import hashlib


def detect_hash_algorithm(hash_value):

    length = len(hash_value)

    if length == 32:
        return "md5"

    if length == 40:
        return "sha1"

    if length == 64:
        return "sha256"

    raise ValueError("Could not detect hash algorithm")


def hash_word(word, algorithm):

    encoded = word.encode("utf-8")

    if algorithm == "md5":
        return hashlib.md5(encoded).hexdigest()

    if algorithm == "sha1":
        return hashlib.sha1(encoded).hexdigest()

    if algorithm == "sha256":
        return hashlib.sha256(encoded).hexdigest()

    raise ValueError("Unsupported algorithm")