"""Ο πυρήνας του dictionary attack σε MD5 hashes.

Ιδέα: δεν "σπάμε" το MD5. Το MD5 είναι μονόδρομο (one-way) — δεν γίνεται
να το αντιστρέψεις. Αυτό που κάνουμε: παίρνουμε κάθε λέξη από ένα wordlist,
υπολογίζουμε το δικό της MD5, και κοιτάμε αν ταιριάζει με κάποιο από τα
hashes-στόχους. Αν ταιριάζει -> βρήκαμε τη λέξη πίσω από το hash.
"""

import hashlib


def md5_of(word: str) -> str:
    """Επιστρέφει το MD5 hash μιας λέξης, σε hex (π.χ. '5f4dcc3b...')."""
    return hashlib.md5(word.encode("utf-8")).hexdigest()


def crack(target_hashes, words):
    """Βρίσκει ποιες λέξεις αντιστοιχούν στα target_hashes.

    target_hashes: iterable από MD5 hashes (hex strings)
    words: iterable από λέξεις του wordlist

    Επιστρέφει dict: { hash -> λέξη } μόνο για όσα βρέθηκαν.
    """
    # Κανονικοποίηση: μικρά γράμματα, χωρίς κενά, για σίγουρη σύγκριση.
    wanted = {h.strip().lower() for h in target_hashes if h.strip()}
    found = {}
    for word in words:
        h = md5_of(word)
        if h in wanted:
            found[h] = word
    return found
