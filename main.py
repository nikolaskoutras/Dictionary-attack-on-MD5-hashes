import sys
import time

from core import crack


def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main(argv):
    if len(argv) != 3:
        print("Usage: python main.py <hashes_file> <wordlist_file>")
        return 1

    target_hashes = read_lines(argv[1])
    words = read_lines(argv[2])

    start = time.perf_counter()
    found = crack(target_hashes, words)
    elapsed = time.perf_counter() - start

    for h, word in found.items():
        print(f"{h} -> {word}")

    print("-" * 40)
    print(f"Matches: {len(found)} / {len(target_hashes)}")
    print(f"Words tried: {len(words)}")
    print(f"Time: {elapsed:.4f}s")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
