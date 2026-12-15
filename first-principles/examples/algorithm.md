# Example: algorithm

Shows: how to break down a procedure. Target: binary search.
Use this file when the target is an algorithm or a procedure.
For an algorithm, show a trace first. Then give the rule. Then give the cost.

---

## Binary search in one line
Binary search finds an item in a sorted list. It cuts the search area in half at each step.

## Why it exists
You have a list of 1,000,000 numbers. You want one of them.
Checking each number one by one can take 1,000,000 checks. Binary search takes at most 20.

## The atoms
- **List:** items in a row. Each item has a position.
- **Index:** the position of an item. The first index is 0.
- **Sorted:** each item is equal to or larger than the item before it.
- **Middle:** the item at the center of the search area.
- **Comparison:** a check. Is A smaller than, equal to, or larger than B?

## Build-up
Example thread:

```
index:  0   1   2   3    4    5    6
list:  [2,  5,  8,  12,  16,  23,  38]
target: 23
```

**Trace:**

1. The search area is index 0 to 6. The middle is index 3. The item is 12.
2. 12 is smaller than 23. The target must be to the right. Discard index 0 to 3.
3. The search area is now index 4 to 6. The middle is index 5. The item is 23.
4. 23 equals 23. Done. The target is at index 5.

It took 2 checks. A one-by-one search takes 6.

**Why the discard is safe:** The list is sorted. Every item to the left of 12 is 12 or smaller. So none of them can be 23.

**Rule, in steps:**
1. Set `low` to the first index. Set `high` to the last index.
2. If `low` is larger than `high`, stop. The target is not in the list.
3. Find `mid`, the middle index.
4. If the item at `mid` equals the target, stop. Return `mid`.
5. If the item at `mid` is smaller than the target, set `low` to `mid + 1`.
6. If the item at `mid` is larger than the target, set `high` to `mid - 1`.
7. Go to step 2.

## The formulas

```
mid = ⌊(low + high) ÷ 2⌋
```

| Symbol | Name | Kind | Meaning |
|---|---|---|---|
| mid | mid | variable | The index of the middle item. |
| low | low | variable | The first index of the search area. |
| high | high | variable | The last index of the search area. |
| ⌊ ⌋ | floor | operator | Round down to a whole number. |
| ÷ | divide | operator | Share equally. |

**Worked example:** low = 4, high = 6.
(4 + 6) ÷ 2 = 5. The floor of 5 is 5. So mid = 5.

**Floor example:** low = 0, high = 3. (0 + 3) ÷ 2 = 1.5. The floor of 1.5 is 1.

**Cost:**

```
steps ≤ ⌊log₂(n)⌋ + 1
```

| Symbol | Name | Kind | Meaning |
|---|---|---|---|
| steps | steps | variable | The most checks you need. |
| n | n | variable | The number of items in the list. |
| log₂(n) | log base 2 of n | function | The number of times you can halve n before you reach 1. |

**Worked example:** n = 7.
Halve 7: 3.5, then 1.75. That is about 2.8 halvings. The floor of 2.807 is 2. So steps ≤ 2 + 1 = 3.
For n = 1,000,000: log₂(n) ≈ 19.9. So steps ≤ 19 + 1 = 20.

**Edges:**
- n = 1: 1 check.
- Target is not in the list: the search area becomes empty. `low` is larger than `high`. Stop.
- The list is not sorted: the result is wrong. The discard step is not safe.

**Common mistake:** Setting `low = mid` and not `mid + 1`. You already checked `mid`. If you keep it, the search can repeat forever.

## Non-example
Looking through a shuffled list for 23 is not binary search. Checking the middle item tells you nothing about the other items.

## Check yourself
1. How many items can you find in at most 3 checks? *(Up to 7 items.)*
2. A list has 100 items. Which formula gives the most checks? *(⌊log₂(100)⌋ + 1 = 6 + 1 = 7)*
3. Why must the list be sorted? *(The discard step assumes all items on one side are smaller.)*

## Next
Big-O notation. It is the name for "steps grow with log n".