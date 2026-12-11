import hashlib


def md5_of(word):
    return hashlib.md5(word.encode("utf-8")).hexdigest()


def crack(target_hashes, words):
    wanted = {h.strip().lower() for h in target_hashes if h.strip()}
    found = {}
    for word in words:
        h = md5_of(word)
        if h in wanted:
            found[h] = word
    return found
