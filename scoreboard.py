from turtle import Turtle
POSITION="center"
FONT=("Jokerman", 18, "normal")

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.teleport(0, 260)
        self.score = 0
        self.write_score()

    def write_score(self):
        self.clear()
        self.write(arg=f"Score:{self.score}",align=POSITION,font=FONT)

    def point(self):
        self.score += 1
        self.write_score()

    def game_over(self):
        self.clear()
        self.teleport(x=0,y=0)
        self.write(arg=f"GAME OVER", align=POSITION, font=("Jokerman", 30, "bold"))
        self.teleport(x=0,y=-20)
        self.write(arg=f"YOUR SCORE: {self.score}", align=POSITION, font=("Jokerman", 15, "normal"))
        self.teleport(x=0,y=-100)
        self.write(arg=f"click on screen to exit the game!", align=POSITION, font=("Jokerman", 10, "normal"))