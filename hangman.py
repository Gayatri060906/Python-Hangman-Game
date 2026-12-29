import random
print("welcome to Hangman Game!")
print("Guess the hidden word.")
words=["apple","python","papaya","chubby","grapes"]
secret_word=random.choice(words)
hidden_word=["_"]*len(secret_word)
print(hidden_word)
wrong_guess = 0
while "_" in hidden_word and wrong_guess < 6:
    guess=input("Guess a letter:")
    if guess in secret_word:
        print("correct guess")  
        for i in range(len(secret_word)):
            if secret_word[i]==guess:
                hidden_word[i]=guess
    else:
        print("wrong guess") 
        wrong_guess += 1           
    print(hidden_word)  
if "_" not in hidden_word:
    print("You Win")
else:
    print("Game over!")
    print("The Word is:",secret_word)      