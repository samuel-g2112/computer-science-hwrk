import turtle

t = turtle.Turtle()
turtle.bgcolor("#35654d")
t.speed(50)
t.hideturtle()

radius = 200
angle = 360 / 37

colors = ["green", "red", "black"]

def draw_section(n):
    if n == 37:
        return

    if n == 0:
        color = colors[0]
    elif n % 2 == 1:
        color = colors[1]
    else:
        color = colors[2]

    t.fillcolor(color)

    t.penup()
    t.goto(0, 0)
    t.setheading(n * angle)
    t.pendown()

    t.begin_fill()
    t.forward(radius)
    t.left(90)
    t.circle(radius, angle)
    t.goto(0, 0)
    t.end_fill()
    t.penup()
    t.goto(0, 0)
    t.setheading(n * angle + angle / 2)
    t.forward(radius * 0.8)
    t.color("white")
    t.write(n, align="center", font=("Arial", 10, "bold"))
    t.color("black")

    draw_section(n + 1)



draw_section(0)

turtle.done()
