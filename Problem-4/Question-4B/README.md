# Question 4B - Cryptographic vs. Non-Cryptographic Hashing

## Question

Explain why integrating an ultra-secure cryptographic hashing routine (such as SHA-256) inside a standard in-memory relational lookup map (e.g., `std::unordered_map`) represents a fundamentally flawed architectural selection for general application runtime performance.

Propose an alternate family of non-cryptographic hashing algorithms optimized strictly for high throughput, and highlight the hash collision trade-offs accepted by doing so.

---

## Solution

This program demonstrates the difference between a cryptographic hash function and a simple non-cryptographic hash function.

- **SHA-256** generates a secure and unique hash value, making it suitable for security-related applications such as password storage and digital signatures.
- **Simple Hash Function** is faster and commonly used in hash tables where speed is more important than security.

---

## Algorithm

### SHA-256

1. Take the input string.
2. Generate a secure 256-bit hash using the hashlib library.

### Simple Hash

1. Traverse each character in the string.
2. Compute the hash value using multiplication and modulo operation.
3. Return the final hash index.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| SHA-256 | O(n) |
| Simple Hash | O(n) |

---

## Space Complexity

```
O(1)
```

---

## Files

```
Question-4B/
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
Input : OpenAI

SHA-256 Hash
8b7d1a3187ab355dc31bc683aaa71ab5ed217940c12196a9cd5f4ca984babfa4

Simple Hash Value
74
```

---

## Advantages

- SHA-256 provides strong security and collision resistance.
- Simple hash functions are much faster and are suitable for implementing hash tables.

---

## Conclusion

Cryptographic hash functions like SHA-256 are designed for security, while non-cryptographic hash functions focus on speed. For hash tables and lookup operations, non-cryptographic hash functions are generally preferred because they provide better performance.