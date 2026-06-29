# Question 3A - The Amortized Queue

## Question

Formulate the programmatic mechanisms required to orchestrate a functional FIFO Queue using precisely two underlying LIFO Stacks.

Provide an analytical or mathematical proof demonstrating why the execution cost of the dequeue operation achieves an **O(1) amortized time complexity** bound, despite the clear occurrence of worst-case scenarios where a specific, isolated dequeue invocation triggers an **O(n)** linear data migration loop between the stacks.

---

## Solution

This program implements a Queue using two stacks.

- **Stack 1** is used for enqueue operations.
- **Stack 2** is used for dequeue operations.

When Stack 2 becomes empty, all elements from Stack 1 are moved into Stack 2. This maintains the FIFO order of the queue.

---

## Algorithm

### Enqueue

1. Push the element into Stack 1.

### Dequeue

1. If Stack 2 is empty, move all elements from Stack 1 to Stack 2.
2. Pop the top element from Stack 2.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Enqueue | O(1) |
| Dequeue | O(1) Amortized |

---

## Space Complexity

```
O(n)
```

---

## Files

```
Question-3A/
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
Queue: [10, 20, 30, 40]
Front: 10
Dequeued: 10
Queue: [20, 30, 40]
Queue: [20, 30, 40, 50]
Dequeued: 20
Queue: [30, 40, 50]
```

---

## Conclusion

Using two stacks, the queue follows the FIFO principle correctly. Although one dequeue operation may take **O(n)** time while transferring elements, each element is moved at most once between the stacks, making the average (amortized) time complexity **O(1)**.