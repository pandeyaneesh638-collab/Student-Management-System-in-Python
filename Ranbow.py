import tkinter as tk
import math
import time

# ===============================
# WINDOW SETUP
# ===============================
WIDTH = 900
HEIGHT = 700

root = tk.Tk()
root.title("Ultra Advanced 3D Rainbow Animation")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

# ===============================
# 3D SETTINGS
# ===============================
points = []
angle_x = 0
angle_y = 0
angle_z = 0
depth = 400

# ===============================
# RAINBOW COLOR FUNCTION
# ===============================
def rainbow_color(i):
    r = int(127 * math.sin(0.02 * i) + 128)
    g = int(127 * math.sin(0.02 * i + 2) + 128)
    b = int(127 * math.sin(0.02 * i + 4) + 128)
    return f'#{r:02x}{g:02x}{b:02x}'

# ===============================
# CREATE 3D SPIRAL POINTS
# ===============================
for i in range(1500):
    angle = i * 0.15
    radius = 150 + 50 * math.sin(i * 0.05)
    x = radius * math.cos(angle)
    y = radius * math.sin(angle)
    z = i - 750
    points.append([x, y, z])

# ===============================
# 3D ROTATION FUNCTIONS
# ===============================
def rotate_x(x, y, z, angle):
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    y2 = y * cos_a - z * sin_a
    z2 = y * sin_a + z * cos_a
    return x, y2, z2

def rotate_y(x, y, z, angle):
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    z2 = z * cos_a - x * sin_a
    x2 = z * sin_a + x * cos_a
    return x2, y, z2

def rotate_z(x, y, z, angle):
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    x2 = x * cos_a - y * sin_a
    y2 = x * sin_a + y * cos_a
    return x2, y2, z

# ===============================
# PERSPECTIVE PROJECTION
# ===============================
def project(x, y, z):
    factor = depth / (depth + z)
    x = x * factor + WIDTH // 2
    y = y * factor + HEIGHT // 2
    return x, y

# ===============================
# ANIMATION LOOP
# ===============================
def animate():
    global angle_x, angle_y, angle_z

    canvas.delete("all")

    for i, point in enumerate(points):
        x, y, z = point

        # Rotate in 3D
        x, y, z = rotate_x(x, y, z, angle_x)
        x, y, z = rotate_y(x, y, z, angle_y)
        x, y, z = rotate_z(x, y, z, angle_z)

        # Wave motion
        z += 50 * math.sin(time.time() + i * 0.02)

        # Project to 2D
        px, py = project(x, y, z)

        # Draw
        size = max(1, int(4 * (depth / (depth + z))))
        color = rainbow_color(i)

        canvas.create_oval(
            px - size,
            py - size,
            px + size,
            py + size,
            fill=color,
            outline=""
        )

    # Rotate continuously
    angle_x += 0.01
    angle_y += 0.02
    angle_z += 0.015

    root.after(16, animate)

# ===============================
# START ANIMATION
# ===============================
animate()
root.mainloop()