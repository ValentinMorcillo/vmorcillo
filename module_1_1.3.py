#Module 1.3: Environment Config Merge


def merge_configs(default_config: dict, override_config: dict) -> dict:
    return {**default_config, **override_config}


def main() -> None:
    default_config = {
        "base_url": "http://localhost:3000",
        "timeout": 30000,
        "retries": 3,
        "headless": False,
        "browser": "chromium",
    }
    ci_config = {
        "base_url": "https://staging.example.com",
        "timeout": 15000,
        "headless": True,
    }

    print(merge_configs(default_config, ci_config))


if __name__ == "__main__":
    main()