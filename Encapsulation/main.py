class Score():
    def __init__(self):
        self.score = 1

    def showscore(self):
        print(self.score)

    def update_score(self):
        self.score += 1
        print(self.score)

player = Score()
player.showscore()
player.score = 100
player.update_score()
player.update_score()

