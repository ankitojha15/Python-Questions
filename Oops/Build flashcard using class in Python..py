''' Build a flashcard using class in python. A flashcard is a card having information on both sides, which can be used as an aid in memoization. Flashcards usually have a question on one side and an answer on the other.

Example 1:

Approach:

Create a class named FlashCard.
Initialize dictionary fruits using init() method. Here you have to define fruit name as key and it's color as value. E.g., {"Banana": "yellow", "Strawberries": "pink"}
Now randomly choose a pair from fruits by using random module and store the key in variable fruit and value in variable color.
Now prompt the user to answer the color of the randomly chosen fruit.
If correct print correct else print wrong. '''

# solution

# write your code here

import random

class FlashCard:
  def __init__(self):
    self.fruits = ({
        "Banana":"Yellow",
        "Strawberries": "pink",
        "Orange":"Orange",
        "Grapes":"Red"
    })


  def choose(self):
    fruit = random.choice(list(self.fruits.keys()))

    color = self.fruits[fruit]

    answer = input(f"what is the color of the fruit {fruit} ? ")

    if color.lower() == answer.lower():
      return f"user is right"
    else:
      return f"user is wrong"
    
