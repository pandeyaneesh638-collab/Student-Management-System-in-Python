import turtle
import random

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Digital Love Tree 🌸")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.left(90)
t.up()
t.backward(250)
t.down()
t.color("brown")

# Tree branch function
def tree(branch_length):
    if branch_length < 10:
        # Blossom
        t.color("pink")
        t.begin_fill()
        t.circle(4)
        t.end_fill()
        t.color("brown")
        return
    
    # Draw main branch
    t.forward(branch_length)
    
    # Right branch
    angle = random.randint(15, 30)
    t.right(angle)
    tree(branch_length - random.randint(10, 20))
    
    # Left branch
    t.left(angle * 2)
    tree(branch_length - random.randint(10, 20))
    
    # Come back
    t.right(angle)
    t.backward(branch_length)

# Call tree function
tree(100)

# Message
t.up()
t.goto(0, -280)
t.color("white")
t.write("When you can't give flowers...\nCompile a whole tree 💖",
        align="center",
        font=("Arial", 14, "bold"))

turtle.done()