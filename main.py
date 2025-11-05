# we are creating a game a perfect guess.
from random import randint
b=randint(1,100)
# now we have to run the loop because it runs the program until the condition mets
print("welocome to the game A Perfect Guess\nKindly!")
a=-1 
guesses=1 
while(a!=b):
    a=int(input("enter a number:"))
    guesses+=1
    #now we run conditionals
    if(a>b):
        print("try lower number.")
    elif(a<b):
        print("try higher number")

print(f"you Guessed the number {a} in {guesses} Guesses")
if(guesses<15):
    print("well played!!!")
elif(guesses>15):
    print("hard luck!")

