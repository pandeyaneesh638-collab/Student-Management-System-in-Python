import turtle
import math
import colorsys
import random

# ---------------- SCREEN SETUP ----------------
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Ultra Advanced 3D Neon Heart ❤️")
screen.setup(width=900, height=900)
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.width(2)

# ---------------- HEART FORMULA ----------------
def heart(t):
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t)
         - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t)
         - math.cos(4 * t))
    return x, y

# ---------------- PARTICLE SYSTEM ----------------
particles = []

def create_particles(x, y):
    for _ in range(5):
        particles.append({
            "x": x,
            "y": y,
            "dx": random.uniform(-2, 2),
            "dy": random.uniform(-2, 2),
            "life": random.randint(10, 30)
        })

def update_particles():
    pen.penup()
    for p in particles[:]:
        pen.goto(p["x"], p["y"])
        pen.dot(3, "white")
        p["x"] += p["dx"]
        p["y"] += p["dy"]
        p["life"] -= 1
        if p["life"] <= 0:
            particles.remove(p)

# ---------------- MAIN ANIMATION ----------------
angle = 0
hue = 0

while True:
    pen.clear()

    # Heartbeat Pulse Effect
    beat = 1 + 0.1 * math.sin(angle * 3)

    # 3D Rotation Effect
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    for i in range(0, 628):
        t = i * 0.01
        x, y = heart(t)

        # Scaling with heartbeat
        x *= 15 * beat
        y *= 15 * beat

        # 3D rotation transform
        x_rot = x * cos_a - y * sin_a
        y_rot = x * sin_a + y * cos_a

        # Color changing neon effect
        color = colorsys.hsv_to_rgb((hue + i/628) % 1, 1, 1)
        pen.color(color)

        pen.penup()
        pen.goto(x_rot, y_rot)
        pen.pendown()

        # Random sparkle
        if random.random() < 0.02:
            create_particles(x_rot, y_rot)

    update_particles()

    angle += 0.02
    hue += 0.01

    screen.update()