import math
input=open(0).readline
for i in range(int(input())):
    m=int(input())
    res=1
    for x in range(1,m+1): res+=math.log10(x)
    res=math.floor(res)
    print(res)