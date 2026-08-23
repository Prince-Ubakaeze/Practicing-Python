#!/bin/python3
'''Assignment 1: The Guest List
Objective: Practice creating lists, accessing specific elements, and using indexes.

Instructions:

Create a list called guests that contains the names of exactly four people you would like to invite to dinner.

Print the entire list to the screen.

Print a welcome message specifically to the second person on your list using their index.

Print a welcome message specifically to the last person on your list using their index.

Print the total number of guests on your list.
'''
guest=["Prince", "Fathia", "Sharon", "Aisha"]
guest[1]
guest[3]
print(guest)
print(f"Hello {guest[1]}, and welcome to the party! Please proceed to the dining area.")
print(f"Hello {guest[3]}, and welcome to the party! Please proceedto to the pool area.")
print(len(guest))
