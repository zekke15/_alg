"""IC 單層格點繞線示範：Lee(BFS)、Dijkstra、A*、多線路順序繞線與 rip-up/reroute。

每格可視為佈線 track。# 是障礙，空格可通行；不同 net 不可共用格子。
此為教學模型，不是完整工業 EDA（無多金屬層、via、DRC/時序約束）。
"""
from collections import deque
from heapq import heappush, heappop
from itertools import count

ROWS, COLS = 11, 19
OBSTACLES = {(r, 9) for r in range(ROWS) if r not in (2, 8)} | {
    (3, c) for c in range(3, 7)
} | {(7, c) for c in range(12, 16)}
NETS = [
    ('A', (1, 1), (9, 17)),
    ('B', (9, 1), (1, 17)),
    ('C', (5, 1), (5, 17)),
]
DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def adjacent(cell):
    r, c = cell
    for dr, dc in DIRECTIONS:
        p = (r + dr, c + dc)
        if 0 <= p[0] < ROWS and 0 <= p[1] < COLS:
            yield p


def search(start, goal, blocked=None, method='astar', costs=None):
    """回傳 (path, visited_count, total_cost)，無解則 (None, count, None)。
    costs 指定進入某格的非負額外成本；BFS 僅支援全等成本。
    """
    blocked = set(OBSTACLES if blocked is None else blocked)
    costs = costs or {}
    if method not in ('bfs', 'dijkstra', 'astar'):
        raise ValueError('method 必須是 bfs/dijkstra/astar')
    if method == 'bfs' and any(v != 0 for v in costs.values()):
        raise ValueError('BFS 僅適用等權成本，請選 Dijkstra 或 A*')
    if any(v < 0 for v in costs.values()):
        raise ValueError('Dijkstra/A* 不支援負權重')
    if start in blocked or goal in blocked:
        return None, 0, None
    if method == 'bfs':
        queue = deque([start])
        parent = {start: None}
        while queue:
            u = queue.popleft()
            if u == goal:
                break
            for v in adjacent(u):
                if v not in blocked and v not in parent:
                    parent[v] = u
                    queue.append(v)
        expanded = len(parent)
        if goal not in parent:
            return None, expanded, None
        path = [goal]
        while parent[path[-1]] is not None:
            path.append(parent[path[-1]])
        path.reverse()
        return path, expanded, len(path) - 1
    serial = count()
    def heuristic(p):
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1]) if method == 'astar' else 0
    heap = [(heuristic(start), 0, next(serial), start)]
    distance = {start: 0}
    parent = {start: None}
    expanded = 0
    while heap:
        _, g, _, u = heappop(heap)
        if g != distance[u]:
            continue
        expanded += 1
        if u == goal:
            path = [goal]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1], expanded, g
        for v in adjacent(u):
            if v in blocked:
                continue
            tentative = g + 1 + costs.get(v, 0)
            if tentative < distance.get(v, float('inf')):
                distance[v] = tentative
                parent[v] = u
                heappush(heap, (tentative + heuristic(v), tentative, next(serial), v))
    return None, expanded, None


def route_nets(nets=NETS, method='astar'):
    """依給定 net 順序繞線；已佔用格子與所有其他 net 的端點都禁止通行。"""
    occupied = set()
    endpoints = {point for _, s, t in nets for point in (s, t)}
    routed = {}
    for name, start, goal in nets:
        forbidden = set(OBSTACLES) | occupied | (endpoints - {start, goal})
        path, _, _ = search(start, goal, forbidden, method)
        if path is not None:
            routed[name] = path
            occupied.update(path)
    return routed


def reroute(nets=NETS, method='astar'):
    """rip-up/reroute 教學版：全部拆線，測試不同連線順序，保留成功最多、總線長最短的方案。"""
    from itertools import permutations
    best_routes, best_order, best_score = {}, (), (-1, float('inf'))
    for ordering in permutations(nets):
        routes = route_nets(ordering, method)
        length = sum(len(p) - 1 for p in routes.values())
        score = (len(routes), -length)
        if score > best_score:
            best_routes, best_order, best_score = routes, tuple(n[0] for n in ordering), score
    return best_routes, best_order


def draw(routes=None):
    board = [['.' for _ in range(COLS)] for _ in range(ROWS)]
    for r, c in OBSTACLES:
        board[r][c] = '#'
    for name, s, t in NETS:
        for r, c in (s, t):
            board[r][c] = name.lower()
    for name, path in (routes or {}).items():
        for r, c in path[1:-1]:
            board[r][c] = name
    return '\n'.join(''.join(row) for row in board)


if __name__ == '__main__':
    print('單一線路 A 在相同障礙圖上的比較：')
    _, start, goal = NETS[0]
    for method in ('bfs', 'dijkstra', 'astar'):
        path, visited, cost = search(start, goal, method=method)
        print(f'{method:8s} 長度={len(path)-1 if path else "無解"}, 搜尋節點={visited}, 成本={cost}')
    basic = route_nets()
    improved, order = reroute()
    print('\n依原順序 A→B→C：', list(basic), '成功數', len(basic))
    print('全部拆線再依不同順序重繞：', order, '成功數', len(improved))
    print(draw(improved))
