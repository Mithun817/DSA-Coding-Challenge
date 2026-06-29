class QueueUsingStacks:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def enqueue(self, value):
        self.stack1.append(value)

    def dequeue(self):

        if len(self.stack1) == 0 and len(self.stack2) == 0:
            print("Queue is Empty")
            return None

        if len(self.stack2) == 0:
            while len(self.stack1) > 0:
                self.stack2.append(self.stack1.pop())

        return self.stack2.pop()

    def front(self):

        if len(self.stack1) == 0 and len(self.stack2) == 0:
            return None

        if len(self.stack2) == 0:
            while len(self.stack1) > 0:
                self.stack2.append(self.stack1.pop())

        return self.stack2[-1]

    def display(self):

        temp = self.stack2[::-1] + self.stack1

        print("Queue:", temp)


def main():

    queue = QueueUsingStacks()

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)
    queue.enqueue(40)

    queue.display()

    print("Front:", queue.front())

    print("Dequeued:", queue.dequeue())

    queue.display()

    queue.enqueue(50)

    queue.display()

    print("Dequeued:", queue.dequeue())

    queue.display()


if __name__ == "__main__":
    main()