import hashlib


def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()


def simple_hash(text, table_size):
    hash_value = 0

    for ch in text:
        hash_value = (hash_value * 31 + ord(ch)) % table_size

    return hash_value


def main():

    word = "OpenAI"

    print("Input :", word)

    print("\nSHA-256 Hash")
    print(sha256_hash(word))

    print("\nSimple Hash Value")
    print(simple_hash(word, 100))


if __name__ == "__main__":
    main()