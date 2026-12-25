import unittest

from validate_resume import (
    REQUIRED_HEADINGS,
    load_data,
    required_source_text,
    validate_extracted_text,
)


class ExtractedTextHeadingTests(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.lines = [
            self.data["name"],
            *REQUIRED_HEADINGS[:3],
            *required_source_text(self.data),
            *REQUIRED_HEADINGS[3:],
        ]

    def test_accepts_standalone_normalized_headings(self):
        lines = [
            f"  {'   '.join(line.upper().split())}  " if line in REQUIRED_HEADINGS else line
            for line in self.lines
        ]
        validate_extracted_text(self.data, "\n".join(lines), "test extraction")

    def test_rejects_missing_headings(self):
        for heading in REQUIRED_HEADINGS:
            with self.subTest(heading=heading):
                lines = [line for line in self.lines if line != heading]
                with self.assertRaisesRegex(ValueError, "section headings"):
                    validate_extracted_text(self.data, "\n".join(lines), "test extraction")

    def test_rejects_education_after_publications(self):
        lines = [line for line in self.lines if line != "Education"]
        lines.append("Education")
        with self.assertRaisesRegex(ValueError, "section headings"):
            validate_extracted_text(self.data, "\n".join(lines), "test extraction")


if __name__ == "__main__":
    unittest.main()
