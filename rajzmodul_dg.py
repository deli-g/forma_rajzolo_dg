import turtle

def draw_circle_dg(x, y, size, color):
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.goto(x, y - size)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.circle(size)
    t.end_fill()
    t.penup()

def draw_square_dg(x, y, size, color):
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.goto(x - size, y - size)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size * 2)
        t.left(90)
    t.end_fill()
    t.penup()

def draw_triangle_dg(x, y, size, color):
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.goto(x, y - size)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.goto(x - size, y + size)
    t.goto(x + size, y + size)
    t.goto(x, y - size)
    t.end_fill()
    t.penup()
