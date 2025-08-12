try:
    num1 = int(input("enter your number"))
    num2 =  int(input("enter your number"))
    result = num1/num2
    print("result is :", result)

except ZeroDivisionError:
    print("division by zero is not allowed")
except ValueError:
    print("please enter the number value")
except Exception as ex:
    print("the exception is",ex)

except:
    print("some error occured")
finally:
    print("i will executes no matter what happen")            
        