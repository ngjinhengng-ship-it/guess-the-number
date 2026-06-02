
import random

number = random.randint(1,50)

attempts = 5

while attempts > 0:
    guess = int(input("guess the number 1 to 50"))

    if guess == number:
        print("You Win")
        break
    elif guess > number:
        print("The number is too big")
    else:
        print("the number is too small")
        
    attempts -= 1
    print("chance:",attempts)

if attempts == 0:
    print("Game over，the answer", number)
