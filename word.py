import random 

# get user's name
name = input("what's you name? ") 
print("good luck!", name)

#listing random words
words = ["fantastic", "swimmer", "bladder", "kidney", "computer",
         "normalization", "filter","summer","mountain","gamer","reverse",
         "playground","chess","degree","slimmer","matchmaker", "kindheart",
         "awesome", "beast","rome", "india","spain","shark"]

#select a random word
word = random.choice(words)

print("\nGuess the characters ")

guesses = ''

turns = 12

#main game 
while turns > 0:
    fail = 0
    for char in word:
        if char in guesses:
            print(char, end=" ")
        else:
            print("_", end=" ")
            fail += 1
    
    print()
    
    #check if the word as guessed
    if fail == 0:
        print("You Won hurrryy ^@^ ")
        print("the word is:", word)
        break
    
    #get user input
    guess = input("Guess the a character: ").lower()
    
    if len(guess) != 1:
        print("please enter single character")
        continue
    
    #duplicate guesses
    if guess in guesses:
        print("You already gussed the character")
        continue
    
    #store guess
    guesses += guess
    
    #handle incorrect guesses
    if guesses not in guess:
        turns -= 1
        print("Wrong")
        print("you have", turns, "more guesses")
        
        #check if user has lost 
        if turns == 0 :
            print("you lost")
            print("The word was:", word)
        

    
    