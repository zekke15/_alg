"""八皇后：逐列 DFS + 回溯，輸出每列皇后的欄位。"""
def solve_n_queens(n:int=8)->list[tuple[int,...]]:
    if n<1:raise ValueError('n 必須大於 0')
    solutions=[];cols=set();diag1=set();diag2=set();board=[]
    def dfs(r):
        if r==n:solutions.append(tuple(board));return
        for c in range(n):
            if c in cols or r-c in diag1 or r+c in diag2:continue
            cols.add(c);diag1.add(r-c);diag2.add(r+c);board.append(c)
            dfs(r+1)
            board.pop();cols.remove(c);diag1.remove(r-c);diag2.remove(r+c)
    dfs(0);return solutions

if __name__=='__main__':
    sols=solve_n_queens();print('解答數量:',len(sols));print('第一組:',sols[0])
