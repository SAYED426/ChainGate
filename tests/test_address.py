import unittest

from chaingate.address import is_address


class IsAddressTest(unittest.TestCase):
    def test_accepts_valid_addresses(self):
        valid = [
            "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
            "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2",
            "0x" + "0" * 40,
        ]
        for value in valid:
            with self.subTest(value=value):
                self.assertTrue(is_address(value))

    def test_rejects_invalid_addresses(self):
        invalid = [
            "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"[:-1],
            "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48" + "0",
            "A0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
            "0xZZb86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
            "0X" + "a" * 40,
            12345,
            "",
        ]
        for value in invalid:
            with self.subTest(value=value):
                self.assertFalse(is_address(value))
