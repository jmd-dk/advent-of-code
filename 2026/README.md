# ☃️ Advent of Code 2026 🧩
*My solutions to the [2026 Advent of Code](https://adventofcode.com/2026/)
puzzles, written in **Python** (≥ 3.16)*

[🌟🌟](solution/01/solve.py)
[⚫⚫](solution/02/solve.py)
[⚫⚫](solution/03/solve.py)
[⚫⚫](solution/04/solve.py)
[⚫⚫](solution/05/solve.py)
[⚫⚫](solution/06/solve.py)
[⚫⚫](solution/07/solve.py)
[⚫⚫](solution/08/solve.py)
[⚫⚫](solution/09/solve.py)
[⚫⚫](solution/10/solve.py)
[⚫⚫](solution/11/solve.py)
[⚫⚫](solution/12/solve.py)


</br>

## 📜 Guidelines
The following self-imposed guidelines are adopted:
* Python **standard library** only (no external packages).
* The solution to part 1 should **not be needlessly overcomplicated**
  in order to accommodate part 2.
* Aim for clean and succinct code, not performance.


</br>

## 📁 Structure
Each day gets its own subdirectory within the [solution](solution) directory,
with a single file `solve.py`, defining the following functions:
* `read()`: For **reading input** into some appropriate data structure.
  Further data processing should be avoided.
* `solve_one()`: Solution algorithm for **part one**.
* `solve_two()`: Solution algorithm for **part two**.

The `helper.py` file implements common helper functionality.

The full (personalized) inputs are
[not included](https://adventofcode.com/about#legal) in this repository.
You should place your own as files named `input` within the different
subdirectories (and modify the `answer` files accordingly).


</br>

## 🤖 Running
Run a given solution script via
```bash
python solve.py < input
```

You can run also solutions via the [`run.sh`](run.sh) script:
```bash
./run.sh           # run all days
./run.sh 01 02 05  # run day 1, 2, 5
```
This used Docker, helpful if you do not have Python 3.16.
