"""Host-side checks for the repository assets and demo audio (not ESP32 tests)."""

import re
import struct
import tempfile
import unittest
import wave
import xml.etree.ElementTree as ET
from pathlib import Path

from generate_demo_audio import generate_demo


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_demo_audio(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "demo.wav"
            generate_demo(output)
            with wave.open(str(output), "rb") as wav:
                self.assertEqual(wav.getnchannels(), 1)
                self.assertEqual(wav.getsampwidth(), 2)
                self.assertEqual(wav.getframerate(), 44_100)
                self.assertEqual(wav.getnframes(), 26_460)
                samples = struct.unpack("<26460h", wav.readframes(wav.getnframes()))
                self.assertEqual(samples[0], 0)
                self.assertEqual(samples[-1], 0)
                self.assertGreater(max(map(abs, samples)), 0)
                self.assertLess(max(map(abs, samples)), 5_000)

    def test_banner_is_valid_xml(self):
        svg = ET.parse(ROOT / "assets" / "sonus-x-banner.svg")
        self.assertEqual(svg.getroot().tag, "{http://www.w3.org/2000/svg}svg")

    def test_relative_markdown_links(self):
        documents = [*ROOT.glob("*.md")]
        for folder in ("docs", "firmware", "hardware", "assets", "examples"):
            documents.extend((ROOT / folder).rglob("*.md"))
        for document in documents:
            for target in re.findall(r"\]\(([^)#]+)\)", document.read_text(encoding="utf-8")):
                if "://" in target:
                    continue
                with self.subTest(document=document, target=target):
                    self.assertTrue((document.parent / target).exists())


if __name__ == "__main__":
    unittest.main()
