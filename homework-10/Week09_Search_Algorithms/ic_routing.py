"""IC 格點繞線：Lee(BFS)、A*、Hadlock；單一 net、四方向、單位線長。"""
from collections import deque
import heapq
from itertools import count
Point=tuple[int,int]
DIRECTIONS=((1,0),(0,1),(-1,0),(0,-1))

def _validate(grid,start,goal):
    if not grid or not grid[0] or any(len(r)!=len(grid[0]) for r in grid):raise ValueError('網格必須是非空矩形')
    rows,cols=len(grid),len(grid[0])
    def ok(p):return 0<=p[0]<rows and 0<=p[1]<cols and grid[p[0]][p[1]]==0
    return ok(start) and ok(goal)

def _adj(grid,p):
    for dr,dc in DIRECTIONS:
        q=(p[0]+dr,p[1]+dc)
        if 0<=q[0]<len(grid) and 0<=q[1]<len(grid[0]) and grid[q[0]][q[1]]==0:yield q

def _path(prev,goal):
    if goal not in prev:return []
    result=[];p=goal
    while p is not None:result.append(p);p=prev[p]
    return result[::-1]

def lee(grid,start,goal):
    if not _validate(grid,start,goal):return [],0
    q=deque([start]);prev={start:None};expanded=0
    while q:
        p=q.popleft();expanded+=1
        if p==goal:break
        for nxt in _adj(grid,p):
            if nxt not in prev:prev[nxt]=p;q.append(nxt)
    return _path(prev,goal),expanded

def astar_route(grid,start,goal):
    if not _validate(grid,start,goal):return [],0
    h=lambda p:abs(p[0]-goal[0])+abs(p[1]-goal[1])
    ticket=count();pq=[(h(start),next(ticket),start)];dist={start:0};prev={start:None};expanded=0
    while pq:
        f,_,p=heapq.heappop(pq)
        if f!=dist[p]+h(p):continue
        expanded+=1
        if p==goal:break
        for nxt in _adj(grid,p):
            nd=dist[p]+1
            if nd<dist.get(nxt,float('inf')):
                dist[nxt]=nd;prev[nxt]=p;heapq.heappush(pq,(nd+h(nxt),next(ticket),nxt))
    return _path(prev,goal),expanded

def hadlock(grid,start,goal):
    """0-1 BFS：朝目標遠離一步的 detour 成本為 1，其餘為 0；同成本按先到順序。"""
    if not _validate(grid,start,goal):return [],0
    h=lambda p:abs(p[0]-goal[0])+abs(p[1]-goal[1])
    q=deque([start]);detours={start:0};prev={start:None};expanded=0
    while q:
        p=q.popleft();expanded+=1
        if p==goal:break
        for nxt in _adj(grid,p):
            extra=int(h(nxt)>h(p));nd=detours[p]+extra
            if nd<detours.get(nxt,float('inf')):
                detours[nxt]=nd;prev[nxt]=p
                if extra:q.append(nxt)
                else:q.appendleft(nxt)
    return _path(prev,goal),expanded

ALGORITHMS={'Lee BFS':lee,'A*':astar_route,'Hadlock':hadlock}

def compare(grid,start,goal):
    import time
    result={}
    for name,fn in ALGORITHMS.items():
        t0=time.perf_counter();path,expanded=fn(grid,start,goal)
        result[name]={'path':path,'length':len(path)-1 if path else None,'expanded':expanded,'elapsed_ms':(time.perf_counter()-t0)*1000}
    return result

if __name__=='__main__':
    grid=[[0]*12 for _ in range(10)]
    for r in range(9):grid[r][5]=1
    for name,data in compare(grid,(1,1),(1,10)).items():print(name,data)
