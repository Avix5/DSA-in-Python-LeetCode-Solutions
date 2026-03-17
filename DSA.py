# two sum
num=[3,2,4]
target=9
result=[]

for i in range(0,len(num)):
    for j in range(i+1,len(num)):
        if num[i]+num[j]==target:
            result=[i,j]
print(result)