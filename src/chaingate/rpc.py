"""Minimal Ethereum JSON-RPC client."""

import os

import requests
from dotenv import load_dotenv

load_dotenv()


def get_rpc_url():
    url = os.getenv("RPC_URL")
    if not url:
        raise RuntimeError("RPC_URL environment variable is not set.")
    return url


def rpc_call(method, params):
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params,
    }

    response = requests.post(get_rpc_url(), json=payload, timeout=10)
    response.raise_for_status()

    data = response.json()
    if "error" in data:
        raise RuntimeError(data["error"]["message"])
    if "result" not in data:
        raise RuntimeError("No result in RPC response: %s" % data)
    return data["result"]


def get_block_number():
    return int(rpc_call("eth_blockNumber", []), 16)
