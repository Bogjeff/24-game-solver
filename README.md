# 24 Game Solver

A Python script that solves the classic "24 Game." It takes four numbers as input and uses a combinational approach to find a mathematical expression that evaluates to exactly 24.

## How It Works
1.  Generates all unique orderings of the four input numbers.
2.  Tests every combination of addition, subtraction, multiplication, and division.
3.  Evaluates different parenthetical arrangements to find a match.

## Features
* **Flexible Input:** Accepts integers or floating-point numbers.
* **Error Handling:** Includes logic to safely handle division-by-zero scenarios during calculation.

## Usage
1.  Run the script:
    ```
    python 24.py
    ```
2.  Enter your four numbers when prompted:
    ```
    Number 1: 3
    Number 2: 4
    Number 3: 6
    Number 4: 33
    ```
3.  The program will output the first valid solution found.
    ```
    ( 33.0 + 3.0 ) * ( 4.0 / 6.0 )
    ```

## Future Improvements
* **Optimization:** Replace manual permutation loops with an implementation involving Python's `itertools` library.
* **Recursion:** Implement a recursive expression tree to replace hard-coded parenthetical logic.

---
*Created by Bogjeff*
