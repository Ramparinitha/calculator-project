import random
number = random.randint(1,100)
attempt = 0
while True:
    guess = int(input("guess a number:"))
    attempt += 1
    
    if guess == number:
        print("correct")
        break
    elif guess > number:
        print("too high")
    else:
        print("too low")    
    if attempt == 10:
        print("game over")
        print("the number is:",number)    
    
