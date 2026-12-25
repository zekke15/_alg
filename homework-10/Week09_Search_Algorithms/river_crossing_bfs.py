"""狼羊菜過河：BFS 求最少渡河次數。狀態 (農夫, 狼, 羊, 菜)，0 左岸、1 右岸。"""
from collections import deque
State=tuple[int,int,int,int]
LABELS={None:'農夫獨自過河',1:'農夫帶狼',2:'農夫帶羊',3:'農夫帶菜'}

def safe(s: State)->bool:
    f,w,g,c=s
    return not ((w==g!=f) or (g==c!=f))

def neighbors(s: State):
    f=s[0]
    for item in (None,1,2,3):
        if item is not None and s[item]!=f: continue
        t=list(s);t[0]=1-f
        if item is not None:t[item]=1-t[item]
        nxt=tuple(t)
        if safe(nxt):yield nxt,LABELS[item]

def solve_river():
    start=(0,0,0,0);goal=(1,1,1,1)
    q=deque([start]);prev={start:(None,None)}
    while q:
        s=q.popleft()
        if s==goal:break
        for nxt,action in neighbors(s):
            if nxt not in prev:prev[nxt]=(s,action);q.append(nxt)
    if goal not in prev:return []
    result=[];cur=goal
    while cur!=start:
        parent,action=prev[cur];result.append((action,cur));cur=parent
    result.reverse();return [("起點",start)]+result

if __name__=='__main__':
    for i,(action,state) in enumerate(solve_river()):print(f'{i}. {action}: {state}')
