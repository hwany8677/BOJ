#이거 할수있을때는 나는 이미 클래스5를 밀고있을것
#->아닌데?
from sys import setrecursionlimit
setrecursionlimit(1000000)
n=int(input())
dp=[0]*(n+1)
def find(n):
    #값 미리확인
    if n==1: return 1
    if dp[n]>0: return 1+dp[n]
    #3 먼저, 2 다음, 1 마지막
    else:
        res=[]
        if n%3==0:
            temp=find(n//3) 
            res.append(temp)
        if n%2==0:
            temp=find(n//2) 
            res.append(temp)
        temp=find(n-1)
        res.append(temp)
        res.sort()
        dp[n]=res[0]
        return 1+res[0]
if n==1:
    print(0)
    exit(0)
res=find(n)
print(res-1)