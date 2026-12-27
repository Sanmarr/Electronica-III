"""Unidad 10: circuitos sintonizados. Análisis nodal en alterna con bobinas acopladas."""
import numpy as np


class Red:
    """Circuito lineal en alterna. Nodo "0" = masa."""

    def __init__(self):
        self.n, self.y, self.g, self.v, self.l = {}, [], [], [], []

    def _k(self, a):
        return -1 if a == "0" else self.n.setdefault(a, len(self.n))

    def R(self, a, b, r):
        self.y.append((self._k(a), self._k(b), 1 / r, 0.0))

    def C(self, a, b, c):
        self.y.append((self._k(a), self._k(b), 0.0, c))

    def G(self, a, b, p, m, gm):
        """Corriente gm (Vp - Vm) que sale de a y entra en b."""
        self.g.append((self._k(a), self._k(b), self._k(p), self._k(m), gm))

    def V(self, a, v=1.0):
        self.v.append((self._k(a), v))

    def L(self, a, b, l):
        self.l.append(([(self._k(a), self._k(b))], np.array([[l]])))

    def toma(self, alto, medio, bajo, l, n):
        """Bobina con derivación: l entre las puntas, n = vueltas totales / vueltas entre bajo y medio."""
        a, b = l * (1 - 1 / n) ** 2, l / n**2
        m = np.sqrt(a * b)
        self.l.append(([(self._k(alto), self._k(medio)), (self._k(medio), self._k(bajo))], np.array([[a, m], [m, b]])))

    def bjt(self, b, c, e, gm, rpi, cpi=0.0, cmu=0.0, ro=np.inf):
        self.G(c, e, b, e, gm), self.R(b, e, rpi), self.C(b, e, cpi), self.C(b, c, cmu)
        if np.isfinite(ro):
            self.R(c, e, ro)

    def resolver(self, f, sal):
        """Tensión compleja del nodo sal para cada frecuencia."""
        n = len(self.n)
        N = n + len(self.v) + sum(len(r) for r, _ in self.l)
        G0, C0, b = np.zeros((N + 1, N + 1)), np.zeros((N + 1, N + 1)), np.zeros(N + 1)
        for p, q, g, c in self.y:
            for M, x in ((G0, g), (C0, c)):
                M[p, p] += x
                M[q, q] += x
                M[p, q] -= x
                M[q, p] -= x
        for a, d, p, m, g in self.g:
            for i, s in ((a, 1), (d, -1)):
                G0[i, p] += s * g
                G0[i, m] -= s * g
        k = n
        for a, v in self.v:
            G0[a, k] += 1
            G0[k, a] += 1
            b[k] = v
            k += 1
        for ramas, M in self.l:
            for i, (p, q) in enumerate(ramas):
                G0[p, k + i] += 1
                G0[q, k + i] -= 1
                G0[k + i, p] += 1
                G0[k + i, q] -= 1
            C0[k:k + len(ramas), k:k + len(ramas)] -= M
            k += len(ramas)
        w = 2j * np.pi * np.atleast_1d(f)[:, None, None]
        A = (G0 + w * C0)[:, :N, :N]
        return np.linalg.solve(A, np.broadcast_to(b[:N, None], (len(w), N, 1)))[:, self.n[sal], 0]


def medir(red, sal, f1, f2):
    """Frecuencia central, ancho de banda a -3 dB y ganancia máxima entre f1 y f2."""
    f = np.linspace(f1, f2, 4001)
    h = np.abs(red.resolver(f, sal))
    i = h.argmax()
    pico = h[i]
    baja = np.interp(pico / np.sqrt(2), h[:i + 1], f[:i + 1])
    alta = np.interp(-pico / np.sqrt(2), -h[i:], f[i:])
    return f[i], alta - baja, pico


def rlc(f, f0=1e6, Q=30.0, n=1):
    return 1 / (1 + 1j * Q * (f / f0 - f0 / f)) ** n


def tanque(R=40e3, L=100e-6, C=100e-12, RS=0.0):
    r = Red()
    r.V("i"), r.R("i", "o", R), r.C("o", "0", C), r.L("o", "x" if RS else "0", L)
    if RS:
        r.R("x", "0", RS)
    return r


def clase(Ce=120e-12, L=100e-6, n=10**.5, RL=2500.0, gm=.04):
    """Ejercicio 5.2 de la práctica, resuelto en clase."""
    r = Red()
    r.V("i"), r.R("i", "a", 120e3), r.C("a", "0", Ce), r.toma("a", "b", "0", L, n)
    r.bjt("b", "c", "0", gm, 12e3, 9e-12, 1e-12), r.R("c", "0", RL)
    return r


def salida_con_toma(n=8.02, L=50e-6, C=126.65e-12, RL=600.0, gm=.02):
    r = Red()
    a = "b" if n == 1 else "a"
    r.V("i"), r.G(a, "0", "i", "0", gm), r.R(a, "0", 100e3), r.C(a, "0", C), r.R(a, "0", 100 * 2 * np.pi * 2e6 * L)
    if n == 1:
        r.L("b", "0", L), r.R("b", "0", RL)
    else:
        r.toma("a", "b", "0", L, n), r.R("b", "0", RL)
    return r


def final_2024(RL=10e3, QL=50.04, cmu2=1e-12):
    """Final del 4/7/2024, ejercicio 1."""
    r, L = Red(), 227e-6
    gm = 275e-6 / .025
    w0 = 1 / np.sqrt(L * 3.375e-12)
    r.V("i"), r.R("i", "a", 77.8e3), r.C("a", "0", 2e-12), r.toma("a", "b", "0", L, 2), r.R("a", "0", QL * w0 * L)
    r.bjt("b", "0", "e", gm, 12e3, 9e-12, 1e-12), r.bjt("0", "c", "e", gm, 12e3, 9e-12, cmu2)
    r.R("c", "0", 100e3), r.R("c", "0", RL)
    return r


def diseno(ro=True, C1=75.37e-12, C2=560e-12):
    """Diseño de la Recopilación: 1 MHz, 12,9 kHz, -40 dB/dec."""
    r, w = Red(), 2 * np.pi * 1e6
    L1, L2, gm, rpi = 318.34e-6, 44.91e-6, 657.17e-6 / 2 / .025, 38.04e3
    r_o = 90 / (657.17e-6 / 2) if ro else np.inf
    r.V("i"), r.R("i", "a", 200e3), r.C("a", "0", C1), r.toma("a", "b", "0", L1, 2.293), r.R("a", "0", 200 * w * L1)
    r.bjt("b", "0", "e", gm, rpi, 36e-12, 4e-12, r_o), r.bjt("0", "c", "e", gm, rpi, 36e-12, 4e-12, r_o)
    r.R("c", "0", 30.43e3), r.C("c", "0", C2), r.L("c", "0", L2), r.R("c", "0", 200 * w * L2), r.R("c", "0", 60e3)
    return r


def emisor_comun(Av, C1=75.37e-12):
    """Tanque de entrada del diseño, pero manejando un emisor común de ganancia -Av (Cmu va a la salida)."""
    r, w, L = Red(), 2 * np.pi * 1e6, 318.34e-6
    r.V("i"), r.R("i", "a", 200e3), r.toma("a", "b", "0", L, 2.293), r.R("a", "0", 200 * w * L), r.R("b", "0", 76.08e3)
    r.C("a", "0", C1), r.C("b", "0", 18e-12), r.C("b", "0", 4e-12 * (1 + Av))
    return r
