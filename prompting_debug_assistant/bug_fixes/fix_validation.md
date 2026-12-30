## Bug 1 – bug1_fixed.py
- **Input**: `[10, 20, 30, 40]` and `[]`
- **Expected Output**: `Average: 25.0` and `Empty list: 0`
- **Actual Output**: `Average: 25.0` and `Empty list: 0` ✅
- **Notes**: Added missing colons after `def` and `if`. No manual tweaks needed beyond AI suggestion.

## Bug 2 – bug2_fixed.py
- **Input**: `fruits = ["apple", "banana", "cherry", "date"]`, `n=2` and `n=4`
- **Expected Output**: `['cherry', 'date']` and `['apple', 'banana', 'cherry', 'date']`
- **Actual Output**: `['cherry', 'date']` and `['apple', 'banana', 'cherry', 'date']` ✅
- **Notes**: Removed `+ 1` from `start` calculation and used `max(0, len(items) - n)` to safely handle `n >= len(items)`.

## Bug 3 – bug3_fixed.js
- **Input**: `[-10, -5, -20, -3]`
- **Expected Output**: `Max score: -3`
- **Actual Output**: `Max score: -3` ✅
- **Notes**: Initialized `max` to `numbers[0]` and added an empty array check.

## Bug 4 – bug4_fixed.py
- **Input**: `user_id = 1`, `user_id = 2` (`attempts=0`), and `user_id = 3` (missing ID)
- **Expected Output**: `10.0`, `0`, and `None`
- **Actual Output**: `10.0`, `0`, and `None` ✅
- **Notes**: Used `.get()` to avoid `KeyError` and added a zero check to prevent `ZeroDivisionError`.

## Bug 5 – bug5_fixed.c
- **Input**: `greeting[] = "Hello"`, `name[] = "World"`, `a = 5`, `b = 2`
- **Expected Output**: `Hello World` and `Division result: 2.50`
- **Actual Output**: `Hello World` and `Division result: 2.50` ✅
- **Notes**: Let the compiler size `greeting[]` automatically to include `'\0'`, and cast `a` to `(float)` before division.
