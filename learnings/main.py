import turtle as t
import random

tim = t.Turtle()
# tim.shape("turtle")
tim.color("aquamarine1")


# Exercise 1 square
# tim.forward(100)
# tim.right(90)
# tim.forward(100)
# tim.right(90)
# tim.forward(100)
# tim.right(90)
# tim.forward(100)

# Exercise 2 dash line - - - -
# tim.forward(10)
# tim.penup()
# tim.forward(10)
# tim.pendown()
# tim.forward(10)
# tim.penup()
# tim.forward(10)

#
# for _ in range(50):
#     tim.forward(10)
#     tim.penup()
#     tim.forward(10)
#     tim.pendown()

# Exercise 3: draw triangle up to decagon
# colors = ['red', 'green', 'blue', 'orange', 'pink', 'purple', 'yellow', 'grey']
# for num_of_sides in range(3,11):
#     angle = 360 / num_of_sides
#     tim.color(random.choice(colors))
#     for _ in range(0, num_of_sides):
#         tim.forward(50)
#         tim.right(angle)


# Exercise 4: random walk
# angles = [0, 90, 180, 270]
# colors = ['light gray', 'aquamarine', 'dark red', 'khaki', 'dark slate blue', 'light steel blue', 'alice blue', 'olive drab']
# pensize = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# speed = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
#
# for _ in range(200):
#     tim.color(random.choice(colors))
#     tim.pensize(random.choice(pensize))
#     tim.speed(random.choice(speed))
#     tim.forward(50)
#     tim.setheading(random.choice(angles))

#Exercise 5: tuples
# t.colormode(255)
#
# def random_color():
#     r = random.randint(0,255)
#     g = random.randint(0,255)
#     b = random.randint(0,255)
#     return r, g, b
#
# tim.color(random_color())

# Exercise 6: spirograph
# t.colormode(255)
# tim.speed("fastest")
#
# def random_color():
#     r = random.randint(0,255)
#     g = random.randint(0,255)
#     b = random.randint(0,255)
#     return r, g, b
#
# for angle in range(0,365,5):
#     tim.setheading(angle)
#     tim.color(random_color())
#     tim.circle(100)

screen = t.Screen()
screen.exitonclick()