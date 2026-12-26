#using for loop
data="RAJARAOAA"
count=0
duplicate=""
for i in range(0,(len(data)-1)):
    for j in range(i+1,len(data)):
        if data[i] not in duplicate and data[i]==data[j]:
            duplicate=duplicate+data[i]
            print("add in string:",duplicate)
            count=count+1
print("count only occur one time character:",count)



 


