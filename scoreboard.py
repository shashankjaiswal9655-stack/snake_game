from turtle import Turtle
ALIGNMENT= "center"
FONT = ("Arial", 18, "normal")

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("Yellow")
        self.penup()
        with open("highscore.txt") as f:
            self.high_score = int(f.read())
        self.goto(0, 220)
        self.hideturtle()
        self.new_game()
        self.current_score()

    def current_score(self):
        self.clear()
        self.write(f"Score : {self.score}   High Score : {self.high_score}", False, ALIGNMENT, FONT )

    def score_track(self):
        self.score += 1
        self.current_score()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", False, ALIGNMENT, FONT)

    def new_game(self):
        if self.score > self.high_score :
            self.high_score = self.score
        with open("highscore.txt", mode= "w") as f :
            f.write(f"{self.high_score}")



