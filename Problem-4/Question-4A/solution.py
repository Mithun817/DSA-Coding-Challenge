class HashTable:

    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key):

        index = self.hash_function(key)

        if key not in self.table[index]:
            self.table[index].append(key)

    def search(self, key):

        index = self.hash_function(key)

        if key in self.table[index]:
            return True

        return False

    def delete(self, key):

        index = self.hash_function(key)

        if key in self.table[index]:
            self.table[index].remove(key)
            print(key, "deleted")
        else:
            print(key, "not found")

    def display(self):

        print("Hash Table:")

        for i in range(self.size):
            print(i, "->", self.table[i])


def main():

    ht = HashTable(7)

    ht.insert(10)
    ht.insert(20)
    ht.insert(15)
    ht.insert(7)
    ht.insert(17)
    ht.insert(27)

    ht.display()

    print("\nSearch 20:", ht.search(20))
    print("Search 30:", ht.search(30))

    ht.delete(20)

    print()

    ht.display()


if __name__ == "__main__":
    main()