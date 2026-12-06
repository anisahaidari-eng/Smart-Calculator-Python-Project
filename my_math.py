
def try_except():
    while True: 
        try:
            number=float(input("Enter a number: "))
            return number
        except ValueError:
             print("Please enter numbers only!")



def add(num_1,number):
    return num_1 + number

def sub(num_1, number):
    return num_1 - number

def mul(num_1, number):
    return num_1 * number

def div(num_1, number):
    if number == 0:
        return "Error: Cannot divide by zero!"
    return (num_1 / number)

def power(num_1, number):
    return num_1 ** number

def per(num_1, number):
    return(num_1 * number / 100)


