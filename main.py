import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
all_states =  data.state.tolist()
guess_states = []

while len(guess_states) < 50:
    answer_state = screen.textinput(title=f"{len(guess_states)}/50 States Correct", prompt="What's another state?")
    user_guess = answer_state.title()

    if user_guess == "Exit":
        # Generate file with missed states
        missed_states = []
        for state in all_states:
            if state not in guess_states:
                missed_states.append(state)
        df = pandas.DataFrame(missed_states)
        df.to_csv('missed_states.csv')
        break
    # Check if user guess is one of the 50 states
    if user_guess in all_states:
        guess_states.append(user_guess)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == user_guess]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(user_guess)

screen.exitonclick()