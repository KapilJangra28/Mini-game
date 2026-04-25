import msvcrt
from user import user_input
from computer import comp_input
from show_result import winner

def mini_game():
    while True:
        print("Are You Ready For This?\n")
        print("Press Escape if you want to Exit!!!")
        print("OR")
        print("Press any key to continue -> ")
        key = msvcrt.getch()
        if key == b'\x1b':
            print('You are exiting.')  
            print("Tadaa, Bye Bye.👋")
            break            
        user = user_input()
        print("\n")
        comp = comp_input()
        print("\n")
        winner(user, comp)
        print("\n")
        

mini_game()
        