n,coupon=input().split()
a=int(input())
n=int(n)
if coupon.isnumeric():
    print(coupon if a<=int(coupon) else -1)
    exit(0)
coupon=list(coupon)
jujak_coupon=''
for i in range(n):
    if coupon[i]=='?': 
        jujak_coupon+='9'
    else:
        jujak_coupon+=coupon[i]
jujak_coupon=int(jujak_coupon)
print(jujak_coupon if a<=jujak_coupon else -1)