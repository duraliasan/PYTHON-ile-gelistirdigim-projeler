import math
import turtle


def xt(degisken):
    return 16 * math.sin(degisken) ** 3


def yt(degisken):
    return 13 * math.cos(degisken) - 5 * math.cos(2 * degisken) - 2 * math.cos(3 * degisken) - math.cos(4 * degisken)


t = turtle.Turtle()
t.speed(500)
turtle.bgcolor('black')

for i in range(2550):
    t.goto(xt(i) * 20, yt(i) * 20)
    t.pencolor('red')
    t.goto(0, 0)
