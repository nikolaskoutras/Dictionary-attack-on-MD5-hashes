"""Tests για τον πυρήνα (core.py).

Τρέχουν με το unittest της Python (δεν χρειάζεται εγκατάσταση τίποτα):

    python -m unittest

Καλύπτουμε τις 3 περιπτώσεις που ζητάει το brief:
  1. hash γνωστής λέξης -> βρίσκεται
  2. hash εκτός wordlist -> κανένα match
  3. κενό wordlist -> χωρίς σφάλμα
"""

import unittest

from core import md5_of, crack


class TestCrack(unittest.TestCase):

    def test_known_word_is_found(self):
        # Φτιάχνουμε ΕΜΕΙΣ το hash μιας λέξης που ΥΠΑΡΧΕΙ στο wordlist.
        wordlist = ["123456", "password", "qwerty"]
        target = md5_of("password")

        found = crack([target], wordlist)

        self.assertEqual(found, {target: "password"})

    def test_hash_not_in_wordlist_returns_no_match(self):
        # Το hash μιας λέξης που ΔΕΝ είναι στο wordlist -> άδειο αποτέλεσμα.
        wordlist = ["123456", "password", "qwerty"]
        target = md5_of("this-word-is-not-here")

        found = crack([target], wordlist)

        self.assertEqual(found, {})

    def test_empty_wordlist_does_not_crash(self):
        # Κενό wordlist -> δεν σκάει, απλώς δεν βρίσκει τίποτα.
        target = md5_of("password")

        found = crack([target], [])

        self.assertEqual(found, {})


if __name__ == "__main__":
    unittest.main()
