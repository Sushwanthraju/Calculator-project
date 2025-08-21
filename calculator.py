import addition
import substraction
import multiplication
import division
import moduls

#function calling
choice = int(input("choice:"))
if choice == 1:
    print("Addition Operation")
    a,b = map(int, input().split())
    res = addition.addition(a,b)
    print(res)

#function calling

elif choice == 2:
    print("Substraction Operation")
    a,b = map(int, input().split())
    res = substraction.sub(a,b)
    print(res)

#function calling

elif choice == 3:
    print("Multiplication Operation")
    a,*b = map(int, input().split())
    res = multiplication.mul(a,*b)
    print(res)

#function calling

elif choice == 4:
    print("Division Operation")
    a,b = map(int, input().split())
    res = division.div(a,b)
    print(res)

#function calling

elif choice == 5:
    print("Moduls Operation")
    a,b = map(int, input().split())
    res = moduls.mod(a,b)
    print(res)

else:
    print("Invalid choice")

