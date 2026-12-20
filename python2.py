def f_div(a,b):
    outpt=a//b
    print("The floor divison of the 2 numbers are: ",outpt)

def casting(a,b):
    string1=str(a)
    string2=str(b)
    print(string1,string2)
    output=string1+string2
    print("The combined strings are: ",output)

def main():
    arg1=float(input("Enter the first number: "))
    arg2=float(input("Enter second number: "))

    f_div(arg1,arg2)
    casting(arg1,arg2)

main()