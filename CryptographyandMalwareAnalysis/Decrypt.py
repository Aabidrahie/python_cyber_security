"""Decrypt an encrypted file using a Fernet symmetric key."""

import argparse
import sys
from cryptography.fernet import Fernet, InvalidToken


def load_key(key_path: str = "secret.key") -> bytes:
    """Load a Fernet decryption key from a file.

    Args:
        key_path: Path to the key file.

    Returns:
        The decryption key as bytes.
    """
    with open(key_path, "rb") as key_file:
        return key_file.read()


def decrypt_file(
    input_path: str = "encrypted_data.enc",
    key_path: str = "secret.key",
) -> str:
    """Decrypt the contents of an encrypted file and print the plaintext.

    Args:
        input_path: Path to the encrypted input file.
        key_path: Path to the Fernet key file.

    Returns:
        The decrypted plaintext message.
    """
    try:
        secret_key = load_key(key_path)
        cipher = Fernet(secret_key)

        with open(input_path, "rb") as encrypted_file:
            encrypted_data = encrypted_file.read()

        decrypted_bytes = cipher.decrypt(encrypted_data)
        decrypted_message = decrypted_bytes.decode("utf-8")
        print("Decrypted Message:", decrypted_message)
        return decrypted_message
    except FileNotFoundError as exc:
        print(f"Error: File not found - {exc}", file=sys.stderr)
        sys.exit(1)
    except InvalidToken:
        print("Error: Invalid key or corrupted encrypted data.", file=sys.stderr)
        sys.exit(1)
    except (ValueError, UnicodeDecodeError, OSError) as exc:
        print(f"Error during decryption: {exc}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Unexpected error: {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Parse CLI arguments and decrypt the target file."""
    parser = argparse.ArgumentParser(
        description="Decrypt a file using a Fernet symmetric key."
    )
    parser.add_argument(
        "-i",
        "--input",
        default="encrypted_data.enc",
        help="Path to the encrypted file (default: encrypted_data.enc)",
    )
    parser.add_argument(
        "-k",
        "--key",
        default="secret.key",
        help="Path to the Fernet key file (default: secret.key)",
    )
    args = parser.parse_args()
    decrypt_file(args.input, args.key)


if __name__ == "__main__":
    main()
