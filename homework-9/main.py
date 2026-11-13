"""一次執行五題。"""
from maze_dfs import MAZE, dfs_maze, draw_path as draw_maze
from river_bfs import START, bfs_river, banks
from eight_queens import solve_queens, draw_board
from npc_astar import MAP, astar, draw_path as draw_npc
from ic_routing import NETS, search, route_nets, reroute, draw


def main():
    print('\n========== 1. 老鼠走迷宮 DFS ==========')
    path, visited = dfs_maze(MAZE)
    print(draw_maze(MAZE, path))
    print('步數:', len(path) - 1 if path else '無解', '探索格數:', visited)

    print('\n========== 2. 狼羊菜過河 BFS ==========')
    steps = bfs_river()
    print('起始:', banks(START))
    for i, (action, old, new) in enumerate(steps or [], 1):
        direction = '左→右' if old[0] == 0 else '右→左'
        print(f'{i}. {action} {direction} | {banks(new)}')
    print('最少航次:', len(steps) if steps is not None else '無解')

    print('\n========== 3. 八皇后 DFS ==========')
    solutions = solve_queens()
    print(draw_board(solutions[0]))
    print('所有合法解:', len(solutions))

    print('\n========== 4. NPC 找玩家 A* ==========')
    path, expanded = astar(MAP)
    print(draw_npc(MAP, path))
    print('最短步數:', len(path) - 1 if path else '無解', '擴展節點:', expanded)

    print('\n========== 5. IC 格點繞線 ==========')
    _, start, goal = NETS[0]
    for method in ('bfs', 'dijkstra', 'astar'):
        path, visited, cost = search(start, goal, method=method)
        print(f'{method:8s} 長度={len(path)-1 if path else "無解"}, 搜尋節點={visited}, 成本={cost}')
    basic = route_nets()
    improved, order = reroute()
    print('預設順序成功:', len(basic), '/', len(NETS))
    print('拆線重繞成功:', len(improved), '/', len(NETS), '順序:', order)
    print(draw(improved))


if __name__ == '__main__':
    main()
