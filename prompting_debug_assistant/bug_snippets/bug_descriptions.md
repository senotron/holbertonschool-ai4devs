## Bug 1 – bug1.py
**Intended Behavior**: Take a list of numeric values, sum all elements, and return the arithmetic mean (average) as a float. If the input list is empty, safely return `0` without attempting division by zero.
**Issue Type**: Syntax error.
**Notes**: Missing colons (`:`) after both the `def` function signature and the `if` condition, which prevents Python from parsing and running the file.

## Bug 2 – bug2.py
**Intended Behavior**: Accept a list and a positive integer `n`, then return a new list containing the last `n` elements in their original order. If `n <= 0`, return an empty list. If `n` equals the length of the list, return all elements.
**Issue Type**: Off-by-one error (loop logic).
**Notes**: Computing `start = len(items) - n + 1` shifts the starting index forward by one, skipping an element and returning fewer items than requested (especially when `n == len(items)`).

## Bug 3 – bug3.js
**Intended Behavior**: Iterate through a non-empty array of numbers (including negative values) and return the largest numeric value found in the array.
**Issue Type**: Logical error.
**Notes**: Initializing `max` to `0` fails when every element in the array is negative, causing the function to erroneously return `0` instead of the actual maximum (`-3`).

## Bug 4 – bug4.py
**Intended Behavior**: Look up a user record by `user_id` in a dictionary, read their `score` and `attempts`, and return the score-to-attempts ratio safely without crashing when the user ID is missing or when `attempts` is `0`.
**Issue Type**: Runtime exceptions.
**Notes**: Accessing `users[user_id]` directly raises a `KeyError` for unknown IDs (like `3`), and dividing `score / attempts` without checking for zero raises a `ZeroDivisionError` (like user `2`).

## Bug 5 – bug5.c
**Intended Behavior**: Store the null-terminated string `"Hello"` and print it followed by `"World"`, then divide two integers (`5` and `2`) and print the exact floating-point result (`2.50`).
**Issue Type**: Misuse of data types.
**Notes**: `char greeting[5] = "Hello";` leaves no space for the null terminator `'\0'`, causing undefined behavior when printing as a string. Also, `a / b` performs integer division (`2`) before converting to `float` (`2.00`).
