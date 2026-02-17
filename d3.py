#WAP to print user from square of two numbers 

def square(num1,num2):
    sq1=num1*num1
    print(f"The square of num1 is {sq1}")

    sq2=num2*num2
    print(f"The square of num2 is {sq2}")

num1=int(input("enter a num1 :"))
num2=int(input("enter a num2 :"))

square(num1,num2)