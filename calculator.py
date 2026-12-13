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
a1=float(input("enter first number:"))
b1=float(input("enter second number:"))
result=calculator(a1,b1)
print(f"{1}st result is:{result}")
if result=="undefined":
    print("since b is o")
else:
    i=2
    new_result=0
    while True:
        calc=input("should the program be finished yes/no")
        if calc=="yes":
            break
        else:
            if i==2:
                b2=float(input("enter another number:"))
                new_result=calculator(result,b2)
                print(f"{i}th solution is {new_result}")
            else:
                b2=float(input("enter another number:"))
                new_result=calculator(new_result,b2)
                print(f"{i}th solution is {new_result}")
        if new_result=="undefined":
            break
        i+=1
print("program finished")

