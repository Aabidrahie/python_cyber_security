"""Scrape page title, headings, links, forms, and input fields from a URL."""

import argparse
import sys
import requests
from bs4 import BeautifulSoup


def scrape_page(
    url: str = "https://books.toscrape.com",
    user_agent: str = "Mozilla/5.0",
    timeout: float = 10.0,
) -> None:
    """Fetch a web page and extract its title, headings, links, and forms.

    Args:
        url: Target web page URL.
        user_agent: User-Agent header value for the HTTP request.
        timeout: Request timeout in seconds.
    """
    headers = {"User-Agent": user_agent}
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"Error fetching '{url}': {exc}", file=sys.stderr)
        sys.exit(1)

    try:
        soup = BeautifulSoup(response.text, "html.parser")

        print("\n--- PAGE TITLE ---")
        print(soup.title.text if soup.title else "No title found")

        print("\n--- HEADINGS (h1 to h6) ---")
        for i in range(1, 7):
            for tag in soup.find_all(f"h{i}"):
                print(f"h{i}: {tag.text.strip()}")

        print("\n--- ALL LINKS ---")
        for link in soup.find_all("a"):
            print(f"Text: {link.text.strip()} | URL: {link.get('href')}")

        print("\n--- FORMS ---")
        forms = soup.find_all("form")
        for form in forms:
            print("\nForm action:", form.get("action"))
            print("Method:", form.get("method"))
            for inp in form.find_all("input"):
                print("  Input name:", inp.get("name"), "| type:", inp.get("type"))

        print("\n--- FULL HTML PREVIEW ---")
        print(soup.prettify()[:1000])
    except Exception as exc:
        print(f"Error parsing HTML from '{url}': {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Parse CLI arguments and run the web scraper."""
    parser = argparse.ArgumentParser(
        description="Scrape title, headings, links, and forms from a web page."
    )
    parser.add_argument(
        "-u",
        "--url",
        default="https://books.toscrape.com",
        help="Target URL to scrape (default: https://books.toscrape.com)",
    )
    parser.add_argument(
        "--user-agent",
        default="Mozilla/5.0",
        help="User-Agent header string (default: Mozilla/5.0)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="HTTP request timeout in seconds (default: 10.0)",
    )
    args = parser.parse_args()
    scrape_page(args.url, args.user_agent, args.timeout)


if __name__ == "__main__":
    main()
