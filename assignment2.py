#!/bin/python3
backpack=[]
backpack.append(input("What do you want to take on a camping trip? "))
backpack.append(input("Tou are allowed to take three items only. What is the second item you want to take? "))
backpack.append(input("What is the third item you want to take? "))
backpack[1] = "Flashlight"
backpack.append("knives")
print(backpack)