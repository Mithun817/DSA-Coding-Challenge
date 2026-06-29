# Question 2B - Memory-Efficient Dual Traversal

## Question

### Part i

Within highly resource-constrained embedded execution environments, demonstrate how a XOR Linked List circumvents traditional layout overheads to permit full bidirectional traversal utilizing only the allocation footprint of a single raw pointer field per node.

Provide the clear bitwise logical equation utilized to compute the target successor node address during forward traversal.

### Part ii

Critically evaluate exactly two distinct operational risks or hardware-level disadvantages introduced by an XOR linked list implementation with respect to real-time interactive debugging utilities and automated execution runtimes (e.g., Automatic Garbage Collection tracing).

---

## Solution

In this program, I implemented a simple XOR Linked List in Python.

Since Python does not support pointer arithmetic like C or C++, I used the `id()` function and a dictionary to simulate the behavior of an XOR Linked List.

The program supports:

- Creating an XOR Linked List
- Inserting nodes
- Forward traversal

---

## XOR Formula

```
Next Address = Previous Address XOR Current Node's npx
```

where

```
npx = Previous Address XOR Next Address
```

---

## Advantages

- Uses only one pointer field (`npx`) per node.
- Reduces memory usage compared to a doubly linked list.
- Supports forward and backward traversal.

---

## Limitations

- Difficult to debug because actual pointers are hidden.
- Not supported directly in Python.
- Garbage collection and pointer management make it impractical in high-level languages.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Insert | O(1) |
| Traverse | O(n) |

---

## Space Complexity

```
O(n)
```

---

## Files

```
Question-2B/
│
├── solution.py
└── README.md
```

---

## How to Run

```bash
python solution.py
```

---

## Sample Output

```
Forward Traversal:
10 20 30 40 50
```