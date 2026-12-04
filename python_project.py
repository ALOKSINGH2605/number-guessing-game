
import random

def play_game():
    lucky_num = random.randint(1,51)
    while True:
        user_name = int(input("enter the user num:"))

        if user_name == lucky_num:
            print('you won the game ')
            break
        elif user_name < lucky_num:
            print("Too low")
        else:
            print("Too high")
            
    print("Thnak You for playing game")

play_game()




