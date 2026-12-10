# DFA Construction Project — Phase 2

## Project Overview
This project implements Deterministic Finite Automata (DFA) construction, validation, and string simulation in Python based on the selected research paper and its worked examples, extended with explicit transition classification, self-loop detection, and backtracking path analysis.

**Paper:** *Simplified Deterministic Finite Automata Construction Algorithm from Language Specification*  
**Authors:** Darshan D. Ruikar, Amruta D. Ruikar, Suhas G. Kulkarni, Ravindra S. Hegadi  
**DOI:** https://doi.org/10.1007/978-981-13-9187-3_52

## Implemented Examples
1. Strings over `{0,1}` that start with `0` (Paper Example 1).
2. Strings over `{0,1}` that end with `1` (Paper Example 2).
3. Strings over `{0,1}` with an even number of `1`s (Paper Example 3).
4. Strings over `{0,1}` with an odd number of `1`s (Additional extension).

## Methodology, Simplifications, and Differences from the Paper
A DFA is formally defined by the 5-tuple $(Q, \Sigma, \delta, q_0, F)$ consisting of a finite set of states, an input alphabet, a transition function, an initial state, and a set of accepting states.

In accordance with the paper's construction steps and Phase 2 requirements, this implementation includes:
* **Transition Construction & Classification (`transitions`):** Builds and validates every transition $\delta(q, a) = q'$ so that each state has exactly one deterministic transition per symbol in `{0, 1}`.
* **Self-Loop Detection (`self-loop`):** Explicitly identifies and labels transitions where a state loops back onto itself ($\delta(q, a) = q$), both in the transition table and during step-by-step string simulation.
* **Backtracking Validation & Path Analysis (`backtracking`):** Uses recursive backtracking during state-transition assignment (`build_transitions_with_backtracking`) and depth-first path exploration (`find_accepting_paths_with_backtracking`) to prune dead-state branches (such as `qd`) and backtrack to explore alternative valid transitions.
* **Simplifications:** Rather than parsing arbitrary unrestricted natural-language specifications, the program models the paper's three worked language specifications (plus the odd-parity complement extension obtained by flipping the accepting state from `q0` to `q1`) and logs the transition, self-loop, and backtracking decisions explicitly.

## Project Files
* `main.py` — Core DFA model, transition builder with backtracking, self-loop detector, transition-table display, and CLI simulator.
* `test_dfa.py` — Automated unit tests covering all specifications, self-loops, backtracking logs, and invalid symbols.
* `sample_test_cases.md` — Sample inputs, execution traces, and expected outputs.
* `test_results.txt` — Clean unit test execution output.
* `requirements.txt` — Python dependency specification (standard library only).


## How to Run the Program
Open a terminal in the project directory and run:

```bash
python main.py
```

Select an option (`1`–`4`), optionally inspect the construction and backtracking log (`y`/`n`), and enter a binary string over `{0, 1}`.

## How to Run Automated Tests

```bash
python -m unittest -v test_dfa.py
```

## GitHub Submission Workflow

```bash
git init
git add .
git commit -m "Implement DFA construction with transitions, self-loops, and backtracking"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
git tag -a v1.0 -m "Final Phase 2 submission"
git push origin v1.0
```

