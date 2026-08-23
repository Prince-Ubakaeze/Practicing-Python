#!/bin/python3
'''Assignment 3: The Library Merge
Objective: Practice creating multiple lists and combining them together.

Instructions:

Create a list called action_movies containing two of your favorite action movie titles.

Create a second list called comedy_movies containing two of your favorite comedy movie titles.

Combine both lists into a brand new, single list called all_movies.

Ask the user to input one more movie title, and add it to the end of the all_movies list.

Print a message saying "You have [number] movies in your library:" followed by the final all_movies list. (Make sure the computer calculates the number of movies for you).
'''
action_movies=["The Dark Knight", "Inception", "The Matrix", "John Wick"]
comedy_movies=["The Hangover", "Superbad", "Step Brothers", "Anchorman"]
all_movies=action_movies + comedy_movies
input=("Add your favorite movie to the list... ")
input=("add another movie to the list... ")
all_movies.append(input)
all_movies.append(input)
all_movies.__len__()
print(f"You have {all_movies.__len__()} movies in your library")
