"""Password strength scoring and suggestions."""

from __future__ import annotations

from dataclasses import dataclass

from utils import has_digits, has_lowercase, has_special, has_uppercase


@dataclass(frozen=True)
class PasswordReport:
    score: int
    strength_level: str
    suggestions: list[str]


def calculate_score(password: str) -> int:
    """Return password score out of 100 based on project rules."""
    score = 0
    length = len(password)

    # Length contribution
    if length >= 12:
        score += 30
    elif length >= 8:
        score += 20

    # Character class contributions
    if has_lowercase(password):
        score += 10
    if has_uppercase(password):
        score += 10
    if has_digits(password):
        score += 10
    if has_special(password):
        score += 20

    return min(score, 100)


def get_strength_level(score: int) -> str:
    """Map score to a strength label."""
    if score <= 30:
        return "Weak"
    if score <= 70:
        return "Medium"
    return "Strong"


def get_suggestions(password: str) -> list[str]:
    """Provide practical improvements when the password is weak."""
    suggestions: list[str] = []

    if len(password) < 12:
        suggestions.append("Increase length to at least 12 characters.")
    if not has_uppercase(password):
        suggestions.append("Add uppercase letters.")
    if not has_digits(password):
        suggestions.append("Add numbers.")
    if not has_special(password):
        suggestions.append("Add special characters (e.g., !@#$%).")

    return suggestions


def evaluate_password(password: str) -> PasswordReport:
    """Return complete score, strength level, and suggestions."""
    score = calculate_score(password)
    level = get_strength_level(score)
    suggestions = get_suggestions(password) if level == "Weak" else []

    return PasswordReport(score=score, strength_level=level, suggestions=suggestions)
