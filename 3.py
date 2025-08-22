import matplotlib.pyplot as plt
import random

def get_float(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val <= 0:
                print("Please enter a positive number.")
                continue
            return val
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    print("Enter container dimensions:")
    W = get_float("Width (W): ")
    H = get_float("Height (H): ")

    n = int(input("Enter number of bins: "))
    bins = []

    print("Enter bin data in format: ID width height")
    print("Example: A 30 20")

    for _ in range(n):
        while True:
            line = input(f"Bin {_+1}: ").strip().split()
            if len(line) != 3:
                print("Invalid input. Please enter exactly 3 values.")
                continue
            bin_id, w_str, h_str = line
            try:
                w = float(w_str)
                h = float(h_str)
                if w <= 0 or h <= 0:
                    print("Width and height must be positive numbers.")
                    continue
                bins.append((bin_id, w, h))
                break
            except ValueError:
                print("Width and height must be numbers.")

    # === Placement logic ===

    placed_bins = {}      # ID -> (x, y, w, h)
    unplaced_bins = []

    current_x = 0
    current_y = 0
    row_height = 0

    for bin_id, bin_w, bin_h in bins:
        if bin_w > W or bin_h > H:
            unplaced_bins.append(bin_id)
            continue

        if current_x + bin_w <= W:
            placed_bins[bin_id] = (current_x, current_y, bin_w, bin_h)
            current_x += bin_w
            row_height = max(row_height, bin_h)
        else:
            current_y += row_height
            if current_y + bin_h > H:
                unplaced_bins.append(bin_id)
                continue
            current_x = 0
            row_height = bin_h
            placed_bins[bin_id] = (current_x, current_y, bin_w, bin_h)
            current_x += bin_w

    # === Visualization ===

    fig, ax = plt.subplots()
    ax.plot([0, W, W, 0, 0], [0, 0, H, H, 0], 'k-', linewidth=2)

    for bin_id, (x, y, w, h) in placed_bins.items():
        color = [random.random() for _ in range(3)]
        rect = plt.Rectangle((x, y), w, h, color=color, alpha=0.6)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h / 2, bin_id, fontsize=10, ha='center', va='center', weight='bold')

    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.set_aspect('equal')
    plt.title("Bin Packing Visualization")
    plt.grid(True)
    plt.show()

    print("\nPlaced Bin IDs:", list(placed_bins.keys()))
    print("Unplaced Bin IDs:", unplaced_bins)

if __name__ == "__main__":
    main()
