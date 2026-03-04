# ===============================================
# Ultra Stylish Animated Analog Wall Clock
# Advanced GUI Project using Tkinter
# ===============================================

import tkinter as tk
import math
from datetime import datetime

# -------------------------------
# Window Setup
# -------------------------------
root = tk.Tk()
root.title("Stylish Analog Wall Clock")
root.geometry("700x700")
root.configure(bg="#1e1e1e")

canvas = tk.Canvas(root, width=600, height=600, bg="#1e1e1e", highlightthickness=0)
canvas.pack()

center_x = 300
center_y = 300
radius = 250

# -------------------------------
# Draw Outer Frame (Golden Border)
# -------------------------------
canvas.create_oval(center_x-radius-10, center_y-radius-10,
                   center_x+radius+10, center_y+radius+10,
                   width=15, outline="#D4AF37")

canvas.create_oval(center_x-radius, center_y-radius,
                   center_x+radius, center_y+radius,
                   width=4, outline="white")

# -------------------------------
# Draw Minute Tick Marks
# -------------------------------
for i in range(60):
    angle = math.radians(i * 6 - 90)

    x1 = center_x + (radius - 15) * math.cos(angle)
    y1 = center_y + (radius - 15) * math.sin(angle)

    if i % 5 == 0:
        x2 = center_x + (radius - 40) * math.cos(angle)
        y2 = center_y + (radius - 40) * math.sin(angle)
        width = 4
    else:
        x2 = center_x + (radius - 25) * math.cos(angle)
        y2 = center_y + (radius - 25) * math.sin(angle)
        width = 2

    canvas.create_line(x1, y1, x2, y2, fill="white", width=width)

# -------------------------------
# Draw Hour Numbers Stylish
# -------------------------------
for i in range(1, 13):
    angle = math.radians(i * 30 - 90)
    x = center_x + (radius - 70) * math.cos(angle)
    y = center_y + (radius - 70) * math.sin(angle)

    canvas.create_text(x, y,
                       text=str(i),
                       font=("Times New Roman", 26, "bold"),
                       fill="#00FFFF")

# -------------------------------
# Update Clock Function
# -------------------------------
def update_clock():
    canvas.delete("hands")

    now = datetime.now()

    hour = now.hour % 12
    minute = now.minute
    second = now.second
    microsecond = now.microsecond

    # Smooth Second Movement
    smooth_second = second + microsecond / 1000000

    # Angle Calculations
    second_angle = math.radians(smooth_second * 6 - 90)
    minute_angle = math.radians((minute + second/60) * 6 - 90)
    hour_angle = math.radians((hour + minute/60) * 30 - 90)

    # Second Hand
    second_x = center_x + (radius - 50) * math.cos(second_angle)
    second_y = center_y + (radius - 50) * math.sin(second_angle)

    # Minute Hand
    minute_x = center_x + (radius - 80) * math.cos(minute_angle)
    minute_y = center_y + (radius - 80) * math.sin(minute_angle)

    # Hour Hand
    hour_x = center_x + (radius - 130) * math.cos(hour_angle)
    hour_y = center_y + (radius - 130) * math.sin(hour_angle)

    # Draw Hour Hand
    canvas.create_line(center_x, center_y, hour_x, hour_y,
                       width=10, fill="#FFD700",
                       capstyle=tk.ROUND, tags="hands")

    # Draw Minute Hand
    canvas.create_line(center_x, center_y, minute_x, minute_y,
                       width=6, fill="#00BFFF",
                       capstyle=tk.ROUND, tags="hands")

    # Draw Second Hand
    canvas.create_line(center_x, center_y, second_x, second_y,
                       width=3, fill="red",
                       capstyle=tk.ROUND, tags="hands")

    # Center Glowing Circle
    canvas.create_oval(center_x-12, center_y-12,
                       center_x+12, center_y+12,
                       fill="#FFD700", outline="white",
                       tags="hands")

    # Update every 100 milliseconds (Smooth Animation)
    root.after(100, update_clock)

update_clock()

root.mainloop()