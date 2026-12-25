"""蒙地卡羅積分。AI 使用聲明：本檔案由 ChatGPT 協助撰寫，結果以測試驗證。"""
from __future__ import annotations
import random
from math import prod, sqrt
from typing import Callable, Sequence
from numerical import _bounds


def monte_carlo_1d(f: Callable[[float],float], a: float, b: float,
                   samples: int = 50000, seed: int = 42) -> float:
    """均勻取樣，平均函數值乘上區間長度。"""
    if samples <= 0:
        raise ValueError('samples 必須大於 0')
    rng = random.Random(seed)
    return (b-a)*sum(f(a+(b-a)*rng.random()) for _ in range(samples))/samples


def monte_carlo_nd(f: Callable[[Sequence[float]],float], low: Sequence[float],
                   high: Sequence[float], samples: int = 50000, seed: int = 42) -> float:
    """n維均勻隨機取樣；固定 seed 方便重現。"""
    _,volume = _bounds(low,high)
    if samples <= 0:
        raise ValueError('samples 必須大於 0')
    if volume == 0:
        return 0.0
    rng = random.Random(seed)
    total = 0.0
    for _ in range(samples):
        point = [a+(b-a)*rng.random() for a,b in zip(low,high)]
        total += f(point)
    return volume*total/samples
