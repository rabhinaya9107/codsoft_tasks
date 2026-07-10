import random
user_score=0
comp_score=0
optionlist=["rock","paper","scissors"]
print("Welcome to Online Rock, Paper, and Scissors Game with me!")
answer="yes"
while answer=="yes":
    userchoice=input("Choose what you want(rock/paper/scissors): ").lower()
    compchoice=random.choice(optionlist)
    if userchoice=="rock" and compchoice=="scissors":
        user_score+=1
        print(f"Your choice is {userchoice} and my choice is {compchoice}.")
        print(f"Rock beats the Scissors. You win! Your Score: {user_score}, My Score: {comp_score}")
    elif userchoice=="rock" and compchoice=="paper":
        comp_score+=1
        print(f"Your choice is {userchoice} and my choice is {compchoice}.")
        print(f"Paper beats the Rock. I win! Your Score: {user_score}, My Score: {comp_score}")
    elif userchoice=="paper" and compchoice=="rock":
        user_score+=1
        print(f"Your choice is {userchoice} and my choice is {compchoice}.")
        print(f"Paper beats the Rock. You win! Your Score: {user_score}, My Score: {comp_score}")
    elif userchoice=="paper" and compchoice=="scissors":
        comp_score+=1
        print(f"Your choice is {userchoice} and my choice is {compchoice}.")
        print(f"Scissors beats the Paper. I win! Your Score: {user_score}, My Score: {comp_score}")
    elif userchoice=="scissors" and compchoice=="rock":
        comp_score+=1
        print(f"Your choice is {userchoice} and my choice is {compchoice}.")
        print(f"Rock beats the Scissors. I win! Your Score: {user_score}, My Score: {comp_score}")
    elif userchoice=="scissors" and compchoice=="paper":
        user_score+=1
        print(f"Your choice is {userchoice} and my choice is {compchoice}.")
        print(f"Scissors beats the Paper. You win! Your Score: {user_score}, My Score: {comp_score}")
    answer=input("Do you want to continue? (yes/no)").lower()



