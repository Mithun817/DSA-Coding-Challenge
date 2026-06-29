class FlatMatrix:

    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = [0] * (rows * cols)

    # Set value at (row, col)
    def set(self, row, col, value):
        if row < 0 or row >= self.rows or col < 0 or col >= self.cols:
            print("Invalid Index")
            return

        index = row * self.cols + col
        self.data[index] = value

    # Get value from (row, col)
    def get(self, row, col):
        if row < 0 or row >= self.rows or col < 0 or col >= self.cols:
            print("Invalid Index")
            return None

        index = row * self.cols + col
        return self.data[index]

    # Display matrix
    def display(self):
        for i in range(self.rows):
            for j in range(self.cols):
                print(self.get(i, j), end=" ")
            print()


def main():

    rows = 3
    cols = 4

    matrix = FlatMatrix(rows, cols)

    value = 1

    for i in range(rows):
        for j in range(cols):
            matrix.set(i, j, value)
            value += 1

    print("Matrix:")
    matrix.display()

    print("\nElement at (2,3):", matrix.get(2, 3))


if __name__ == "__main__":
    main()