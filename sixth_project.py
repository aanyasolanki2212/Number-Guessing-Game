import random
print("This is a number guessing game")
print("You have only 5 attempts to guess the game")
print("you can have only two hints whether the number is greater or smaller then you guessed")
b=random.randint(1,11)
at=1
hint=2
while at<=5:
    a=int(input("Enter your guess between 1 and 100:    "))
    if a<1 or a>100:
        print("Please enter a valid number between 1 and 100")
        continue
    if a==b:
        print("you have found the number")
        s="True"
        break
    else:
        print("Oops your guess is wrong")
        at+=1
        if hint>0:
            c=input("Do u want a hint?(y/n):    ")
            if c.lower()=="y":
                hint-=1
                if a<b:
                    print("Your guess is too low")
                else:
                    print("Your guess is too high")
            else:
                pass

if s=="True":
    print(f"You number was {a} and you found it in {at} attempts with {2-hint} hints")
else:
    print(f"the number was {b} and you couldn't find it in 5 attempts.")


