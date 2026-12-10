# DFA Construction Project — Phase 2

## Project overview
This project demonstrates DFA construction and simulation based on the selected
research paper and its examples.

**Paper:** *Simplified Deterministic Finite Automata Construction Algorithm from Language Specification*  
**Authors:** Darshan D. Ruikar, Amruta D. Ruikar, Suhas G. Kulkarni, Ravindra S. Hegadi  
**DOI:** https://doi.org/10.1007/978-981-13-9187-3_52

## Implemented examples
1. Strings over `{0,1}` that start with `0` (paper Example 1).
2. Strings over `{0,1}` that end with `1` (paper Example 2).
3. Strings over `{0,1}` with an even number of `1`s (paper Example 3).
4. Strings over `{0,1}` with an odd number of `1`s (additional extension).

## Methodology and implementation
A DFA consists of an alphabet, states, an initial state, accepting states, and
a transition function. The program represents each transition explicitly,
checks that every state has exactly one transition for every alphabet symbol,
prints the transition table, and simulates input strings while recording the
visited states.

The paper's construction procedure discusses identifying valid and invalid
strings, establishing a minimum state structure, and completing transitions
using self-loops and backtracking decisions. Those decisions depend on the
interpretation of the validation rule. This implementation demonstrates the
resulting construction for the paper's three worked examples using explicit
transition definitions; it does not claim to parse arbitrary natural-language
specifications or independently infer an arbitrary DFA from any rule.

The odd-number-of-1s option is an extension of the even-parity example. It is
obtained by changing the accepting state from `q0` to `q1`; it is not claimed
to be a separate example from the paper.

## Project files
- `main.py` — DFA definitions, validation, transition-table display, and simulation.
- `test_dfa.py` — automated unit tests.
- `sample_test_cases.md` — sample inputs and expected results.
- `requirements.txt` — dependency list (no external packages).

## Requirements
Python 3.9 or later. No external libraries are required.

## Run the program
Open this folder in VS Code and run:

```bash
py main.py
```

Choose option 1–4 and enter a binary string containing only `0` and `1`.

## Run automated tests

```bash
py -m unittest -v
```

## GitHub submission
Create a new GitHub repository, then run these commands from the project folder:

```bash
git init
git add .
git commit -m "Complete DFA construction project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
git tag -a v1.0 -m "Final Phase 2 submission"
git push origin v1.0
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the URL of the repository you create.
