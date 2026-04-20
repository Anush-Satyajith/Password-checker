"""Utility helpers for crack-time estimation and formatting."""

from __future__ import annotations

import random
import string

ATTEMPTS_PER_SECOND = 1_000_000_000


def has_lowercase(password: str) -> bool:
    return any(char.islower() for char in password)


def has_uppercase(password: str) -> bool:
    return any(char.isupper() for char in password)


def has_digits(password: str) -> bool:
    return any(char.isdigit() for char in password)


def has_special(password: str) -> bool:
    return any(char in string.punctuation for char in password)


def get_charset_size(password: str) -> int:
    """Return effective character set size based on used character classes."""
    charset_size = 0

    if has_lowercase(password):
        charset_size += 26
    if has_uppercase(password):
        charset_size += 26
    if has_digits(password):
        charset_size += 10
    if has_special(password):
        charset_size += len(string.punctuation)

    return charset_size


def estimate_crack_time_seconds(password: str) -> float:
    """Estimate brute-force crack time in seconds."""
    if not password:
        return 0.0

    charset_size = get_charset_size(password)
    if charset_size == 0:
        return 0.0

    combinations = charset_size ** len(password)
    return combinations / ATTEMPTS_PER_SECOND


def format_duration(seconds: float) -> str:
    """Return a human-readable duration string."""
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    if seconds < 3600:
        return f"{seconds / 60:.2f} minutes"
    if seconds < 86400:
        return f"{seconds / 3600:.2f} hours"
    if seconds < 31_536_000:
        return f"{seconds / 86400:.2f} days"
    return f"{seconds / 31_536_000:.2f} years"


def generate_password(length: int = 12) -> str:
    """
    Generate a random password containing all major character groups.
    Falls back to length 8 for invalid small lengths.
    """
    if length < 8:
        length = 8

    required_chars = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]

    all_chars = string.ascii_letters + string.digits + string.punctuation
    remaining = [random.choice(all_chars) for _ in range(length - len(required_chars))]

    password_chars = required_chars + remaining
    random.shuffle(password_chars)
    return "".join(password_chars)
