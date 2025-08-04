'''
Workflow of proejct
1.Input from user(Rock,paper,scissor)
2.Computer choice (Computer will choose randomly not conditionally)
3.Result print


Cases:
A- ROCK
ROCK - ROCK = TIE
ROCK - PAPER = PAPER WIN
ROCK - SCISSOR = ROCK WIN

B- PAPER
PAPER - PAPER = TIE
PAPER -ROCK = ROCK WIN
PAPER - SCISSOR = PAPER WIN

C- SCISSOR
SCISSOR - SCISSOR = TIE
SCISSOR - ROCK = ROCK WIN
SCISSOR - PAPER = PAPER WIN


import java.util.*;
import java.io.*;
class helo{publlic static void main(String args[]){System.out.prinlen()}}
'''

import random
item_list = ["rock","paper","scissor"]
user_choice = input("Enter a choice (rock, paper, scissor): ")
comp_choice = random.choice(item_list)

print(f"User choice = {user_choice}, Computer choice = {comp_choice}")


if user_choice == comp_choice:
    print("Both players selected", user_choice, ". It's a tie!")
elif user_choice == "rock":
    if comp_choice == "paper":
        print("paper covers rock = computer wins")
    else:
        print("rock smashes scissor = you win")
elif user_choice == "paper":
        if comp_choice == "scissor":
            print("scissor cuts paper = computer wins")
        else:
            print("paper covers rock = you win")

elif user_choice == "scissor":
    if comp_choice == "paper":
     print("scissor cuts paper, You win")
    else:
      print("rock smashees scissor, Computer wins")




