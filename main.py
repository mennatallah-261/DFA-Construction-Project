"""
DFA Construction Project - Phase 2
Based on the three examples in the selected research paper.

Paper:
"Simplified Deterministic Finite Automata Construction Algorithm
from Language Specification"
DOI: https://doi.org/10.1007/978-981-13-9187-3_52
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class DFA:
    alphabet: List[str]
    states: List[str]
    start_state: str
    accepting_states: List[str]
    transitions: Dict[str, Dict[str, str]]
    description: str

    def is_complete_and_deterministic(self) -> bool:
        """Check that each state has exactly one transition per alphabet symbol."""
        if self.start_state not in self.states:
            return False
        if any(state not in self.states for state in self.accepting_states):
            return False

        for state in self.states:
            if state not in self.transitions:
                return False
            if set(self.transitions[state]) != set(self.alphabet):
                return False
            for destination in self.transitions[state].values():
                if destination not in self.states:
                    return False
        return True

    def process(self, input_string: str) -> Tuple[bool, List[str]]:
        """Run the DFA and return its result and the sequence of visited states."""
        current_state = self.start_state
        visited_states = [current_state]

        for symbol in input_string:
            if symbol not in self.alphabet:
                return False, visited_states
            current_state = self.transitions[current_state][symbol]
            visited_states.append(current_state)

        return current_state in self.accepting_states, visited_states

    def show_transition_table(self) -> None:
        print("\nTransition Table")
        print("-" * (12 + 10 * len(self.alphabet)))
        print(f"{'State':<12}", end="")
        for symbol in self.alphabet:
            print(f"{symbol:<10}", end="")
        print()

        for state in self.states:
            print(f"{state:<12}", end="")
            for symbol in self.alphabet:
                print(f"{self.transitions[state][symbol]:<10}", end="")
            print()


def construct_dfa(choice: str) -> DFA:
    """
    Build the transition system for one of the paper's examples.
    The odd-parity option is an additional extension.
    """
    alphabet = ["0", "1"]

    if choice == "1":
        # Paper Example 1: all strings start with 0.
        return DFA(
            alphabet, ["q0", "q1", "qd"], "q0", ["q1"],
            {
                "q0": {"0": "q1", "1": "qd"},
                "q1": {"0": "q1", "1": "q1"},
                "qd": {"0": "qd", "1": "qd"},
            },
            "Strings over {0,1} that start with 0"
        )

    if choice == "2":
        # Paper Example 2: all strings end with 1.
        return DFA(
            alphabet, ["q0", "q1"], "q0", ["q1"],
            {
                "q0": {"0": "q0", "1": "q1"},
                "q1": {"0": "q0", "1": "q1"},
            },
            "Strings over {0,1} that end with 1"
        )

    if choice == "3":
        # Paper Example 3: an even number of 1s.
        # q0 represents even parity; q1 represents odd parity.
        return DFA(
            alphabet, ["q0", "q1"], "q0", ["q0"],
            {
                "q0": {"0": "q0", "1": "q1"},
                "q1": {"0": "q1", "1": "q0"},
            },
            "Strings over {0,1} with an even number of 1s"
        )

    if choice == "4":
        # Extension: odd number of 1s (complement of paper Example 3).
        return DFA(
            alphabet, ["q0", "q1"], "q0", ["q1"],
            {
                "q0": {"0": "q0", "1": "q1"},
                "q1": {"0": "q1", "1": "q0"},
            },
            "Extension: strings over {0,1} with an odd number of 1s"
        )

    raise ValueError("Invalid choice. Enter a number from 1 to 4.")


def display_dfa(dfa: DFA) -> None:
    print("\nLanguage specification:", dfa.description)
    print("Alphabet:", dfa.alphabet)
    print("States:", dfa.states)
    print("Initial state:", dfa.start_state)
    print("Final/accepting states:", dfa.accepting_states)
    dfa.show_transition_table()


def run_program() -> None:
    print("=" * 55)
    print("              DFA CONSTRUCTION PROJECT")
    print("=" * 55)
    print("Choose a language specification:")
    print("1. Strings that start with 0 (Paper Example 1)")
    print("2. Strings that end with 1 (Paper Example 2)")
    print("3. Even number of 1s (Paper Example 3)")
    print("4. Odd number of 1s (Additional extension)")

    choice = input("\nEnter your choice (1-4): ").strip()

    try:
        dfa = construct_dfa(choice)
    except ValueError as error:
        print(error)
        return

    if not dfa.is_complete_and_deterministic():
        print("Error: DFA is incomplete or nondeterministic.")
        return

    print("\nDFA constructed successfully.")
    display_dfa(dfa)

    input_string = input("\nEnter a string using 0 and 1: ").strip()
    accepted, visited_states = dfa.process(input_string)

    print("\nExecution trace:")
    print(" -> ".join(visited_states))
    print("Result:", "ACCEPTED" if accepted else "REJECTED")


if __name__ == "__main__":
    run_program()
