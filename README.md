# md5-dictionary-attack

A small, educational Python tool that performs a **dictionary attack** on MD5 hashes:
given a list of MD5 hashes and a wordlist, it finds which words correspond to which
hashes. Runs **locally, with no network access**.

> This project exists for learning and interview preparation — not for use against
> hashes that aren't yours.

## ⚠️ Scope / Ethical use

**I only use MD5 hashes that I created myself for testing**, from words I know in advance.
No third-party hashes, no real password databases, no network use. The goal is to
understand *how* such an attack works so that I know how to defend against it.

## How it works

MD5 is a **one-way** function: you cannot compute the original word back from the hash.
So we don't "reverse" anything. Instead:

1. We take each word from the wordlist.
2. We compute its MD5.
3. We check whether it matches any of the target hashes.

If it matches → we found the word behind the hash. This works because MD5 is
**deterministic** (the same word always produces the same hash).

## Project layout

- `core.py` — the logic: `md5_of(word)` and `crack(target_hashes, words)`. Pure functions, no I/O.
- `main.py` — the runnable program: reads the files, runs the attack, prints the results.
- `test_core.py` — unit tests for the core logic.

## Usage

Run it from the command line with two files — one with MD5 hashes (one per line),
one with the wordlist (one word per line):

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

Or use the core directly from Python:

```python
from core import md5_of, crack

md5_of("password")
# '5f4dcc3b5aa765d61d8327deb882cf99'

targets = ["5f4dcc3b5aa765d61d8327deb882cf99"]   # hash of the word "password"
wordlist = ["123456", "password", "qwerty"]
crack(targets, wordlist)
# {'5f4dcc3b5aa765d61d8327deb882cf99': 'password'}
```

## Tests

No dependencies — uses Python's built-in `unittest`:

```bash
python -m unittest
```

Covers the three required cases:
- hash of a known word → found
- hash not in the wordlist → no match
- empty wordlist → no error

## Why MD5 is a bad choice for passwords (the security part)

This is the point that matters in an interview:

- **MD5 is very fast.** It was designed for speed (checksums, integrity). On an ordinary
  computer you can compute **millions–billions** of MD5 hashes per second. For passwords
  that is exactly the problem: whatever is fast for you is fast for the attacker too.
  A dictionary or brute-force attack becomes cheap.

- **It is unsalted.** Without a salt, identical passwords produce identical hashes. That
  lets an attacker precompute **rainbow tables** and crack many passwords at once. A salt
  (a random per-user value) breaks that ability.

- **The fix: slow, deliberately expensive password hashes** — **bcrypt** or **argon2**
  (or scrypt / PBKDF2). They are built to:
  - be **slow, with a tunable cost** (work factor), so every guess costs something,
  - include a **salt** automatically,
  - (argon2) also demand **memory**, making GPU/ASIC attacks uneconomical.

In short: for **data integrity** → a fast hash is fine. For **passwords** → never a fast
hash; always bcrypt/argon2 with a salt.
