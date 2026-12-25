"""第11週作業展示。AI 使用聲明：ChatGPT 協助產生程式與說明。"""
from numerical import derivative, integrate_1d, gradient, integral, squared_sum, exact_squared_sum_unit_cube
from monte_carlo import monte_carlo_1d, monte_carlo_nd


def main():
    print('1. 單變數數值微分：f(x)=x², f\'(2)=4')
    print('   計算結果：', derivative(lambda x:x*x, 2))
    print('1. 單變數中點積分：∫₀¹ x² dx = 1/3')
    print('   計算結果：', integrate_1d(lambda x:x*x,0,1))
    print('2. 單變數蒙地卡羅積分：', monte_carlo_1d(lambda x:x*x,0,1))
    print('3. 多變數梯度：f(x,y)=x²+y², ∇f(1,2)=[2,4]')
    print('   計算結果：', gradient(squared_sum,[1,2]))
    print('3. 多變數數值積分（2維）：', integral(squared_sum,[0,0],[1,1]))
    print('4. 多變數蒙地卡羅積分（2維）：', monte_carlo_nd(squared_sum,[0,0],[1,1]))
    print('\n5/6. f(x)=Σxᵢ² 在 [0,1]^n 的積分；解析值 n/3')
    print(f"{'維度':>4} {'解析值':>12} {'黎曼/分層中點':>18} {'蒙地卡羅':>16}")
    for n in (1,2,5,100):
        low, high = [0.0]*n, [1.0]*n
        riemann = integral(squared_sum,low,high,steps=24,max_evaluations=20000)
        mc = monte_carlo_nd(squared_sum,low,high,samples=30000,seed=42)
        print(f'{n:4d} {exact_squared_sum_unit_cube(n):12.6f} {riemann:18.6f} {mc:16.6f}')
    print('\n注意：高維「黎曼/分層中點」因計算量限制，改用確定性分層近似，非完整網格。')

if __name__ == '__main__':
    main()
