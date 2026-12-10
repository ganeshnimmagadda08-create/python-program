def calculator(n,a,b):
    if n == "+":
        result=a+b
    elif n=="-":
        result=a-b
    elif n=="*":
        result=a*b
    elif n=="**":
        result=a**b
    elif n=="/" or n=="//" or n=="%":
        if b!=0:
            if n=="/":
                result=a/b
            elif n=="//":
                result=a//b
            else:
                result=a%b
        else:
            return "undefined"
    else:
        print("invalid operator")
    return result
a=int(input("enter first number"))
b=int(input("enter second number"))
n=input("enter what u want to do:(+,-,**,/..)")
result = calculator(n,a,b)
print(f"your result is:{result}")
new_result=result
while True:
    calc=input("is program finished or not:(yes/no)")
    if calc=="yes" or new_result=="undefined":
        break
    else:
        n=input("enter operators u want to do:(+,_,/,%...)")
        b=int(input("enter another number:"))
        new_result=calculator(n,new_result,b)
        print(f"new reslut is:{new_result}")