import unittest
import math
from integracion_numerica import regla_trapecio, suma_riemann

class TestTodo(unittest.TestCase):
    # Pruebas del Trapecio
    def test_trapecio(self):
        f = lambda x: x
        self.assertAlmostEqual(regla_trapecio(f, 0, 1, n=10), 0.5)

    # Pruebas de Riemann
    def test_riemann(self):
        f = lambda x: x
        self.assertAlmostEqual(suma_riemann(f, 0, 1, n=100, tipo='centro'), 0.5)

if __name__ == "__main__":
    unittest.main()