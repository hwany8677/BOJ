#Classical DP problem
input=open(0).readline 
n=int(input())
stairs=[0] #시작 지점은 0점
for _ in range(n): stairs.append(int(input()))
dp_table=[[0,0] for _ in range(n+3)]
scores=0
stairs.reverse()
def opti_find(pos,stack):
    #print(f"Stair no.{n-pos}")
    if pos>=n: return 0
    stepscore=stairs[pos]
    if stack==2:
        if dp_table[pos][1]:
            res=dp_table[pos][1]
        else:
            res=opti_find(pos+2,1)
            res+=stepscore
            dp_table[pos][1]=res
        return res
    if dp_table[pos][0]:
        res1=dp_table[pos][0]
    else:
        res1=opti_find(pos+1,stack+1)
        res1+=stepscore
        dp_table[pos][0]=res1
    if dp_table[pos][1]:
        res2=dp_table[pos][1]
    else:
        res2=opti_find(pos+2,stack)
        res2+=stepscore
        dp_table[pos][1]=res2
    res=res1 if res1>res2 else res2
    return res
path=opti_find(0,1)
print(path)
