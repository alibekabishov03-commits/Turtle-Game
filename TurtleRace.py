import turtle
import tkinter as tk
from turtle import Turtle
from random import randint

window = turtle.Screen()
window.title("TURTLE RACE")
turtle.speed(0)
turtle.penup()
turtle.setpos(-190, 200)
turtle.write("TURTLE RACE", font=("Arial", 40, "bold"))
turtle.penup()

turtle.setpos(-400, -180)
turtle.color("chocolate")
turtle.begin_fill()
turtle.pendown()
turtle.forward(800)
turtle.right(90)
turtle.forward(300)
turtle.right(90)
turtle.forward(800)
turtle.right(90)
turtle.forward(300)
turtle.end_fill()

stamp_size = 20
square_size = 15
finish_line = 290

turtle.color("black")
turtle.shape("square")
turtle.shapesize(square_size / stamp_size)
turtle.penup()
turtle.setheading(90)

for i in range(10):
    turtle.setpos(finish_line, 150 - (i * square_size * 2))
    turtle.stamp()

for j in range(10):
    turtle.setpos(finish_line + square_size, (150 - square_size) - (j * square_size * 2))
    turtle.stamp()

for e in range(10):
    turtle.setpos(finish_line - square_size, (150 - square_size) - (e * square_size * 2))
    turtle.stamp()

turtle.hideturtle()

# ---------- Тасбақалар ----------
window.tracer(0)
colors = ["black", "green", "pink", "red", "blue", "orange"]
racers = []
for i, c in enumerate(colors):
    t = Turtle()
    t.color(c)
    t.shape("turtle")
    t.speed(0)
    t.penup()
    t.goto(-250, 140 - i * 50)
    t.pendown()
    racers.append(t)

player = racers[0]  # қара тасбақаны ойыншы басқарады
state = {"running": False, "over": False}

turtle.setpos(-400, 170)
turtle.write(
    "Enter - старт | Ctrl - стоп | стрелка солға/оңға - бұру",
    font=("Arial", 12, "normal"),
)

# ---------- Басқару функциялары ----------
msg = Turtle()  # жеңімпаз туралы жазуға арналған тасбақа
msg.hideturtle()
msg.penup()


def reset():
    msg.clear()
    for i, t in enumerate(racers):
        t.clear()
        t.penup()
        t.goto(-250, 140 - i * 50)
        t.setheading(0)
        t.pendown()
    state["over"] = False
    state["running"] = False


def start():
    if state["over"]:
        reset()  # ойын біткен болса, басынан бастау
    state["running"] = True


def stop():
    state["running"] = False


def go_left():
    player.left(10)  # солға бұрылу


def go_right():
    player.right(10)  # оңға бұрылу


def finish(winner):
    state["over"] = True
    state["running"] = False
    msg.goto(-190, -180)
    if winner is player:
        msg.write("Сен жеңдің! (Enter - қайта)", font=("Arial", 26, "bold"))
    else:
        msg.write(
            "Жеңімпаз: " + winner.color()[0] + " (Enter - қайта)",
            font=("Arial", 26, "bold"),
        )


def tick():
    if state["running"]:
        for t in racers:
            if t is player:
                t.forward(randint(2, 6))
            else:
                t.forward(randint(1, 6))
            if t.xcor() >= finish_line:
                finish(t)
                break
    window.update()
    window.ontimer(tick, 20)


# ---------- Батырмалар мен пернелер ----------
root = window.getcanvas().winfo_toplevel()
panel = tk.Frame(root)
panel.pack(side="bottom", pady=5)
for text, cmd in [("Старт", start), ("Стоп", stop), ("Солға", go_left), ("Оңға", go_right)]:
    tk.Button(
        panel,
        text=text,
        width=10,
        takefocus=0,
        command=lambda f=cmd: (f(), window.getcanvas().focus_set()),
    ).pack(side="left", padx=5)

window.onkeypress(go_left, "Left")  # ← солға
window.onkeypress(go_right, "Right")  # → оңға
window.onkeypress(start, "Return")  # Enter – старт
window.onkeypress(stop, "Control_L")  # Ctrl – стоп
window.onkeypress(stop, "Control_R")
window.listen()

tick()
turtle.mainloop()
