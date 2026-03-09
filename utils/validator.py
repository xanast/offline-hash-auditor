import os


SUPPORTED_ALGORITHMS = ["md5", "sha1", "sha256"]


def validate_inputs(target_hash, algorithm, wordlist):

    if algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError("Unsupported algorithm")

    if not os.path.isfile(wordlist):
        raise FileNotFoundError("Wordlist file not found")

    if len(target_hash.strip()) == 0:
        raise ValueError("Target hash is empty")


def get_wordlist_stats(wordlist_path):

    if not os.path.isfile(wordlist_path):
        raise FileNotFoundError("Wordlist file not found")

    entries = 0

    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            if line.strip():
                entries += 1

    file_size_bytes = os.path.getsize(wordlist_path)
    file_size_kb = file_size_bytes / 1024

    return {
        "entries": entries,
        "file_size_bytes": file_size_bytes,
        "file_size_kb": file_size_kb,
    }