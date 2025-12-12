import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_array(arr):
    print("Array:", arr, "\n")

def print_tree(arr):
    print("Tree:")
    n = len(arr)
    index = 0
    level = 0
    while index < n:
        end = min(index + 2**level, n)
        spacing = " " * max(0, (8 - level * 2))

        print(spacing, end="")
        for i in range(index, end):
            print(arr[i], end="   ")
        print()

        if end < n:
            print(spacing, end="")
            for i in range(index, end):
                if 2*i+1 < n: print("/ ", end="")
                if 2*i+2 < n: print("\\ ", end="")
                print(" ", end="")
            print()

        index = end
        level += 1
    print()

def step(arr, text):
    clear()
    print(text + "\n")
    print_array(arr)
    print_tree(arr)
    input("Press ENTER...")

def max_heapify(arr, n, i):
    step(arr, f"Heapifying index {i}")

    largest = i
    left = 2*i + 1
    right = 2*i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        step(arr, f"Swapping {arr[i]} ↔ {arr[largest]}")
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest)

def build_max_heap(arr):
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        step(arr, f"Start heapify at index {i}")
        max_heapify(arr, n, i)

if __name__ == "__main__":
    arr = [4,1,3,2,16,9,10,14,8,7]
    step(arr, "Starting MAX HEAP...")
    build_max_heap(arr)
    step(arr, "Heap Completed!")
