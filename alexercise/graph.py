import sys

def dijkstra(n, m, edges, start, end):
    grid=[[float('inf')]*(n+1) for _ in range(n+1)]
    for p1,p2,val in edges:
        grid[p1][p2]=val
    visited=[0]*(n+1)
    min_dist=[float('inf')]*(n+1)
    min_dist[start]=0

    for i in range(1,n+1):
        min_val=float('inf')
        cur=-1

        for j in range(1,n+1):
            if not visited[j] and min_dist[j]<min_val:
                min_val=min_dist[j]
                cur=j
            
        if cur==-1:
            break
        visited[cur]=1

        for j in range(1,n+1):
            if not visited[j] and grid[cur][j]!=float('inf') and min_dist[j]>grid[cur][j]+min_dist[cur]:
                min_dist[j]=grid[cur][j]+min_dist[cur]

    return -1 if min_dist[end]==float('inf') else min_dist[end]



if __name__ == "__main__":
    input=sys.stdin.read
    data=input().split()
    index=2
    n,m=int(data[0]),int(data[1])
    edges=[]
    index=2
    for _ in range(m):
        p1=int(data[index])
        p2=int(data[index+1])
        val=int(data[index+2])
        edges.append((p1,p2,val))
        index+=3

    start=1
    end=n
    print(dijkstra(n,m,edges,start,end))



#堆优化的版本
import heapq

class Edge:
    def __init__(self,to,val):
        self.to=to
        self.val=val

def dij(n,edges,start,end):
    grid=[[]for _ in range(n+1)]
    for p1,p2,val in edges:
        grid[p1].append(Edge(p2,val))

    min_dist=[float('inf')]*(n+1)
    visited=[0]*(n+1)
    pq=[]
    heapq.heappush(pq,(0,start))
    min_dist[start]=0

    while pq:
        cur_dist,cur_node=heapq.heappop(pq)
        if visited[cur_node]:
            continue
        visited[cur_node]=1
        for edge in grid[cur_node]:
            if not visited[edge.to] and edge.val+cur_dist<min_dist[edge.to]:
                min_dist[edge.to]=edge.val+cur_dist
                heapq.heappush(pq,(min_dist[edge.to],edge.to))
    return -1 if min_dist[end]==float('inf') else min_dist[end]



n,m=map(int,input().split())
edges=[tuple(map(int,input().split()))for _ in range(m)]
start=1
end=n
print(dij(n,edges,start,end))




#参考ubc
import heapq

class Edge:
    def __init__(self, to, val):
        self.to = to
        self.val = val

def dij(n, edges, start, end):
    grid = [[] for _ in range(n + 1)]
    for p1, p2, val in edges:
        grid[p1].append(Edge(p2, val))

    best_cost = {}  # 保存当前找到的最小代价
    pq = [(0, start)]

    while pq:
        cur_dist, cur_node = heapq.heappop(pq)

        if cur_node ==end:
            return cur_dist
        

        for edge in grid[cur_node]:
            if edge.to not in best_cost or cur_dist + edge.val<best_cost[edge.to]:
                best_cost[edge.to]=cur_dist + edge.val
                heapq.heappush(pq, (cur_dist + edge.val, edge.to))

    return -1


n,m=map(int,input().split())
edges=[tuple(map(int,input().split()))for _ in range(m)]
start=1
end=n
print(dij(n,edges,start,end))



#bellman
import sys

def bellman(n,edges):
    min_dist=[float('inf')]*(n+1)
    min_dist[1]=0
    for i in range(1,n):
        updated=False
        for edge in edges:
            fro=edge[0]
            to=edge[1]
            val=edge[2]
            if min_dist[fro]!=float('inf') and min_dist[to] > min_dist[fro] + val:
                min_dist[to]=min_dist[fro]+val
                updated=True
        if not updated:
            break

    return -1 if min_dist[n] ==float('inf') else min_dist[n]



data=sys.stdin.read().split()
n,m=int(data[0]),int(data[1])
edges=[]
index=2
for _ in range(m):
    p1=int(data[index])
    p2=int(data[index+1])
    val=int(data[index+2])
    edges.append([p1,p2,val])
    index+=3
res = bellman(n, edges)
print(res if res != -1 else "unconnected")


#que ue优化的bellman
import sys
import collections

def bellman(n,edges):
    min_dist=[float('inf')]*(n+1)
    min_dist[1]=0
    visited=[0]*(n+1)
    que=collections.deque([1])
    visited[1]=1
    while que:
        cur=que.popleft()
        visited[cur]=0
        for p2,val in edges[cur]:
            
            if min_dist[p2]>min_dist[cur]+val:
                min_dist[p2]=min_dist[cur]+val
                if(visited[p2]==0):
                    que.append(p2)
                    visited[p2]=1


            

    return -1 if min_dist[n] ==float('inf') else min_dist[n]



data=sys.stdin.read().split()
n,m=int(data[0]),int(data[1])
edges=[[]for _ in range(n+1)]
index=2
for _ in range(m):
    p1=int(data[index])
    p2=int(data[index+1])
    val=int(data[index+2])
    edges[p1].append([p2,val])
    index+=3
res = bellman(n, edges)
print(res if res != -1 else "unconnected")





#判断负权环
import sys
import collections
def bellman(n,edges):
    que=collections.deque([1])
    min_dist=[float('inf')]*(n+1)
    visited=[0]*(n+1)
    min_dist[1]=0
    visited[1]=1
    count=[0]*(n+1)

    while(que):
        cur=que.popleft()
        visited[cur]=0
        for p2,val in edges[cur]:
            if min_dist[p2]>min_dist[cur]+val:
                min_dist[p2]=min_dist[cur]+val
                if visited[p2]==0:
                    que.append(p2)
                    visited[p2]=1
                    count[p2]+=1
                    if count[p2]>=n:
                        return 'circle'


    if min_dist[n] == float('inf'):
        return 'unconnected'
    return min_dist[n]  


            


data=sys.stdin.read().split()
n,m=int(data[0]),int(data[1])
index=2
edges=[[]for _ in range(n+1)]
for _ in range(m):
    p1=int(data[index])
    p2=int(data[index+1])
    val=int(data[index+2])
    edges[p1].append([p2,val])
    index+=3
print(bellman(n,edges))

#A*
import sys
import heapq
moves=[(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]

def herustic(a,b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5

def Astar(start,end):
    (a1,a2)=start
    (b1,b2)=end
    que=[(herustic(start,end),start)]
    step={start:0}
    while que:
        d,cur=heapq.heappop(que)
        (c1,c2)=cur
        if cur==end:
            return step[(c1,c2)]
        for i in range(8):
            d1=c1+moves[i][0]
            d2=c2+moves[i][1]
            next=(d1,d2)
            if 1<=d1<=1000 and 1<=d2<=1000:
                step_new=step[(c1,c2)]+1
                if step_new<step.get((d1,d2),float('inf')):
                    step[(d1,d2)]=step_new
                    heapq.heappush(que,(herustic(next,end)+step[next],next))
    return False



n=int(input())
for _ in range(n):
    a1,a2,b1,b2=map(int,input().split())
    print(Astar((a1,a2),(b1,b2)))

