print("temperature monitoring system")
while True :
    temp=float(input("enter the temperature"))
    if temp<0:
        print("Invalid temperature")
    elif temp<14:
        print("Low temperature")
    elif temp<35:
        print("Normal temperature")
    else:
        print("high temperature alert")
    k=input("continue the program (Yes/No)")
    if k == "No" or k == "no":
        break
print("program stopped by user")