def test(n):
    i=2
    while(i<n):
        if(i%n==0):
            return 1
        else:
            return 0
z=test(7)
if(z==0):
    print("Number is prime")
else:
    print("Number is not prime")
    