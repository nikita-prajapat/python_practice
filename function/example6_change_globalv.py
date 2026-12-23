age=18
def test(n):
    global age #if we want to change the global variable inside the function then we have to use global keyword
    print("before:",age)
    age = 22
    print("after:",age)
test(3)
print("global variable outside function:",age)