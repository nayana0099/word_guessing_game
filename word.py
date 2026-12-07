import random 

# get user's name
name = input("what's you name? ") 
print("good luck!", name)

#listing random words
words = ["fantastic", "swimmer", "bladder", "kidney", "computer",
         "normalization", "filter","summer","mountain","gamer","reverse",
         "playground","chess","degree","slimmer"]

#select a random word
word = random.choice(words)

print("\nGuess the characters ")

