
import json
import os
from pathlib import Path
from getpass import getpass

CONFIG_FILE = Path(__file__).parent / "config.json"

BASE_URL = "https://integrations-assignment-ticketforge.vercel.app"


def setup():
    """Configure and save TicketForge credentials."""

    print("\n=== TicketForge Setup ===")

    username = input("Username: ").strip()
    password = getpass("Password: ")

    if not username or not password:
        print("Username and password are required.")
        return

    config = {
        "base_url": BASE_URL,
        "username": username,
        "password": password
    }

    CONFIG_FILE.write_text(
        json.dumps(config, indent=4),
        encoding="utf-8"
    )

    # Restrict access to the configuration file on Linux.
    os.chmod(CONFIG_FILE, 0o600)

    print("Configuration saved successfully!")


def load_config():
    """Load saved configuration."""

    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            "Configuration not found. Please run Setup first."
        )

    return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
