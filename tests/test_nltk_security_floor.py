"""Targeted NLTK security-floor and benign ROUGE regressions."""

import pathlib
import sys
import unittest

import nltk
from rouge_score import rouge_scorer

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib


class NltkSecurityRegression(unittest.TestCase):
    def test_locked_and_installed_security_floor(self):
        lock = pathlib.Path(__file__).resolve().parents[1] / "uv.lock"
        data = tomllib.loads(lock.read_text(encoding="utf-8"))
        locked = [p["version"] for p in data["package"] if p["name"] == "nltk"]
        self.assertEqual(len(locked), 1)
        self.assertGreaterEqual(tuple(map(int, locked[0].split("."))), (3, 10, 4))
        self.assertEqual(nltk.__version__, locked[0])

    def test_rouge_identical_text(self):
        scorer = rouge_scorer.RougeScorer(["rouge1", "rougeL"], use_stemmer=True)
        self.assertEqual(
            scorer.score("the cats run", "the cats run")["rougeL"].fmeasure, 1.0
        )

    def test_rouge_disjoint_text(self):
        scorer = rouge_scorer.RougeScorer(["rouge1"], use_stemmer=True)
        self.assertEqual(scorer.score("cat", "dog")["rouge1"].fmeasure, 0.0)


if __name__ == "__main__":
    unittest.main()
