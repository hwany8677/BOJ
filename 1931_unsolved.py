input=open(0).readline
n=int(input())
start_exists=[]
schedule=[]
schedule_gap=[]
for _ in range(n):
    start,end=map(int,input().split())
    schedule.append((start,end))
    schedule_gap.append(end-start)
    start_exists.append(start)
start_exists.append(end+1)
sort_pair=list(zip(schedule,schedule_gap))
sort_pair.sort(key=lambda x: x[0])
# schedule=[sc for sc, sch in sort_pair]
# schedule_gap=[sch for sc, sch in sort_pair]
# schedule.sort()
i=0
while(1):
    anchor=sort_pair[i]
    