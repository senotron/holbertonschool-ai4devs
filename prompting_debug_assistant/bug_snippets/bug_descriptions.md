## Bug 1 – bug1.py
**Intended Behavior**: Calculate the average of a list of numbers and return 0 if the list is empty.
**Issue Type**: Syntax error.
**Notes**: Forgot the colons after `def` and `if`, so the script doesn't even run.

## Bug 2 – bug2.py
**Intended Behavior**: Get the last `n` elements from a list.
**Issue Type**: Off-by-one error.
**Notes**: Adding `+ 1` to `start` skips an item. Also doesn't work properly when `n` equals the list length.

## Bug 3 – bug3.js
**Intended Behavior**: Find the largest number in an array.
**Issue Type**: Logical error.
**Notes**: `max` starts at `0`, which breaks the logic if the array only has negative numbers.

## Bug 4 – bug4.py
**Intended Behavior**: Return the score-to-attempts ratio for a specific user.
**Issue Type**: Runtime exception.
**Notes**: Crashes with `ZeroDivisionError` when attempts are 0, and `KeyError` if the user ID isn't in the dictionary.

## Bug 5 – bug5.c
**Intended Behavior**: Print a greeting and divide two numbers as a float.
**Issue Type**: Misuse of data types.
**Notes**: `greeting[5]` doesn't leave room for the null terminator, and `a / b` does integer division so the decimal part gets lost.
