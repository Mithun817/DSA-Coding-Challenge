from __future__ import annotations

class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None
        self.random: Node | None = None


def copy_random_list(head):

    if head is None:
        return None

    # Step 1: Insert copied nodes after each original node
    current = head

    while current:
        new_node = Node(current.val)
        new_node.next = current.next
        current.next = new_node
        current = new_node.next

    # Step 2: Copy random pointers
    current = head

    while current:
        if current.random:
            current.next.random = current.random.next
        current = current.next.next

    # Step 3: Separate the copied list
    current = head
    copy_head = head.next

    while current:
        copy = current.next
        current.next = copy.next

        if copy.next:
            copy.next = copy.next.next

        current = current.next

    return copy_head


def print_list(head):

    while head:

        random_value = None

        if head.random:
            random_value = head.random.val

        print("Node:", head.val, " Random:", random_value)

        head = head.next


def main():

    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)

    node1.next = node2
    node2.next = node3
    node3.next = node4

    node1.random = node3
    node2.random = node1
    node3.random = node4
    node4.random = node2

    print("Original List")
    print_list(node1)

    copied = copy_random_list(node1)

    print("\nCopied List")
    print_list(copied)


if __name__ == "__main__":
    main()