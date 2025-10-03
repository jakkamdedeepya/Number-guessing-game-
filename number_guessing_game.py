import random
n=random.randint(1,100)
g=int(input("Guess a number blw 1-100"))
if g==n:
      print("Correct!")
else:
    print("Wrong! Try again")
