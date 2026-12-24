def add(a,b):
    return a+b
def mul(a,b):
    return a*b
def sub(a,b):
    return a-b

def calculater(x,y,func):
    ans=func(x,y)
    return ans
operation1=add
operation2=mul
operation3=sub
print(calculater(10,20,operation1))
print(calculater(12,2,operation2))
print(calculater(100,20,operation3))
