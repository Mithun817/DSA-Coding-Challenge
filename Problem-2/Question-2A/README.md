# Question 2A - The Arbitrary Pointer

## Question

Consider a specialized variation of a singly linked list where every discrete node contains a standard structural **next** pointer along with an additional **random** pointer (which can reference any arbitrary node resident within the topology, or evaluate to `null`).

Formalize an algorithm to construct an independent **deep copy** of this list. The procedure must strictly execute in a single-pass or constant-pass runtime bounded by **O(n)** time complexity, utilizing exactly **O(1)** auxiliary space (excluding the target heap allocations explicitly required for the cloned destination list). Document the phase mutations of the structural pointers.

---

## Solution Approach

This solution creates a deep copy of the linked list without using any extra data structures like a hash map.

The algorithm works in three phases:

1. Insert a copy of every node after the original node.
2. Assign the random pointers for the copied nodes.
3. Separate the copied list from the original list.

This approach satisfies the required **O(n)** time complexity and **O(1)** auxiliary space (excluding the copied nodes).

---

## Algorithm

### Phase 1

Insert each copied node immediately after its original node.

Example:

```
Original:

1 → 2 → 3

After Copy:

1 → 1' → 2 → 2' → 3 → 3'
```

---

### Phase 2

Assign the random pointers.

```
copy.random = original.random.next
```

---

### Phase 3

Separate the copied nodes from the original list to create two independent linked lists.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Deep Copy | **O(n)** |

---

## Auxiliary Space

**O(1)**

(Excluding the memory required for the copied nodes.)

---

## Files

```
Question-2A/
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
Original List

Node: 1  Random: 3
Node: 2  Random: 1
Node: 3  Random: 4
Node: 4  Random: 2

Copied List

Node: 1  Random: 3
Node: 2  Random: 1
Node: 3  Random: 4
Node: 4  Random: 2
```

---

## Advantages

- Performs deep copy correctly.
- Preserves both `next` and `random` pointers.
- Does not modify the final structure of the original list.
- Uses constant auxiliary space.
- Efficient for large linked lists.