"""SHA-256 hashing utility for strings and files."""

import argparse
import hashlib
import sys
from pathlib import Path


def hash_string(text: str, encoding: str = "utf-8") -> str:
    """Compute the SHA-256 hex digest of a string."""
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")
    return hashlib.sha256(text.encode(encoding)).hexdigest()


def hash_file(file_path: str, chunk_size: int = 65536) -> str:
    """Compute the SHA-256 hex digest of a file."""
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")
    sha256 = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Compute SHA-256 hash of a string or file.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-s", "--string", help="Input string to hash.")
    group.add_argument("-f", "--file", help="Path to the file to hash.")
    return parser.parse_args()


def main() -> None:
    """Main entry point for the SHA-256 hashing CLI."""
    args = parse_args()
    try:
        if args.string is not None:
            print(hash_string(args.string))
        elif args.file is not None:
            print(hash_file(args.file))
    except (FileNotFoundError, PermissionError, OSError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
