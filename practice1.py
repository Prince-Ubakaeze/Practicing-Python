#attempting to practice the basic concepts of python programming language.
#first task is to write a programme that will accept an integer(miles) and convert to float(kilometers).
#allows user to input the miles
m = input('enter mile ')
#convert string to integer
m = int(m)
#convert num to miles
km = m * 1.60934
#print the results
print("{} miles equals {} kilometers".format(m,km))