"""Command-line entry point for ChainGate."""

import argparse

from address import is_address
from contract import byte_length, classify, get_code_cached
from metadata import parse_metadata


def main():
    parser = argparse.ArgumentParser(
        prog="chaingate",
        description="Classify an Ethereum address and read its embedded compiler metadata.",
    )
    parser.add_argument("address", help="0x-prefixed Ethereum address")
    parser.add_argument(
        "--no-metadata",
        action="store_true",
        help="skip reading compiler metadata",
    )
    args = parser.parse_args()

    if not is_address(args.address):
        parser.error("invalid Ethereum address: %r" % args.address)

    code = get_code_cached(args.address)

    print("address : %s" % args.address)
    print("type    : %s" % classify(code))
    print("bytecode: %d bytes" % byte_length(code))
    if not args.no_metadata:
        print("metadata: %s" % parse_metadata(code))


if __name__ == "__main__":
    main()
