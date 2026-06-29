from __future__ import annotations
from typing import Dict


class Node:
    def __init__(self, data):
        self.data = data
        self.npx = 0


class XORLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.memory: Dict[int, Node] = {}

    def add(self, data):

        new_node = Node(data)
        new_id = id(new_node)

        self.memory[new_id] = new_node

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        # self.tail is guaranteed to be not None here because we returned earlier
        # but guard anyway to satisfy static analyzers
        if self.tail is None:
            return

        tail = self.tail

        tail.npx = tail.npx ^ new_id
        new_node.npx = id(tail)

        self.tail = new_node

    def display(self):

        prev = 0
        current = self.head

        print("Forward Traversal:")

        while current is not None:

            print(current.data, end=" ")

            next_id = prev ^ current.npx

            prev = id(current)
            current = self.memory.get(next_id)

        print()


def main():

    xor_list = XORLinkedList()

    xor_list.add(10)
    xor_list.add(20)
    xor_list.add(30)
    xor_list.add(40)
    xor_list.add(50)

    xor_list.display()


if __name__ == "__main__":
    main()