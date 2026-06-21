from turtle import Screen
from snake_body import Snake
from food import Food
import time
from scoreboard import ScoreBoard

screen=Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

score_board=ScoreBoard()
snake=Snake()
food=Food()

screen.listen()
screen.onkey(snake.up,key="Up")
screen.onkey(snake.down,key="Down")
screen.onkey(snake.left,key="Left")
screen.onkey(snake.right,key="Right")

game_is_on=True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.moved()

    if snake.head.distance(food)<15:
        food.new_position()
        snake.extend()
        score_board.point()

    if snake.head.xcor()>280 or snake.head.xcor()<-280 or snake.head.ycor()>280 or snake.head.ycor()<-280:
        score_board.game_over()
        game_is_on=False

    for i in snake.segments[1::]:
        if snake.head.distance(i)<10:
            score_board.game_over()
            game_is_on=False

screen.exitonclick()