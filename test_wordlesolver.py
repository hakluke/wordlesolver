#!/usr/bin/env python3
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(ROOT, "wordlesolver.py")


def run_solver(args, cwd=None):
    return subprocess.run(
        [sys.executable, SCRIPT, *args],
        cwd=cwd or ROOT,
        capture_output=True,
        text=True,
    )


class WordleSolverTests(unittest.TestCase):
    def test_default_example_still_works(self):
        result = run_solver(["fa", "bqwetl", "f___r"])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(
            result.stdout.splitlines(),
            ["Loaded 2315 words from dictionary.", "favor", "friar"],
        )

    def test_invalid_letters_exit_with_error(self):
        result = run_solver(["FA!", "bqwetl", "f___r"])
        self.assertEqual(result.returncode, 1)
        self.assertIn(
            "The first and second arguments should either be lowercase letters",
            result.stdout,
        )
        self.assertNotIn("favor", result.stdout.splitlines())

    def test_invalid_placement_exits_with_error(self):
        result = run_solver(["fa", "bqwetl", "f__R"])
        self.assertEqual(result.returncode, 1)
        self.assertIn("exactly 5 characters long", result.stdout)

    def test_wrong_argument_count_exits_with_error(self):
        result = run_solver([])
        self.assertEqual(result.returncode, 1)
        self.assertIn("Usage:", result.stdout)

    def test_word_list_loads_outside_repo_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_solver(["fa", "bqwetl", "f___r"], cwd=tmp)
        self.assertEqual(result.returncode, 0)
        self.assertIn("favor", result.stdout.splitlines())
        self.assertIn("friar", result.stdout.splitlines())

    def test_word_list_loads_when_script_is_symlinked(self):
        with tempfile.TemporaryDirectory() as tmp:
            link = os.path.join(tmp, "wordlesolver.py")
            os.symlink(SCRIPT, link)
            result = subprocess.run(
                [sys.executable, link, "fa", "bqwetl", "f___r"],
                cwd=tmp,
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.returncode, 0)
        self.assertIn("favor", result.stdout.splitlines())
        self.assertIn("friar", result.stdout.splitlines())

    def test_yellow_letter_excludes_that_position(self):
        result = run_solver(["fa", "bqwetl", "f___r", "a:2"])
        self.assertEqual(result.returncode, 0)
        words = result.stdout.splitlines()[1:]
        self.assertEqual(words, ["friar"])
        self.assertNotIn("favor", words)

    def test_yellow_placeholder_keeps_default_results(self):
        result = run_solver(["fa", "bqwetl", "f___r", "?"])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.splitlines()[1:], ["favor", "friar"])

    def test_invalid_yellow_exits_with_error(self):
        result = run_solver(["fa", "bqwetl", "f___r", "a:9"])
        self.assertEqual(result.returncode, 1)
        self.assertIn("Yellow letters should be letter:position pairs", result.stdout)


if __name__ == "__main__":
    unittest.main()
