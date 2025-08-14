try:
    num1=int(input("enter a number :"))
    num2=int(input("enter a number:"))
    result=num1/num2
    print("Result is :",result)
    print("Result is :",result1)

except ZeroDivisionError:
    print("division by zero is not allowed")
except ValueError:
    print("please anter a numerical value")
except NameError as ex:
    print("the exception is", ex)

except:
    print("some error occured")
finally:
    print("I WILL EXECUTE NO MATTER WHAT HAPPENS") 


