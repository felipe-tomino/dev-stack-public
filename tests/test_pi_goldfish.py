"""Offline EGM transport checks with a fake Pi child; no provider inference.

Run: python3 -m unittest discover -s tests -p test_pi_goldfish.py -v
"""
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/egm"
RUNNER = SKILL / "scripts/pi_goldfish.py"
FAKE_PI = r'''
import json, os, pathlib, stat, sys, time
if '--help' in sys.argv:
    print('--print --mode --no-session --no-extensions --no-mcp --no-skills '
          '--no-prompt-templates --no-context-files --no-tools --model --system-prompt')
    sys.exit(0)
args = sys.argv[1:]
system_path = pathlib.Path(args[args.index('--system-prompt') + 1])
prompt = sys.stdin.read()
observation = {'args': args, 'stdin': prompt, 'system': system_path.read_text(),
               'system_path': str(system_path), 'mode': stat.S_IMODE(system_path.stat().st_mode),
               'cwd': os.getcwd()}
pathlib.Path(os.environ['EGM_TEST_LOG'], str(os.getpid()) + '.json').write_text(json.dumps(observation))
mode = os.environ.get('EGM_TEST_MODE', '')
if mode == 'partial_failure' and 'FAIL_THIS_REVIEWER' in prompt:
    print('synthetic sensitive provider error', file=sys.stderr)
    sys.exit(1)
if mode == 'timeout':
    time.sleep(5)
if mode == 'tool':
    print(json.dumps({'type': 'tool_execution_start', 'toolName': 'read'}))
if mode == 'malformed':
    print('not a JSON event')
    sys.exit(0)
stop = 'length' if mode == 'truncated' else 'stop'
print(json.dumps({'type': 'message_end', 'message': {'role': 'assistant',
    'stopReason': stop, 'content': [{'type': 'text', 'text': 'Synthetic reviewer report.'}]}}))
if mode != 'nonterminal':
    print(json.dumps({'type': 'agent_end', 'messages': []}))
'''


class PiGoldfishTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="egm-regression-")
        self.addCleanup(self.temporary.cleanup)
        self.temp = Path(self.temporary.name).resolve()
        self.workspace = self.temp / "project"
        self.workspace.mkdir()
        self.bin = self.temp / "bin"
        self.bin.mkdir()
        fake = self.bin / "pi"
        fake.write_text("#!" + sys.executable + "\n" + FAKE_PI)
        fake.chmod(0o700)
        self.log = self.temp / "calls"
        self.log.mkdir()
        # Large enough to expose passing source bytes through argv on macOS.
        self.target = self.workspace / "design.md"
        self.target.write_text("\n".join("CURATED_SOURCE_" + str(i) + "x" * 3000
                                         for i in range(1, 121)) + "\n")
        (self.workspace / "not-approved.txt").write_text("UNAPPROVED_SOURCE_SENTINEL")
        self.policy = self.workspace / "AGENTS.md"
        self.policy.write_text("MANDATORY_POLICY_SENTINEL: synthetic read-only boundary.")
        match = re.search(r"```json\n(.*?)\n```", (SKILL / "RUNTIME.md").read_text(), re.S)
        self.request = json.loads(match.group(1))
        self.request.update(workspace=str(self.workspace), model="synthetic/no-inference:high",
                            policy_files=[str(self.policy)])
        for task in self.request["tasks"]:
            for item in task["files"]:
                if item["path"].endswith("/design.md"):
                    item["path"] = str(self.target)
                elif item["path"].endswith("/zoom-out-standard.md"):
                    item["path"] = str(SKILL / "upstream/resources/document_standards/zoom-out-standard.md")
                else:
                    self.fail("documented example gained an unhandled evidence path")

    def run_request(self, name, mode="", timeout=10):
        request_file = self.temp / (name + "-request.json")
        request_file.write_text(json.dumps(self.request))
        output = self.temp / name
        env = {**os.environ, "PATH": str(self.bin) + os.pathsep + os.environ.get("PATH", ""),
               "EGM_TEST_LOG": str(self.log), "EGM_TEST_MODE": mode}
        result = subprocess.run(
            [sys.executable, str(RUNNER), str(request_file), "--output", str(output),
             "--timeout", str(timeout)], env=env, capture_output=True, text=True, timeout=20
        )
        return result, output

    def assert_no_ephemeral_or_raw_files(self, output):
        self.assertFalse(list(output.glob(".egm-system-*")))
        self.assertFalse(list(output.glob("*.jsonl")))
        self.assertFalse(list(output.glob("*.txt")))

    def test_documented_example_uses_stdin_private_system_file_and_no_tools(self):
        result, output = self.run_request("success")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["tools"], [])
        self.assertEqual(len(receipt["results"]), 2)
        self.assertTrue(all(item["status"] == "completed" for item in receipt["results"]))
        calls = [json.loads(path.read_text()) for path in self.log.iterdir()]
        self.assertEqual(len(calls), 2)
        self.assertEqual(len({call["system_path"] for call in calls}), 2)
        for call in calls:
            arguments = " ".join(call["args"])
            self.assertNotIn("CURATED_SOURCE_", arguments)
            self.assertNotIn("MANDATORY_POLICY_SENTINEL", arguments)
            self.assertNotIn("Exact Stage 5 prompt", arguments)
            self.assertLess(len(arguments), 4096)
            self.assertIn("CURATED_SOURCE_120", call["stdin"])
            self.assertIn("MANDATORY_POLICY_SENTINEL", call["system"])
            self.assertNotIn("UNAPPROVED_SOURCE_SENTINEL", call["stdin"] + call["system"])
            self.assertEqual(call["mode"], stat.S_IRUSR | stat.S_IWUSR)
            self.assertFalse(Path(call["system_path"]).exists())
            self.assertEqual(Path(call["cwd"]), output)
            for flag in ("--no-tools", "--no-session", "--no-context-files", "--no-mcp", "--no-extensions"):
                self.assertIn(flag, call["args"])
            self.assertNotIn("--approve", call["args"])
            self.assertNotIn("--no-approve", call["args"])
        self.assert_no_ephemeral_or_raw_files(output)

    def test_one_failed_child_keeps_stage_incomplete_and_cleans_system_files(self):
        self.request["tasks"][0]["prompt"] += " FAIL_THIS_REVIEWER"
        result, output = self.run_request("partial", "partial_failure")
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        statuses = [item["status"] for item in json.loads(result.stdout)["results"]]
        self.assertEqual(statuses, ["failed", "completed"])
        self.assertEqual(len(list(output.glob("*.md"))), 1)
        self.assertNotIn("synthetic sensitive provider error", result.stdout + result.stderr)
        self.assert_no_ephemeral_or_raw_files(output)

    def test_tool_invalid_partial_and_truncated_responses_fail_closed(self):
        for mode in ("tool", "malformed", "nonterminal", "truncated"):
            with self.subTest(mode=mode):
                result, output = self.run_request(mode, mode)
                self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
                self.assertTrue(all(item["status"] == "failed" for item in json.loads(result.stdout)["results"]))
                self.assertFalse(list(output.glob("*.md")))
                self.assert_no_ephemeral_or_raw_files(output)

    def test_timeout_cleans_private_system_files(self):
        result, output = self.run_request("timeout", "timeout", timeout=1)
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        self.assertTrue(all(item["status"] == "failed" for item in json.loads(result.stdout)["results"]))
        self.assert_no_ephemeral_or_raw_files(output)


if __name__ == "__main__":
    unittest.main()
