#allows user to input age to determine grade level
age = input('enter your age: ')
#convert string to integer
age = int(age)
if age < 5:
  print ("too young for school")
elif age == 5:
  print("go to kindergaten")
elif age >= 6 and age <= 17:
  print("go to grade {}".format(age-5))
elif age >= 17:
  print("go to college")
else:
  print("stay home")