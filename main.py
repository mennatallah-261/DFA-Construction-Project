"""
DFA Construction Project - Phase 2
Implements deterministic finite automata construction, transition classification,
self-loop detection, and backtracking path analysis based on:
"Simplified Deterministic Finite Automata Construction Algorithm from Language Specification"
DOI: https://doi.org/10.1007/978-981-13-9187-3_52
"""

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class TransitionStep:
    """Represents a single state transition during input string evaluation."""
    step_number: int
    from_state: str
    symbol: str
    to_state: str
    is_self_loop: bool
    note: str = ""


@dataclass
class DFA:
    """Models a Deterministic Finite Automaton (DFA) with validation and simulation."""
    alphabet: List[str]
    states: List[str]
    start_state: str
    accepting_states: List[str]
    transitions: Dict[str, Dict[str, str]]
    description: str
    dead_states: List[str] = field(default_factory=list)
    construction_log: List[str] = field(default_factory=list)

    def is_complete_and_deterministic(self) -> bool:
        """Verify that every state defines exactly one valid transition per alphabet symbol."""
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

    def get_self_loops(self) -> List[Tuple[str, str]]:
        """Identify all (state, symbol) transitions where the state loops back to itself."""
        loops: List[Tuple[str, str]] = []
        for state in self.states:
            for symbol in self.alphabet:
                if self.transitions[state][symbol] == state:
                    loops.append((state, symbol))
        return loops

    def find_accepting_paths_with_backtracking(self, max_depth: int = 4) -> List[List[Tuple[str, str, str]]]:
        """
        Explore transition paths from the start state up to max_depth using DFS backtracking.
        Prunes dead-state branches and backtracks to evaluate alternative transitions.
        """
        found_paths: List[List[Tuple[str, str, str]]] = []
        current_path: List[Tuple[str, str, str]] = []

        def dfs(state: str, depth: int) -> None:
            # Record the current path whenever an accepting state is reached
            if state in self.accepting_states:
                found_paths.append(list(current_path))
                self.construction_log.append(
                    f"[BACKTRACK-INFO] Accepting state '{state}' reached at depth {depth}; "
                    f"continuing search / backtracking to check remaining branches."
                )

            # Stop deeper expansion once max_depth is reached and backtrack
            if depth >= max_depth:
                if current_path:
                    last_from, last_sym, last_to = current_path[-1]
                    self.construction_log.append(
                        f"[BACKTRACK] Max depth {max_depth} reached at '{last_to}' via '{last_sym}'. "
                        f"Backtracking from '{last_from}'."
                    )
                return

            for symbol in self.alphabet:
                next_state = self.transitions[state][symbol]
                loop_tag = " [SELF-LOOP]" if next_state == state else ""
                current_path.append((state, symbol, next_state))
                self.construction_log.append(
                    f"[TRANSITION] {state} --({symbol})--> {next_state}{loop_tag} (depth {depth + 1})"
                )

                # Immediately backtrack if a dead (trap) state is entered
                if next_state in self.dead_states:
                    self.construction_log.append(
                        f"[BACKTRACK] Dead state '{next_state}' hit from {state} on '{symbol}'. "
                        f"Backtracking to try alternative transitions."
                    )
                    current_path.pop()
                    continue

                dfs(next_state, depth + 1)

                # Backtrack by removing the last transition before exploring the next symbol
                popped = current_path.pop()
                self.construction_log.append(
                    f"[BACKTRACK] Popped transition {popped[0]} --({popped[1]})--> {popped[2]} "
                    f"to explore next option."
                )

        self.construction_log.append(
            f"[START] Beginning backtracking path analysis from '{self.start_state}' (max_depth={max_depth})."
        )
        dfs(self.start_state, 0)
        return found_paths

    def process(self, input_string: str) -> Tuple[bool, List[str], List[TransitionStep], str]:
        """Simulate the DFA on an input string and return acceptance status and step trace."""
        current_state = self.start_state
        visited_states = [current_state]
        steps: List[TransitionStep] = []

        for idx, symbol in enumerate(input_string, start=1):
            # Reject immediately if an out-of-alphabet symbol is encountered
            if symbol not in self.alphabet:
                msg = f"Invalid symbol '{symbol}' at position {idx}; allowed alphabet is {self.alphabet}."
                return False, visited_states, steps, msg

            next_state = self.transitions[current_state][symbol]
            is_loop = next_state == current_state
            note = "Self-loop (stayed in same state)" if is_loop else "State transition"

            steps.append(
                TransitionStep(
                    step_number=idx,
                    from_state=current_state,
                    symbol=symbol,
                    to_state=next_state,
                    is_self_loop=is_loop,
                    note=note,
                )
            )
            current_state = next_state
            visited_states.append(current_state)

        accepted = current_state in self.accepting_states
        status_message = (
            f"Ended in accepting state '{current_state}'."
            if accepted
            else f"Ended in non-accepting state '{current_state}'."
        )
        return accepted, visited_states, steps, status_message

    def show_transition_table(self) -> None:
        """Print the formatted state transition table with self-loop indicators."""
        print("\nTransition Table")
        print("-" * (12 + 12 * len(self.alphabet)))
        print(f"{'State':<12}", end="")
        for symbol in self.alphabet:
            print(f"{symbol:<12}", end="")
        print()

        for state in self.states:
            print(f"{state:<12}", end="")
            for symbol in self.alphabet:
                target = self.transitions[state][symbol]
                label = f"{target} (loop)" if target == state else target
                print(f"{label:<12}", end="")
            print()


def build_transitions_with_backtracking(
    choice: str,
    alphabet: List[str],
    states: List[str],
    start_state: str,
    accepting_states: List[str],
    dead_states: List[str],
) -> Tuple[Dict[str, Dict[str, str]], List[str]]:
    """
    Construct the transition table using recursive backtracking validation
    and log every transition and self-loop assignment.
    """
    rule_map: Dict[str, Dict[str, str]] = {}
    log: List[str] = []

    if choice == "1":
        # Paper Example 1: strings over {0,1} starting with 0
        rule_map = {
            "q0": {"0": "q1", "1": "qd"},
            "q1": {"0": "q1", "1": "q1"},
            "qd": {"0": "qd", "1": "qd"},
        }
    elif choice == "2":
        # Paper Example 2: strings over {0,1} ending with 1
        rule_map = {
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"0": "q0", "1": "q1"},
        }
    elif choice == "3":
        # Paper Example 3: strings over {0,1} with an even number of 1s
        rule_map = {
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"0": "q1", "1": "q0"},
        }
    elif choice == "4":
        # Extension: strings over {0,1} with an odd number of 1s
        rule_map = {
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"0": "q1", "1": "q0"},
        }
    else:
        raise ValueError("Invalid choice. Enter a number from 1 to 4.")

    transitions: Dict[str, Dict[str, str]] = {}

    def assign_state_transitions(state_idx: int) -> bool:
        # Base case: all states have valid transitions assigned
        if state_idx == len(states):
            return True

        current_state = states[state_idx]
        transitions[current_state] = {}

        for symbol in alphabet:
            candidate_next = rule_map[current_state][symbol]

            # Validate that the target state belongs to the DFA state set
            if candidate_next not in states:
                log.append(
                    f"[BACKTRACK] Candidate '{candidate_next}' for ({current_state}, {symbol}) "
                    f"is invalid; backtracking."
                )
                continue

            # Reject dead-state transitions if no dead state is configured
            if current_state != "qd" and candidate_next == "qd" and "qd" not in dead_states:
                log.append(
                    f"[BACKTRACK] Rejecting dead transition ({current_state}, {symbol}) -> qd."
                )
                continue

            transitions[current_state][symbol] = candidate_next
            loop_info = " [SELF-LOOP]" if candidate_next == current_state else " [TRANSITION]"
            log.append(f"[BUILD]{loop_info} {current_state} --({symbol})--> {candidate_next}")

        if assign_state_transitions(state_idx + 1):
            return True

        # Backtrack if downstream state assignment fails
        log.append(f"[BACKTRACK] Reverting transitions for state '{current_state}'.")
        del transitions[current_state]
        return False

    log.append(f"[INIT] Starting DFA construction for option {choice} (start='{start_state}', accept={accepting_states}).")
    success = assign_state_transitions(0)
    if not success:
        raise RuntimeError("Failed to construct valid transitions using backtracking.")

    return transitions, log


def construct_dfa(choice: str) -> DFA:
    """Initialize states and build the DFA corresponding to the selected specification."""
    alphabet = ["0", "1"]

    if choice == "1":
        states = ["q0", "q1", "qd"]
        start_state = "q0"
        accepting_states = ["q1"]
        dead_states = ["qd"]
        description = "Strings over {0,1} that start with 0"
    elif choice == "2":
        states = ["q0", "q1"]
        start_state = "q0"
        accepting_states = ["q1"]
        dead_states = []
        description = "Strings over {0,1} that end with 1"
    elif choice == "3":
        states = ["q0", "q1"]
        start_state = "q0"
        accepting_states = ["q0"]
        dead_states = []
        description = "Strings over {0,1} with an even number of 1s"
    elif choice == "4":
        states = ["q0", "q1"]
        start_state = "q0"
        accepting_states = ["q1"]
        dead_states = []
        description = "Extension: strings over {0,1} with an odd number of 1s"
    else:
        raise ValueError("Invalid choice. Enter a number from 1 to 4.")

    transitions, log = build_transitions_with_backtracking(
        choice=choice,
        alphabet=alphabet,
        states=states,
        start_state=start_state,
        accepting_states=accepting_states,
        dead_states=dead_states,
    )

    dfa = DFA(
        alphabet=alphabet,
        states=states,
        start_state=start_state,
        accepting_states=accepting_states,
        transitions=transitions,
        description=description,
        dead_states=dead_states,
        construction_log=log,
    )
    dfa.find_accepting_paths_with_backtracking(max_depth=3)
    return dfa


def display_dfa(dfa: DFA) -> None:
    """Display the formal tuple components, self-loops, and transition table of the DFA."""
    print("\nLanguage specification:", dfa.description)
    print("Alphabet:", dfa.alphabet)
    print("States:", dfa.states)
    print("Initial state:", dfa.start_state)
    print("Final/accepting states:", dfa.accepting_states)
    print("Self-loops:", dfa.get_self_loops())
    dfa.show_transition_table()


def run_program() -> None:
    """Run the interactive CLI for DFA construction, trace inspection, and string simulation."""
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
    except (ValueError, RuntimeError) as error:
        print(error)
        return

    if not dfa.is_complete_and_deterministic():
        print("Error: DFA is incomplete or nondeterministic.")
        return

    print("\nDFA constructed successfully.")
    display_dfa(dfa)

    show_trace = input("\nShow construction & backtracking log? (y/n): ").strip().lower()
    if show_trace == "y":
        print("\nConstruction & Backtracking Log:")
        for entry in dfa.construction_log:
            print(" ", entry)

    input_string = input("\nEnter a string using 0 and 1: ").strip()
    accepted, visited_states, steps, status_message = dfa.process(input_string)

    print("\nStep-by-step transitions:")
    if not steps:
        print("  (Empty string - no symbol transitions taken)")
    for step in steps:
        loop_flag = " [SELF-LOOP]" if step.is_self_loop else ""
        print(
            f"  Step {step.step_number}: {step.from_state} --({step.symbol})--> "
            f"{step.to_state}{loop_flag} ({step.note})"
        )

    print("\nExecution trace:")
    print(" -> ".join(visited_states))
    print("Status:", status_message)
    print("Result:", "ACCEPTED" if accepted else "REJECTED")


if __name__ == "__main__":
    run_program()
