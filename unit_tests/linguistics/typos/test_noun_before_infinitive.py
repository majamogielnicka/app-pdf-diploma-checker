"""Tests for the ADMIT_ENJOY_VB filter: "risk" as a noun before an infinitive is not a gerund error."""

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "src"))

from analysis.modules.linguistics.language_error_extractor import is_noun_before_infinitive


def _noun(sentence, word="risk"):
    return is_noun_before_infinitive(sentence, sentence.index(word))


class NounBeforeInfinitiveTest(unittest.TestCase):
    def test_noun_after_preposition(self):
        self.assertTrue(_noun("The helmet lowers exposure to risk to be avoided."))

    def test_noun_after_article(self):
        self.assertTrue(_noun("There is a risk to be considered."))
        self.assertTrue(_noun("The risk to be assessed is small."))

    def test_verb_after_subject(self):
        self.assertFalse(_noun("We risk to lose the data."))
        self.assertFalse(_noun("They enjoy to swim.", "enjoy"))

    def test_start_of_text(self):
        self.assertFalse(_noun("Risk to lose everything.", "Risk"))


if __name__ == "__main__":
    unittest.main()
