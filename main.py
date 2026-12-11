"""Το runnable πρόγραμμα: διαβάζει αρχεία, καλεί τον πυρήνα, τυπώνει αποτέλεσμα.

Κρατάμε χωριστά:
- core.py  -> η "λογική" (md5_of, crack). Καθαρές συναρτήσεις, χωρίς I/O.
- main.py  -> το "πρόγραμμα" (διάβασμα αρχείων, εκτύπωση, CLI).

Αυτός ο διαχωρισμός κάνει τη λογική εύκολη να τεσταριστεί χωρίς αρχεία.

Χρήση:
    python main.py <hashes_file> <wordlist_file>
"""

import sys
import time

from core import crack


def read_lines(path):
    """Διαβάζει ένα αρχείο κειμένου και επιστρέφει λίστα από γραμμές.

    - Κάθε γραμμή καθαρίζεται από κενά/newline στις άκρες (.strip()).
    - Οι κενές γραμμές αγνοούνται (ώστε ένα τελευταίο κενό row να μη μετράει).
    """
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main(argv):
    # argv[0] είναι το όνομα του script. Θέλουμε 2 ακόμη ορίσματα -> len == 3.
    if len(argv) != 3:
        print("Usage: python main.py <hashes_file> <wordlist_file>")
        return 1  # exit code != 0 => "κάτι πήγε στραβά"

    hashes_path, wordlist_path = argv[1], argv[2]

    target_hashes = read_lines(hashes_path)
    words = read_lines(wordlist_path)

    # Μετράμε μόνο τον χρόνο της ίδιας της επίθεσης, όχι του διαβάσματος.
    start = time.perf_counter()
    found = crack(target_hashes, words)
    elapsed = time.perf_counter() - start

    # Τα ζεύγη που βρέθηκαν.
    for h, word in found.items():
        print(f"{h} -> {word}")

    # Σύνοψη.
    print("-" * 40)
    print(f"Matches: {len(found)} / {len(target_hashes)}")
    print(f"Words tried: {len(words)}")
    print(f"Time: {elapsed:.4f}s")

    return 0


if __name__ == "__main__":
    # sys.exit(...) περνάει το exit code στο λειτουργικό.
    sys.exit(main(sys.argv))
