#find only one pair of targeted value
s="243571"
i=0
size=len(s)
j=size-1
target=6
while(i<j):
    if(int(i) + int(j) == target):
        print("Targeted value:",(int(i)),(int(j)))
    elif(int(i)+int(j)>target):
        j=j-1
    elif(int(i)+int(j)<target):
        i=i+1
print("i,j",i,j)


    
        
