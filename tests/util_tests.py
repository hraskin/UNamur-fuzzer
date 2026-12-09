import json
import unittest

from fuzzer.utils import equivalent


class UtilTest(unittest.TestCase):
    def test_compare_out_double(self):
        actual = 1.7976931348623157e+308
        expected = float('inf')

        self.assertTrue(equivalent(actual, expected))

    def test_compare_out_sign_double_1(self):
        actual = 1.7976931348623157e+308
        expected = float('-inf')

        self.assertFalse(equivalent(actual, expected))

    def test_compare_out_sign_double_2(self):
        actual = -1.7976931348623157e+308
        expected = float('inf')

        self.assertFalse(equivalent(actual, expected))

    def test_compare_not_out_double(self):
        actual = 15
        expected = float('inf')

        self.assertFalse(equivalent(actual, expected))

    def test_compare_json_with_out_double(self):
        actual = json.loads('{"a": -1.7976931348623157e+308 }')
        expected = {'a': float('-inf')}

        self.assertTrue(equivalent(actual, expected))

    def test_compare_json_with_out_double_2(self):
        actual = json.loads('{"a": -1.7976931348623157e+308 }')
        expected = {'a': float('inf')}

        self.assertFalse(equivalent(actual, expected))

    def test_compare_json_with_out_double_3(self):
        actual = json.loads('{"a": 1.7976931348623157e+308 }')
        expected = {'a': float('-inf')}

        self.assertFalse(equivalent(actual, expected))

if __name__ == '__main__':
    unittest.main()