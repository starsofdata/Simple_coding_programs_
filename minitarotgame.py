import random
cards = ('The Fool', 'The Magician', 'The High Priestess', 'The empress')

choice = random.choice(cards)

def start_game():
    """ str -> str
    user inputs 1 or 2 and either starts the tarot game,
     or exits the tarot game.
     '>>> welcome to my tarot game.'
     enter 1 to play or 2 to quit.
     1
     enter your question:
    """
    print("welcome to my tarot game.")
    user = input("enter 1 to play or 2 to quit: " )
    if  user == "1":
        tarot_reading()
    if user == '2':
        end_game()

def tarot_reading():
    """ str -> str
    user inputs their specific question
    and gets a randomized tarot card in response.
    '>>> think about your question and press 1 to proceed: 1'
    you got The Magician.
    'think about your question and press 1 to proceed: 2
    try again.
    """
    user = input("think about your question and press 1 to proceed: ")
    if user == '1':
        print(f'you got {choice}.')
        end_game()
    if user != 1:
        print('try again.')
        tarot_reading()

def end_game():
    """ str -> None
    Thank you for playing!
    welcome to my tarot game.
    enter 1 to play or 2 to quit.
    """
    print('Thank you for playing!')
    start_game()

start_game()
