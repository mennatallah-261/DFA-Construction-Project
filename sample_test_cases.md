# Sample Test Cases and Expected Results

## Test Matrix

| Option | Language Specification | Input | Execution Trace | Self-Loops Triggered | Expected Result |
|---|---|---|---|---|---|
| 1 | Starts with `0` (Paper Example 1) | `0110` | `q0 -> q1 -> q1 -> q1 -> q1` | `(q1, '1')`, `(q1, '1')`, `(q1, '0')` | ACCEPTED |
| 1 | Starts with `0` (Paper Example 1) | `101` | `q0 -> qd -> qd -> qd` | `(qd, '0')`, `(qd, '1')` | REJECTED |
| 1 | Starts with `0` (Paper Example 1) | `""` (empty) | `q0` | None | REJECTED |
| 2 | Ends with `1` (Paper Example 2) | `1011` | `q0 -> q1 -> q0 -> q1 -> q1` | `(q1, '1')` | ACCEPTED |
| 2 | Ends with `1` (Paper Example 2) | `100` | `q0 -> q1 -> q0 -> q0` | `(q0, '0')` | REJECTED |
| 2 | Ends with `1` (Paper Example 2) | `""` (empty) | `q0` | None | REJECTED |
| 3 | Even number of `1`s (Paper Example 3) | `1010` | `q0 -> q1 -> q1 -> q0 -> q0` | `(q1, '0')`, `(q0, '0')` | ACCEPTED |
| 3 | Even number of `1`s (Paper Example 3) | `111` | `q0 -> q1 -> q0 -> q1` | None | REJECTED |
| 3 | Even number of `1`s (Paper Example 3) | `""` (empty) | `q0` | None | ACCEPTED |
| 4 | Odd number of `1`s (Extension) | `111` | `q0 -> q1 -> q0 -> q1` | None | ACCEPTED |
| 4 | Odd number of `1`s (Extension) | `1010` | `q0 -> q1 -> q1 -> q0 -> q0` | `(q1, '0')`, `(q0, '0')` | REJECTED |
| 4 | Odd number of `1`s (Extension) | `""` (empty) | `q0` | None | REJECTED |
| 1 | Invalid Symbol Check | `01a` | `q0 -> q1 -> q1` (halted at `'a'`) | `(q1, '1')` | REJECTED |

## Sample CLI Output (Option 1, Input: `0110`)

```text
Language specification: Strings over {0,1} that start with 0
Alphabet: ['0', '1']
States: ['q0', 'q1', 'qd']
Initial state: q0
Final/accepting states: ['q1']
Self-loops: [('q1', '0'), ('q1', '1'), ('qd', '0'), ('qd', '1')]

Transition Table
------------------------------------
State       0           1           
q0          q1          qd          
q1          q1 (loop)   q1 (loop)   
qd          qd (loop)   qd (loop)   

Step-by-step transitions:
  Step 1: q0 --(0)--> q1 (State transition)
  Step 2: q1 --(1)--> q1 [SELF-LOOP] (Self-loop (stayed in same state))
  Step 3: q1 --(1)--> q1 [SELF-LOOP] (Self-loop (stayed in same state))
  Step 4: q1 --(0)--> q1 [SELF-LOOP] (Self-loop (stayed in same state))

Execution trace:
q0 -> q1 -> q1 -> q1 -> q1
Status: Ended in accepting state 'q1'.
Result: ACCEPTED
```
