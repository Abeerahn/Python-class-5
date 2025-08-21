#This function adds 2 number
def add(x,y):
    return x+y
# this functions subtracts 2 numbers
def subtract (x,y):
    return x-y
#this function multiplies 2 number
def multiply (x,y): 
    return x*y 
#this function divides 2 numbers
def divide (x,y):
    return x/y

num1 = int(input("enter number 1: ")) 
num2= int(input("enter number 2: "))
product= multiply(num1,num2)
product2=divide(num1,num2)
print("Sum:",add(num1,num2))
print("Difference:",subtract(num1,num2))
print("Product:", product)
print("Quotient:",product2)