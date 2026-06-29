# Question 3B - The Browser History Engine

## Question

You are tasked with engineering the state-management subsystem for a client-side web browser navigation history component.

The system must natively facilitate three fundamental routines:

- `visit(url)`
- `back(steps)`
- `forward(steps)`

Analyze the structural trade-offs between a dual-stack execution model and a doubly linked list layout containing a dynamic cursor pointer. Explicitly deduce which paradigm optimally limits memory fragmentation and guarantees instantaneous pointer redirection when the current navigation trajectory is abruptly mutated midway.

---

## Solution

This program implements a browser history system using two stacks.

- The **back stack** stores previously visited pages.
- The **forward stack** stores pages that can be revisited after moving back.
- Whenever a new page is visited, the forward stack is cleared.

This approach is simple and efficiently performs browser navigation operations.

---

## Algorithm

### Visit

1. Push the current page into the back stack.
2. Set the new page as the current page.
3. Clear the forward stack.

### Back

1. Move the current page to the forward stack.
2. Pop the previous page from the back stack.
3. Make it the current page.

### Forward

1. Move the current page to the back stack.
2. Pop a page from the forward stack.
3. Make it the current page.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| visit() | O(1) |
| back() | O(k) |
| forward() | O(k) |

where **k** is the number of steps moved.

---

## Space Complexity

```
O(n)
```

---

## Files

```
Question-3B/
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
Current Page: leetcode.com

Back: github.com
Current Page: github.com

Back: youtube.com
Current Page: youtube.com

Forward: github.com
Current Page: github.com

Current Page: openai.com
```

---

## Conclusion

This implementation successfully performs browser navigation using two stacks. It supports visiting new pages, moving backward, and moving forward while maintaining the correct browsing history.