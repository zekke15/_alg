"""第11週：數值微積分。AI 使用聲明：本檔案由 ChatGPT 協助撰寫，使用者應自行理解與驗證。"""
from __future__ import annotations
from itertools import product
from math import prod
from typing import Callable, Sequence


def derivative(f: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    """中央差分 f'(x) ≈ (f(x+h)-f(x-h))/(2h)。"""
    if h <= 0:
        raise ValueError('h 必須大於 0')
    return (f(x+h)-f(x-h))/(2*h)


def integrate_1d(f: Callable[[float], float], a: float, b: float, steps: int = 10000) -> float:
    """中點黎曼和；支援反向區間。"""
    if steps <= 0:
        raise ValueError('steps 必須大於 0')
    dx = (b-a)/steps
    return sum(f(a+(i+0.5)*dx) for i in range(steps))*dx


def gradient(f: Callable[[Sequence[float]], float], x: Sequence[float], h: float = 1e-5) -> list[float]:
    """對各座標使用中央差分。"""
    if h <= 0 or not x:
        raise ValueError('h 必須大於 0，x 不可為空')
    answer = []
    for j in range(len(x)):
        left, right = list(x), list(x)
        left[j] -= h
        right[j] += h
        answer.append((f(right)-f(left))/(2*h))
    return answer


def _bounds(low: Sequence[float], high: Sequence[float]):
    if not low or len(low) != len(high):
        raise ValueError('low/high 必須是長度相同的非空陣列')
    if any(b < a for a,b in zip(low, high)):
        raise ValueError('各維度 high 不可小於 low')
    return len(low), prod(b-a for a,b in zip(low,high))


def integral(f: Callable[[Sequence[float]], float], low: Sequence[float], high: Sequence[float],
             steps: int = 24, max_evaluations: int = 50000) -> float:
    """n維中點黎曼法。

    低維：完整張量網格中點黎曼和。
    高維：完整網格超過預算時，採用確定性分層中點求積（非完整張量黎曼和）。
    100維無法實際枚舉 steps**100 個格子，故高維結果屬近似估計。
    """
    n, volume = _bounds(low, high)
    if steps <= 0 or max_evaluations <= 0:
        raise ValueError('steps/max_evaluations 必須大於 0')
    if volume == 0:
        return 0.0
    if steps**n <= max_evaluations:
        total = 0.0
        for indices in product(range(steps), repeat=n):
            x = [a+(i+0.5)*(b-a)/steps for a,b,i in zip(low,high,indices)]
            total += f(x)
        return volume*total/(steps**n)
    # 每個維度各取 m 個等距中點，並以不同的互質步長排列，避免所有維度同步。
    # 這是 deterministic stratified cubature，不是完整網格黎曼和。
    m = max_evaluations
    total = 0.0
    for i in range(m):
        x = []
        for j,(a,b) in enumerate(zip(low,high)):
            stride = 2*j+1
            while __import__('math').gcd(stride,m) != 1:
                stride += 2
            index = (i*stride + j*7919) % m
            x.append(a+(index+0.5)*(b-a)/m)
        total += f(x)
    return volume*total/m


def squared_sum(x: Sequence[float]) -> float:
    """f(x)=x_1²+...+x_n²。"""
    return sum(v*v for v in x)


def exact_squared_sum_unit_cube(dim: int) -> float:
    """在 [0,1]^n 上，積分解析解為 n/3。"""
    if dim <= 0:
        raise ValueError('dim 必須為正整數')
    return dim/3
