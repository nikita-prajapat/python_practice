
#using for loop
data="RAJRAOjj"
count=0
i=0
dup=""
while(i<(len(data)-1)):
    if data[i] not in dup:
        dup=dup+data[i]
    j=i+1
    while(j<len(data)):
        if data[i]==data[j]:
            count=count+1
        j=j+1
    i=i+1
print("count duplicate value:",count)