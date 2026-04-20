"""CLI entry point for password strength checker."""

from __future__ import annotations

from checker import evaluate_password
from utils import estimate_crack_time_seconds, format_duration, generate_password


def _get_password_from_user() -> str:
    print("Password Strength Checker with Crack Time Estimation")
    print("-" * 52)
    print("1) Check my password")
    print("2) Generate a strong password and check it")
    choice = input("Choose an option (1/2): ").strip()

    if choice == "2":
        length_input = input("Enter desired length (default 12): ").strip()
        length = 12
        if length_input:
            try:
                length = int(length_input)
            except ValueError:
                print("Invalid length. Using default length: 12")
                length = 12

        generated = generate_password(length)
        print(f"\nGenerated password: {generated}")
        return generated

    return input("Enter password: ")


def main() -> None:
    password = _get_password_from_user()
    report = evaluate_password(password)
    crack_time_seconds = estimate_crack_time_seconds(password)

    print("\nResults")
    print("-" * 52)
    print(f"Score: {report.score}/100")
    print(f"Strength level: {report.strength_level}")
    print(f"Estimated crack time: {format_duration(crack_time_seconds)}")

    if report.suggestions:
        print("Suggestions:")
        for suggestion in report.suggestions:
            print(f"- {suggestion}")


if __name__ == "__main__":
    main()
