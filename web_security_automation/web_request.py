"""Fetch and print the response body from an HTTP/HTTPS URL using urllib."""

import argparse
import sys
import urllib.error
import urllib.request


def fetch_url(
    url: str = "https://httpbin.org/get",
    timeout: float = 10.0,
) -> str:
    """Perform an HTTP GET request and print the decoded response body.

    Args:
        url: Target URL to request.
        timeout: Request timeout in seconds.

    Returns:
        The decoded response body as a string.
    """
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            data = response.read().decode("utf-8")
        print(data)
        return data
    except urllib.error.HTTPError as exc:
        print(f"HTTP error {exc.code} fetching '{url}': {exc.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as exc:
        print(f"URL error fetching '{url}': {exc.reason}", file=sys.stderr)
        sys.exit(1)
    except UnicodeDecodeError as exc:
        print(f"Error decoding response from '{url}': {exc}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Unexpected error: {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Parse CLI arguments and fetch the specified URL."""
    parser = argparse.ArgumentParser(
        description="Fetch and display the response from a URL."
    )
    parser.add_argument(
        "-u",
        "--url",
        default="https://httpbin.org/get",
        help="Target URL to request (default: https://httpbin.org/get)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Request timeout in seconds (default: 10.0)",
    )
    args = parser.parse_args()
    fetch_url(args.url, args.timeout)


if __name__ == "__main__":
    main()
