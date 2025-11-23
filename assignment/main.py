import turtle as t
import random

race_is_on = False
screen = t.Screen()
screen.setup(width=500, height=400)
# print((screen.window_width() / 2) - 10.5)
# exit()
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


if bet:
    race_is_on = True

starting_places(racing_turtles)
finish_line = t.Turtle()
finish_line.pu()
finish_line.setpos(250, 200)
finish_line.pd()
finish_line.setpos(250, -200)
finish_line.pu()
winner = ''
while race_is_on:
    for turtle in racing_turtles:
        turtle.forward(random.randint(0,10))
        # print(f"Turtle color:{turtle.pencolor()} is at xcor: {turtle.xcor()} is xcor bigger: {turtle.xcor() >= (screen.window_width() / 2) - 10.5}")
        if turtle.xcor() >= (screen.window_width() / 2) - 10.5:
            race_is_on = False
            # print(turtle.xcor())
            winner = turtle.pencolor()

if winner == bet:
    print(f"You were right the turtle was {winner}!")
else:
    print(f"You were wrong the winning turtle was {winner}")


screen.listen()
screen.exitonclick()