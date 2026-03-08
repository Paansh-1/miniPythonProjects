## user / player choose any of the action
## computer/pc randomly chooses its part of action
## rock defeats scissor
## scissor defeats paper
## paper defeats rock
import random as rand
print("Select your choice : \n "
      "1. Rock \n"
      "2. Paper \n"
      "3. Scissor \n")

userChoice = int(input())
computerChoice = rand.randint(1,3)
if userChoice == 1:
    if computerChoice == 1:
        print("Both choose rock , game draws")
    elif computerChoice == 2:
        print("User choose rock , computer choice paper , user lost")
    elif computerChoice == 3:
        print("User choose rock , computer choice scissor , user wins")

elif userChoice == 2:
    if computerChoice == 1:
        print("User choose Paper,computer choose rock , user wins")
    elif computerChoice == 2:
        print("Both choose Paper,game draws")
    elif computerChoice == 3:
        print("User choose Paper,computer choose scissor,user lost")
elif userChoice == 3:
    if computerChoice == 1:
        print("User choose scissor,computer choose rock , user lost")
    elif computerChoice == 2:
        print("User choose scissor,computer choose paper, user wins")
    elif computerChoice == 3:
        print("Both choose scissor,game draws")
else :
    print("Invalid choice for user")
