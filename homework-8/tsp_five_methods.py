"""旅行推銷員問題：2-opt、爬山、模擬退火、梯度下降、貪婪法。
執行：python tsp_five_methods.py
梯度下降需要 numpy：python -m pip install numpy
"""
import math
import random

# 可以自行修改城市座標。城市 0 固定作為出發點，最後回到城市 0。
CITIES = [(0, 0), (2, 6), (5, 2), (6, 7), (8, 3), (1, 9), (9, 9), (3, 4)]
SEED = 42


def distance_matrix(cities):
    return [[math.dist(a, b) for b in cities] for a in cities]


def tour_length(tour, dist):
    return sum(dist[tour[k]][tour[(k + 1) % len(tour)]] for k in range(len(tour)))


def validate_tour(tour, n):
    assert len(tour) == n and sorted(tour) == list(range(n)) and tour[0] == 0, tour


def greedy(dist):
    """最近鄰貪婪法，從城市 0 出發。"""
    unvisited = set(range(1, len(dist)))
    route = [0]
    while unvisited:
        nxt = min(unvisited, key=lambda j: (dist[route[-1]][j], j))
        route.append(nxt)
        unvisited.remove(nxt)
    return route


def two_opt(dist, initial=None):
    """2-opt 改良法：持續反轉片段，直到找不到更短的路線。"""
    route = list(initial if initial is not None else greedy(dist))
    n = len(route)
    while True:
        best_length = tour_length(route, dist)
        best = None
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                trial = route[:i] + route[i:j + 1][::-1] + route[j + 1:]
                cost = tour_length(trial, dist)
                if cost < best_length - 1e-10:
                    best_length, best = cost, trial
        if best is None:
            return route
        route = best


def hill_climbing(dist, restarts=25, seed=SEED):
    """爬山法：交換兩座城市的位置，只接受更好的解；多次隨機重啟。"""
    rng = random.Random(seed)
    n = len(dist)
    best_global = greedy(dist)
    for restart in range(restarts):
        current = greedy(dist) if restart == 0 else [0] + rng.sample(range(1, n), n - 1)
        while True:
            current_length = tour_length(current, dist)
            next_route, next_length = None, current_length
            for i in range(1, n):
                for j in range(i + 1, n):
                    candidate = current.copy()
                    candidate[i], candidate[j] = candidate[j], candidate[i]
                    cand_length = tour_length(candidate, dist)
                    if cand_length < next_length - 1e-10:
                        next_route, next_length = candidate, cand_length
            if next_route is None:
                break
            current = next_route
        if tour_length(current, dist) < tour_length(best_global, dist):
            best_global = current.copy()
    return best_global


def simulated_annealing(dist, seed=SEED, steps=25000, start_temp=15.0, end_temp=0.001):
    """模擬退火：2-opt 鄰域；以 exp(-Δ/T) 的機率接受較差路線。"""
    rng = random.Random(seed)
    n = len(dist)
    current = [0] + rng.sample(range(1, n), n - 1)
    cur_cost = tour_length(current, dist)
    best, best_cost = current.copy(), cur_cost
    for step in range(steps):
        t = start_temp * (end_temp / start_temp) ** (step / max(1, steps - 1))
        i, j = sorted(rng.sample(range(1, n), 2))
        candidate = current[:i] + current[i:j + 1][::-1] + current[j + 1:]
        candidate_cost = tour_length(candidate, dist)
        delta = candidate_cost - cur_cost
        if delta <= 0 or rng.random() < math.exp(-delta / t):
            current, cur_cost = candidate, candidate_cost
            if cur_cost < best_cost:
                best, best_cost = current.copy(), cur_cost
    return best


def decode_assignment(p):
    """將連續機率矩陣解碼成不重複的城市排列；固定第 0 步到城市 0。

    使用位元遮罩動態規劃，最大化各位置的 log 機率和（非 TSP 路徑最佳化）。
    """
    import numpy as np
    n = p.shape[0]
    memo = {}
    def dp(k, mask):
        if k == n:
            return (0.0, ())
        key = (k, mask)
        if key in memo:
            return memo[key]
        best_score = -float('inf')
        best_suffix = ()
        for city in range(1, n):
            if not (mask & (1 << city)):
                tail_score, tail = dp(k + 1, mask | (1 << city))
                score = math.log(max(float(p[k, city]), 1e-300)) + tail_score
                if score > best_score:
                    best_score, best_suffix = score, (city,) + tail
        memo[key] = (best_score, best_suffix)
        return memo[key]
    return [0] + list(dp(1, 1)[1])


def gradient_descent(dist, seed=SEED, iterations=4000, lr=0.08, penalty=12.0):
    """梯度下降 TSP：softmax 連續鬆弛 + 欄約束懲罰 + Adam + 排列解碼。

    P[k,i] = 第 k 步走城市 i 的機率，row-softmax 保證每列和為 1。
    目標 = sum_k P[k] D P[k+1]^T + λ sum_i (sum_k P[k,i]-1)^2。
    第 0 步固定是城市 0，其他步不允許城市 0。
    """
    try:
        import numpy as np
    except ImportError as exc:
        raise RuntimeError('梯度下降法需要 numpy；請執行 python -m pip install numpy') from exc
    d = np.array(dist, dtype=float)
    n = len(dist)
    rng = np.random.default_rng(seed)
    z = rng.normal(scale=0.3, size=(n - 1, n - 1))
    m = np.zeros_like(z)
    v = np.zeros_like(z)
    best = greedy(dist)
    best_cost = tour_length(best, dist)
    for t in range(1, iterations + 1):
        shifted = z - z.max(axis=1, keepdims=True)
        exp_z = np.exp(shifted)
        p_mid = exp_z / exp_z.sum(axis=1, keepdims=True)
        p = np.zeros((n, n))
        p[0, 0] = 1.0
        p[1:, 1:] = p_mid
        # E[路線長度] 對 P[k,i] 的梯度，包括來自前一步與下一步的邊。
        grad_p = np.roll(p, 1, axis=0) @ d + np.roll(p, -1, axis=0) @ d.T
        col_error = p.sum(axis=0) - 1.0
        grad_p += 2.0 * penalty * col_error[None, :]
        gp = grad_p[1:, 1:]
        grad_z = p_mid * (gp - (gp * p_mid).sum(axis=1, keepdims=True))
        # Adam 更新（梯度下降的自適應步長變體）
        m = 0.9 * m + 0.1 * grad_z
        v = 0.999 * v + 0.001 * grad_z * grad_z
        mhat = m / (1 - 0.9 ** t)
        vhat = v / (1 - 0.999 ** t)
        z -= lr * mhat / (np.sqrt(vhat) + 1e-8)
        if t % 100 == 0 or t == iterations:
            candidate = decode_assignment(p)
            cost = tour_length(candidate, dist)
            if cost < best_cost:
                best, best_cost = candidate, cost
    return best


def main():
    dist = distance_matrix(CITIES)
    methods = [
        ('1. 改良法（2-opt）', two_opt(dist)),
        ('2. 爬山演算法', hill_climbing(dist)),
        ('3. 模擬退火法', simulated_annealing(dist)),
        ('4. 梯度下降法', gradient_descent(dist)),
        ('5. 貪婪演算法', greedy(dist)),
    ]
    print('城市座標：', dict(enumerate(CITIES)))
    print('路線以城市 0 出發並回到城市 0；距離使用歐氏距離。\n')
    for name, route in methods:
        validate_tour(route, len(CITIES))
        path = ' -> '.join(map(str, route + [0]))
        print(f'{name:18s} 距離：{tour_length(route, dist):8.3f} | 路線：{path}')
    print('\n提醒：五種皆為啟發式／近似法，未保證全域最佳。')


if __name__ == '__main__':
    main()
