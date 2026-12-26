"""Resuelve un circuito lineal por el método de nodos, sin ninguna aproximación.

Sirve para controlar los resultados del método de cuadripolos:

    c = Circuito()
    c.V("vi", "0", 1)                      # fuente de 1 V: cada tensión ya es una ganancia
    c.ao("vi", "x", "vo", Avol, Ri, Ro)    # operacional: (+), (-), salida
    c.R("vo", "x", R2)
    c.R("x", "0", R1)
    s = c.resolver()
    s["vo"]                                # tensión del nodo
    s.i("x", "0", R1)                      # corriente de x a 0 por R1

El nodo "0" es masa.
"""
import numpy as np


def par(*r):
    """Resistencias en paralelo."""
    return 1 / sum(1 / x for x in r)


class Solucion(dict):
    def i(self, a, b, r):
        return (self[a] - self[b]) / r


class Circuito:
    def __init__(self):
        self.n, self.g, self.src, self.vs = {}, [], [], []

    def _k(self, a):
        if a == "0":
            return None
        return self.n.setdefault(a, len(self.n))

    def R(self, a, b, r):
        self.g.append((self._k(a), self._k(b), self._k(a), self._k(b), 1 / r))

    def G(self, a, b, c, d, gm):
        """Fuente de corriente de a hacia b, de valor gm (vc - vd)."""
        self.g.append((self._k(a), self._k(b), self._k(c), self._k(d), gm))

    def I(self, a, b, i):
        """Fuente de corriente de a hacia b."""
        self.src.append((self._k(a), self._k(b), i))

    def V(self, a, b, v):
        self.vs.append((self._k(a), self._k(b), None, None, 0, v, None))

    def ao(self, mas, menos, sal, avol, ri, ro):
        self.R(mas, menos, ri)
        interno = f"_{sal}{len(self.vs)}"
        self.vs.append((self._k(interno), None, self._k(mas), self._k(menos), avol, 0, None))
        self.R(interno, sal, ro)

    def npn_señal(self, b, c, e, gm, hfe):
        """Modelo pi con r_o infinita."""
        self.R(b, e, hfe / gm)
        self.G(c, e, b, e, gm)

    def npn_continua(self, b, c, e, hfe, vbe=0.7):
        """Zona activa: V_BE fija e I_C = hfe I_B."""
        self.vs.append((self._k(b), self._k(e), None, None, 0, vbe,
                        (self._k(c), self._k(e), hfe)))

    def resolver(self):
        n, m = len(self.n), len(self.vs)
        A, z = np.zeros((n + m, n + m)), np.zeros(n + m)

        def suma(f, c, v):
            if f is not None and c is not None:
                A[f, c] += v
        for a, b, c, d, g in self.g:
            suma(a, c, g), suma(a, d, -g), suma(b, c, -g), suma(b, d, g)
        for a, b, i in self.src:
            if a is not None:
                z[a] -= i
            if b is not None:
                z[b] += i
        for k, (a, b, c, d, av, v, q) in enumerate(self.vs):
            j = n + k
            suma(a, j, 1), suma(b, j, -1), suma(j, a, 1), suma(j, b, -1)
            suma(j, c, -av), suma(j, d, av)
            z[j] = v
            if q:
                suma(q[0], j, q[2]), suma(q[1], j, -q[2])
        x = np.linalg.solve(A, z)
        s = Solucion({k: x[i] for k, i in self.n.items()})
        s["0"] = 0.0
        s.fuentes = x[n:]       # corriente que entra por el (+) de cada fuente, en orden
        return s
