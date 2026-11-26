from sys import setrecursionlimit
setrecursionlimit(100000)
input=open(0).readline
n=int(input()) #n=2,4,8,16,32,64,128
paper=[[0]*(n+1)]
for i in range(n): paper.append([0]+list(map(int,input().split())))
#start와 end는 좌표로
#x는 세로, y는 가로
def check(x,y,n):
    pivot=paper[x][y]
    for i in range(x,x+n):
        for j in range(y,y+n):
            if paper[i][j]!=pivot: return -1
    return pivot
white,blue=0,0
def divConq(startX,startY,n):
    global white
    global blue
    res=check(startX,startY,n)
    if res==1: blue+=1
    elif res==0: white+=1
    else:
        divConq(startX,startY,n//2)
        divConq(startX,startY+n//2,n//2)
        divConq(startX+n//2,startY,n//2)
        divConq(startX+n//2,startY+n//2,n//2)
divConq(1,1,n)
print(white)
print(blue)