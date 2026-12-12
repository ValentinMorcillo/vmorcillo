import os

# Base URL (can be overridden with the TEST_APP_URL environment variable, e.g. by Jenkins)
TEST_APP_URL = os.getenv("TEST_APP_URL", "https://the-internet.herokuapp.com")

# Configuration
DEFAULT_CONFIGURATION_FILE = "configs/test_data/configuration.json"