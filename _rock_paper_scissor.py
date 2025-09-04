import random

item_list = ["Rock","Paper","Scissor"]

user_Choice = input("Enter your move = Rock,Paper,Scissor =")
computer_choice = random.choice(item_list)

print("User choice = {user_Choice},Computer choice = {computer_choice}")

if user_Choice == computer_choice:
    print("Both chooses same: = Match Tie")

elif user_Choice == "Rock":
    if computer_choice == "Paper":
        print("Paper covers Rock = computer Win !")
    else:
        print("Rock smashes Scissor = You win")    

elif user_Choice == "Paper":
    if computer_choice == "Scissor":
        print("Paper covers rock ,you win")        

elif user_Choice == "Scissor":
    if computer_choice == "Paper":
            print("Scissor cuts paper,You win!")
    else:
         print("Rock smashes scissor,Computer win!")        


        

    