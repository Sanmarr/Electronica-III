"""Simulaciones propias del libro de práctica: finales y parciales que no están en la teoría."""
import numpy as np

from continua import Continua
from lazo import DOS_PI


def _res(c, desde):
    s = c.resolver(None if desde is None else desde.x)
    s.x = c.x
    return s


def dic26(vi, R1=100, R2=10, R3=25, RL=10, desde=None):
    """Final del 15/12/2026, ejercicio 1, ±10 V. Seguidor de potencia clase B."""
    h = 1e4
    c = Continua()
    c.V("cc", "0", 10), c.V("ee", "0", -10), c.V("i", "0", vi)
    c.npn("o", "a", "t", hfe=h, i07=.05, nombre="Q1"), c.npn("i", "b3", "t", hfe=h, i07=.05, nombre="Q2"), c.R("t", "ee", R1)
    c.R("cc", "b3", R2), c.pnp("b3", "b4", "cc", hfe=5, i07=.05, nombre="Q3")
    c.pnp("a", "a", "cc", hfe=h, i07=.05), c.pnp("a", "m", "cc", hfe=h, i07=.05)
    c.npn("m", "m", "ee", hfe=h, i07=.05), c.npn("m", "b5", "ee", hfe=h, i07=.05, nombre="Q9")
    c.R("b4", "b5", R3)
    c.npn("b4", "cc", "o", hfe=5, i07=.5, nombre="Q4"), c.pnp("b5", "ee", "o", hfe=5, i07=.5, nombre="Q5")
    c.R("o", "0", RL)
    return _res(c, desde)


def barrer(f, vis, **k):
    s, r = None, []
    for v in vis:
        s = f(v, desde=s, **k)
        r.append(s)
    return r


def excursion(f, tope, **k):
    """(V_o mínima, máxima) empujando la entrada de 0 a ±tope."""
    v = np.linspace(0, tope, 25)
    r = [s["o"] for g in (-1, 1) for s in barrer(f, g * v, **k)]
    return min(r), max(r)


# ---------------------------------------------------------------- 15/12/2026, ejercicio 2
REQ = 1 / (1 / 5e3 + 1 / 10e3 + 1 / 10e3)          # lo que ve C1: R7 || RL || (R5 + R6)


def dic26_lazo(C1=10e-9, T0=4.0, f1=1582.0):
    """Polos en Hz del lazo: el del operacional y el de C1. Devuelve (T0, f1, f2)."""
    return T0, f1, 1 / (DOS_PI * REQ * C1)


def dic26_escalon(t, C1=10e-9, A0=80.0, f1=1582.0, V=1.0):
    """V_o(t) resolviendo las dos ecuaciones de estado del circuito, sin fórmulas de 2.º orden."""
    from scipy.integrate import solve_ivp

    def d(_, y):
        va, vo = y                                  # salida del operacional y nodo de C1
        e = V - vo / 10
        return [DOS_PI * f1 * (A0 * e - va), ((va - vo) / 5e3 - vo / 10e3 - vo / 10e3) / C1]
    s = solve_ivp(d, (0, t[-1]), [0, 0], t_eval=t, rtol=1e-9, atol=1e-10, method="LSODA")
    return s.y[1]
