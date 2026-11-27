"""Fetch, classify, and cache deployed bytecode."""

from pathlib import Path

from .address import is_address
from .rpc import rpc_call

CACHE_DIR = Path("cache")


def get_code(address):
    if not is_address(address):
        raise ValueError("Invalid Ethereum address: %s" % address)
    return rpc_call("eth_getCode", [address, "latest"])


def classify(code):
    """Return 'eoa', 'delegated_eoa' (EIP-7702), or 'contract'."""
    if code == "0x":
        return "eoa"
    if code.startswith("0xef0100") and len(code) == 48:
        return "delegated_eoa"
    return "contract"


def byte_length(code):
    return (len(code) - 2) // 2


def save_code(address, code):
    CACHE_DIR.mkdir(exist_ok=True)
    path = CACHE_DIR / ("%s.hex" % address.lower())
    path.write_text(code, encoding="utf-8")
    return path


def get_code_cached(address):
    path = CACHE_DIR / ("%s.hex" % address.lower())
    if path.exists():
        return path.read_text(encoding="utf-8")

    code = get_code(address)
    save_code(address, code)
    return code
