"""Automated unit tests for the DFA construction project (Phase 2)."""

import unittest
from main import construct_dfa


class TestDFAProject(unittest.TestCase):

    def test_start_with_zero(self):
        dfa = construct_dfa("1")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertEqual(dfa.get_self_loops(), [("q1", "0"), ("q1", "1"), ("qd", "0"), ("qd", "1")])

        accepted, visited, steps, _ = dfa.process("0110")
        self.assertTrue(accepted)
        self.assertEqual(visited, ["q0", "q1", "q1", "q1", "q1"])
        self.assertTrue(steps[1].is_self_loop)

        self.assertFalse(dfa.process("101")[0])
        self.assertFalse(dfa.process("")[0])

    def test_end_with_one(self):
        dfa = construct_dfa("2")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertEqual(dfa.get_self_loops(), [("q0", "0"), ("q1", "1")])

        accepted, visited, _, _ = dfa.process("1011")
        self.assertTrue(accepted)
        self.assertEqual(visited, ["q0", "q1", "q0", "q1", "q1"])

        self.assertFalse(dfa.process("100")[0])
        self.assertFalse(dfa.process("")[0])

    def test_even_number_of_ones(self):
        dfa = construct_dfa("3")
        self.assertTrue(dfa.is_complete_and_deterministic())
        self.assertEqual(dfa.get_self_loops(), [("q0", "0"), ("q1", "0")])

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
        accepted, visited, steps, status = dfa.process("01a")
        self.assertFalse(accepted)
        self.assertEqual(visited, ["q0", "q1", "q1"])
        self.assertEqual(len(steps), 2)
        self.assertIn("Invalid symbol 'a'", status)

    def test_backtracking_and_transition_logging(self):
        dfa = construct_dfa("1")
        log_text = "\n".join(dfa.construction_log)
        self.assertIn("[TRANSITION]", log_text)
        self.assertIn("[SELF-LOOP]", log_text)
        self.assertIn("[BACKTRACK]", log_text)


if __name__ == "__main__":
    unittest.main(verbosity=2)


