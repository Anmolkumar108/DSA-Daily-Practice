"""
================================================================================
🚀 MASTERING DSA WITH PYTHON: CHAPTER 01 - TIME & SPACE COMPLEXITY
================================================================================
Author   : Anmol Singh
Language : Python 3.x
Topic    : Data Structures & Algorithms (Beginner's Guide)
================================================================================
Welcome to Chapter 01 of the Python DSA Journey!
Understanding how data is stored and how fast your code scales is the secret
to writing efficient software and cracking coding interviews.
================================================================================
"""


# ==============================================================================
# 📌 1. WHAT IS DSA?
# ==============================================================================
# DSA (Data Structures & Algorithms) = Smart Storage + Fast Problem Solving.
#
# 1. Data Structure : A way to organize and store data in memory.
# 2. Algorithm      : A step-by-step recipe to solve a specific problem.

# --- Built-in Python Data Structures ---
numbers_list = [10, 20, 30, 40]          # List (Array): Ordered, mutable
coords_tuple = (10, 20)                  # Tuple       : Ordered, immutable
unique_set   = {10, 20, 30}              # Set         : Unordered, unique items
student_dict = {                         # Dictionary  : Fast Key-Value lookup
    "name": "Anmol",
    "age": 19,
    "course": "BCA"
}


# --- Simple Algorithm Example: Find Largest Number ---
def find_largest(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest


# ==============================================================================
# ⚙️ 2. WHY COMPLEXITY ANALYSIS?
# ==============================================================================
# Two programs can give the exact same answer, yet one finishes in 1 second
# while the other takes 10 minutes on huge data.
#
# Complexity Analysis measures how Time and Memory grow as Input Size (n) grows.
# Note: It does NOT measure exact seconds; it counts growth in operations.


# ==============================================================================
# ⏱️ 3. TIME COMPLEXITY & COMMON CLASSES (Fastest ➔ Slowest)
# ==============================================================================

# ------------------------------------------------------------------------------
# 3.1 O(1) — Constant Time (Fastest)
# ------------------------------------------------------------------------------
# Operations stay the same no matter how large the input list is.
def get_first_element(items):
    return items[0]  # Always 1 step -> O(1)


# ------------------------------------------------------------------------------
# 3.2 O(log n) — Logarithmic Time
# ------------------------------------------------------------------------------
# Problem size shrinks by a constant factor (like half) in every step.
# Example: Binary Search, or multiplying/dividing the loop counter.
def logarithmic_example(n):
    i = 1
    while i < n:
        i *= 2  # Doubles every step -> O(log n)


# ------------------------------------------------------------------------------
# 3.3 O(n) — Linear Time
# ------------------------------------------------------------------------------
# Work grows directly in proportion to input size (n).
def linear_example(n):
    for i in range(n):
        pass  # Runs n times -> O(n)


# ------------------------------------------------------------------------------
# 3.4 O(n log n) — Linearithmic Time
# ------------------------------------------------------------------------------
# Slightly slower than linear. Common in fast sorting algorithms
# like Merge Sort and Python's built-in .sort() / sorted().


# ------------------------------------------------------------------------------
# 3.5 O(n²) — Quadratic Time
# ------------------------------------------------------------------------------
# Work grows by the square of n. Usually happens with two nested loops.
def quadratic_example(n):
    for i in range(n):
        for j in range(n):
            pass  # n * n operations -> O(n²)


# ------------------------------------------------------------------------------
# 3.6 O(2^n) — Exponential Time (Very Slow)
# ------------------------------------------------------------------------------
# Operations double with every single +1 increase in n.
def naive_fibonacci(n):
    if n <= 1:
        return n
    return naive_fibonacci(n - 1) + naive_fibonacci(n - 2)


# ==============================================================================
# 🧮 4. GOLDEN RULES FOR CALCULATING TIME COMPLEXITY
# ==============================================================================
# Rule 1 | Separate Loops (Add)      : O(n) + O(n) = O(2n) ➔ O(n)
# Rule 2 | Nested Loops (Multiply)   : O(n) * O(n)         ➔ O(n²)
# Rule 3 | Nested with Fixed Number  : for i in range(n): for j in range(5): ➔ O(n)
# Rule 4 | Different Input Sizes     : Loop n + Loop m     ➔ O(n + m)
# Rule 5 | Ignore Constants          : O(100n)             ➔ O(n)
# Rule 6 | Keep Highest-Growing Term : O(n² + n + 10)      ➔ O(n²)


# ==============================================================================
# 📊 5. BEST, AVERAGE, AND WORST CASE (Linear Search Example)
# ==============================================================================
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

# Best Case    -> O(1) : Target is at index 0 (first check).
# Average Case -> O(n) : Target is somewhere in the middle.
# Worst Case   -> O(n) : Target is at the last index or not present at all.


# ==============================================================================
# 💾 6. SPACE COMPLEXITY vs. AUXILIARY SPACE
# ==============================================================================
# Space Complexity : Total memory used (Input memory + Extra memory).
# Auxiliary Space  : ONLY the extra temporary memory created during execution.

def constant_space_sum(n):
    total = 0                  # Only 1 extra variable -> Auxiliary Space: O(1)
    for i in range(n):
        total += i
    return total

def linear_space_list(n):
    result = []                # List grows with n     -> Auxiliary Space: O(n)
    for i in range(n):
        result.append(i)
    return result


# ==============================================================================
# 📐 7. ASYMPTOTIC NOTATIONS (Big-O, Big-Omega, Big-Theta)
# ==============================================================================
# +------------+------------+--------------------------------------------------+
# | Notation   | Name       | Meaning                                          |
# +------------+------------+--------------------------------------------------+
# | O(g(n))    | Big-O      | Upper Bound (Maximum growth ceiling)             |
# | Ω(g(n))    | Big-Omega  | Lower Bound (Minimum growth floor)               |
# | Θ(g(n))    | Big-Theta  | Tight Bound (Upper & Lower bounds match)         |
# +------------+------------+--------------------------------------------------+
# Tip: Big-O is a mathematical upper bound, not strictly "Worst Case".


# ==============================================================================
# ⚡ 8. QUICK CHEAT SHEET
# ==============================================================================
# +----------------------------------------+------------+-----------------+
# | Code Pattern                           | Time       | Auxiliary Space |
# +----------------------------------------+------------+-----------------+
# | Single statement / math operation      | O(1)       | O(1)            |
# | Single loop (0 to n)                   | O(n)       | O(1)            |
# | Two separate loops (0 to n)            | O(n)       | O(1)            |
# | Nested loops (0 to n)                  | O(n²)      | O(1)            |
# | Nested loop with constant inner loop   | O(n)       | O(1)            |
# | While loop multiplying/dividing by 2   | O(log n)   | O(1)            |
# | Creating a new list of size n          | O(n)       | O(n)            |
# +----------------------------------------+------------+-----------------+


# ==============================================================================
# 🧠 9. PRACTICE QUESTIONS (Self-Check)
# ==============================================================================
def question_1(n):
    for i in range(n):
        for j in range(10):
            pass
    # Answer -> Time: O(n) | Aux Space: O(1)

def question_2(n):
    for i in range(n):
        pass
    for j in range(n * n):
        pass
    # Answer -> Time: O(n²) | Aux Space: O(1)

def question_3(n):
    result = []
    for i in range(n):
        result.append(i)
    # Answer -> Time: O(n) | Aux Space: O(n)


# ==============================================================================
# ▶️ RUN & VERIFY EXAMPLES (Zero Errors!)
# ==============================================================================
if __name__ == "__main__":
    sample_nums = [10, 50, 20, 80, 30]

    print("--- Running Chapter 01 DSA Examples ---")
    print("Largest Number       :", find_largest(sample_nums))
    print("First Element O(1)   :", get_first_element(sample_nums))
    print("Linear Search (80)   :", linear_search(sample_nums, 80))
    print("Fibonacci(5) O(2^n)  :", naive_fibonacci(5))
    print("Sum (n=5) Space O(1) :", constant_space_sum(5))
    print("List (n=5) Space O(n):", linear_space_list(5))
    print("\n✅ Chapter 01 Completed! Next Chapter: Arrays")
