# ==========================================
# Advanced Animated Analog Clock in Python
# Features:
# - Real Time Clock
# - Hour, Minute, Second Hands
# - Smooth Animation
# - Wall Clock Design
# ==========================================

import tkinter as tk
import math
import time
from datetime import datetime

# -------------------------------
# Window Setup
# -------------------------------
root = tk.Tk()
root.title("Analog Wall Clock")
root.geometry("600x600")
root.configure(bg="white")

# Canvas Setup
canvas = tk.Canvas(root, width=500, height=500, bg="white")
canvas.pack(pady=20)

center_x = 250
center_y = 250
radius = 200

# -------------------------------
# Draw Clock Face
# -------------------------------
canvas.create_oval(center_x-radius, center_y-radius,
                   center_x+radius, center_y+radius,
                   width=4)

# Draw Hour Numbers
for i in range(1, 13):
    angle = math.radians(i * 30 - 90)
    x = center_x + (radius - 30) * math.cos(angle)
    y = center_y + (radius - 30) * math.sin(angle)
    canvas.create_text(x, y, text=str(i), font=("Arial", 18, "bold"))

# -------------------------------
# Clock Update Function
# -------------------------------
def update_clock():
    canvas.delete("hands")

    now = datetime.now()

    hour = now.hour % 12
    minute = now.minute
    second = now.second

    # Calculate Angles
    second_angle = math.radians(second * 6 - 90)
    minute_angle = math.radians(minute * 6 - 90)
    hour_angle = math.radians((hour * 30 + minute * 0.5) - 90)

    # Second Hand
    second_x = center_x + (radius - 20) * math.cos(second_angle)
    second_y = center_y + (radius - 20) * math.sin(second_angle)

    # Minute Hand
    minute_x = center_x + (radius - 40) * math.cos(minute_angle)
    minute_y = center_y + (radius - 40) * math.sin(minute_angle)

    # Hour Hand
    hour_x = center_x + (radius - 80) * math.cos(hour_angle)
    hour_y = center_y + (radius - 80) * math.sin(hour_angle)

    # Draw Hands
    canvas.create_line(center_x, center_y, hour_x, hour_y,
                       width=8, fill="black", tags="hands")

    canvas.create_line(center_x, center_y, minute_x, minute_y,
                       width=5, fill="blue", tags="hands")

    canvas.create_line(center_x, center_y, second_x, second_y,
                       width=2, fill="red", tags="hands")

    # Center Circle
    canvas.create_oval(center_x-10, center_y-10,
                       center_x+10, center_y+10,
                       fill="black", tags="hands")

    root.after(1000, update_clock)

# Start Clock
update_clock()

root.mainloop()