import unittest
from analyzer import analyze_textblob, analyze_vader


class Sentiment(unittest.TestCase):
    def test_polarity(self):
        for analyze in (analyze_textblob, analyze_vader):
            for text, label in [("excellent", "Positive"), ("terrible", "Negative"), ("", "Neutral")]:
                self.assertEqual(analyze(text)["label"], label)
