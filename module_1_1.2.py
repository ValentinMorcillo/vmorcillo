#Module 1.2: Test Results Classifier

SLOW_TEST_THRESHOLD_MS = 5000


def group_names_by_status(test_results: list) -> dict:
    statuses = dict.fromkeys(test["status"] for test in test_results)
    return {
        status: [test["name"] for test in test_results if test["status"] == status]
        for status in statuses
    }


def get_failed_tests(test_results: list) -> list:
    return [test for test in test_results if test["status"] == "failed"]


def get_slow_tests(test_results: list) -> list:
    return [test for test in test_results if test["duration"] > SLOW_TEST_THRESHOLD_MS]


def add_speed_badges(test_results: list) -> list:
    return [
        f"{test['name']} ({test['duration']}ms) – "
        f"[{'fast' if test['duration'] < SLOW_TEST_THRESHOLD_MS else 'slow'}]"
        for test in test_results
    ]


def calculate_average_duration(test_results: list) -> float:
    durations = [test["duration"] for test in test_results]
    return sum(durations) / len(durations)


def find_slowest_test(test_results: list) -> dict:
    return max(test_results, key=lambda test: test["duration"])


def get_unique_statuses(test_results: list) -> set:
    return set(test["status"] for test in test_results)


def main() -> None:
    test_results = [
        {"name": "Login test", "duration": 1200, "status": "passed"},
        {"name": "Search test", "duration": 8500, "status": "failed"},
        {"name": "Checkout test", "duration": 3200, "status": "passed"},
        {"name": "Registration test", "duration": 15000, "status": "failed"},
        {"name": "Profile update", "duration": 950, "status": "passed"},
        {"name": "Password reset", "duration": 7200, "status": "skipped"},
        {"name": "Cart validation", "duration": 4300, "status": "passed"},
        {"name": "Payment flow", "duration": 12000, "status": "failed"},
        {"name": "Logout test", "duration": 600, "status": "passed"},
        {"name": "Session timeout", "duration": 9800, "status": "passed"},
    ]

    print("Part 1 - Group by status:", group_names_by_status(test_results))
    print("Part 2 - Failed tests:", get_failed_tests(test_results))
    print("Part 2 - Slow tests:", get_slow_tests(test_results))
    print("Part 3 - Speed badges:", *add_speed_badges(test_results), sep="\n")
    print("Part 4 - Average duration:", calculate_average_duration(test_results))
    print("Part 4 - Slowest test:", find_slowest_test(test_results))
    print("Part 5 - Unique statuses:", get_unique_statuses(test_results))


if __name__ == "__main__":
    main()