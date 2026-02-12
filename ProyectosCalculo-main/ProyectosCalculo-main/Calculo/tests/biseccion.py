def biseccion(f, a, b, tol=1e-6, max_iter=100):
    """
    Método de bisección para encontrar una raíz de la función f en el intervalo [a, b].

    Parámetros:
    f : función
        Función continua para la cual se busca la raíz.
    a : float
        Extremo izquierdo del intervalo.
    b : float
        Extremo derecho del intervalo.
    tol : float, opcional
        Tolerancia para el criterio de parada (por defecto 1e-6).
    max_iter : int, opcional
        Número máximo de iteraciones (por defecto 100).

    Retorna:
    float
        Aproximación de la raíz encontrada.

    Lanza:
    ValueError
        Si f(a) y f(b) no tienen signos opuestos.
    """
    if f(a) * f(b) >= 0:
        raise ValueError("La función debe tener signos opuestos en los extremos del intervalo.")

    for i in range(max_iter):
        c = (a + b) / 2.0
        fc = f(c)
        if abs(fc) < tol or (b - a) / 2 < tol:
            return c
        if f(a) * fc < 0:
            b = c
        else:
            a = c
    raise RuntimeError("No se encontró la raíz en el número máximo de iteraciones.")
