from random import choice
from flask import Flask

random_number = choice(range(10))
print(random_number)

app = Flask(__name__)

@app.route("/")
def home():
    return ("<h1>Guess A Number Between 0 and 9</h1>"
            "<img src='https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif'>")


#Creating variable paths and converting the path to a specified data type
@app.route("/<int:guess>")
def guess_number(guess):
    if guess < random_number:
        return ("<h1>Too Low, unlucky son try again !!!</h1>"
                "<img src='https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif'/>")

    elif guess > random_number:
        return ("<h1>Too High, unlucky son try again !!!</h1>"
                "<img src='https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif'/>")

    else:
        return ("<h1>CORRECTO MONDO  !!!</h1>"
                "<img src='https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif'/>")


if __name__ == "__main__":
    #Run the app in debug mode to auto-load
    app.run(debug=True)
