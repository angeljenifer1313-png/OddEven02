#no argument and no return type

def number():
    number = int(input("Enter a number: "))

    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")

number()

#with argument and no return type
def number(n):
    if n % 2 == 0:
        print(n, "is Even")
    else:
        print(n, "is Odd")

number(16)

#with argument and with return type
def number(n):
    return n % 2 == 0

if number(4):
    print("4 is Even")
else:
    print("4 is Odd")

#no argument and return type
def number():
    n = int(input("Enter a number: "))
    return n % 2 == 0

if number():
    print("The number is Even")
else:
    print("The number is Odd")
