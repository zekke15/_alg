"""計算理論實作範例。AI 使用：ChatGPT 協助撰寫與測試，請自行閱讀驗證。"""

def even_zeros(word: str) -> bool:
    """DFA：辨識二進位字串中 0 的數量是否為偶數（空字串接受）。"""
    state = 0
    for char in word:
        if char not in '01':
            return False
        if char == '0':
            state ^= 1
    return state == 0


def anbn(word: str) -> bool:
    """辨識 a^n b^n (n>=1)；用堆疊模擬 PDA 的配對。"""
    stack = []
    reading_b = False
    for char in word:
        if char == 'a' and not reading_b:
            stack.append('a')
        elif char == 'b':
            reading_b = True
            if not stack:
                return False
            stack.pop()
        else:
            return False
    return reading_b and not stack
