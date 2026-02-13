import turtle

# create the turtle
t = turtle.Turtle()

# draw a square
for _ in range(4):
    t.forward(100)   # move forward 100 units
    t.right(90)      # turn right 90 degrees

turtle.done()
