import os
import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import subprocess

# ----------------------
# BUILD FRAMES DIRECTORY
# ----------------------
FRAMES_DIR = "frames"
if not os.path.exists(FRAMES_DIR):
    os.makedirs(FRAMES_DIR)


# ----------------------
# DRAW ARRAY AS BOXES
# ----------------------
def draw_array(ax, arr, highlight=None):
    ax.set_xlim(0, len(arr))
    ax.set_ylim(0, 1)
    ax.axis("off")

    for i, val in enumerate(arr):
        color = "lightgreen" if i == highlight else "white"
        rect = patches.Rectangle((i, 0.3), 0.9, 0.4,
                                 fill=True, edgecolor="black", facecolor=color)
        ax.add_patch(rect)
        ax.text(i + 0.45, 0.5, str(val), ha="center", va="center", fontsize=14)
        ax.text(i + 0.45, 0.25, str(i), ha="center", va="center", fontsize=10)


# ----------------------
# DRAW HEAP TREE
# ----------------------
def draw_tree(ax, arr, highlight=None):
    ax.set_xlim(-1, len(arr))
    ax.set_ylim(0, 10)
    ax.axis("off")

    n = len(arr)
    for i in range(n):
        level = int(math.log2(i + 1))
        x = (i - 2**level + 1) * 2
        y = 8 - level * 2

        color = "orange" if i == highlight else "white"
        circ = plt.Circle((x, y), 0.5, fill=True, color=color, ec="black")
        ax.add_patch(circ)
        ax.text(x, y, str(arr[i]), fontsize=14, ha="center", va="center")

        parent = (i - 1) // 2
        if i > 0:
            parent_level = int(math.log2(parent + 1))
            px = (parent - 2**parent_level + 1) * 2
            py = 8 - parent_level * 2
            ax.plot([px, x], [py - 0.5, y + 0.5], color="black")


# ----------------------
# SAVE FRAME
# ----------------------
def save_frame(arr, step_num, step_text, highlight_idx=None):
    fig, ax = plt.subplots(2, 1, figsize=(12, 8))

    draw_array(ax[0], arr, highlight_idx)
    draw_tree(ax[1], arr, highlight_idx)

    fig.suptitle(f"Step {step_num}: {step_text}", fontsize=16)
    plt.tight_layout()
    plt.savefig(f"{FRAMES_DIR}/frame_{step_num:03}.png")
    plt.close()


# ----------------------
# HEAPIFY METHODS (LOGGING STEPS)
# ----------------------
def max_heapify(arr, n, i, steps):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < n and arr[l] > arr[largest]:
        largest = l
    if r < n and arr[r] > arr[largest]:
        largest = r

    if largest != i:
        steps.append((f"Swap {arr[i]} ↔ {arr[largest]}", largest))
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest, steps)


def build_max_heap(arr):
    steps = []
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        steps.append((f"Heapify index {i}", i))
        max_heapify(arr, n, i, steps)
    return steps


# ----------------------
# CREATE VIDEO FROM FRAMES
# ----------------------
def create_video():
    output = "heap_visualization.mp4"
    command = [
        "ffmpeg", "-y",
        "-framerate", "1.5",
        "-i", f"{FRAMES_DIR}/frame_%03d.png",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        output
    ]
    subprocess.run(command)
    print("\n🎉 VIDEO GENERATED → heap_visualization.mp4\n")


# ----------------------
# MAIN
# ----------------------
if __name__ == "__main__":
    arr = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]
    steps = build_max_heap(arr.copy())

    step_num = 1
    temp = arr.copy()

    for txt, idx in steps:
        save_frame(temp, step_num, txt, idx)
        step_num += 1

    create_video()
