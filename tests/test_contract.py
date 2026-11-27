import unittest

from chaingate.contract import byte_length, classify, get_code


class ClassifyTest(unittest.TestCase):
    def test_empty_code_is_eoa(self):
        self.assertEqual(classify("0x"), "eoa")

    def test_eip7702_delegation_is_delegated_eoa(self):
        code = "0xef0100" + "11" * 20
        self.assertEqual(classify(code), "delegated_eoa")

    def test_other_code_is_contract(self):
        self.assertEqual(classify("0x6001600201"), "contract")


class ByteLengthTest(unittest.TestCase):
    def test_counts_bytes_not_hex_characters(self):
        self.assertEqual(byte_length("0x"), 0)
        self.assertEqual(byte_length("0x1234"), 2)
        self.assertEqual(byte_length("0xef0100" + "11" * 20), 23)


class GetCodeTest(unittest.TestCase):
    def test_invalid_address_is_rejected_before_rpc_call(self):
        with self.assertRaises(ValueError):
            get_code("not-an-address")
