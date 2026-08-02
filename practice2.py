#this practice is intended to be used to build a calculator using python
#will allow user to input two numbers with operator of choice
#will do the calculation and give the accurate answer
#first step is to create the input for num 1 & num 2
num1, operator, num2 = input('enter math problem ').split()
#convert the strings into regular numbers
num1 = int(num1)
num2 = int(num2)
#if + then we need to provide output based on addition
if operator == "+":
  print("{} + {} = {}".format(num1, num2, num1+num2))
elif operator == "-":
  print("{} - {} = {}".format(num1, num2, num1-num2))
elif operator == "*":
  print("{} * {} = {}".format(num1, num2, num1*num2))
elif operator == "/":
  print("{} / {} = {}".format(num1, num2, num1/num2))
else: 
  print("Input Calculation")