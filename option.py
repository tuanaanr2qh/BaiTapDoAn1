class GameOption:

    def __init__(self):

        self.difficulty = "NORMAL"

    def set_easy(self):

        self.difficulty = "EASY"

    def set_normal(self):

        self.difficulty = "NORMAL"

    def set_hard(self):

        self.difficulty = "HARD"

    def get_difficulty(self):

        return self.difficulty