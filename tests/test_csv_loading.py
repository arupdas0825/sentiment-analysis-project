import unittest

import pandas as pd

from utils import get_texts_from_dataframe, load_csv_bytes


class CsvLoadingTests(unittest.TestCase):
    def test_accepts_camel_case_xquik_aliases(self):
        frame = pd.DataFrame({"replyText": [" Useful update ", None, ""]})

        texts, error = get_texts_from_dataframe(frame)

        self.assertEqual(texts, ["Useful update"])
        self.assertIsNone(error)

    def test_reports_non_utf8_upload(self):
        texts, error = load_csv_bytes(b"text\n\xff")

        self.assertIsNone(texts)
        self.assertEqual(error, "CSV must use UTF-8 encoding.")

    def test_reports_empty_upload(self):
        texts, error = load_csv_bytes(b"")

        self.assertIsNone(texts)
        self.assertEqual(error, "CSV file is empty.")

    def test_supports_utf8_byte_order_mark(self):
        texts, error = load_csv_bytes(b"\xef\xbb\xbftext\nhello\n")

        self.assertEqual(texts, ["hello"])
        self.assertIsNone(error)


if __name__ == "__main__":
    unittest.main()
