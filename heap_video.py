import os
import math
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import subprocess

# ============================
# FFmpeg local path
# ============================
FFMPEG_PATH = "ffmpeg.exe"   # ffmpeg must be placed in C:\visual\

# ============================
# Frame directory
# ============================
FRAMES_DIR = "frames"
if not os.path.exists(FRAMES_DIR):
    os.makedirs(FRAMES_DIR)


# ============================
# Draw Array
# ============================
def draw_array(ax, arr, highlight=None):
    ax.set_xlim(0, len(arr))
    ax.set_ylim(0, 1)
    ax.axis("off")

    for i, v in enumerate(arr):
        color = "yellow" if i == highlight else "white"
        rect = patches.Rectangle((i, 0.3), 0.9, 0.4,
                                 linewidth=1, edgecolor="black",
                                 facecolor=color)
        ax.add_patch(rect)
        ax.text(i + 0.45, 0.5, str(v), ha="center", va="center", fontsize=14)
        ax.text(i + 0.45, 0.25, str(i), ha="center", va="center", fontsize=10)


# ============================
# Draw Tree
# ============================
def draw_tree(ax, arr, highlight=None):
    ax.set_xlim(-3, 16)
    ax.set_ylim(0, 10)
    ax.axis("off")

    n = len(arr)

    for i in range(n):
        level = int(math.log2(i + 1))
        x = (i - (2**level - 1)) * 2
        y = 8 - level * 2

        color = "orange" if i == highlight else "white"
        circ = plt.Circle((x, y), 0.5, fill=True, ec="black", color=color)
        ax.add_patch(circ)
        ax.text(x, y, str(arr[i]), fontsize=14, ha="center", va="center")

        if i > 0:
            parent = (i - 1) // 2
            parent_level = int(math.log2(parent + 1))
            px = (parent - (2**parent_level - 1)) * 2
            py = 8 - parent_level * 2
            ax.plot([px, x], [py - 0.5, y + 0.5], color="black")


# ============================
# Save Frame
# ============================
def save_frame(arr, step_no, step_text, highlight=None):
    fig, ax = plt.subplots(2, 1, figsize=(12, 8))
    draw_array(ax[0], arr, highlight)
    draw_tree(ax[1], arr, highlight)
    fig.suptitle(f"Step {step_no}: {step_text}", fontsize=18)
    plt.tight_layout()
    plt.savefig(f"{FRAMES_DIR}/frame_{step_no:03}.png")
    plt.close()


# ============================
# Max-Heapify
# ============================
def max_heapify(arr, n, i, steps):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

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


# ============================
# Create Video using FFmpeg
# ============================
def make_video():
    output = "heap_visualization.mp4"

    command = [
        FFMPEG_PATH, "-y",
        "-framerate", "1.5",
        "-i", f"{FRAMES_DIR}/frame_%03d.png",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        output
    ]

    print("\nCreating video (using local ffmpeg.exe)...\n")

    try:
        subprocess.run(command, check=True)
        print(f"\n🎉 SUCCESS! Video generated → {output}\n")
    except Exception as e:
        print("\n❌ FFmpeg failed! Error:")
        print(e)
        print("\nMake sure ffmpeg.exe is placed in the SAME folder as heap_video.py.\n")


# ============================
# Main
# ============================
if __name__ == "__main__":
    arr = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]
    working = arr.copy()

    steps = build_max_heap(working)

    step_no = 1
    for text, idx in steps:
        save_frame(working, step_no, text, idx)
        step_no += 1

    make_video()
