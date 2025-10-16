from turtle import Screen
from snake import Snake
from food import Food
from time import sleep
from scoreboard import Score
DIMENSION = 500
BOUNDARY = DIMENSION/2 - 10

screen = Screen()
screen.setup(DIMENSION,DIMENSION)
screen.title("Snake Game")
screen.bgcolor("black")
screen.tracer(False)

snake = Snake()
food = Food()
score = Score()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on :
    screen.update()
    sleep(0.1)
    snake.move()

    #Detect collision of head with food
    if snake.head.distance(food) < 15 :
        food.refresh()
        score.score_track()
        snake.extend_body()

    #dETECT collision with wall
    if snake.head.xcor() >BOUNDARY or snake.head.xcor() < -BOUNDARY or snake.head.ycor() >BOUNDARY or snake.head.ycor() < -BOUNDARY :
        score.new_game()
        game_is_on = False
        score.game_over()
        print("Here")

    for block in snake.segments[1:]:
        # if block == snake.head :
        #     pass
        if snake.head.distance(block) < 15 :
            score.new_game()
            game_is_on = False
            score.game_over()
            # print("here")



screen.exitonclick()