try:
    num1,num2 = eval(input("enter two numbers:"))
    result = num1 / num2
    print("the result is", result)

except ZeroDivisionError :
    print("division by zero is error!!")

except SyntaxError :
    print("Comma is missing. enter numbers seprated by comma like this 1, 2")

except:
    print("wrong input")

else:
    print("no exceptions")

finally:
    print("This will be executed no matter what")