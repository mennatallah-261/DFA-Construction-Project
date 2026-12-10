# Sample Test Cases and Expected Results

| Option | Language specification | Input | Expected result |
|---|---|---|---|
| 1 | Starts with 0 | `0110` | ACCEPTED |
| 1 | Starts with 0 | `101` | REJECTED |
| 1 | Starts with 0 | empty string | REJECTED |
| 2 | Ends with 1 | `1011` | ACCEPTED |
| 2 | Ends with 1 | `100` | REJECTED |
| 2 | Ends with 1 | empty string | REJECTED |
| 3 | Even number of 1s | `1010` | ACCEPTED |
| 3 | Even number of 1s | `111` | REJECTED |
| 3 | Even number of 1s | empty string | ACCEPTED |
| 4 | Odd number of 1s (extension) | `111` | ACCEPTED |
| 4 | Odd number of 1s (extension) | `1010` | REJECTED |
| 4 | Odd number of 1s (extension) | empty string | REJECTED |

The empty string means pressing Enter without typing any symbols. It has zero
occurrences of `1`, so it is accepted by the even-parity DFA.
