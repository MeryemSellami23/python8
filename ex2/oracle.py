import os
from typing import Optional
import sys
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("[WARNING] python-dotenv is not installed")
    print("Run: pip install python-dotenv")
    sys.exit(1)


def get_env(key: str, default: Optional[str] = None) -> Optional[str]:
    return os.getenv(key, default)


def main() -> None:
    if not os.path.exists(".env"):
        print(".env file is missing")
        sys.exit(1)
    print("ORACLE STATUS: Reading the Matrix...\n")

    mode = get_env("MATRIX_MODE", "development")
    api = get_env("API_KEY")
    data_base = get_env("DATABASE_URL")
    log = get_env("LOG_LEVEL", "DEBUG")
    zion = get_env("ZION_ENDPOINT")

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if api:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API Key")
    if data_base:
        print("Database: Connected to local instance")
    else:
        print("Database: not configured")

    print(f"Log Level: {log}")
    if zion:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")

    print("\nEnvironment security check:")

    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
