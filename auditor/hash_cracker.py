import math
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from utils.console import info
from utils.hash_utils import hash_word


def check_chunk(words, target_hash, algorithm, start_index=0, verbose=False):
    attempts = 0

    for word in words:
        cleaned_word = word.strip()

        if not cleaned_word:
            continue

        attempts += 1

        if verbose:
            info(f"Testing word #{start_index + attempts}: {cleaned_word}")

        current_hash = hash_word(cleaned_word, algorithm)

        if current_hash == target_hash:
            return {
                "found": True,
                "password": cleaned_word,
                "attempts": attempts,
            }

    return {
        "found": False,
        "password": None,
        "attempts": attempts,
    }


def split_into_chunks(items, chunk_size):
    for i in range(0, len(items), chunk_size):
        yield items[i:i + chunk_size], i


def crack_hash(
    target_hash,
    algorithm,
    wordlist_path,
    total_words=None,
    progress_interval=1000,
    verbose=False,
    threads=4,
):
    start_time = time.time()

    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as file:
        all_words = [line.strip() for line in file if line.strip()]

    if not all_words:
        return {
            "found": False,
            "password": None,
            "attempts": 0,
            "time": 0,
        }

    total_entries = len(all_words)
    chunk_size = max(1, math.ceil(total_entries / threads))

    total_attempts = 0
    processed_words = 0

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = []

        for chunk, start_index in split_into_chunks(all_words, chunk_size):
            future = executor.submit(
                check_chunk,
                chunk,
                target_hash,
                algorithm,
                start_index,
                verbose,
            )
            futures.append((future, len(chunk)))

        for future, chunk_length in futures:
            result = future.result()

            total_attempts += result["attempts"]
            processed_words += chunk_length

            if progress_interval > 0 and processed_words % progress_interval == 0:
                if total_words is not None:
                    info(f"Progress: {min(processed_words, total_words)} / {total_words} words checked")
                else:
                    info(f"Progress: {processed_words} words checked")

            if result["found"]:
                elapsed = time.time() - start_time
                return {
                    "found": True,
                    "password": result["password"],
                    "attempts": total_attempts,
                    "time": elapsed,
                }

    elapsed = time.time() - start_time

    return {
        "found": False,
        "password": None,
        "attempts": total_attempts,
        "time": elapsed,
    }