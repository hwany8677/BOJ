#cpython에선 tle, pypy에선 mle 나는 코드
from sys import setrecursionlimit
setrecursionlimit(100000)
input=open(0).readline
n=int(input())
paper=[[0]*(n+1)]
for i in range(n): paper.append([0]+list(map(int,input().split())))
def divConq(start,end,n):
    expected=(n//2)**2
    sigma=0
    startPos=[(start[0],start[1]),(start[0],end[1]//2+1),(end[0]//2+1,start[1]),(end[0]//2+1,end[1]//2+1)]
    endPos=[(end[0]//2,end[1]//2),(end[0]//2,end[1]),(end[0],end[1]//2),(end[0],end[1])]
    white,blue=0,0
    for k in range(4):
        cur_start=startPos[k]
        cur_end=endPos[k]
        sigma=0
        for i in range(cur_start[0],cur_end[0]+1):
            for j in range(cur_start[1],cur_end[1]+1):
                sigma+=paper[i][j]
        if sigma==0: white+=1
        elif sigma==expected: blue+=1
        else:
            w_res,b_res=divConq((cur_start[0],cur_start[1]),(cur_end[0],cur_end[1]),n//2)
            white+=w_res
            blue+=b_res
    return (white,blue)
white,blue=divConq((1,1),(n,n),n)
print(white)
print(blue)