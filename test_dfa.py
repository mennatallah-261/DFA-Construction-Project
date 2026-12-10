"""Automated unit tests for the DFA project."""

import unittest
from main import construct_dfa


class TestDFAProject(unittest.TestCase):

    def test_start_with_zero(self):
        dfa = construct_dfa("1")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertTrue(dfa.process("0110")[0])
        self.assertFalse(dfa.process("101")[0])
        self.assertFalse(dfa.process("")[0])

    def test_end_with_one(self):
        dfa = construct_dfa("2")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertTrue(dfa.process("1011")[0])
        self.assertFalse(dfa.process("100")[0])
        self.assertFalse(dfa.process("")[0])

    def test_even_number_of_ones(self):
        dfa = construct_dfa("3")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertTrue(dfa.process("1010")[0])
        self.assertTrue(dfa.process("")[0])
        self.assertFalse(dfa.process("111")[0])

    def test_odd_number_of_ones_extension(self):
        dfa = construct_dfa("4")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertTrue(dfa.process("111")[0])
        self.assertFalse(dfa.process("1010")[0])
        self.assertFalse(dfa.process("")[0])

    def test_invalid_symbol(self):
        dfa = construct_dfa("1")
        self.assertFalse(dfa.process("01a")[0])

    def test_empty_string_is_even_parity(self):
        dfa = construct_dfa("3")
        self.assertTrue(dfa.process("")[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
