import os

FILE_PATH = "assets/highscore.txt"

def load_high_score():

    if not os.path.exists("assets"):
        os.makedirs("assets")

    if not os.path.exists(FILE_PATH):

        with open(FILE_PATH, "w") as f:
            f.write("0")

    try:

        with open(FILE_PATH, "r") as f:

            data = f.read().strip()

            if data == "":
                return 0

            return int(data)

    except:

        return 0


def save_high_score(score):

    current = load_high_score()

    if score > current:

        with open(FILE_PATH, "w") as f:
            f.write(str(score))