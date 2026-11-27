HEX_CHARS = "0123456789abcdefABCDEF"


def is_address(address):
    """Return True for a 0x-prefixed, 40-character hex address."""
    if not isinstance(address, str):
        return False

    if len(address) != 42:
        return False

    if not address.startswith("0x"):
        return False

    return all(char in HEX_CHARS for char in address[2:])
