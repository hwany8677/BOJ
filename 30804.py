input=open(0).readline
n=int(input())
S=list(map(int,input().split()))
if n==1:
    print(1)
    exit(0)
fruits=[0 for _ in range(10)]
window_size=2
mx=0
start,end=0,window_size-1
fruits[S[start]]+=1
fruits[S[end]]+=1
while(1):
    count=0
    start_num=S[start]
    end_num=S[end]
    #fruits[S[end]]+=1
    #print(f"start={start}, end={end}")
    #print(fruits)
    #print(f"Probing on: {S[start:end+1]}")
    for fruit in fruits:
        if fruit: count+=1
    if count<=2: 
        mx=window_size if window_size>mx else mx
        window_size+=1
        end+=1
        if end==n: break
        fruits[S[end]]+=1
    else: 
        window_size-=1
        fruits[S[start]]-=1
        start+=1
    #window_size=end-start+1 if end-start+1>window_size else window_size
print(mx)
