class Score():
    def __init__(self):
        self.__score = 1

    def showscore(self):
        print(self.__score)

    def update_score(self):
        self.__score += 1
        print(self.__score)

player = Score()
player.showscore()
player.__score = 100  
player.update_score()
player.update_score()