import turtle as t

import time as tt
t.delay(0)
t.speed(0)
t.tracer(0, 0)
t.setup(300, 700)
t.penup()
t.hideturtle()

#-100, -250
#100, 250
xn = -100
xp = 100
yn = -250
yp = 250
keyx = 0
keyy = 0
figure = "tshape"

def wholescreen():
    t.goto(xn, yn)
    t.pendown()
    t.goto(xp, yn)
    t.goto(xp, yp)
    t.goto(xn, yp)
    t.goto(xn, yn)
    t.penup()

def block():
    t.penup()
    for odquwiduqw in range(4):
        t.pendown()
        t.forward(10)
        t.right(90)
    t.penup()


def lshape(keyx, keyy):
    t.goto(keyx, keyy)
    block()
    t.forward(10)
    block()
    t.forward(10)
    block()
    t.backward(20)
    t.left(90)
    t.forward(10)
    t.right(90)
    block()

def tshape(keyx, keyy):
    t.goto(keyx, keyy)
    block()
    t.forward(10)
    block()
    t.forward(10)
    block()
    t.backward(10)
    t.left(90)
    t.forward(10)
    t.right(90)
    block()
keyxm = keyx
def figright():
    global keyxm
    keyxm = keyxm + 10
    draw_all_shapes()

def figleft():
    global keyxm
    keyxm = keyxm - 10
    draw_all_shapes()

placed_shapes = []  # Store positions of settled shapes

def draw_all_shapes():
    t.clear()
    wholescreen()
    # Draw all settled shapes
    for shape_x, shape_y in placed_shapes:
        tshape(shape_x, shape_y)
    # Draw the current falling shape
    tshape(keyxm, keyy)

def grav():
    global keyy, keyxm
    # Check if shape hit the bottom or another shape
    if keyy > yn +10:  # Adjust based on shape height
        keyy = keyy - 10
        draw_all_shapes()
        t.ontimer(grav, 500)
    else:
        # Shape hit bottom - add to placed shapes and create new one
        placed_shapes.append((keyxm, keyy))  # Save current shape position
        keyy = 0  # Reset to top
        keyxm = 0  # Reset horizontal position
        draw_all_shapes()
        t.ontimer(grav, 500)
        
    



t.onkey(figright, "d")
t.onkey(figleft, "a")
wholescreen()
t.listen()
grav()
t.mainloop()