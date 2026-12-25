"""NPC 尋路：A*，四方向、每步成本 1、曼哈頓啟發式。"""
import heapq
from itertools import count
Point=tuple[int,int]

def astar(grid:list[list[int]],start:Point,goal:Point)->list[Point]:
    if not grid or not grid[0] or any(len(r)!=len(grid[0]) for r in grid):raise ValueError('地圖必須是非空矩形')
    rows,cols=len(grid),len(grid[0])
    def valid(p):return 0<=p[0]<rows and 0<=p[1]<cols and grid[p[0]][p[1]]==0
    if not valid(start) or not valid(goal):return []
    h=lambda p:abs(p[0]-goal[0])+abs(p[1]-goal[1])
    order=count();pq=[(h(start),next(order),start)];cost={start:0};parent={start:None}
    while pq:
        f,_,cur=heapq.heappop(pq)
        if f!=cost[cur]+h(cur):continue
        if cur==goal:
            path=[]
            while cur is not None:path.append(cur);cur=parent[cur]
            return path[::-1]
        for dr,dc in ((1,0),(0,1),(-1,0),(0,-1)):
            nxt=(cur[0]+dr,cur[1]+dc)
            if not valid(nxt):continue
            new=cost[cur]+1
            if new<cost.get(nxt,float('inf')):
                cost[nxt]=new;parent[nxt]=cur;heapq.heappush(pq,(new+h(nxt),next(order),nxt))
    return []

if __name__=='__main__':
    grid=[[0,0,0,0,0],[0,1,1,1,0],[0,0,0,1,0],[0,1,0,0,0],[0,0,0,1,0]]
    print('A* 最短路徑:',astar(grid,(0,0),(4,4)))
