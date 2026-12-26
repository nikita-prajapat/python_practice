data="RAJARAO"
i=0
unique=""
while(i<len(data)):
    if data[i] not in unique:
        unique=unique+data[i]
    i=i+1
print("unique value is:",unique)



