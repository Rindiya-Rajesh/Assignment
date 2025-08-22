import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, Point
import math

# === Polygon Vertices ===
vertices = [
    (9.05, 7.76),
    (12.5, 3.0),
    (10.0, 0.0),
    (5.0, 0.0),
    (2.5, 3.0)
]

# Close the polygon by adding the first vertex at the end
vertices.append(vertices[0])

# === Represent polygon edges as vectors ===
edges = [np.subtract(vertices[i+1], vertices[i]) for i in range(len(vertices)-1)]

# === Compute polygon area using shoelace formula ===
def shoelace_area(pts):
    x = [p[0] for p in pts]
    y = [p[1] for p in pts]
    return 0.5 * abs(sum(x[i]*y[i+1] - x[i+1]*y[i] for i in range(len(pts)-1)))

shoelace = shoelace_area(vertices)

# Using Shapely
shapely_polygon = Polygon(vertices[:-1])  # Shapely doesn't need repeated point
shapely_area = shapely_polygon.area

# === Compute edge lengths using vector norms ===
edge_lengths = [np.linalg.norm(edge) for edge in edges]

# === Compute interior angles ===
def angle_between_vectors(v1, v2):
    unit_v1 = v1 / np.linalg.norm(v1)
    unit_v2 = v2 / np.linalg.norm(v2)
    dot = np.clip(np.dot(unit_v1, unit_v2), -1.0, 1.0)
    angle = np.arccos(dot)
    return np.degrees(angle)

angles = []
is_convex = True

for i in range(len(vertices) - 1):
    prev = np.subtract(vertices[i - 1], vertices[i])
    next = np.subtract(vertices[(i + 1) % (len(vertices) - 1)], vertices[i])
    angle = angle_between_vectors(prev, next)

    # Check cross product sign for convexity (should all be same sign)
    cross_z = np.cross(prev, next)
    if cross_z < 0:
        angle = 360 - angle
    if angle >= 180:
        is_convex = False

    angles.append(round(angle, 2))

# === Compute centroid ===
centroid_np = np.mean(vertices[:-1], axis=0)
centroid_shapely = shapely_polygon.centroid.coords[0]

# === Display Output ===
print(f"Polygon Area (Shoelace): {shoelace:.2f}")
print(f"Polygon Area (Shapely): {shapely_area:.2f}")
print(f"Edge Lengths: {[round(l, 2) for l in edge_lengths]}")
print(f"Interior Angles (degrees): {angles}")
print(f"Is Convex: {is_convex}")
print(f"Centroid (Calculated): ({centroid_np[0]:.2f}, {centroid_np[1]:.2f})")
print(f"Centroid (Shapely): ({centroid_shapely[0]:.2f}, {centroid_shapely[1]:.2f})")

# === Visualization ===
fig, ax = plt.subplots()
x, y = zip(*vertices)

# Fill polygon
ax.fill(x, y, color='lightblue', alpha=0.5, edgecolor='black')

# Plot vertices
for i, (vx, vy) in enumerate(vertices[:-1]):
    ax.plot(vx, vy, 'ko')
    ax.text(vx + 0.2, vy + 0.2, f'V{i+1}', fontsize=10)

# Plot centroid
ax.plot(centroid_np[0], centroid_np[1], 'ro')  # Calculated centroid
ax.text(centroid_np[0] + 0.2, centroid_np[1], 'Centroid', color='red', fontsize=10)

# Annotate angles
for i, (vx, vy) in enumerate(vertices[:-1]):
    ax.text(vx - 0.5, vy - 0.5, f'{angles[i]:.1f}°', fontsize=9, color='darkgreen')

ax.set_aspect('equal')
plt.title("Polygon Geometry and Angles")
plt.grid(True)
plt.show()
