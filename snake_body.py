from turtle import Turtle
MOVE_DISTANCE=20
UP=90
DOWN=270
LEFT=180
RIGHT=0

class Snake:

    def __init__(self):
        self.segments = []
        self.updating_xcoordinate = 0
        self.create_snake()
        self.head=self.segments[0]

    def create_snake(self):
        for i in range(3):
            self.add_segment(i)

    def add_segment(self, position):
        timmy = Turtle("square")
        timmy.penup()
        timmy.color("black")
        timmy.fillcolor("green")
        timmy.teleport(x=self.updating_xcoordinate, y=0)
        self.updating_xcoordinate -= 20
        self.segments.append(timmy)


    def extend(self):
        self.add_segment(self.segments[-1].position())

    def moved(self):
        for segment in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[segment - 1].xcor()
            new_y = self.segments[segment - 1].ycor()
            self.segments[segment].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading()!=DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)