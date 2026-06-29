# Question 4A - The Colliding Reality

## Question

### Part i

Analyze the behavioral runtime profiles of **Separate Chaining (via linked elements)** versus **Open Addressing (via Linear Probing)** when a lookup table operates under a highly saturated load factor threshold (α > 0.8).

Focus your comparison on how **L1/L2 cache line utilization** either thrives or encounters thrashing between these two paradigms.

### Part ii

When relying on Linear Probing, a standard deletion operation breaks lookup pathways, resulting in false negatives during subsequent search cycles.

Describe the precise operational mechanism required to coordinate safe element deletion without initiating an immediate, expensive full-table rehash.

---

## Solution

This program implements a Hash Table using **Separate Chaining**.

Each index in the hash table stores a list. If multiple keys produce the same hash value, they are stored in the same list.

The program supports:

- Insert
- Search
- Delete
- Display

---

## Algorithm

### Insert

1. Find the hash index.
2. Insert the key into the corresponding bucket.

### Search

1. Find the bucket.
2. Search for the key.

### Delete

1. Find the bucket.
2. Remove the key if it exists.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Insert | O(1) Average |
| Search | O(1) Average |
| Delete | O(1) Average |

Worst Case: **O(n)**

---

## Space Complexity

```
O(n)
```

---

## Files

```
Question-4A/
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
Hash Table:
0 -> []
1 -> [15]
2 -> []
3 -> [10, 17]
4 -> []
5 -> []
6 -> [20, 27]

Search 20: True
Search 30: False

20 deleted

Hash Table:
0 -> []
1 -> [15]
2 -> []
3 -> [10, 17]
4 -> []
5 -> []
6 -> [27]
```

---

## Conclusion

Separate Chaining handles collisions by storing multiple elements in the same bucket. It is simple to implement and performs efficiently under normal load conditions.