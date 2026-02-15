from math import cos
from NumericalMethods import Secant

def fn1(x):
    # x - 3cos(x) = 0
    return x - 3.0 * cos(x)

def fn2(x):
    # cos(2*x^3) = 0
    return cos(2.0 * (x ** 3))

def main():
    r1 = Secant(fn1, 1.0, 2.0, maxiter=5, xtol=1e-4)
    r2 = Secant(fn2, 1.0, 2.0, maxiter=15, xtol=1e-8)
    r3 = Secant(fn2, 1.0, 2.0, maxiter=3, xtol=1e-8)

    print(f"Case 1 root = {r1:.10f}")
    print(f"Case 2 root = {r2:.10f}")
    print(f"Case 3 root = {r3:.10f}")

if __name__ == "__main__":
    main()
