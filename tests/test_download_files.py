"""Tests that a downloaded file has the right content."""
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from toolbox.sets.dw.download import Download

CONTENT = bytes(range(256)) * 100


class FileHandler(BaseHTTPRequestHandler):
    """Serve the same content for every path. Paths with "norange" ignore the Range header."""

    def do_GET(self):  # pylint: disable=invalid-name
        """Answer with the whole file, or with the rest of it for a Range request."""
        requested_range = self.headers.get("Range")
        start = 0
        if requested_range and "norange" not in self.path:
            start = int(requested_range.removeprefix("bytes=").removesuffix("-"))
        body = CONTENT[start:]
        self.send_response(206 if start else 200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # pylint: disable=arguments-differ
        """Keep the test output clean."""


class TestDownloadedFiles(unittest.TestCase):
    """Testing class for the files written by a download."""

    def setUp(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), FileHandler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.url = f"http://127.0.0.1:{server.server_port}"
        directory = tempfile.TemporaryDirectory()  # pylint: disable=consider-using-with
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)
        self.file = self.directory / "file.bin"

    def download(self, path="file.bin", **options):
        """Download a file from the local server."""
        Download(f"{self.url}/{path}", des=str(self.file), quiet=True, **options).download()

    def test_new_file(self):
        """A new file has the content from the server."""
        self.download()
        self.assertEqual(CONTENT, self.file.read_bytes())

    def test_force_replaces_the_file(self):
        """The old content is gone after an overwrite."""
        self.file.write_bytes(b"old content")
        self.download(overwrite=True)
        self.assertEqual(CONTENT, self.file.read_bytes())

    def test_resume_downloads_only_the_rest(self):
        """A partial file is completed."""
        self.file.write_bytes(CONTENT[:1000])
        self.download(continue_download=True)
        self.assertEqual(CONTENT, self.file.read_bytes())

    def test_resume_keeps_a_complete_file(self):
        """A complete file does not change."""
        self.file.write_bytes(CONTENT)
        self.download(continue_download=True)
        self.assertEqual(CONTENT, self.file.read_bytes())

    def test_resume_refuses_a_larger_file(self):
        """A file larger than the original is not a partial download."""
        self.file.write_bytes(CONTENT + b"more")
        with self.assertRaises(SystemExit):
            self.download(continue_download=True)
        self.assertEqual(CONTENT + b"more", self.file.read_bytes())

    def test_resume_starts_again_without_range_support(self):
        """The server sends the whole file, so it must replace the partial one."""
        self.file.write_bytes(CONTENT[:1000])
        self.download("norange.bin", continue_download=True)
        self.assertEqual(CONTENT, self.file.read_bytes())

    def test_batch_resume_downloads_the_other_files_from_the_start(self):
        """Resuming the first file does not affect the second one."""
        (self.directory / "one.bin").write_bytes(CONTENT[:1000])
        urls = self.directory / "urls.txt"
        urls.write_text(f"{self.url}/one.bin\n{self.url}/two.bin", encoding="utf8")
        Download(str(urls), des=str(self.directory), quiet=True, batch=True,
                 continue_download=True).download()
        self.assertEqual(CONTENT, (self.directory / "one.bin").read_bytes())
        self.assertEqual(CONTENT, (self.directory / "two.bin").read_bytes())


if __name__ == '__main__':
    unittest.main()
