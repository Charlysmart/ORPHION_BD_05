import random

def generate_username():
    attach:str = ""
    for _ in range(5):
        attach += str(random.randint(0,9))
    return f"guest{attach}"