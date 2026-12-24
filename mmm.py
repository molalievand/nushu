# import turtle
# import math
# import random

# screen = turtle.Screen()
# screen.bgcolor("black")

# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
# t.pensize(1)

# colors = ["red", "blue", "lime", "yellow", "cyan", "magenta", "orange", "pink"]

# for i in range(120):
#     t.penup()
#     t.goto(0, 40)
#     angle = i * (math.pi * 2) / 120
#     x = 16 * (math.sin(angle) ** 3) * 15
#     y = (13 * math.cos(angle) - 5 * math.cos(2 * angle)
#          - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * 15
#     c = random.choice(colors)
#     t.color(c)
#     t.pendown()
#     t.goto(x, y)
#     for _ in range(8):
#         t.forward(6)
#         t.backward(6)
#         t.right(45)

# turtle.done()


# import turtle
# import math
# import random

# screen = turtle.Screen()
# screen.bgcolor("black")

# t = turtle.Turtle()
# t.speed(0)
# t.pensize(2)

# colors = ["red", "blue", "pink", "cyan",
#           "yellow", "purple", "orange"]


# import turtle

# t = turtle.Turtle()
# t.speed(0)
# turtle.bgcolor("black")

# colors = ["red", "yellow", "cyan", "pink", "purple"]

# def gul():
#     for i in range(36):
#         t.color(colors[i % 5])
#         t.circle(100)
#         t.right(10)

# gul()
# turtle.done()

# import turtle

# t = turtle.Turtle()
# t.speed(0)
# turtle.bgcolor("black")

# colors = ["red", "orange", "yellow",
#           "green", "blue", "purple"]

# def spiral():
#     for i in range(200):
#         t.color(colors[i % 6])
#         t.forward(i * 1.5)
#         t.right(91)

# spiral()
# turtle.done()

# # import turtle
# # import random

# t = turtle.Turtle()
# screen = turtle.Screen()
# screen.bgcolor("black")
# t.speed(0)
# t.left(90)
# t.penup()
# t.goto(0, -250)
# t.pendown()

# def darak(uzunduk, denge):
#     if denge == 0:
#         return

#     t.pensize(denge)
#     t.color(random.choice(
#         ["green", "lime", "yellow", "orange"]
#     ))

#     t.forward(uzunduk)

#     t.right(30)
#     darak(uzunduk * 0.7, denge - 1)

#     t.left(60)
#     darak(uzunduk * 0.7, denge - 1)

#     t.right(30)
#     t.backward(uzunduk)

# darak(100, 9)
# turtle.done()


# import turtle

# t = turtle.Turtle()
# screen = turtle.Screen()
# screen.bgcolor("black")
# t.speed(0)

# def triangle(points, color):
#     t.fillcolor(color)
#     t.penup()
#     t.goto(points[0])
#     t.pendown()

#     t.begin_fill()
#     for point in points[1:]:
#         t.goto(point)
#     t.goto(points[0])
#     t.end_fill()

# def sierpinski(points, level):
#     colors = ["red", "cyan", "yellow", "pink"]

#     if level == 0:
#         triangle(points, colors[level])
#     else:
#         mid = [
#             ((points[0][0] + points[1][0]) / 2,
#              (points[0][1] + points[1][1]) / 2),

#             ((points[1][0] + points[2][0]) / 2,
#              (points[1][1] + points[2][1]) / 2),

#             ((points[2][0] + points[0][0]) / 2,
#              (points[2][1] + points[0][1]) / 2)
#         ]

#         sierpinski(
#             [points[0], mid[0], mid[2]], level - 1
#         )
#         sierpinski(
#             [points[1], mid[1], mid[0]], level - 1
#         )
#         sierpinski(
#             [points[2], mid[2], mid[1]], level - 1
#         )

# points = [(-250, -200), (250, -200), (0, 230)]

# sierpinski(points, 5)
# turtle.done()


# import turtle

# screen = turtle.Screen()
# screen.bgcolor("black")
# screen.colormode(255)

# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()

# def mandelbrot(cx, cy, limit):
#     x = 0
#     y = 0

#     for i in range(limit):
#         x2 = x*x - y*y + cx
#         y = 2*x*y + cy
#         x = x2

#         if x*x + y*y > 4:
#             return i

#     return limit

# def draw():
#     for px in range(-200, 200, 3):
#         for py in range(-150, 150, 3):
#             cx = px / 100
#             cy = py / 100

#             n = mandelbrot(cx, cy, 40)

#             color = (
#                 (n * 9) % 255,
#                 (n * 5) % 255,
#                 (n * 13) % 255
#             )

#             t.penup()
#             t.goto(px, py)
#             t.dot(3, color)

# draw()
# turtle.done()