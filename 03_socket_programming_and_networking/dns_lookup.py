"""DNS Lookup Utility.

Perform forward (hostname to IP) and reverse (IP to hostname) DNS lookups
using Python's built-in socket module.

Examples:
    python dns_lookup.py --forward example.com
    python dns_lookup.py --reverse 8.8.8.8
"""

import argparse
import socket
import sys


def forward_lookup(hostname: str) -> tuple[str, list[str], list[str]]:
    """Resolve a hostname to its canonical name, aliases, and IPv4 addresses."""
    return socket.gethostbyname_ex(hostname)


def reverse_lookup(ip_address: str) -> tuple[str, list[str], list[str]]:
    """Resolve an IP address to its primary hostname, aliases, and addresses."""
    return socket.gethostbyaddr(ip_address)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Perform forward and reverse DNS lookups using Python's socket module."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "-f", "--forward",
        metavar="HOSTNAME",
        help="Perform forward DNS lookup (hostname -> IP addresses)",
    )
    group.add_argument(
        "-r", "--reverse",
        metavar="IP_ADDRESS",
        help="Perform reverse DNS lookup (IP address -> hostname)",
    )
    return parser.parse_args()


def main() -> int:
    """Run the DNS lookup CLI."""
    args = parse_args()

    try:
        if args.forward:
            canonical, aliases, ips = forward_lookup(args.forward)
            print(f"Forward DNS Lookup for: {args.forward}")
            print(f"  Canonical Name : {canonical}")
            print(f"  Aliases        : {', '.join(aliases) if aliases else 'None'}")
            print(f"  IP Addresses   : {', '.join(ips)}")
        elif args.reverse:
            hostname, aliases, ips = reverse_lookup(args.reverse)
            print(f"Reverse DNS Lookup for: {args.reverse}")
            print(f"  Hostname       : {hostname}")
            print(f"  Aliases        : {', '.join(aliases) if aliases else 'None'}")
            print(f"  IP Addresses   : {', '.join(ips)}")
    except socket.gaierror as exc:
        print(f"DNS lookup error (gaierror): {exc}", file=sys.stderr)
        return 1
    except socket.herror as exc:
        print(f"Host lookup error (herror): {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Socket error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
