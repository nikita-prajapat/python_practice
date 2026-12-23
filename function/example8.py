age=18
def fun(n):
    n=n+1
    print(n,age)
fun(age)
print("age outside the function:",age)

age=[18]
def fun1(n):
    n.append(19)
    print(n,age)
fun1(age)
print(age)



