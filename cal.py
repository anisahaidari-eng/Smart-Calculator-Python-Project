print("----------------------------------")
print("Welcome to the smart Calculator")
print("----------------------------------")


while True:
        try:
            num_1=float(input("Enter your first number: "))
            break 

        except ValueError:
            print("Please enter numbers only!")
            

operation=input("Enter the operator (+, -, *, /, **, %): ")
import my_math
while operation != ("="):
    if operation == ("+"):
        number = my_math.try_except()
        num_1 = my_math.add(num_1, number)
        print(num_1)
    elif operation ==("-"):
        number = my_math.try_except()
        num_1=my_math.sub(num_1, number)
        print(num_1)
    elif operation == ("*"):
        number = my_math.try_except()
        num_1=my_math.mul(num_1, number)
        print(num_1)
    elif operation == ("/"):
        number = my_math.try_except()

        if number == 0:
            print("Error: You cannot divide by zero!")
        else:
            num_1 = my_math.div(num_1, number)
            print(num_1)
    elif operation==("**"):
        number = my_math.try_except()
        num_1=my_math.power(num_1, number)
        print(num_1)
    elif operation == ("%"):
        number = my_math.try_except()

        if number == 0:
            print("Error: Cannot calculate percentage with zero!")
        else:
            num_1 = my_math.per(num_1, number)
            print(num_1)
    else: 
        print("Invalid operation, please enter again! ")
    operation= input("Enter the operator or (=) to finish: ")
print("Thank you for using the calculator!")
print("The final result is:", (num_1))





