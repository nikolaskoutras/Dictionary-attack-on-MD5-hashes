# Μd5-dictionary-attack

A Python tool that performs a dictionary attack on MD5 hashes: given a list of
MD5 hashes and a wordlist, it finds which words correspond to which hashes. Runs
locally, with no network access.

## Scope

This project is for learning and interview preparation. The MD5 hashes used for
testing are generated locally from known words; it is not meant to be used
against hashes that are not your own.

## How it works

MD5 is a one-way function, so the original word cannot be computed back from the
hash. Instead, the tool takes each word from the wordlist, computes its MD5, and
checks whether it matches any of the target hashes. A match reveals the word
behind that hash. This works because MD5 is deterministic: the same word always
produces the same hash.

## Project layout

- `core.py` — the logic: `md5_of(word)` and `crack(target_hashes, words)`.
- `main.py` — the CLI program: reads the files, runs the attack, prints results.
- `test_core.py` — unit tests for the core logic.

## Usage

Run it with two files, one MD5 hash per line and one word per line:

```bash
python main.py hashes.txt wordlist.txt
```

Example output:

```
5f4dcc3b5aa765d61d8327deb882cf99 -> password
8621ffdbc5698829397d97767ac13db3 -> dragon
----------------------------------------
Matches: 2 / 3
Words tried: 5
Time: 0.0001s
```

Using the core directly:

```python
from core import md5_of, crack

md5_of("password")
# '5f4dcc3b5aa765d61d8327deb882cf99'

crack(["5f4dcc3b5aa765d61d8327deb882cf99"], ["123456", "password", "qwerty"])
# {'5f4dcc3b5aa765d61d8327deb882cf99': 'password'}
```

## Tests

Uses Python's built-in `unittest` (no dependencies):

```bash
python -m unittest
```

Cases covered:
- hash of a known word is found
- hash not in the wordlist returns no match
- empty wordlist returns no error

## Why MD5 is a poor choice for passwords

MD5 is designed to be fast, so a single machine can compute millions to billions
of hashes per second. For passwords that speed works in the attacker's favour and
makes dictionary and brute-force attacks cheap.

MD5 is also used without a salt in naive setups, so identical passwords produce
identical hashes. That lets an attacker precompute rainbow tables and crack many
passwords at once. A per-user salt prevents this.

For passwords, use a slow, purpose-built hash such as bcrypt or argon2 (or scrypt
/ PBKDF2). These have a tunable cost factor so each guess is expensive, include a
salt by default, and (argon2) also require memory, which makes GPU and ASIC
attacks uneconomical. A fast hash like MD5 is fine for data integrity, but never
for passwords.
