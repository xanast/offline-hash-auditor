import argparse

from auditor.hash_cracker import crack_hash
from utils.console import error, info, success, warning
from utils.hash_utils import detect_hash_algorithm
from utils.reporter import build_report, save_json_report
from utils.validator import get_wordlist_stats, validate_inputs


def main():
    parser = argparse.ArgumentParser(description="Offline Hash Auditor")

    parser.add_argument(
        "-t",
        "--target",
        required=True,
        help="Target hash",
    )

    parser.add_argument(
        "-w",
        "--wordlist",
        required=True,
        help="Wordlist path",
    )

    parser.add_argument(
        "-o",
        "--output",
        default="reports/report.json",
        help="Path to JSON report output file",
    )

    parser.add_argument(
        "-p",
        "--progress-interval",
        type=int,
        default=1000,
        help="Show progress every N attempts",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Show every tested word",
    )

    parser.add_argument(
        "--threads",
        type=int,
        default=4,
        help="Number of worker threads",
    )

    args = parser.parse_args()

    try:
        if args.threads < 1:
            raise ValueError("Threads must be at least 1")

        algorithm = detect_hash_algorithm(args.target)
        validate_inputs(args.target, algorithm, args.wordlist)

        wordlist_stats = get_wordlist_stats(args.wordlist)

        info("Starting offline hash audit...")
        info(f"Detected algorithm : {algorithm}")
        info(f"Wordlist           : {args.wordlist}")
        info(f"Target             : {args.target}")
        info(f"Wordlist entries   : {wordlist_stats['entries']}")
        info(f"File size          : {wordlist_stats['file_size_kb']:.2f} KB")
        info(f"Threads            : {args.threads}")

        if args.verbose:
            warning("Verbose mode enabled")

        result = crack_hash(
            target_hash=args.target,
            algorithm=algorithm,
            wordlist_path=args.wordlist,
            total_words=wordlist_stats["entries"],
            progress_interval=args.progress_interval,
            verbose=args.verbose,
            threads=args.threads,
        )

        info(f"Attempts           : {result['attempts']}")
        info(f"Time               : {result['time']:.4f} seconds")

        if result["found"]:
            success(f"Match found: {result['password']}")
        else:
            warning("No match found")

        report_data = build_report(
            target_hash=args.target,
            algorithm=algorithm,
            wordlist_path=args.wordlist,
            wordlist_stats=wordlist_stats,
            result=result,
        )

        save_json_report(report_data, args.output)
        success(f"Report saved to: {args.output}")

    except Exception as exc:
        error(str(exc))


if __name__ == "__main__":
    main()