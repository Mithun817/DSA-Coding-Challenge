import random

def fisher_yates_shuffle(arr):
    n = len(arr)

    for i in range(n - 1, 0, -1):
        j = random.randint(0, i)

        arr[i], arr[j] = arr[j], arr[i]

    return arr


def main():
    arr = [1, 2, 3, 4, 5]

    print("Original Array:")
    print(arr)

    fisher_yates_shuffle(arr)

    print("\nShuffled Array:")
    print(arr)


if __name__ == "__main__":
    main()