"""pytest 自動化測試：正確性、最短路徑、不可達、輸入邊界。"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pytest
from maze_dfs import solve_maze
from river_crossing_bfs import solve_river,safe,neighbors
from eight_queens_dfs import solve_n_queens
from npc_astar import astar
from ic_routing import lee,astar_route,hadlock,compare

def valid_path(grid,path,start,goal):
    assert path and path[0]==start and path[-1]==goal
    for r,c in path:assert grid[r][c]==0
    for a,b in zip(path,path[1:]):assert abs(a[0]-b[0])+abs(a[1]-b[1])==1

def test_maze_path():
    g=[[0,0,1],[1,0,0],[0,0,0]];valid_path(g,solve_maze(g),(0,0),(2,2))
def test_maze_unreachable():assert solve_maze([[0,1],[1,0]])==[]
def test_maze_start_goal():assert solve_maze([[0]],(0,0),(0,0))==[(0,0)]
def test_maze_bad_grid():
    with pytest.raises(ValueError):solve_maze([[0],[0,0]])
def test_river_minimal_and_safe():
    steps=solve_river();assert len(steps)-1==7
    assert steps[0][1]==(0,0,0,0) and steps[-1][1]==(1,1,1,1)
    for (_,old),(_,new) in zip(steps,steps[1:]):
        assert safe(new) and new in [state for state,_ in neighbors(old)]
def test_queens_92():assert len(solve_n_queens(8))==92
def test_queens_unique_valid():
    sols=solve_n_queens(8);assert len(set(sols))==92
    for sol in sols:
        assert len(set(sol))==8
        assert len({r-c for r,c in enumerate(sol)})==8
        assert len({r+c for r,c in enumerate(sol)})==8
def test_queens_small():assert solve_n_queens(1)==[(0,)] and solve_n_queens(2)==[]
def test_queens_bad_n():
    with pytest.raises(ValueError):solve_n_queens(0)
def test_npc_shortest():
    g=[[0,0,0],[1,1,0],[0,0,0]];path=astar(g,(0,0),(2,0));valid_path(g,path,(0,0),(2,0));assert len(path)-1==6
def test_npc_unreachable():assert astar([[0,1],[1,0]],(0,0),(1,1))==[]
def test_npc_invalid():assert astar([[1]],(0,0),(0,0))==[]
@pytest.mark.parametrize('fn',[lee,astar_route,hadlock])
def test_ic_optimal(fn):
    g=[[0]*7 for _ in range(5)]
    for r in range(4):g[r][3]=1
    path,expanded=fn(g,(0,0),(0,6));valid_path(g,path,(0,0),(0,6));assert len(path)-1==14 and expanded>0
@pytest.mark.parametrize('fn',[lee,astar_route,hadlock])
def test_ic_no_route(fn):assert fn([[0,1],[1,0]],(0,0),(1,1))[0]==[]
@pytest.mark.parametrize('fn',[lee,astar_route,hadlock])
def test_ic_same_cell(fn):assert fn([[0]],(0,0),(0,0))[0]==[(0,0)]
def test_ic_comparison():
    g=[[0]*5 for _ in range(5)];data=compare(g,(0,0),(4,4))
    assert set(data)=={'Lee BFS','A*','Hadlock'}
    assert all(v['length']==8 for v in data.values())
