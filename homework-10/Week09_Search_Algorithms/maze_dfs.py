"""迷宮老鼠：DFS + 回溯，座標為 (row, col)。"""
from typing import List, Tuple
Point = Tuple[int, int]

def solve_maze(grid: List[List[int]], start: Point=(0,0), goal: Point|None=None) -> List[Point]:
    if not grid or not grid[0] or any(len(row)!=len(grid[0]) for row in grid):
        raise ValueError("迷宮必須是非空矩形")
    rows, cols = len(grid), len(grid[0]); goal = goal if goal is not None else (rows-1, cols-1)
    def valid(p): return 0<=p[0]<rows and 0<=p[1]<cols and grid[p[0]][p[1]]==0
    if not valid(start) or not valid(goal): return []
    visited=set(); path=[]
    def dfs(pos):
        visited.add(pos); path.append(pos)
        if pos==goal: return True
        for dr,dc in ((1,0),(0,1),(-1,0),(0,-1)):
            nxt=(pos[0]+dr,pos[1]+dc)
            if valid(nxt) and nxt not in visited and dfs(nxt): return True
        path.pop(); return False
    return path.copy() if dfs(start) else []

if __name__=='__main__':
    grid=[[0,0,1,0,0],[1,0,1,0,1],[0,0,0,0,0],[0,1,1,1,0],[0,0,0,0,0]]
    print('DFS 路徑:',solve_maze(grid))
