"""Decode the CBOR metadata trailer embedded in compiled bytecode."""

from .contract import get_code_cached


def to_bytes(code):
    return bytes.fromhex(code[2:])


def metadata_length(raw):
    return int.from_bytes(raw[-2:], "big")


def metadata(raw):
    length = metadata_length(raw)
    if length + 2 > len(raw):
        return None
    if length == 0:
        return b""
    return raw[:-2][-length:]


def parse_metadata(code):
    """Return solc / bzzr0 / ipfs fields found in the metadata trailer."""
    data = metadata(to_bytes(code))
    if data is None:
        return None

    result = {}

    index = data.find(b"solc")
    if index != -1:
        version = data[index + 5:index + 8]
        if len(version) == 3:
            result["solc"] = "%d.%d.%d" % tuple(version)

    if data.find(b"bzzr0") != -1:
        result["bzzr0"] = True

    index = data.find(b"ipfs")
    if index != -1:
        marker = data[index + 4:index + 6]
        if len(marker) == 2 and marker[0] == 0x58:
            start = index + 6
            end = start + marker[1]
            if end <= len(data):
                result["ipfs"] = data[start:end].hex()

    return result


def metadata_for_address(address):
    """Fetch (or read from cache) an address and decode its metadata."""
    return parse_metadata(get_code_cached(address))
