#먼저 4분할을 한 다음 각 구역을 확인하고 진입
n,r,c=map(int,input().split())
start_coord=(2**n-1,2**n-1)
end_tile_num=2**(2*n)-1
def find(coord,num):
    coordR=coord[0]
    coordC=coord[1]
    if (coordR-1,coordC-1)==(r,c): return num-3
    elif (coordR-1,coordC)==(r,c): return num-2
    elif (coordR,coordC-1)==(r,c): return num-1
    else: return num
def divConq(btmrt_coord,btmrt_num,n):
    if n==1: return find(btmrt_coord,btmrt_num)
    coordR=btmrt_coord[0]
    coordC=btmrt_coord[1]
    btmrt_coord_list=[(coordR-2**(n-1),coordC-2**(n-1)),(coordR-2**(n-1),coordC),(coordR,coordC-2**(n-1)),btmrt_coord]
    btmrt_num_list=[btmrt_num-(2**(2*(n-1)))*i for i in range(3,-1,-1)]
    to_go=0
    for i in range(4):
        coord=btmrt_coord_list[i]
        a=coord[0]-2**(n-1)+1; x=coord[1]-2**(n-1)+1
        b=coord[0];            y=coord[1]
        if a<=r<=b and x<=c<=y: 
            to_go=i
    if to_go==4: return btmrt_num
    else: return divConq(btmrt_coord_list[to_go],btmrt_num_list[to_go],n-1)
res=divConq(start_coord,end_tile_num,n)
print(res)