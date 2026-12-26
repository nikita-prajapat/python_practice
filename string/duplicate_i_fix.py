data="MUNNABHAI"
i=0
j=len(data)-1
count=0
while(i<(len(data)-1)):
    print(i,j)
    if(data[i]==data[j]):
        print("duplicate:",data[i],data[j])
        print("----------->At index------:",i,j)
        count=count+1
    j=j-1
    if(j==i):
        i=i+1
        j=len(data)-1
        print("Reset value:",i,j)
print("count duplicate:",count)