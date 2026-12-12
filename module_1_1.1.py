#Module 1.1: Test Log Analysis (Frequency Dictionary)


def count_log_entries(test_log: str) -> dict:
    entries = test_log.split()
    return {entry: entries.count(entry) for entry in dict.fromkeys(entries)}


def format_frequencies(frequencies: dict) -> str:
    sorted_entries = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)
    return "\n".join(f"{entry}: {count} occurrences" for entry, count in sorted_entries)


def main() -> None:
    test_log = "PASS FAIL PASS PASS FAIL ERROR PASS FAIL ERROR FAIL PASS TIMEOUT ERROR PASS FAIL"

    frequencies = count_log_entries(test_log)
    print(frequencies)
    print(format_frequencies(frequencies))


if __name__ == "__main__":
    main()