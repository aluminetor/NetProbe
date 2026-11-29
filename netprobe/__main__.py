import argparse
import json
from .subnet import describe
from .dns import resolve
from .tcp import probe

def main():
    parser = argparse.ArgumentParser(description="NetProbe Lab")
    sub = parser.add_subparsers(dest="command", required=True)
    subnet = sub.add_parser("subnet")
    subnet.add_argument("cidr")
    dns = sub.add_parser("dns")
    dns.add_argument("host")
    tcp = sub.add_parser("tcp")
    tcp.add_argument("host")
    tcp.add_argument("port", type=int)
    tcp.add_argument("--timeout", type=float, default=2.0)
    args = parser.parse_args()
    try:
        if args.command == "subnet":
            result = describe(args.cidr)
        elif args.command == "dns":
            result = {"host": args.host, "addresses": resolve(args.host)}
        else:
            result = probe(args.host, args.port, args.timeout)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(json.dumps(result, indent=2))
    return 1 if result.get("reachable") is False else 0

if __name__ == "__main__":
    raise SystemExit(main())
