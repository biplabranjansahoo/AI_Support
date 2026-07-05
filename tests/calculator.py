import random

def calculator():

    print('----Mini Calculator----')

    try :
        num1 = float(input('Enter the first number : '))
        num2 = float(input('Enter the second number : '))
        operator = input('Enter the operator (+, -, *, /) : ')

        if operator == '+' :
            result = num1 + num2
        elif operator == '-' :
            result = num1 - num2
        elif operator == '*' :
            result = num1 * num2
        elif operator == '/' :
            if num2 == 0:
                result = 'Error (Cannot devide by zero)'
            else:
                result = num1/num2
        else :
            result = "Invalid Operator"
    
        print(f"result = {result}")
    
    except ValueError:
        print('Enter a valid number')

calculator()

