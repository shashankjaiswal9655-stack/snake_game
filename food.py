from turtle import Turtle
import random

LEFT_BOUNDARY = -230
RIGHT_BOUNDARY = 230
TOP_BOUNDARY = 230
BOTTOM_BOUNDARY = -230

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(0.5,0.5)
        self.color("red")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        x_position =random.randint(LEFT_BOUNDARY, RIGHT_BOUNDARY)
        y_position = random.randint(BOTTOM_BOUNDARY, TOP_BOUNDARY)
        self.goto(x_position,y_position )