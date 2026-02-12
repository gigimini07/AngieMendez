def newton_raphson(f, df, x0, tol=1e-6, max_iter=100):
    """
    Método de Newton-Raphson para encontrar una raíz de la función f.

    Parámetros:
    f : función
        Función para la cual se busca la raíz.
    df : función
        Derivada de f.
    x0 : float
        Valor inicial para la iteración.
    tol : float, opcional
        Tolerancia para el criterio de parada (por defecto 1e-6).
    max_iter : int, opcional
        Número máximo de iteraciones (por defecto 100).

    Retorna:
    float
        Aproximación de la raíz encontrada.

    Lanza:
    RuntimeError
        Si no se encuentra la raíz en el número máximo de iteraciones o si la derivada se hace cero.
    """
    x = x0
    for i in range(max_iter):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            raise RuntimeError("La derivada se hizo cero. No se puede continuar.")
        x_new = x - fx / dfx
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    raise RuntimeError("No se encontró la raíz en el número máximo de iteraciones.")
