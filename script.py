"""
M Mitchell - 11/30/2026

Press a key and watch what happens.

R = red circle, B = blue square
H = draw a house, D = dog, C = cat
S = yellow star, M = cow, SPACE = clean the screen

"""

import os
import subprocess
import sys
import turtle

screen = turtle.Screen()
screen.title("My First Game!")
screen.setup(width=800, height=600)
screen.bgcolor("white")

t = turtle.Turtle()
t.pensize(5)
t.speed(6)

label = turtle.Turtle()
label.hideturtle()
#label.color("red")
label.penup()


#------ Sound ------
def play_sound(name):
    "Plays a sound <name>.wav if it exists, otherwise it will beep"
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, "sounds", name + ".wav")
    if not os.path.exists(path):
        screen.getcanvas().bell()
        return
    try:
        if sys.platform == "win32":
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        elif sys.platform == "darwin":
                subprocess.Popen(["afplay", path])
        else:
            subprocess.Popen(["afplay", path])
    except Exception:
        pass


#------ Shapes ------
def move_to(x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()


def red_circle():
    t.color("red")
    move_to(-250,0)
    t.circle(50)

def blue_square():
    t.color("blue")
    move_to(150,-50)
    for _ in range(4):
        t.forward(80)
        t.left(90)

def yellow_star():
    t.color("orange","yellow")
    move_to(-50, 150)
    t.begin_fill()
    for _ in range(5):
        t.forward(100)
        t.right(144)
    t.end_fill()


# ------ House ------
def rectangle(x, y, width, height, color):
    t.color("black", color)
    move_to(x, y)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()


def draw_house():
    rectangle(-100, -200, 200, 150, "khaki")
    #roof
    t.color("black", "firebrick")
    move_to(-120, -50)
    t.begin_fill()
    t.goto(120, -50)
    t.goto(0, 50)
    t.goto(-120, -50)
    t.end_fill()
    rectangle(-20, -200, 40, 80, "saddlebrown") #door
    rectangle(40, -140, 40, 40, "skyblue")  # window -1
    rectangle(-80, -140, 40, 40, "skyblue")  # window -2


# ------ Animals ------
def show_animal(name, emoji, word, color):
    label.clear()
    label.color(color)
    label.goto(0,80)
    label.write(emoji, align="center", font=("Arial", 80, "normal"))
    label.goto(0,-20)
    label.write(word, align="center", font=("Arial", 48, "bold"))
    play_sound(name)


def dog():
    show_animal("dog", "🐶" , "WOOF!", "saddlebrown")

def cat():
    show_animal("cat", "🐱" , "MEOW!", "orange")

def cow():
    show_animal("cow", "🐮" , "MOO!", "black")


# ------ Clean up ------
def clean():
    t.clear()
    label.clear()


# ------ Keys ------
screen.onkey(red_circle, "r")
screen.onkey(blue_square, "b")
screen.onkey(yellow_star, "s")
screen.onkey(draw_house, "h")
screen.onkey(dog, "d")
screen.onkey(cat, "c")
screen.onkey(cow, "m")
screen.onkey(clean, "space")


screen.listen()
screen.mainloop()




