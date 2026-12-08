"""
M Mitchell - 11/30/2026

Press a key and watch what happens.

R = red circle, B = blue square
H = draw a house, D = dog, C = cat
S = yellow star, M = cow,
SPACE = clean the screen

Draw Mode:
Drag the turtle with the mouse to draw .
R B G Y O P K = change color (red, blue, green, yellow, orange, purple, black)
E = eraser (paints white)
UP arrow = fatter pencil
DOWN arrow = thinner pencil
SPACE = clean the screen

In both modes: QUIT button (top right) closes the game, ESC goes home.

"""

import os
import subprocess
import sys
import turtle

screen = turtle.Screen()
screen.title("Marcus Jr Game!")
screen.setup(width=800, height=600)
screen.bgcolor("white")

t = turtle.Turtle()
t.pensize(5)
t.speed(6)

label = turtle.Turtle()
label.hideturtle()
#label.color("red")
label.penup()

ui = turtle.Turtle()
ui.hideturtle()
ui.penup()
ui.speed(0)

hud = turtle.Turtle()
hud.hideturtle()
hud.penup()
hud.speed(0)

hint = turtle.Turtle()
hint.hideturtle()
hint.penup()
hint.speed(0)

mode = "home"

#Buttons: (left, right, bottom, top)
PLAY_BUTTON = (-230, -30, -90, -10)
DRAW_BUTTON = (30, 230, -90, -10)
QUIT_BUTTON = (300, 380, 245, 285)


# ------ Buttons ------
def draw_button(pen, rect, text, fill, outline, text_color, size, text_up):
    left, right, bottom, top = rect
    pen.color(outline, fill)
    pen.pensize(4)
    pen.penup()
    pen.goto(left, bottom)
    pen.setheading(0)
    pen.pendown()
    pen.begin_fill()
    for _ in range(2):
        pen.forward(right - left)
        pen.left(90)
        pen.forward(top - bottom)
        pen.left(90)
    pen.end_fill()
    pen.penup()
    pen.color(text_color)
    pen.goto((left + right)/2, bottom + text_up)
    pen.write(text, align="center", font=("Arial", size, "bold"))

def hit (rect, x, y):
    left, right, bottom, top = rect
    return left <= x <= right and bottom <= y <= top

def draw_quit_button():
    draw_button(hud, QUIT_BUTTON, "QUIT", "tomato", "darkred", "white", 16, 10)

def on_click(x,y):
    if mode == "home":
        if hit(PLAY_BUTTON, x, y):
            start_game()
        elif hit(DRAW_BUTTON, x, y):
            start_draw()
    else:
        if hit(QUIT_BUTTON, x, y):
            quit_program()

def quit_program():
    screen.bye()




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

# ------ Draw mode colors ------
def set_color(color):
    t.color(color)

def bigger_pen():
    t.pensize(min(t.pensize() + 4, 40))

def smaller_pen():
    t.pensize(max(t.pensize() - 4, 2))


DRAW_COLORS = {
    "r" : "red",
    "b" : "blue",
    "g" : "green",
    "y" : "yellow",
    "o" : "orange",
    "p" : "purple",
    "k" : "black",
    "s" : "saddlebrown",
    "e" : "white",      #eraser paints with the background color
}

# ------ Keys ------
GAME_KEYS = {
    "r" : red_circle(),
    "b" : blue_square(),
    "s" : yellow_star(),
    "h" : draw_house(),
    "d" : dog,
    "c" : cat,
    "m" : cow,
    "space" : clean,
}

DRAW_KEYS = {key: lambda c=color: set_color(color) for key, color in DRAW_COLORS.items()}
DRAW_KEYS["space"] = clean()
DRAW_KEYS["Up"] = bigger_pen()
DRAW_KEYS["Down"] = smaller_pen()

ALL_KEYS = set(GAME_KEYS) | set(DRAW_KEYS) | {"ESCAPE", "Return"}

def turn_off_all_keys():
    for key in ALL_KEYS:
        screen.onkey(None, key)

# ------ Home Screen ------
def draw_home():
    global mode
    mode = "home"

    t.ondrag(None)
    t.clear()
    t.hideturtle()
    label.clear()
    ui.clear()
    hud.clear()
    hint.clear()
    screen.bgcolor("lightskyblue")
    turn_off_all_keys()

    ui.color("navy")
    ui.goto(0, 80)
    ui.write("Juniors Game", align="center", font=("Arial", 65, "bold"))

    draw_button(ui, PLAY_BUTTON, "PLAY", "limegreen", "darkgreen", "white", 32, 12)
    draw_button(ui, DRAW_BUTTON, "DRAW", "orange", "darkorange", "white", 32, 12)

    ui.color("navy")
    ui.goto(0, -150)
    ui.write("Pick PLAY or DRAW", align="center", font=("Arial", 20, "normal"))

    screen.onkey(start_game, "Return")
    screen.listen()


# ------ PLAY mode ------
def start_game():
    global mode
    mode = "game"

    ui.clear()
    hint.clear()
    turn_off_all_keys()
    screen.bgcolor("white")

    t.clear()
    t.ondrag(None)
    t.shapesize(1)
    t.pensize(5)
    t.penup()
    t.goto(0, 0)
    t.showturtle()

    draw_quit_button()

    for key, action in GAME_KEYS.items():
        screen.onkey(action, key)
    screen.onkey(draw_home, "Escape")
    screen.listen()

# ------ DRAW Mode ------

def start_draw():
    global mode
    mode = "draw"

    ui.clear()
    turn_off_all_keys()
    screen.bgcolor("white")

    t.clear()
    label.clear()
    t.shapesize(2)
    t.pensize(8)
    t.color("black")
    t.penup()
    t.goto(0, 0)
    t.setheading(0)
    t.pendown()
    t.showturtle()
    t.ondrag(t.goto)        #drag the turtle to draw

    draw_quit_button()

    hint.color("gray")
    hint.goto(0, -280)
    hint.write("Drag the turtle!  R B G Y O P K = colors  E = erase  UP/DOWN = size  SPACE = clean",
               align="center", font=("Arial", 16, "normal"))

    for key, action in DRAW_KEYS.items():
        screen.onkey(action, key)
    screen.onkey(draw_home, "Escape")
    screen.listen()


screen.onclick(on_click)
draw_home()
screen.mainloop()




