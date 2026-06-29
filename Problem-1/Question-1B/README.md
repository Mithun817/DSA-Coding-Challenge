# Question 1B - The Memory Contiguity Conundrum

## Question

You are architecting a highly optimized, low-latency execution engine for a high-frequency trading (HFT) platform where sub-microsecond processing deltas dictate market viability.

Detail the architectural reasons why flattening a multidimensional grid into a single contiguous **1D array** of absolute size **N × M** fundamentally outperforms a native **2D array abstraction** (such as a nested dynamic container `vector<vector<int>>` or a dynamic pointer-to-pointer structure `int**`) when elements are evaluated sequentially.

Structure your engineering defense explicitly around:

- CPU cache line operational semantics
- Spatial locality optimization
- Systemic deletion of pointer-chasing penalties

---

## Solution Approach

A custom `FlatMatrix` class is implemented that stores all matrix elements inside a single one-dimensional list.

The mapping used is:

```
index = row × columns + column
```

This enables efficient memory access while maintaining logical two-dimensional indexing.

---

## Algorithm

### Set

```
index = row × columns + column
data[index] = value
```

### Get

```
index = row × columns + column
return data[index]
```

### Traverse

Sequentially iterate over the underlying one-dimensional array.

---

## Advantages of a Flat Array

- Better CPU cache utilization
- Improved spatial locality
- Faster sequential traversal
- Eliminates pointer-chasing
- Reduced memory fragmentation

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| set() | O(1) |
| get() | O(1) |
| traverse() | O(N × M) |

---

## Space Complexity

**O(N × M)**

---

## Files

```
Question-1B/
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
1 2 3 4
5 6 7 8
9 10 11 12
```

---

## Testing

The following test cases are included:

- Verify set()
- Verify get()
- Default initialization
- Access last element