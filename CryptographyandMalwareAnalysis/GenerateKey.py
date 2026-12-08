"""Generate a Fernet symmetric encryption key and save it to a file."""

import argparse
import sys
from cryptography.fernet import Fernet


def generate_key(output_path: str = "secret.key") -> None:
    """Generate a Fernet key and write it to the specified output file.

    Args:
        output_path: Path where the generated key file will be saved.
    """
    try:
        key = Fernet.generate_key()
        with open(output_path, "wb") as key_file:
            key_file.write(key)
        print(f"Key successfully generated and saved to '{output_path}'.")
    except OSError as exc:
        print(f"Error writing key to '{output_path}': {exc}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Unexpected error generating key: {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Parse CLI arguments and generate the encryption key."""
    parser = argparse.ArgumentParser(
        description="Generate a Fernet symmetric encryption key."
    )
    parser.add_argument(
        "-o",
        "--output",
        default="secret.key",
        help="Output file path for the generated key (default: secret.key)",
    )
    args = parser.parse_args()
    generate_key(args.output)


if __name__ == "__main__":
    main()
	
	key_file.write(key)
