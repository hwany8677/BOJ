#기존 코드가 한참 전에 작성된 코드이므로 새로 작성함
#q=d-(a+b)+c
#누적합 코드 재활용때문에 코드 느려짐 (대략 300ms 더 걸림)
input=open(0).readline
def Sn(buf,length): #이거 쓰면 안됐음...다음부턴 의심부터 하자
    S=[buf[0]]
    for k in range(1,length):
        S.append(buf[k]+S[k-1])
    return S
n,m=map(int,input().split())
buf=[]
for _ in range(n):
    buf.append(list(map(int,input().split())))
cusum=[]
to_add=[]
for i in range(n):
    if i==0:
        to_add=Sn(buf[i],n)
        cusum.append(to_add)
    else:
        cusum.append(to_add.copy())
        to_add=Sn(buf[i],n)
        prev=0
        for j in range(n): 
            prev=cusum[i-1][j]
            cusum[i][j]=prev+to_add[j]
for _ in range(m):
    x1,y1,x2,y2=map(int,input().split())
    d,a,b,c=0,0,0,0
    if x1==x2 and y1==y2: print(buf[x1-1][y1-1]) #같은 위치
    else:
        #dp테이블이 0으로 시작 안해서 이 뻘짓을 해줘야함
        d=cusum[x2-1][y2-1]
        a=cusum[x2-1][y1-2] if y1-2>-1 else 0
        b=cusum[x1-2][y2-1] if x1-2>-1 else 0
        c=cusum[x1-2][y1-2] if x1-2>-1 and y1-2>-1 else 0
        q_res=d-(a+b)+c
        print(q_res)