numFruit1 = (7)

numFruit2 = (2.5)

fruit1 = ("Apples")

fruit2 = ("Oranges")  

print("Johnny has " + str(numFruit1) + " " + str(fruit1) + " and " + str(numFruit2) + " " + str(fruit2) + ".")

if input("would you like to change the first fruit?") == ("yes"):
    fruit1 = input("What fruit should it be?")
if input("Would you like to change the second fruit?") == ("yes"):
    fruit2 = input("What fruit should it be?")

print("Johnny has " + str(numFruit1) + " " + str(fruit1) + " and " + str(numFruit2) + " " + str(fruit2) + ".")   