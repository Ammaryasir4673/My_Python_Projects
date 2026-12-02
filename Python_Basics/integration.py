import random

def f(x):
    return x**2

def monte_carlo(a, b, N):

    total = 0

    for i in range(N):
        x = random.uniform(a, b)
        total = total + f(x)

    integral = (b - a) * total / N

    return integral
def trapezoidal(a, b, n):
    """Approximate the integral of f from a to b using the trapezoidal rule."""
    h = (b - a) / n
    total = 0.5 * (f(a) + f(b))

    for i in range(1, n):
        total += f(a + i * h)

    return total * h
def simpson_13(a, b, N):

    if N <= 0 or N % 2 != 0:
        raise ValueError("N must be a positive even number.")

    h = (b - a) / N

    total = f(a) + f(b)

    for i in range(1, N):

        if i % 2 == 0:
            total += 2 * f(a + i*h)

        else:
            total += 4 * f(a + i*h)

    return (h/3) * total
def simpson_38(a, b, N):

    if N <= 0 or N % 3 != 0:
        raise ValueError("N must be a positive multiple of 3.")

    h = (b - a) / N

    total = f(a) + f(b)

    for i in range(1, N):

        if i % 3 == 0:
            total += 2 * f(a + i*h)

        else:
            total += 3 * f(a + i*h)

    return (3*h/8) * total


simpson_38(1,2,99)