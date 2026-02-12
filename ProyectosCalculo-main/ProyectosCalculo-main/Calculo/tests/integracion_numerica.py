def regla_trapecio(f, a, b, n):
    " Calcula la integral usando trapecios "
    if n < 1:
        raise ValueError("El número de subintervalos debe ser al menos 1.")
    h = (b - a) / n
    suma = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        suma += f(a + i * h)
    return suma * h

def suma_riemann(f, a, b, n=100, tipo='izquierda'):
    " Calcula la integral usando rectángulos "
    if n < 1:
        raise ValueError("El número de subintervalos debe ser al menos 1.")
    if tipo not in ['izquierda', 'derecha', 'centro']:
        raise ValueError("El tipo debe ser 'izquierda', 'derecha' o 'centro'.")
    h = (b - a) / n
    suma = 0.0
    for i in range(n):
        if tipo == 'izquierda':
            x = a + i * h
        elif tipo == 'derecha':
            x = a + (i + 1) * h
        elif tipo == 'centro':
            x = a + (i + 0.5) * h
        suma += f(x)
    return suma * h
    for i in range(1, n):
        suma += f(a + i * h)
    return suma * h

