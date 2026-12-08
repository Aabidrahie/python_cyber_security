"""TCP port scanner using Python sockets."""

import argparse
import socket
import sys


def scan_ports(
    target: str = "127.0.0.1",
    start_port: int = 1,
    end_port: int = 1024,
    timeout: float = 1.0,
) -> list[int]:
    """Scan a range of TCP ports on a target host.

    Args:
        target: Target IP address or hostname.
        start_port: Starting port number (1-65535).
        end_port: Ending port number (1-65535).
        timeout: Socket connection timeout in seconds.

    Returns:
        A list of open port numbers discovered during the scan.
    """
    if start_port < 1 or end_port > 65535 or start_port > end_port:
        raise ValueError("Port range must be within 1-65535 with start_port <= end_port.")

    open_ports: list[int] = []
    print("\nScanning started...\n")

    try:
        target_ip = socket.gethostbyname(target)
        for port in range(start_port, end_port + 1):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(timeout)
                result = sock.connect_ex((target_ip, port))
                if result == 0:
                    print(f"Port {port} is OPEN")
                    open_ports.append(port)
                else:
                    print(f"Port {port} is CLOSED")
    except socket.gaierror as exc:
        print(f"Error resolving hostname '{target}': {exc}", file=sys.stderr)
        sys.exit(1)
    except socket.error as exc:
        print(f"Socket error during scan: {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nScan interrupted by user.", file=sys.stderr)
        sys.exit(1)

    return open_ports


def main() -> None:
    """Parse CLI arguments and run the TCP port scanner."""
    parser = argparse.ArgumentParser(
        description="Scan a range of TCP ports on a target host."
    )
    parser.add_argument(
        "-t",
        "--target",
        default="127.0.0.1",
        help="Target IP address or hostname (default: 127.0.0.1)",
    )
    parser.add_argument(
        "-s",
        "--start-port",
        type=int,
        default=1,
        help="Start port number (default: 1)",
    )
    parser.add_argument(
        "-e",
        "--end-port",
        type=int,
        default=1024,
        help="End port number (default: 1024)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=1.0,
        help="Connection timeout in seconds (default: 1.0)",
    )
    args = parser.parse_args()

    try:
        scan_ports(args.target, args.start_port, args.end_port, args.timeout)
    except ValueError as exc:
        print(f"Invalid argument: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
