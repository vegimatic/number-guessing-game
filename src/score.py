HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    try:
        with open(HIGHSCORE_FILE, "r") as file:
            return int(file.read())
    except:
        return None
    
def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as file:
        file.write(str(score))