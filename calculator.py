def add(x,y):
    return x+y
def substraction(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    return x/y
def modulo(x,y):
    return x%y
def power(x,y):
    return x**y

while True:
    a = float(input("enter 1st digit"))
    b = float(input("enter 2nd digit"))
    operator = input("enter which operation u want to perform")

    if operator == "+":
        print("addition:",add(a,b))
    elif operator == "-":
        print("substraction:",substraction(a,b))
    elif operator == "*":
        print("multiplication:",multiplication(a,b)) 
    elif operator == "/":
        print("division:",division(a,b))
    elif operator == "%":
        print("modulo:",modulo(a,b))
    elif operator == "**":
        print("power:",power(a,b))    
    else:
        print("select operator")  

    rating = int(input("Rate this simple calculator from 1 to 5:"))
    if rating == 5:
        print("thank you! glad that u loved it")
    elif rating >= 3:
        print("thank you, we will improve")
    else:
        print("thanks for ur feedback")        
