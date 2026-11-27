import unittest

from chaingate.metadata import parse_metadata


def bytecode(payload, prefix=b"\x60\x00"):
    """Build minimal runtime bytecode carrying a CBOR metadata trailer."""
    return "0x" + (prefix + payload + len(payload).to_bytes(2, "big")).hex()


class ParseMetadataTest(unittest.TestCase):
    def test_reads_solc_version_and_swarm_hash(self):
        payload = b"solc" + bytes([0x43, 0, 8, 22]) + b"bzzr0"
        self.assertEqual(
            parse_metadata(bytecode(payload)),
            {"solc": "0.8.22", "bzzr0": True},
        )

    def test_reads_ipfs_hash(self):
        ipfs_hash = bytes(range(32))
        payload = b"ipfs" + bytes([0x58, 0x20]) + ipfs_hash
        self.assertEqual(
            parse_metadata(bytecode(payload)),
            {"ipfs": ipfs_hash.hex()},
        )

    def test_truncated_bytecode_has_no_metadata(self):
        self.assertIsNone(parse_metadata("0x6000"))

    def test_empty_metadata(self):
        self.assertEqual(parse_metadata(bytecode(b"")), {})
