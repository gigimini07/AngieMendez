import unittest
from newthon_raphson import newton_raphson
import math

class TestNewtonRaphson(unittest.TestCase):
    def test_raiz_simple(self):
        # f(x) = x^2 - 2 tiene raíz en sqrt(2)
        f = lambda x: x**2 - 2
        df = lambda x: 2*x
        raiz = newton_raphson(f, df, x0=1)
        self.assertAlmostEqual(raiz, math.sqrt(2), places=5)

    def test_funcion_trigonometrica(self):
        # f(x) = cos(x) - x tiene raíz cerca de 0.74
        f = lambda x: math.cos(x) - x
        df = lambda x: -math.sin(x) - 1
        raiz = newton_raphson(f, df, x0=1)
        self.assertAlmostEqual(raiz, 0.739085, places=5)

    def test_derivada_cero(self):
        # f(x) = x^3, df(x) = 3x^2, en x0=0 la derivada es cero
        f = lambda x: x**3
        df = lambda x: 3*x**2
        with self.assertRaises(RuntimeError):
            newton_raphson(f, df, x0=0)

    def test_max_iter(self):
        # f(x) = x^2 - 2, df(x) = 2x, x0 muy lejos y pocas iteraciones
        f = lambda x: x**2 - 2
        df = lambda x: 2*x
        with self.assertRaises(RuntimeError):
            newton_raphson(f, df, x0=100, tol=1e-15, max_iter=3)

if __name__ == "__main__":
    unittest.main()
