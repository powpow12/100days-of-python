###This code will not work in repl.it as there is no access to the colorgram package here.###
##We talk about this in the video tutorials##
# import colorgram
#
# rgb_colors = []
# colors = colorgram.extract('image.jpg', 30)
# for color in colors:
#     rgb_colors.append((color.rgb.r, color.rgb.g, color.rgb.b))
#
# print(rgb_colors)

color_list = [(202, 164, 110), (240, 245, 241), (236, 239, 243), (149, 75, 50), (222, 201, 136), (53, 93, 123), (170, 154, 41), (138, 31, 20), (134, 163, 184), (197, 92, 73), (47, 121, 86), (73, 43, 35), (145, 178, 149), (14, 98, 70), (232, 176, 165), (160, 142, 158), (54, 45, 50), (101, 75, 77), (183, 205, 171), (36, 60, 74), (19, 86, 89), (82, 148, 129), (147, 17, 19), (27, 68, 102), (12, 70, 64), (107, 127, 153), (176, 192, 208), (168, 99, 102)]

# todo: print a circle of diameter 20 above color with
# todo: 50 space
# todo: 10x10 grid

# print one circle
import turtle as t
import random

DISTANCE = 50
DIAMETER = 20
STARTING_POS = -250

t.colormode(255)
draw = t.Turtle()
draw.pu()
draw.hideturtle()
draw.setpos(STARTING_POS, STARTING_POS)
# print(draw.pos())
# print(draw.pos()[0])
# exit()
draw.speed("fastest")


def draw_row(spacing, size):
    draw.color(random.choice(color_list))
    draw.dot(size, random.choice(color_list))
    draw.forward(spacing)

for _ in range(0, 10):
    ycord = draw.pos()[1] + DISTANCE
    draw.setpos(STARTING_POS, ycord)
    for _ in range(0, 10):
        draw_row(DISTANCE, DIAMETER)



screen = t.Screen()
screen.exitonclick()