# def my_function(l_name, f_name):
#     a = f_name.title()
#     b = l_name.title()

#     print(f"{a} {b}")

# c= my_function("kumar", "ram")
# print(c)


#   PROJECT : day10.py 
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b

a =int(input("Enter your first number : "))
print("+ , - , * , / ")
x=input("pick an operator :")
b =int(input("Enter your next number : "))
if x == "+":
     print("addition :", add(a,b))
elif x == "-" :
        print("subtraction :", subtract(a,b))
elif x == "*":
        print("multiplication :", multiply(a,b))
elif x == "/":
        print("division :", division(a,b))
else:
    print("Invalid operator")
