import random as r

Words=['apple','bananna','mango','cherry','wallnuts','badam']

word=r.choice(Words)
word_letters=set(word)
guessed_letters=set()
tries=6     # which is decresing when you entered wrogn letter
while len(word_letters)>0 and tries>0:
    print("You have ",tries," tries left")
    print("Guessed letters :"," ".join(guessed_letters))

    display_word = []
    for letter in word:
        if letter in guessed_letters:
            display_word.append(letter)
        else:
            display_word.append('_')

    print("word: ", " ".join(display_word))

    guess=input("Guess a letter :").lower()

    if guess in guessed_letters:
        print("You have already guessed that letter.")
    elif guess in word_letters:
        guessed_letters.add(guess)
        word_letters.remove(guess)
        print("Good guess")
    else:
        guessed_letters.add(guess)
        tries-=1
        print("Wrong guess")


if tries==0:
    print("You lost! the word is ",word)
else:
    print("Congratulations! you gussed the word : ",word)   
