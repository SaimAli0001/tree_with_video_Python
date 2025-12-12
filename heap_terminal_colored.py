import os
import time
import math

# ============================
# ANSI COLORS
# ============================
RESET = "\033[0m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
CYAN = "\033[96m"
BOLD = "\033[1m"

# ============================
# CLEAR TERMINAL
# ============================
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# ============================
# PRINT ARRAY
# ============================
def print_array(arr, highlight=None, swapA=None, swapB=None):
    print(BOLD + "Array:" + RESET)
    for i, v in enumerate(arr):
        if i == highlight:
            print(f"{YELLOW}[{v}]{RESET}", end=" ")
        elif i == swapA or i == swapB:
            print(f"{GREEN}[{v}]{RESET}", end=" ")
        else:
            print(v, end=" ")
    print("\n")


# ============================
# PRINT TREE WITH ASCII LINES
# ============================
def print_tree(arr, highlight=None, swapA=None, swapB=None):
    print(BOLD + "Tree:" + RESET)
    n = len(arr)

    # Level by level printing with lines
    index = 0
    level = 0
    while index < n:
        level_count = 2 ** level
        end = min(index + level_count, n)

        # Print node row
        spacing = " " * max(0, (8 - level * 2))
        node_row = spacing

        for i in range(index, end):
            val = str(arr[i])
            if i == highlight:
                node_row += f"{YELLOW}{val}{RESET}   "
            elif i == swapA or i == swapB:
                node_row += f"{GREEN}{val}{RESET}   "
            else:
                node_row += f"{val}   "

        print(node_row)

        # Print connecting lines for next row
        if end < n:  
            line_row = spacing
            for i in range(index, end):
                if 2*i+1 < n:      line_row += "/ "
                if 2*i+2 < n:      line_row += "\\ "
                line_row += "  "
            print(line_row)

        index = end
        level += 1

    print("\n")


# ============================
# STEP DISPLAY (WAIT ENTER)
# ============================
def show_step(arr, text, highlight=None, swapA=None, swapB=None):
    clear()
    print(BOLD + CYAN + text + RESET + "\n")
    print_array(arr, highlight, swapA, swapB)
    print_tree(arr, highlight, swapA, swapB)
    input("Press ENTER to continue...")


# ============================
# HEAPIFY WITH COLORS + LINES
# ============================
def max_heapify(arr, n, i):
    show_step(arr, f"Heapifying index {i}", highlight=i)

    largest = i
    left = 2*i + 1
    right = 2*i + 2

    if left < n:
        show_step(arr, f"Compare LEFT child {arr[left]}", highlight=left)
        if arr[left] > arr[largest]:
            largest = left

    if right < n:
        show_step(arr, f"Compare RIGHT child {arr[right]}", highlight=right)
        if arr[right] > arr[largest]:
            largest = right

    if largest != i:
        show_step(arr, f"Swap {arr[i]} ↔ {arr[largest]}", swapA=i, swapB=largest)
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest)


# ============================
# BUILD MAX HEAP
# ============================
def build_max_heap(arr):
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        show_step(arr, f"Start heapify at index {i}", highlight=i)
        max_heapify(arr, n, i)


# ============================
# MAIN
# ============================
if __name__ == "__main__":
    arr = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]
    show_step(arr, "Starting MAX HEAP Build...")
    build_max_heap(arr)
    show_step(arr, "🎉 MAX HEAP Completed!")


