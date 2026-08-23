#!/bin/python3
'''Assignment 2: The Backpack Inventory
Objective: Practice starting with an empty list, using user input to populate it, and modifying existing elements.

Instructions:

Create an empty list called backpack.

Ask the user for three different items they want to take on a camping trip, one at a time. Add each item to the backpack list as they type it.

Print the list to show the user what they packed.

Oh no, the second item they packed is no longer needed! Replace the second item in the list with the word "Flashlight".

Add one final item to the very end of the list without asking the user (hardcode a string of your choice).

Print the updated backpack list.
'''
backpack=[]
backpack.append(input("What do you want to take on a camping trip? "))
backpack.append(input("Tou are allowed to take three items only. What is the second item you want to take? "))
backpack.append(input("What is the third item you want to take? "))
backpack[1] = "Flashlight"
backpack.append("knives")
print(backpack)
