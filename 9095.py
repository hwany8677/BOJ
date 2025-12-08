#점화식으로 됨
input=open(0).readline
precalc=[0,1,2,4,7,13,24,44,81,149,274]
for _ in range(int(input())):
    n=int(input())
    print(precalc[n])