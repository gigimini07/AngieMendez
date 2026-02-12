import unittest
from biseccion import biseccion
import math

class TestBiseccion(unittest.TestCase):
    def test_raiz_simple(self):
        # f(x) = x^2 - 4 tiene raíces en x=2 y x=-2
        f = lambda x: x**2 - 4
        raiz = biseccion(f, 0, 4)
        self.assertAlmostEqual(raiz, 2, places=5)

    def test_raiz_negativa(self):
        f = lambda x: x**2 - 4
        raiz = biseccion(f, -4, 0)
        self.assertAlmostEqual(raiz, -2, places=5)

    def test_funcion_trigonometrica(self):
        # f(x) = sin(x) tiene raíz en x=0
        f = math.sin
        raiz = biseccion(f, -1, 1)
        self.assertAlmostEqual(raiz, 0, places=5)

    def test_error_signos_iguales(self):
        f = lambda x: x**2 + 1  # No tiene raíz real
        with self.assertRaises(ValueError):
            biseccion(f, -1, 1)

    def test_max_iter(self):
        f = lambda x: x**2 - 2
        # Intervalo muy grande y tolerancia muy pequeña
        with self.assertRaises(RuntimeError):
            biseccion(f, 0, 100, tol=1e-15, max_iter=5)

if __name__ == "__main__":
    unittest.main()
