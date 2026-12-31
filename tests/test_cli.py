"""Module for testing that every command starts."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from typer.testing import CliRunner
from toolbox.cli import app

runner = CliRunner()


class TestCli(unittest.TestCase):
    """Testing class for the main command line."""

    def test_help_works_for_every_command(self):
        """Help is the first thing a new user runs, so it must never crash."""
        commands = [
            [],
            ["business"],
            ["business", "working-days"],
            ["business", "working-hours"],
            ["dw"],
            ["dw", "url"],
            ["hash"],
            ["hash", "files"],
        ]
        for command in commands:
            with self.subTest(command=command):
                result = runner.invoke(app, [*command, "--help"])
                self.assertEqual(0, result.exit_code, result.output)
                self.assertIn("Usage", result.output)

    def test_hash_files_uses_sha512_by_default(self):
        """Hash a file without choosing an algorithm."""
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "example.txt"
            file.write_bytes(b"example")
            result = runner.invoke(app, ["hash", "files", "--file", str(file)])
        self.assertEqual(0, result.exit_code, result.output)
        self.assertIn("sha512", result.output)
        self.assertIn(hashlib.sha512(b"example").hexdigest()[:10], result.output)

    def test_hash_files_includes_the_last_partial_chunk(self):
        """Include bytes after a full block in the digest."""
        data = b"a" * (1024 * 1024) + b"end"
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "large.bin"
            file.write_bytes(data)
            result = runner.invoke(app, ["hash", "files", "--file", str(file)])
        self.assertEqual(0, result.exit_code, result.output)
        self.assertIn(hashlib.sha512(data).hexdigest()[:10], result.output)

    def test_hash_files_shows_the_whole_hash(self):
        """The hash is folded in a narrow terminal, not cut."""
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "example.txt"
            file.write_bytes(b"example")
            result = runner.invoke(app, ["hash", "files", "--file", str(file)],
                                   env={"COLUMNS": "80"})
        rows = [line.split("│") for line in result.output.splitlines() if line.startswith("│")]
        shown_hash = "".join(row[2].strip() for row in rows)
        self.assertEqual(hashlib.sha512(b"example").hexdigest(), shown_hash)


if __name__ == '__main__':
    unittest.main()
