data="munnabhai"
i=0
j=1
count=0
while(j<=(len(data)-1)):
    if data[i]==data[j]:
        print("value is duplicate at index ",i,j,"with value of index",data[i],data[j])
        count=count+1
    j=j+1
    if(j==len(data)-1):
        i=i+1
        j=i+1
        continue
j=j+1
print("count:",count)


