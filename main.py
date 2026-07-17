#sample calculator


print("welcome the calculator")
print("1. add")
print("2. substract")
print("3. multiply")
print("4.divide")

option= int(input("enter option:"))
print(f"option: {option}")

num1= int(input("enter your first number: "))
num2= int(input("enter your second number: "))

def add(x,y):
    print(f"resul: {num1 +num2}")
def substract(a,b):
    print(f"result: {num1 -num2}")
def multiply(a,b):
    print(f"result: {num1 * num2}")
def divider(q,b):
    print(f"result: {num1 / num2}")
if option ==1:
    add(num1 , num2)
elif option ==2:
    substract(num1, num2)
elif option == 3:
    multiply(num1 ,num2)
elif option ==4:
    divider(num1,num2)
else:
    print("error !")