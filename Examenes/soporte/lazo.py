"""Cuentas de estabilidad: hoja de fórmulas de 2.º orden, margen de fase, respuesta
al escalón y circuitos con capacitores resueltos por nodos.

Todas las frecuencias van en Hz. T0 es el módulo de la ganancia de lazo en continua.
"""
import numpy as np
from scipy import signal
from scipy.optimize import brentq

from verificar import Circuito, Solucion

DOS_PI = 2 * np.pi


def hoja(xi, fn=1.0):
    """Fórmulas de Tabla2doOrden.pdf para un sistema de dos polos."""
    y = np.sqrt(np.sqrt(4 * xi**4 + 1) - 2 * xi**2)
    x = 1 - 2 * xi**2
    return dict(ft=fn * y, fc=fn * np.sqrt(x + np.sqrt(x**2 + 1)),
                PM=np.degrees(np.arctan(2 * xi / y)),
                Mpt=1 + np.exp(-np.pi * xi / np.sqrt(1 - xi**2)) if xi < 1 else 1.0,
                Mpf=1 / (2 * xi * np.sqrt(1 - xi**2)) if x > 0 else 1.0,
                tr=(0.37 * xi**2 + 0.17) / fn)


def dos_polos(T0, f1, f2):
    """Devuelve (fn, xi) del sistema cerrado."""
    fn = np.sqrt(f1 * f2 * (1 + T0))
    return fn, (f1 + f2) / (2 * fn)


def xi_de_mpt(p):
    """Amortiguamiento que da un sobrepico p (0,05 es 5 %) en la respuesta al escalón."""
    L = np.log(1 / p)
    return L / np.sqrt(np.pi**2 + L**2)


def ganancia(f, T0, polos, ceros=()):
    """|T0| con sus polos y ceros, sin el signo menos de la realimentación."""
    f = np.asarray(f, dtype=float)
    r = T0 * np.ones_like(f, dtype=complex)
    for z in ceros:
        r = r * (1 + 1j * f / z)
    for p in polos:
        r = r / (1 + 1j * f / p)
    return r


def margen(T0, polos, ceros=()):
    """Devuelve (frecuencia de cruce, margen de fase en grados)."""
    ft = 10**brentq(lambda x: abs(ganancia(10**x, T0, polos, ceros)) - 1, -3, 13)
    fase = sum(np.arctan(ft / z) for z in ceros) - sum(np.arctan(ft / p) for p in polos)
    return ft, 180 + np.degrees(fase)


def cerrado(T0, polos, ceros=(), num=None):
    """Numerador y denominador de T/(1+T). num reemplaza a los ceros del numerador."""
    def poli(fs):
        q = np.array([1.0])
        for x in fs:
            q = np.polymul(q, [1 / (DOS_PI * x), 1])
        return q
    return T0 * poli(ceros if num is None else num), np.polyadd(poli(polos), T0 * poli(ceros))


def escalon(num, den, t):
    """Respuesta al escalón, normalizada para que termine en 1."""
    return signal.step((num, den), T=t)[1] * den[-1] / num[-1]


def medir(num, den, n=60000):
    """Devuelve (máximo, tiempo de crecimiento 10 % a 90 %)."""
    t = np.linspace(0, 40 / min(abs(np.roots(den).real)), n)
    y = escalon(num, den, t)
    return y.max(), t[np.argmax(y >= 0.9)] - t[np.argmax(y >= 0.1)]


class CircuitoAC(Circuito):
    """El Circuito de verificar.py, con capacitores y a una frecuencia f."""

    def __init__(self, f):
        super().__init__()
        self.s = 2j * np.pi * f

    def C(self, a, b, c):
        self.R(a, b, 1 / (self.s * c))

    def E(self, sal, mas, menos, av):
        """Fuente de tensión ideal de sal a masa, de valor av (mas - menos)."""
        self.vs.append((self._k(sal), None, self._k(mas), self._k(menos), av, 0, None))

    def resolver(self):
        n, m = len(self.n), len(self.vs)
        A, z = np.zeros((n + m, n + m), complex), np.zeros(n + m, complex)

        def suma(i, j, v):
            if i is not None and j is not None:
                A[i, j] += v
        for a, b, c, d, g in self.g:
            suma(a, c, g), suma(a, d, -g), suma(b, c, -g), suma(b, d, g)
        for a, b, i in self.src:
            if a is not None:
                z[a] -= i
            if b is not None:
                z[b] += i
        for k, (a, b, c, d, av, v, _) in enumerate(self.vs):
            j = n + k
            suma(a, j, 1), suma(b, j, -1), suma(j, a, 1), suma(j, b, -1)
            suma(j, c, -av), suma(j, d, av)
            z[j] = v
        x = np.linalg.solve(A, z)
        s = Solucion({k: x[i] for k, i in self.n.items()})
        s["0"] = 0.0
        return s
