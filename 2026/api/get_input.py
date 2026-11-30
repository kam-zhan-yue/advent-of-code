# Reference; https://github.com/ItsMacto/Advent-of-Code/blob/master/download_input.py
from typing import Optional
from datetime import datetime
from dotenv import load_dotenv
import urllib.request
import urllib.error
import argparse
import os

load_dotenv()

def get_current_day() -> int:
    """Get the current day in December, or 25 if not December."""
    today = datetime.now()
    if today.month == 12:
        return min(today.day, 25)
    return 25


def get_session_cookie() -> Optional[str]:
    """
    Get AOC session cookie from environment or .aoc_session file.

    Returns:
        Session cookie string or None
    """
    # Try environment variable first
    session = os.getenv("AOC_SESSION")
    if session:
        return session

    return None


def get_input(day: int, year: Optional[int] = None) -> Optional[str]:
    """
    Download AoC input for a specific day.

    Args:
        day: Day number (1-25)
        year: Year (default: current year)

    Returns:
        Input data as string, or None if download fails
    """
    if year is None:
        year = get_current_year()

    if not 1 <= day <= 12:
        print(f"❌ Error: Day must be between 1 and 12, got {day}")
        return None

    session_cookie = get_session_cookie()
    if not session_cookie:
        print("❌ Error: AOC session cookie not found!")
        print("   Set AOC_SESSION environment variable or create .aoc_session file")
        print("   See README.md for instructions on getting your session cookie")
        return None

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    try:
        headers = {
            "User-Agent": "aoc-client (https://github.com/user/Advent-of-Code-2025)",
            "Cookie": f"session={session_cookie}"
        }

        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            return response.read().decode("utf-8").strip()

    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"❌ Error: Day {day} not found (advent not started yet?)")
        elif e.code == 401:
            print(f"❌ Error: Invalid session cookie")
        else:
            print(f"❌ HTTP Error {e.code}: {e.reason}")
        return None
    except Exception as e:
        print(f"❌ Error downloading input: {e}")
        return None
