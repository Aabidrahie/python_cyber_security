"""Encrypt a plaintext message using a Fernet symmetric key."""

import argparse
import sys
from cryptography.fernet import Fernet


def load_key(key_path: str = "secret.key") -> bytes:
    """Load a Fernet encryption key from a file.

    Args:
        key_path: Path to the key file.

    Returns:
        The encryption key as bytes.
    """
    with open(key_path, "rb") as key_file:
        return key_file.read()


def encrypt_message(
    plain_text: str = "Hello Students! This is confidential",
    key_path: str = "secret.key",
    output_path: str = "encoded_data.enc",
) -> bytes:
    """Encrypt a plaintext string and save the ciphertext to a file.

    Args:
        plain_text: The plaintext string to encrypt.
        key_path: Path to the Fernet key file.
        output_path: Path where the encrypted data will be saved.

    Returns:
        The encrypted message bytes.
    """
    try:
        secret_key = load_key(key_path)
        cipher = Fernet(secret_key)
        encoded_text = plain_text.encode("utf-8")
        encrypted_message = cipher.encrypt(encoded_text)

        with open(output_path, "wb") as encrypted_file:
            encrypted_file.write(encrypted_message)

        print("Encrypted Message", encrypted_message)
        return encrypted_message
    except FileNotFoundError as exc:
        print(f"Error: File not found - {exc}", file=sys.stderr)
        sys.exit(1)
    except (ValueError, OSError) as exc:
        print(f"Error during encryption: {exc}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Unexpected error: {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Parse CLI arguments and encrypt the message."""
    parser = argparse.ArgumentParser(
        description="Encrypt a message using a Fernet symmetric key."
    )
    parser.add_argument(
        "-k",
        "--key",
        default="secret.key",
        help="Path to the Fernet key file (default: secret.key)",
    )
    parser.add_argument(
        "-m",
        "--message",
        default="Hello Students! This is confidential",
        help="Plaintext message to encrypt (default: 'Hello Students! This is confidential')",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="encoded_data.enc",
        help="Output file path for encrypted data (default: encoded_data.enc)",
    )
    args = parser.parse_args()
    encrypt_message(args.message, args.key, args.output)


if __name__ == "__main__":
    main()

cipher = Fernet(secret_key)

plain_text = "Hello Students! This is confidential"
encoded_text = plain_text.encode()

encrypted_message = cipher.encrypt(encoded_text)

with open("encoded_data.enc", "wb") as encrypted_file:
	encrypted_file.write(encrypted_message)
	
print("Encrypted Message", encrypted_message)
