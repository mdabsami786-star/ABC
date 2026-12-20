user_input1=float(input("Enter number 1: "))
user_input2=float(input("Enter number 2: "))
def sum():
    sum= user_input1+ user_input2
    print("The sum of the 2 numbers are: ",sum)


def multiply():   
    mult= user_input1*user_input2
    print("The product of the 2 numbers are: ",mult)


def subtract():
    if user_input1>user_input2:
        subtr=user_input1-user_input2
    else:
        subtr=user_input2-user_input1
    print("The difference of the number is: ",subtr)


def divide():
    div=user_input1/user_input2
    print("The divided number is: ",div)

def main():
    sum()
    multiply()
    subtract()
    divide()

main()