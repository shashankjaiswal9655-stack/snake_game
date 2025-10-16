MOVE_FORWARD = 20
STARTING_X_POSITION = 0
STARTING_Y_POSITION = 0
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

from turtle import Turtle
class Snake:
    def __init__(self):
        self.segments = []
        self.snake()
        self.head = self.segments[0]
        self.head.shapesize(0.8,1)
        self.head.color("green")
        self.head.shape("circle")

    def snake(self):
        x_position = 0
        for turtles in range(3):
            t = Turtle("square")
            t.penup()
            t.goto(STARTING_X_POSITION + x_position, STARTING_Y_POSITION)
            t.color("white")
            x_position -= 20
            self.segments.append(t)

    def extend_body(self):
        t =Turtle("square")
        t.color("white")
        t.penup()
        t.goto(self.segments[-1].position())
        self.segments.append(t)

    def move(self):
        for blocks in range(len(self.segments) - 1, 0, -1):
            x_cor = self.segments[blocks-1].xcor()
            y_cor = self.segments[blocks-1].ycor()
            self.segments[blocks].goto(x_cor,y_cor)
        self.head.fd(MOVE_FORWARD)

    def up(self):
        if self.head.heading() != DOWN :
            self.head.seth(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.seth(DOWN)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.seth(RIGHT)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.seth(LEFT)



