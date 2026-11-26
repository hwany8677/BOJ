n=int(input())
dp=[0]*(1001)
dp[1],dp[2],dp[3]=1,2,3
def sol(n):
    if dp[n]: return dp[n]
    else:
        sol_2=sol(n-2)
        sol_1=sol(n-1)
        dp[n]=sol_2+sol_1
        return dp[n]
res=sol(n)
print(res%10007)