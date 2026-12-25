"""一鍵執行五題並顯示比較表。"""
from maze_dfs import solve_maze
from river_crossing_bfs import solve_river
from eight_queens_dfs import solve_n_queens
from npc_astar import astar
from ic_routing import compare
from visualize import MAZE,NPC,IC

def main():
    print('【1】迷宮 DFS:',solve_maze(MAZE))
    steps=solve_river();print('【2】狼羊菜 BFS：',len(steps)-1,'次過河')
    for i,(action,state) in enumerate(steps):print(f'    {i}. {action} -> {state}')
    solutions=solve_n_queens();print('【3】八皇后 DFS：',len(solutions),'組解；第一組：',solutions[0])
    path=astar(NPC,(0,0),(4,4));print('【4】NPC A*：',len(path)-1,'步；路徑：',path)
    print('【5】IC routing:')
    for name,v in compare(IC,(1,1),(1,10)).items():
        print(f'    {name:10s} | 線長={v["length"]:2d} | 展開節點={v["expanded"]:3d} | 時間={v["elapsed_ms"]:.3f} ms')
if __name__=='__main__':main()
