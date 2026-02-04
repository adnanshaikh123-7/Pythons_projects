a=int(input("enter the first number :"))
b=int(input("enter the second number :"))
print(" press 1 for addition")
print(" press 2 for substraction")
print(" press 3 for multiplication")
print(" press 4 for divide")
choice=input("enter you choices(1/2/3/4):")
if choice=='1':
    print(a+b)
elif choice=='2':
    print(a-b)
elif choice=='3':
    print(a*b)
elif choice=='4':
    print(a/b)
else:
        print("invalid choices")  
   