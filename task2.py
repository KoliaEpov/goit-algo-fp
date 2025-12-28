import turtle
import math


def init_playgroung(level: int = 0):
    line_length = 120

    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("black")

    t.penup()
    t.goto(0, -250)
    t.setheading(90)
    t.pendown()

    draw_pif_curve(t, level, line_length)

    window.mainloop()


def draw_pif_curve(t: turtle.Turtle, level: int, line_length: float):
    if level == 0:
        t.forward(line_length)
        return

    t.forward(line_length)

    pos = t.pos()
    heading = t.heading()

    t.left(45)
    draw_pif_curve(t, level - 1, line_length / math.sqrt(2))

    t.penup()
    t.setpos(pos)
    t.setheading(heading)
    t.pendown()

    t.right(45)
    draw_pif_curve(t, level - 1, line_length / math.sqrt(2))

    t.penup()
    t.setpos(pos)
    t.setheading(heading)
    t.pendown()


def main():
    input_level = int(input("Enter level = "))
    init_playgroung(input_level)


if __name__ == "__main__":
    main()
