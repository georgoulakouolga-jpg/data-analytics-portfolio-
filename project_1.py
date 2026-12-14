# number guessing game 
# import random 
# number=random.randint(1,100) #ο υπολογιστής επιλέγει τυχαία έναν αριθμό 
# attempts=7
# flag=True 
# while flag:
#     ans=int(input("Enter your guess"))
#     if ans==number:
#          print("you win!!")
#          flag=False
#     elif ans< number:
#         if ans>=1 and ans<=100:
#             print("Too Low")
#             attempts-=1
#     elif ans>number:
#         if ans>=1 and ans<=100:
#             print("Too High")
#             attempts-=1
    

#     if attempts==0:
#        print(f"you lose the number is {number}")
#        flag=False

#2ος τρόπος - σωστός 
# χρησιμοπποιώ συναρτήσεις για κάθε λειτουργία + προβλέπω τα πιθανά λάθη 
# import random
# attempts=7
# def display_rules():
#     print("Welcome to the guessing game!\n") #\n αφήνει ολόκληρη γραμμή από κάτω 
#     print("I have selecetd a number from 1 to 100\n")
#     print("you have 7 attempts to guess it")
# #1η συνάρτηση για τους κανόνες έναρξης 

# def play_game(number,attempt=1):
#     if attempt>attempts: #πρώτα τσεκάρω τις προσπάθειες 
#         print(f"game over the correct number was {number}" )
#         return 
#     guess=input(f"Attempt {attempt}/7 - enter your guess!!")
#     try:
#         guess=int(guess)
#     except ValueError:
#         print("please enter a valid number")
#         return play_game(number,attempt)
#     if guess<1 or guess>100:
#         print("please enter a valid number from 1 to 100")
#         return play_game(number,attempt) #ελέγχω για όλα τα πιθανά λάθη και κάνω return 
#     check_guess=lambda x,y:"correct" if x==y else("low" if x<y else "high")
#     result=check_guess(guess,number)
    
#     if result=="correct":
#         print("Congratulations you guessed the correct number!")
#         print(f"you guessed it in {attempt} attempts")
#     if result=="low":
#         print("too low! Try a higher number!")
#     else:
#         print("too high! Try a lower number!")
#     play_game(number,attempt+1)

# display_rules()
# random_n=random.randint(1,100)
# play_game(random_n)
    


#project number 2
#word guessing name

# import random 
# turns=12
# name=input("Whats your name! ")
# words=["tomato","laptop","flower","table","food"]
# word=random.choice(words)
# guesses=""
# print("\n Guess the characters")
# while turns>0:
#     failed=0
#     for char in word:  #για κάθε χαρακτήρα της τυχαία επιλεγμένης λέξης 
#         if char in guesses:
#             print(char,end="")
#         else:
#             print("_",end="")
#             failed+=1
#         print()
#     if failed==0:  #αν το βρήκε 
#         print("You win!")
#         print(" the word is: ", word)
#         break 
#     guess=input("Guess the character: ").lower()
#     if len(guess)!=1: # αν έδωσε 2+ ψηφία
#         print("please enter a single character")
#         continue
#     if guess in guesses: # αν το έχει ξαναμαντέψει 
#         print("you already guessed that character")
#         continue
#     guesses+=guess
#     if guess not in word: #αν είναι λάθος μειώνω προσπάθεια 
#         turns-=1
#         print("Wrong")
#         print("You have", turns, "more guesses")
#         if turns==0: #ελέγψω αν τελειώνουν οι προσπάθειες
            # print("You lose!")
            # print("the word was: ", word)


#project number3 Hangman
           
import random 
words=["chair","table","flower","laptop"]
guessed=[]
word=random.choice(words)
hangman=[
    """
     -----
     |   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """]
max_attempts=6
wrong_guesses=0
print("welcome to Hangman!")
while wrong_guesses< max_attempts:
    display=""
    for char in word: #τσεκάρω για κάθε χαρακτήρα της λέξης , αν είναι στα guessed
        if char in guessed:
            diplay+= char + " "
        else:
            display+= "_"
    print(hangman[wrong_guesses])
    print(" word", display )
    if "_" not in display: #αν δεν θπάρχουν _
        print("Congratulations")
        print("the word is ", word)
        break
    
    guess=input("Guess a letter! ").lower()
    if len(guess)!= 1 or not guess.isalpha():
        print("enter one number")
        continue
    if guess in guessed:
        print("you already guessed that number")
        guessed.append(guess)
        continue
    if guess in word:
        print("correct guess")
        
    else:
        print("wrong guess")
        wrong_guesses+=1
else:
    wrong_guesses=5
    print("Game over!")
    print(hangman[wrong_guesses])
    print("The word is", word)




