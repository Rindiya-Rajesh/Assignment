import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict

# Tile sizes (largest to smallest) and their colors
TILE_SIZES = [4, 3, 2, 1]
TILE_COLORS = {
    4: 'green',
    3: 'yellow',
    2: 'blue',
    1: 'red'
}

def create_room(m, n):
    return np.zeros((m, n), dtype=int)

def can_place(room, x, y, size):
    m, n = room.shape
    if x + size > m or y + size > n:
        return False
    return np.all(room[x:x+size, y:y+size] == 0)

def place_tile(room, x, y, size):
    room[x:x+size, y:y+size] = size

def get_spiral_order(m, n):
    # Spiral order starting from center
    cx, cy = m // 2, n // 2
    if m % 2 == 0: cx -= 1
    if n % 2 == 0: cy -= 1

    visited = set()
    order = []

    dx = [0, 1, 0, -1]  # Right, Down, Left, Up
    dy = [1, 0, -1, 0]
    x, y = cx, cy
    steps = 1

    while len(order) < m * n:
        for direction in range(4):
            for _ in range(steps):
                if 0 <= x < m and 0 <= y < n and (x, y) not in visited:
                    order.append((x, y))
                    visited.add((x, y))
                x += dx[direction]
                y += dy[direction]
            if direction % 2 == 1:
                steps += 1
    return order

def tile_room(m, n):
    room = create_room(m, n)
    tile_counts = defaultdict(int)
    spiral = get_spiral_order(m, n)

    for x, y in spiral:
        if room[x, y] != 0:
            continue  # Already covered by a tile
        for size in TILE_SIZES:
            if can_place(room, x, y, size):
                place_tile(room, x, y, size)
                tile_counts[size] += 1
                break

    return room, tile_counts

def visualize_room(room):
    m, n = room.shape
    fig, ax = plt.subplots()
    for i in range(m):
        for j in range(n):
            size = room[i, j]
            if size != 0:
                color = TILE_COLORS[size]
                rect = plt.Rectangle((j, m - i - 1), 1, 1, facecolor=color, edgecolor='black')
                ax.add_patch(rect)

    ax.set_xlim(0, n)
    ax.set_ylim(0, m)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect('equal')
    plt.title("Spiral Room Tiling")
    plt.show()

def main():
    m = int(input("Enter room height (rows): "))
    n = int(input("Enter room width (columns): "))

    room, tile_counts = tile_room(m, n)

    print("\nTile usage summary:")
    for size in sorted(TILE_SIZES, reverse=True):
        print(f"Tile {size}x{size}: {tile_counts[size]}")

    visualize_room(room)

if __name__ == "__main__":
    main()
