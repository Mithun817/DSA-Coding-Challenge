# Question 1A - The In-Place Shuffle

## Question

**Part i:**

Design a fully deterministic, optimal algorithm to shuffle a linear array of **n** elements completely at random such that every possible permutation from the sample space is generated with strictly equal probability.

Your response must ensure the solution runs in **O(n)** time complexity while maintaining a rigorous **O(1)** auxiliary spatial footprint.

---

## Solution Approach

This solution implements the **Fisher-Yates Shuffle Algorithm**.

The algorithm starts from the last element of the array and swaps it with a randomly selected element from the unshuffled portion of the array. This guarantees that every permutation is generated with equal probability.

---

## Algorithm

1. Traverse the array from the last index to the first.
2. Generate a random index between **0** and the current index.
3. Swap both elements.
4. Repeat until the array is fully shuffled.

---

## Time Complexity

**O(n)**

---

## Space Complexity

**O(1)**

---

## Files

```
Question-1A/
│
├── solution.py
├── test_solution.py
└── README.md
```

---

## How to Run

```bash
python solution.py
```

---

## Run Unit Tests

```bash
python -m unittest discover -v
```

---

## Sample Output

```
Original Array
[1, 2, 3, 4, 5]

Shuffled Array
[4, 1, 5, 3, 2]
```

---

## Testing

The following cases are tested using Python's **unittest** framework.

- Empty array
- Single element
- Length remains unchanged
- All original elements exist after shuffling