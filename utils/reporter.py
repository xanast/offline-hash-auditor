import json
import os
from datetime import datetime


def save_json_report(report_data, output_path):

    directory = os.path.dirname(output_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)


def build_report(target_hash, algorithm, wordlist_path, wordlist_stats, result):

    return {
        "timestamp": datetime.now().isoformat(),
        "target_hash": target_hash,
        "algorithm": algorithm,
        "wordlist_path": wordlist_path,
        "wordlist_entries": wordlist_stats["entries"],
        "wordlist_file_size_kb": round(wordlist_stats["file_size_kb"], 2),
        "match_found": result["found"],
        "matched_password": result["password"],
        "attempts": result["attempts"],
        "elapsed_time_seconds": round(result["time"], 4),
    }