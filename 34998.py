input=open(0).readline
n=int(input())
for _ in range(n):
    x=int(input())
    exp=input().rstrip().split()
    sigma=0
    to_continue=False
    for num in exp:
        if num=='!':
            to_continue=True
            break
        if num.isnumeric(): sigma+=int(num)
        if sigma>9: 
            to_continue=True
            break
    if to_continue: 
        print('!')
        continue
    else: print(sigma)