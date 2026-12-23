age=18 #life scope =global
def test(n):
    print("local variable inside function:",n)
    print("global variable inside function:",age)
test(3)
print("global variable outside function:",age)
#n cantt be accessed outside the function because it is local variable
