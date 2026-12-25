"""AI 使用聲明：測試由 ChatGPT 協助設計。"""
import unittest
from numerical import derivative, integrate_1d, gradient, integral, squared_sum
from monte_carlo import monte_carlo_1d, monte_carlo_nd

class TestWeek11(unittest.TestCase):
    def test_derivative(self):
        self.assertAlmostEqual(derivative(lambda x:x*x,2),4,places=6)
    def test_integrate_1d(self):
        self.assertAlmostEqual(integrate_1d(lambda x:x*x,0,1),1/3,delta=1e-7)
    def test_monte_carlo_1d(self):
        self.assertAlmostEqual(monte_carlo_1d(lambda x:x*x,0,1,100000),1/3,delta=0.005)
    def test_gradient(self):
        g=gradient(squared_sum,[1,2,3])
        for actual, expected in zip(g,[2,4,6]):
            self.assertAlmostEqual(actual,expected,places=5)
    def test_integral_nd(self):
        self.assertAlmostEqual(integral(squared_sum,[0,0],[1,1],steps=100),2/3,delta=0.0001)
    def test_monte_carlo_nd(self):
        self.assertAlmostEqual(monte_carlo_nd(squared_sum,[0,0],[1,1],100000),2/3,delta=0.008)
    def test_dimensions_riemann(self):
        for n in (1,2,5,100):
            value=integral(squared_sum,[0]*n,[1]*n,steps=12,max_evaluations=4000)
            self.assertAlmostEqual(value,n/3,delta=max(0.02,0.005*n))
    def test_dimensions_mc(self):
        for n in (1,2,5,100):
            value=monte_carlo_nd(squared_sum,[0]*n,[1]*n,samples=30000)
            self.assertAlmostEqual(value,n/3,delta=max(0.02,0.015*n))
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): derivative(lambda x:x,1,h=0)
        with self.assertRaises(ValueError): integral(squared_sum,[0],[1,2])
        with self.assertRaises(ValueError): monte_carlo_nd(squared_sum,[0],[1],samples=0)
    def test_zero_volume(self):
        self.assertEqual(integral(squared_sum,[0,0],[0,1]),0)
        self.assertEqual(monte_carlo_nd(squared_sum,[0,0],[0,1]),0)

if __name__ == '__main__':
    unittest.main()
