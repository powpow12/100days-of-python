import turtle as t


# Exersice 1 - event listener
# tim = t.Turtle()
# screen = t.Screen()
# def move_forwards():
#     tim.forward(10)
#
# screen.listen()
# screen.onkey(key="space", fun=move_forwards)
# screen.exitonclick()

# Exercise 2 - etch-a-sketch
# tim = t.Turtle()
# screen = t.Screen()
# MOVE_AMOUNT = 10
# def move_forwards():
#     tim.forward(MOVE_AMOUNT)
#
# def move_backwards():
#     tim.forward(-MOVE_AMOUNT)
#
# def move_clockwise():
#     tim.setheading(tim.heading() - MOVE_AMOUNT)
#
# def move_cclockwise():
#     tim.setheading(tim.heading() + MOVE_AMOUNT)
#
# def clear():
#     tim.hideturtle()
#     tim.home()
#     tim.clear()
#     tim.showturtle()
#
#
# screen.listen()
# screen.onkeypress(move_forwards, "w")
# screen.onkeypress(move_backwards, "s")
# screen.onkeypress(move_clockwise, "d")
# screen.onkeypress(move_cclockwise, "a")
# screen.onkeypress(clear, "c")


# Exercise 4
screen = t.Screen()
screen.setup(width=500, height=400)
bet = screen.textinput(title="Place your bets", prompt="Which turtle do you think will win the race? Enter a color: ")
colors = ['red', 'green', 'blue', 'yellow', 'purple', 'orange']

racing_turtles = []

for color in colors:
    turtle = t.Turtle(shape="turtle")
    turtle.pu()
    turtle.color(color)
    racing_turtles.append(turtle)

def starting_places(turtles):
    num_of_turtles = len(turtles)
    spacing = 30
    calc_floor = num_of_turtles/2 * spacing * -1
    y_pos = calc_floor
    for turtle in turtles:
        turtle.goto(-225, y_pos)
        y_pos += spacing

starting_places(racing_turtles)

screen.listen()
screen.exitonclick()
