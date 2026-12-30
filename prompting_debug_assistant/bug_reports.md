## Bug Report – bug1.py
- **Summary**: Syntax error preventing the script from executing.
- **Root Cause**: Missing colons (`:`) at the end of `def calculate_average(numbers)` and `if len(numbers) == 0`.
- **Resolution**: Added the missing colons after both statements (AI suggestion). Also added a test call for an empty list manually.
- **Lesson Learned**: Always verify basic syntax and block delimiters before running or debugging logic.

## Bug Report – bug2.py
- **Summary**: Off-by-one error in the loop start index when retrieving the last `n` elements.
- **Root Cause**: `start = len(items) - n + 1` shifted the starting index forward by one, skipping an item and breaking when `n == len(items)`.
- **Resolution**: Removed `+ 1` (AI suggestion) and added `max(0, len(items) - n)` to safely handle cases where `n` exceeds the list length (manual improvement).
- **Lesson Learned**: Always test loop boundaries with edge cases like `n == 0`, `n == len(items)`, and `n > len(items)`.

## Bug Report – bug3.js
- **Summary**: Logical error when finding the maximum value in an array of negative numbers.
- **Root Cause**: Initializing `let max = 0;` caused the function to return `0` instead of the actual largest negative number (`-3`).
- **Resolution**: Changed initialization to `let max = numbers[0];` and started the loop at `i = 1` (AI suggestion), plus added an empty array check returning `null` (manual edit).
- **Lesson Learned**: Never initialize min/max trackers to `0`; always base them on the input data or `-Infinity`/`Infinity`.

## Bug Report – bug4.py
- **Summary**: Unhandled `KeyError` and `ZeroDivisionError` runtime exceptions.
- **Root Cause**: Directly indexing `users[user_id]` crashed on missing IDs, and dividing `score / attempts` crashed when `attempts` was `0`.
- **Resolution**: Replaced direct indexing with `users.get(user_id)` and checked `if user is None:` and `if attempts == 0:` before dividing (AI suggestion + manual verification with test cases `1`, `2`, and `3`).
- **Lesson Learned**: Always validate dictionary keys and guard against division by zero when handling user data.

## Bug Report – bug5.c
- **Summary**: Buffer/string termination issue and integer division truncation.
- **Root Cause**: `char greeting[5] = "Hello";` left no space for the null terminator `'\0'`, and `a / b` performed integer division before converting to `float`.
- **Resolution**: Changed the declaration to `char greeting[] = "Hello";` so the compiler includes `'\0'`, and cast `a` to `(float)` in `(float)a / b` (AI suggestion).
- **Lesson Learned**: Always account for the null terminator in C strings and explicitly cast operands when floating-point division is required.
