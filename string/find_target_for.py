# find all possible targets form string
s="243571"
i=0
j=len(s)-1
target=6
string=""
for i in range(0,(len(s)-1)):
    for j in range(i+1,len(s)):
        if(int(s[i])+int(s[j])==target):
           string= (s[i]),(s[j])
           print(string)
            