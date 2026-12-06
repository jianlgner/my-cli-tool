"""Command-line interface for my-cli-tool."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="my-cli-tool", description="A simple CLI tool.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    hello = subparsers.add_parser("hello", help="Print a greeting message.")
    hello.add_argument("name", nargs="?", default="world", help="Name to greet")

    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.command == "hello":
        print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
