import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import main


class TestEntry(unittest.TestCase):
    def test_gate_length_including_newline(self):
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY) + 1, 160)

    def test_not_only_whitespace(self):
        self.assertTrue(main.ENTRY.strip())

    def test_single_line_no_explanation(self):
        self.assertNotIn("\n", main.ENTRY)

    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "entry.txt")
            subprocess.run([sys.executable, main.__file__, out], check=True)
            with open(out, encoding="utf-8") as f:
                content = f.read()
            self.assertEqual(content, main.ENTRY + "\n")
            self.assertLessEqual(len(content), 160)


if __name__ == "__main__":
    unittest.main()
