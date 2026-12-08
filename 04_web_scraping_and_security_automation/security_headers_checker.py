"""HTTP Security Headers Checker CLI tool.

Inspects a target URL for common HTTP security headers using Python's
standard library and reports which headers are present or missing.
"""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Dict, Optional, Tuple

SECURITY_HEADERS = (
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
    "Cross-Origin-Opener-Policy",
    "Cross-Origin-Resource-Policy",
    "X-XSS-Protection",
)


def normalize_url(url: str) -> str:
    """Validate and normalize the target URL."""
    parsed = urllib.parse.urlparse(url.strip())
    if not parsed.scheme:
        url = f"https://{url.strip()}"
        parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid HTTP/HTTPS URL: {url}")
    return url


def fetch_security_headers(
    url: str, timeout: float = 10.0
) -> Tuple[int, Dict[str, Optional[str]]]:
    """Fetch HTTP response headers and extract security headers.

    Args:
        url: Target URL to inspect.
        timeout: Request timeout in seconds.

    Returns:
        A tuple of (status_code, mapping of security header name to value or None).
    """
    target_url = normalize_url(url)
    request = urllib.request.Request(
        target_url,
        headers={"User-Agent": "SecurityHeadersChecker/1.0"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status_code = response.status
            raw_headers = response.headers
    except urllib.error.HTTPError as exc:
        status_code = exc.code
        raw_headers = exc.headers
        if raw_headers is None:
            raise

    results: Dict[str, Optional[str]] = {
        header: raw_headers.get(header) for header in SECURITY_HEADERS
    }
    return status_code, results


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Inspect HTTP security headers for a target URL."
    )
    parser.add_argument("url", help="Target URL to inspect (e.g. https://example.com)")
    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=10.0,
        help="Request timeout in seconds (default: 10.0)",
    )
    return parser.parse_args(argv)


def main() -> int:
    """CLI entry point."""
    args = parse_args()
    try:
        status_code, headers = fetch_security_headers(args.url, timeout=args.timeout)
    except ValueError as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Network/URL error: {exc.reason}", file=sys.stderr)
        return 1
    except TimeoutError:
        print("Request timed out.", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Unexpected error: {exc}", file=sys.stderr)
        return 1

    print(f"Target: {args.url} (HTTP {status_code})")
    print("-" * 60)
    for header, value in headers.items():
        if value is not None:
            print(f"[PRESENT] {header}: {value}")
        else:
            print(f"[MISSING] {header}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
