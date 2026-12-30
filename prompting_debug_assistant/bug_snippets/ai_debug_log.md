## Bug 1 – bug1.py
**AI Diagnosis**: Python raises a `SyntaxError` because colons (`:`) are missing at the end of the `def calculate_average(numbers)` function signature and the `if len(numbers) == 0` conditional statement.
**Suggested Fix**: Add colons (`:`) after both `def calculate_average(numbers):` and `if len(numbers) == 0:`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. Calling `calculate_average([10, 20, 30, 40])` returns `25.0`, and an empty list safely returns `0`.

## Bug 2 – bug2.py
**AI Diagnosis**: Off-by-one error in the loop start calculation. `start = len(items) - n + 1` shifts the starting index forward by one, skipping the first expected element. When `n == len(items)`, it starts at index `1` instead of `0`.
**Suggested Fix**: Remove `+ 1` so the line becomes `start = len(items) - n`. Also handle the edge case where `n > len(items)` using `max(0, len(items) - n)`.
**Alternative Fixes Tested**: Using Python slicing `return items[-n:]` directly instead of a loop.
**Result**: Both fixes work as expected. `get_last_n_items(fruits, 2)` returns `["cherry", "date"]`, and `get_last_n_items(fruits, len(fruits))` returns the full list.

## Bug 3 – bug3.js
**AI Diagnosis**: Logical error caused by initializing `let max = 0;`. When all elements in the array are negative, none of them are greater than `0`, so the function wrongly returns `0` instead of the largest negative number.
**Suggested Fix**: Initialize `let max = numbers[0];` and start the loop at `i = 1` (after checking if the array is empty).
**Alternative Fixes Tested**: Initializing `let max = -Infinity;` so it handles any negative numbers, or using `Math.max(...numbers)`.
**Result**: Fix works as expected. `findMax([-10, -5, -20, -3])` correctly returns `-3`.

## Bug 4 – bug4.py
**AI Diagnosis**: Two unhandled runtime exceptions: `KeyError` occurs when accessing `users[user_id]` for a missing ID (e.g., `3`), and `ZeroDivisionError` occurs when dividing `score / attempts` while `attempts` is `0` (e.g., user `2`).
**Suggested Fix**: Use `users.get(user_id)` and return `None` (or a safe message) if the user is not found. Check `if attempts == 0: return 0` before performing division.
**Alternative Fixes Tested**: Wrapping the lookup and division inside a `try ... except (KeyError, ZeroDivisionError)` block.
**Result**: Fix works as expected. Both user `2` (`attempts == 0`) and user `3` (missing ID) are handled cleanly without crashing.

## Bug 5 – bug5.c
**AI Diagnosis**: Two data type issues: first, `char greeting[5] = "Hello";` has no room for the null terminator `'\0'`, causing undefined behavior when printing it with `%s`. Second, `a / b` performs integer division (`5 / 2 == 2`) before assigning the result to `float result`.
**Suggested Fix**: Change the array declaration to `char greeting[] = "Hello";` (or `char greeting[6]`) to include `'\0'`, and cast one operand to float: `float result = (float)a / b;`.
**Alternative Fixes Tested**: Using `char greeting[6] = "Hello";` with `5.0 / 2` literal division.
**Result**: Fix works as expected. Output prints `Hello World` cleanly and `Division result: 2.50`.## Bug 1 – bug1.py
**AI Diagnosis**: Python raises a `SyntaxError` because colons (`:`) are missing at the end of the `def calculate_average(numbers)` function signature and the `if len(numbers) == 0` conditional statement.
**Suggested Fix**: Add colons (`:`) after both `def calculate_average(numbers):` and `if len(numbers) == 0:`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. Calling `calculate_average([10, 20, 30, 40])` returns `25.0`, and an empty list safely returns `0`.

## Bug 2 – bug2.py
**AI Diagnosis**: Off-by-one error in the loop start calculation. `start = len(items) - n + 1` shifts the starting index forward by one, skipping the first expected element. When `n == len(items)`, it starts at index `1` instead of `0`.
**Suggested Fix**: Remove `+ 1` so the line becomes `start = len(items) - n`. Also handle the edge case where `n > len(items)` using `max(0, len(items) - n)`.
**Alternative Fixes Tested**: Using Python slicing `return items[-n:]` directly instead of a loop.
**Result**: Both fixes work as expected. `get_last_n_items(fruits, 2)` returns `["cherry", "date"]`, and `get_last_n_items(fruits, len(fruits))` returns the full list.

## Bug 3 – bug3.js
**AI Diagnosis**: Logical error caused by initializing `let max = 0;`. When all elements in the array are negative, none of them are greater than `0`, so the function wrongly returns `0` instead of the largest negative number.
**Suggested Fix**: Initialize `let max = numbers[0];` and start the loop at `i = 1` (after checking if the array is empty).
**Alternative Fixes Tested**: Initializing `let max = -Infinity;` so it handles any negative numbers, or using `Math.max(...numbers)`.
**Result**: Fix works as expected. `findMax([-10, -5, -20, -3])` correctly returns `-3`.

## Bug 4 – bug4.py
**AI Diagnosis**: Two unhandled runtime exceptions: `KeyError` occurs when accessing `users[user_id]` for a missing ID (e.g., `3`), and `ZeroDivisionError` occurs when dividing `score / attempts` while `attempts` is `0` (e.g., user `2`).
**Suggested Fix**: Use `users.get(user_id)` and return `None` (or a safe message) if the user is not found. Check `if attempts == 0: return 0` before performing division.
**Alternative Fixes Tested**: Wrapping the lookup and division inside a `try ... except (KeyError, ZeroDivisionError)` block.
**Result**: Fix works as expected. Both user `2` (`attempts == 0`) and user `3` (missing ID) are handled cleanly without crashing.

## Bug 5 – bug5.c
**AI Diagnosis**: Two data type issues: first, `char greeting[5] = "Hello";` has no room for the null terminator `'\0'`, causing undefined behavior when printing it with `%s`. Second, `a / b` performs integer division (`5 / 2 == 2`) before assigning the result to `float result`.
**Suggested Fix**: Change the array declaration to `char greeting[] = "Hello";` (or `char greeting[6]`) to include `'\0'`, and cast one operand to float: `float result = (float)a / b;`.
**Alternative Fixes Tested**: Using `char greeting[6] = "Hello";` with `5.0 / 2` literal division.
**Result**: Fix works as expected. Output prints `Hello World` cleanly and `Division result: 2.50`.
