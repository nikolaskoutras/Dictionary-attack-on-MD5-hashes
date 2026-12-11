import unittest

from core import md5_of, crack


class TestCrack(unittest.TestCase):

    def test_known_word_is_found(self):
        wordlist = ["123456", "password", "qwerty"]
        target = md5_of("password")
        self.assertEqual(crack([target], wordlist), {target: "password"})

    def test_hash_not_in_wordlist_returns_no_match(self):
        wordlist = ["123456", "password", "qwerty"]
        target = md5_of("this-word-is-not-here")
        self.assertEqual(crack([target], wordlist), {})

    def test_empty_wordlist_does_not_crash(self):
        target = md5_of("password")
        self.assertEqual(crack([target], []), {})


if __name__ == "__main__":
    unittest.main()
