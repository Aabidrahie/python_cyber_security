"""Password Strength Checker CLI tool.

Evaluates password strength based on length, character classes
(uppercase, lowercase, digits, special characters), and common weaknesses.
"""

import argparse
import getpass
import re
import sys

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "monkey",
    "letmein", "dragon", "111111", "baseball", "iloveyou", "trustno1",
    "sunshine", "princess", "admin", "welcome", "shadow", "ashley",
    "football", "jesus", "michael", "ninja", "mustang", "password1",
}


def has_sequential_chars(password: str, seq_len: int = 4) -> bool:
    """Return True if password contains sequential alphanumeric characters."""
    lower = password.lower()
    for i in range(len(lower) - seq_len + 1):
        chunk = lower[i : i + seq_len]
        if chunk.isalpha() or chunk.isdigit():
            diffs = [ord(chunk[j + 1]) - ord(chunk[j]) for j in range(seq_len - 1)]
            if all(d == 1 for d in diffs) or all(d == -1 for d in diffs):
                return True
    return False


def check_password_strength(password: str, min_length: int = 8) -> dict:
    """Evaluate password strength and return score, rating, and feedback."""
    if not isinstance(password, str) or not password:
        raise ValueError("Password must be a non-empty string.")
    if min_length < 1:
        raise ValueError("Minimum length must be at least 1.")

    feedback = []
    score = 0

    # 1. Length check
    if len(password) >= min_length:
        score += 1
    else:
        feedback.append(f"Password should be at least {min_length} characters long.")

    if len(password) >= 12:
        score += 1

    # 2. Character classes check
    classes = {
        "uppercase letter": bool(re.search(r"[A-Z]", password)),
        "lowercase letter": bool(re.search(r"[a-z]", password)),
        "digit": bool(re.search(r"\d", password)),
        "special character": bool(re.search(r"[^A-Za-z0-9\s]", password)),
    }
    for name, present in classes.items():
        if present:
            score += 1
        else:
            feedback.append(f"Add at least one {name}.")

    # 3. Common weaknesses check
    if password.lower() in COMMON_PASSWORDS:
        score = max(0, score - 2)
        feedback.append("Avoid commonly used passwords.")

    if re.search(r"(.)\1{2,}", password):
        score = max(0, score - 1)
        feedback.append("Avoid repeating the same character 3 or more times.")

    if has_sequential_chars(password):
        score = max(0, score - 1)
        feedback.append("Avoid sequential characters (e.g., '1234' or 'abcd').")

    if re.search(r"\s", password):
        feedback.append("Avoid whitespace characters in your password.")

    if score >= 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Moderate"
    else:
        rating = "Weak"

    return {"score": score, "max_score": 6, "rating": rating, "feedback": feedback}


def parse_args(argv=None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Check password strength based on length, character classes, and common weaknesses."
    )
    parser.add_argument(
        "password",
        nargs="?",
        help="Password to evaluate (omit to enter securely via prompt).",
    )
    parser.add_argument(
        "-m", "--min-length",
        type=int,
        default=8,
        help="Minimum required password length (default: 8).",
    )
    return parser.parse_args(argv)


def main() -> int:
    """CLI entry point."""
    try:
        args = parse_args()
        password = args.password
        if password is None:
            password = getpass.getpass("Enter password to check: ")

        result = check_password_strength(password, min_length=args.min_length)
        print(f"Strength: {result['rating']} ({result['score']}/{result['max_score']})")
        if result["feedback"]:
            print("Suggestions:")
            for item in result["feedback"]:
                print(f"  - {item}")
        return 0
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\nOperation cancelled.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
