#!/usr/bin/env python3
"""
Configuration settings for Xbox automation
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"
LOGS_DIR = PROJECT_ROOT / "logs"
DATA_DIR = PROJECT_ROOT / "data"

# URLs
URLS = {
    "smailpro": "https://smailpro.com/temporary-email",
    "xbox_play": "https://www.xbox.com/en-us/play",
    "fortnite": "https://www.xbox.com/en-US/play/games/fortnite/BT5P2X999VH2"
}

# Account details
ACCOUNT_INFO = {
    "first_name": "Joe",
    "last_name": "Volge", 
    "birth_date": {
        "month": "June",
        "day": "02", 
        "year": "1988"
    }
}
