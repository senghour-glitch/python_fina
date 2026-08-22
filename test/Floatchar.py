turtle import
import colorsys
import math

bgcolor("black")
speed(0)
hideturtle()
pemnsize(2)
redius = 150

for i in range(80):
    angle = (i / 80) * 2 * math.pi
    x = redius * math.cos(angle)
    y = redius * math.sin(angle)
    h = i / 80
    rgb = colorsys.hls_to_rgb(h, 1.0, 1.0)
    pencolor(rgb)
    penup()
    goto(x, y)
    pendown()
    circle(30)

done()    