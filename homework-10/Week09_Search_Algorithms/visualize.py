"""生成 PNG 圖：迷宮、過河狀態、八皇后、NPC A*、IC 三種方法。"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from maze_dfs import solve_maze
from river_crossing_bfs import solve_river
from eight_queens_dfs import solve_n_queens
from npc_astar import astar
from ic_routing import compare
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'images';OUT.mkdir(exist_ok=True)
MAZE=[[0,0,1,0,0],[1,0,1,0,1],[0,0,0,0,0],[0,1,1,1,0],[0,0,0,0,0]]
NPC=[[0,0,0,0,0],[0,1,1,1,0],[0,0,0,1,0],[0,1,0,0,0],[0,0,0,1,0]]
IC=[[0]*12 for _ in range(10)]
for r in range(9):IC[r][5]=1

def draw_grid(ax,grid,path,title,start=None,goal=None):
    ax.imshow(grid,cmap='Greys',vmin=0,vmax=1,interpolation='nearest')
    if path:
        ax.plot([p[1] for p in path],[p[0] for p in path],color='#e8590c',linewidth=2.7,marker='o',markersize=3)
    if start is not None:ax.scatter(start[1],start[0],s=100,c='#2b8a3e',marker='s',zorder=4)
    if goal is not None:ax.scatter(goal[1],goal[0],s=110,c='#1971c2',marker='*',zorder=4)
    ax.set_title(title);ax.set_xticks(range(len(grid[0])));ax.set_yticks(range(len(grid)))
    ax.set_xticks([x-.5 for x in range(len(grid[0])+1)],minor=True)
    ax.set_yticks([x-.5 for x in range(len(grid)+1)],minor=True)
    ax.grid(which='minor',color='#adb5bd',linewidth=.5);ax.tick_params(length=0)

def save(name):plt.tight_layout();plt.savefig(OUT/name,dpi=160,bbox_inches='tight');plt.close()

def main():
    fig,ax=plt.subplots(figsize=(6,5));draw_grid(ax,MAZE,solve_maze(MAZE),'Maze DFS',(0,0),(4,4));save('01_maze_dfs.png')
    steps=solve_river();fig,ax=plt.subplots(figsize=(10,4));ax.axis('off')
    names={'起點':'Start','農夫帶狼':'Farmer + Wolf','農夫帶羊':'Farmer + Goat','農夫帶菜':'Farmer + Cabbage','農夫獨自過河':'Farmer alone'}
    text='\n'.join(f'{i}. {names[action]}  {state}' for i,(action,state) in enumerate(steps))
    ax.text(.03,.95,'River crossing BFS (F, W, G, C)',fontsize=15,weight='bold',va='top',transform=ax.transAxes)
    ax.text(.04,.80,text,fontsize=12,va='top',family='monospace',linespacing=1.7,transform=ax.transAxes);save('02_river_bfs.png')
    sol=solve_n_queens()[0];fig,ax=plt.subplots(figsize=(6,6))
    ax.imshow([[(r+c)%2 for c in range(8)] for r in range(8)],cmap='Pastel1',vmin=0,vmax=1)
    for r,c in enumerate(sol):ax.text(c,r,'Q',ha='center',va='center',fontsize=25,weight='bold',color='#212529')
    ax.set_xticks(range(8));ax.set_yticks(range(8));ax.set_title('8 Queens DFS - solution 1 / 92');save('03_eight_queens.png')
    fig,ax=plt.subplots(figsize=(6,5));draw_grid(ax,NPC,astar(NPC,(0,0),(4,4)),'NPC A* shortest path',(0,0),(4,4));save('04_npc_astar.png')
    result=compare(IC,(1,1),(1,10));fig,axes=plt.subplots(1,3,figsize=(16,5))
    for ax,(name,data) in zip(axes,result.items()):draw_grid(ax,IC,data['path'],f'{name}: len={data["length"]}, visited={data["expanded"]}',(1,1),(1,10))
    save('05_ic_routing_comparison.png')
    fig,ax=plt.subplots(figsize=(7,4));names=list(result);vals=[result[k]['expanded'] for k in names]
    bars=ax.bar(names,vals,color=['#4dabf7','#ffa94d','#69db7c']);ax.bar_label(bars)
    ax.set_ylabel('Expanded states');ax.set_title('IC routing search effort (sample grid)');save('06_ic_expanded_comparison.png')
    print('產生 6 張 PNG 圖片於',OUT)
if __name__=='__main__':main()
