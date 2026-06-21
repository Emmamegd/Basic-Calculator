def calculator():
    print("Welcome to the calculator!")
    number1 = int(input("Please enter the first number.")) #User inputs answer
    number2 = int(input("Please enter the second number.")) #User inputs number
    int(number1) #Assigning number one to be an integer for calculation
    int(number2) #Assigning number two to be an integer for calculation
    print("Please select an operation to perform.") #Prints menu of operations
    print("Addition (+)") 
    print("Subtraction (-)")
    print("Multiplication (*)")
    print("Division (/)")
    operation = input("Please enter the selected operation (+ , -, *, /).") #User inputs selected operation
    if operation == "+": # Using an if/else statement to assign operation to a formula
        result = number1 + number2 #Formula for addition
        print(f"{number1} + {number2} = {result}") #Function for addition
    elif operation == "-": #Subtraction
        result = number1 - number2 #Formula for subtraction
        print(f"{number1} - {number2} = {result}") #Function for subtraction
    elif operation == "*": #Multiplication
        result = number1 * number2 #Formula for multiplication
        print(f"{number1} * {number2} = {result}") #Function for multiplication
    elif operation == "/":#Division
        if number2 == 0: #Using another if statement, If user inputs zero as their second number
            print("Error: Division by zero is not allowed.") #Cannot divide by zero
        else: #If number2 is not 0
            result = number1 / number2 #Formula for division
            print(f"{number1} / {number2} = {result}") #Function for division
calculator() #Calculates the function
print("Thank you for using the calculator. Goodbye!") #Prints a goodbye message




