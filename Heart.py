# ================================
#      ULTIMATE HEART PROJECT
#  Advanced 3D Animated System
# ================================

import turtle
import math
import random
import colorsys
import time

# ---------------- SCREEN SETUP ----------------

WIDTH = 900
HEIGHT = 900

screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("black")
screen.title("Ultimate 3D Neon Heart ❤️")
screen.tracer(0)

# ---------------- MAIN PEN ----------------

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.width(2)

# ---------------- TEXT PEN ----------------

text_pen = turtle.Turtle()
text_pen.hideturtle()
text_pen.penup()
text_pen.color("white")

# ---------------- HEART FORMULA ----------------

def heart_function(t):
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t)
         - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t)
         - math.cos(4 * t))
    return x, y

# ---------------- PARTICLE SYSTEM ----------------

particles = []

def create_particle(x, y):
    particle = {
        "x": x,
        "y": y,
        "dx": random.uniform(-2, 2),
        "dy": random.uniform(-2, 2),
        "life": random.randint(20, 40),
        "size": random.randint(2, 4)
    }
    particles.append(particle)

def update_particles():
    pen.penup()
    for p in particles[:]:
        pen.goto(p["x"], p["y"])
        pen.dot(p["size"], "white")
        p["x"] += p["dx"]
        p["y"] += p["dy"]
        p["life"] -= 1
        if p["life"] <= 0:
            particles.remove(p)

# ---------------- GLOW LAYER FUNCTION ----------------

def draw_glow_layer(scale, hue_shift, angle, beat):
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    first = True

    for i in range(0, 628):
        t = i * 0.01
        x, y = heart_function(t)

        # Beat scaling
        x *= scale * beat
        y *= scale * beat

        # Rotation transform
        x_rot = x * cos_a - y * sin_a
        y_rot = x * sin_a + y * cos_a

        # Dynamic color
        color = colorsys.hsv_to_rgb((hue_shift + i/628) % 1, 1, 1)
        pen.color(color)

        if first:
            pen.penup()
            pen.goto(x_rot, y_rot)
            pen.pendown()
            first = False
        else:
            pen.goto(x_rot, y_rot)

        # Random sparkle
        if random.random() < 0.01:
            create_particle(x_rot, y_rot)

    pen.penup()

# ---------------- TEXT ANIMATION ----------------

def draw_center_text(scale_factor):
    text_pen.clear()
    text_pen.goto(0, -20 * scale_factor)
    text_pen.write("ANEESH ❤️ CODING",
                   align="center",
                   font=("Arial", int(24 * scale_factor), "bold"))

# ---------------- MAIN LOOP ----------------

angle = 0
hue = 0

while True:

    pen.clear()

    # Heartbeat pulse
    beat = 1 + 0.1 * math.sin(angle * 4)

    # Multiple glow layers
    for layer in range(6):
        draw_glow_layer(
            scale=12 + layer * 1.5,
            hue_shift=hue + layer * 0.1,
            angle=angle,
            beat=beat
        )

    # Update particles
    update_particles()

    # Animated text scaling
    text_scale = 1 + 0.1 * math.sin(angle * 4)
    draw_center_text(text_scale)

    # Update screen
    screen.update()

    # Increase animation values
    angle += 0.03
    hue += 0.01

    time.sleep(0.01)