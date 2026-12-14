"""Tests for main.py: verification invariants and deterministic output."""

import hashlib
import os
import struct
import sys
import tempfile
import unittest
import zlib

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main as news_image  # noqa: E402


def make_png(path, width=1024, height=1024):
    """Write a minimal valid PNG with the given IHDR dimensions."""
    def chunk(tag, data):
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    raw = b"".join(b"\x00" + b"\x00\x00\x00" * width for _ in range(height))
    png = (news_image.PNG_SIGNATURE + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return path


class VerifyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_verify_accepts_expected_image(self):
        path = make_png(os.path.join(self.tmp.name, "entry.png"))
        report = news_image.verify(path)
        self.assertEqual((report["width"], report["height"]), (1024, 1024))
        self.assertLessEqual(report["bytes"], news_image.MAX_BYTES)
        with open(path, "rb") as fh:
            self.assertEqual(report["sha256"],
                             hashlib.sha256(fh.read()).hexdigest())

    def test_verify_rejects_wrong_dimensions(self):
        path = make_png(os.path.join(self.tmp.name, "small.png"), 512, 512)
        with self.assertRaises(ValueError):
            news_image.verify(path)

    def test_verify_rejects_non_png(self):
        path = os.path.join(self.tmp.name, "fake.png")
        with open(path, "wb") as fh:
            fh.write(b"this is not a png at all........")
        with self.assertRaises(ValueError):
            news_image.verify(path)

    def test_verify_rejects_missing_file(self):
        with self.assertRaises(ValueError):
            news_image.verify(os.path.join(self.tmp.name, "nope.png"))


class WriteEntryTest(unittest.TestCase):
    def test_output_is_byte_identical_across_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = make_png(os.path.join(tmp, "entry.png"))
            first = news_image.write_entry(os.path.join(tmp, "a"), source=src)
            second = news_image.write_entry(os.path.join(tmp, "b"), source=src)
            with open(first, "rb") as fh:
                first_bytes = fh.read()
            with open(second, "rb") as fh:
                self.assertEqual(first_bytes, fh.read())


class ShippedImageTest(unittest.TestCase):
    @unittest.skipUnless(os.path.isfile(news_image.ENTRY_PNG),
                         "entry.png not present in this checkout")
    def test_shipped_entry_png_satisfies_invariants(self):
        report = news_image.verify()
        self.assertEqual((report["width"], report["height"]), (1024, 1024))


if __name__ == "__main__":
    unittest.main()
