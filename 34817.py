#i번째가 (i+1)번째보다 작다 -> 넘어감
#i번째가 (i+1)번째보다 크다 -> 차이가 k보다 작으면 넘어감, k보다 크면 즉시 NO
#한번 리스트 돌고 특이사항 없으면 YES출력
n,k=map(int,input().split())
a=list(map(int,input().split()))
for i in range(n-1):
    diff=abs(a[i]-a[i+1])
    if a[i]>a[i+1]:
        if diff>k: 
            print("NO")
            exit(0)
print("YES")