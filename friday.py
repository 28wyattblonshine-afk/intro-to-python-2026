print("Welcome to your calculator! When I ask you for a mathamatical function, please answer with the symbol. If you want an exponent, write exponent and if you want long division write long division.")

mathFunct = input("What function would you like?")

num1 = input("What is the first number?")

num2 = input("What is the second number?")

if mathFunct == ("+"):
    answer = (eval(num1) + eval(num2))
    print ("The answer is " + str(answer))

if mathFunct == ("-"):
    answer = (eval(num1) - eval(num2))
    print ("The answer is " + str(answer))

if mathFunct == ("x"):
    answer = (eval(num1) * eval(num2))
    print ("The answer is " + str(answer))

if mathFunct == ("/"):
    answer = (eval(num1) / eval(num2))
    print ("The answer is " + str(answer))

if mathFunct == ("exponent"):
    answer = (eval(num1) ** eval(num2))
    print ("The answer is " + str(answer))

if mathFunct == ("long division"):
    remainder = (eval(num1) % eval(num2))
    baseAnswer = ((eval(num1) - remainder) / eval(num2))
    answer = (str(baseAnswer) + " with a remainder of " + str(remainder))
    print("The answer is " + answer)