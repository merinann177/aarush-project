'''ROCK-PAPER-SCISSORS
How To Play
-choose rock,paper,or scissors when prompted
-the computer will randomyly choose its move.
_rock beats scissors,scissors beat paper,and paper beats rocks.
_the game will keep running until you choose to exit.'''
import random
def menu_display():
    print('************************** CODE FOR AARUSH*********************************')
    print('ROCK 🪨,paper📄,scissors✂️')
    print('1.LETS PLAY☃️')
    print('2.VIEW SCOREBOARD🥁')
    print('3.EXIT')

def computer_choice():
    return random.choice(['rock','paper','scissors'])
def user_choice():
    while True:
        ch=input('enter users choice:')
        if ch in['rock','paper','scissors']:
            return ch
        else:
            print('enter invalid choice!!,TRY AGAIN')
def game_winner(user,computer):
    if user==computer:
        return 'draw'
    elif (user=='rock'and computer=='scissors')or\
         (user=='paper'and computer=='rock')or\
         (user=='scissors'and computer=='paper'):
         return user
    else:
        return computer
def main():
    user_score=0
    computer_score=0
    draw=0

    while True:
        menu_display()
        choice=int(input('enter your choice:'))
        if choice==1:
            user=user_choice()
            computer=computer_choice()
            print(f'computer chose:{computer}')
            result=game_winner(user,computer)
            if result==user:
                print('YAY U WON !!💃')
                user_score+=1
            elif result==computer:
                print('THE COMPUTER WON 👻') 
                computer_score+=1
            else:
                print('ITS A DRAW 🤝')
                draw+=1
        elif choice==2:
            print('SCOREBOARD')
            print (f'you:{user_score},computer:{computer_score},draws;{draw}')
        elif choice==3:
            print('THANKYOU FOR PLAYING!⛄') 
            print (f'you:{user_score},computer:{computer_score},draws;{draw}')
        else:
            print('INVALID CHOICE❌')    

main()








    
    

