from user import user_input
from computer import comp_input

def winner(user,comp):
    
    user = user.upper()
    comp = comp.upper()

    if (user == 'ROCK' and comp == 'ROCK') or (user == 'SCISSORS' and comp == 'SCISSORS') or (user == 'PAPER' and comp == 'PAPER'):
        print("You played very well, But the match is draw")

    elif (user == "ROCK" and comp == "SCISSORS") or \
         (user == "PAPER" and comp == "ROCK") or \
         (user == "SCISSORS" and comp == "PAPER"):
        print("And the winner of this glamorous night is : YOU\n")
        print("You are a champion, champion 🥳")
    
    else:
        print("And the winner of this glamorous night is : COMPUTER.\n")
        print("Computer said: Looser, Looser 😏")

    