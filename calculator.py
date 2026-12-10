def calculator(a,b):
    n=input("type of operator u need(+,/,//..)")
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
        return 0
    return result
a=float(input("enter first number"))
b=float(input("enter second number"))
result = calculator(a,b)
if result==0:
    print("try valid operator")
    result=calculator(a,b)
else:
    result=result
print(f"your result is:{result}")
new_result=result
while True:
    calc=input("is program finished or not:(yes/no)")
    if calc=="yes" or new_result=="undefined":
        break
    else:
        b=int(input("enter another number:"))
        new_result=calculator(new_result,b)
        print(f"new reslut is:{new_result}")
print("the program stopped")