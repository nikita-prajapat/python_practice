def add(a,b):
    return a+b
def mul(a,b):
    return a*b
def calculate(fun,x,y):
    print("Result:",fun(x,y))
calculate(add,10,20)
calculate(mul,20,2)