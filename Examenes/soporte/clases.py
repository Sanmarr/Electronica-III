"""Circuitos de clase que no están en el libro de teoría, simulados con continua.py."""
import numpy as np

from continua import Continua
from salidas import _res


def _base(vcc, vi):
    c = Continua()
    c.V("cc", "0", vcc), c.V("ee", "0", -vcc), c.V("i", "0", vi)
    return c


def lineales(vi, RL=8, R3=10e3, R4=4.4e3, desde=None):
    """"Amplificadores lineales", primer circuito, ±18 V. Ganancia 11."""
    c = _base(18, vi)
    esp = dict(hfe=1e5, i07=3e-3)
    c.pnp("a", "a", "cc", nombre="Q5", **esp)
    for n in ("Q3", "Q4"):
        c.pnp("a", "t", "cc", nombre=n, **esp)
    for n in ("Q6", "Q7"):
        c.pnp("a", "b14", "cc", nombre=n, **esp)
    c.R("a", "m", R3), c.R("m", "d", R4), c.npn("d", "d", "ee", nombre="Q11", **esp)
    for n in ("Q9", "Q10"):
        c.npn("d", "n", "ee", nombre=n, **esp)
    c.npn("d", "b16", "ee", nombre="Q12", **esp)
    c.pnp("i", "ee", "t", hfe=1e5, i07=3e-3, nombre="Q1"), c.pnp("f", "n", "t", hfe=1e5, i07=3e-3, nombre="Q2")
    c.R("f", "o", 10e3), c.R("f", "0", 1e3), c.npn("m", "b16", "n", hfe=1e5, i07=3e-3, nombre="Q8")
    c.R("b14", "p", 2e3), c.R("p", "b16", 1e3), c.npn("p", "b14", "b16", hfe=1e5, i07=2e-3, nombre="Q13")
    c.npn("b14", "cc", "e14", hfe=24, i07=.05, nombre="Q14"), c.npn("e14", "cc", "x", hfe=15, i07=1, nombre="Q15"), c.R("x", "o", 2)
    c.R("o", "y", 1), c.pnp("b16", "k", "y", hfe=25, i07=.05, nombre="Q16"), c.npn("k", "y", "ee", hfe=15, i07=1, nombre="Q17")
    c.R("o", "0", RL)
    return _res(c, desde)


def con_ao(vi, Vcc=15, RL=10, desde=None):
    """"Amplificadores lineales", segundo circuito. Ganancia 3."""
    c = _base(Vcc, vi)
    c.ao("i", "f", "u", A=1e4, vmax=Vcc, vmin=-Vcc), c.R("f", "o", 2e3), c.R("f", "0", 1e3)
    c.R("cc", "b3", 350), c.R("b3", "m", 2273), c.R("m", "u", 1e3), c.npn("m", "b3", "u", hfe=500, i07=.02, nombre="Q5")
    c.npn("b3", "cc", "b1", hfe=100, i07=.05, nombre="Q3"), c.R("b1", "o", 100)
    c.npn("b1", "cc", "x", hfe=10, i07=.5, nombre="Q1"), c.R("x", "o", 1)
    c.pnp("u", "b2", "o", hfe=100, i07=.05, nombre="Q4"), c.R("b2", "ee", 100)
    c.npn("b2", "o", "y", hfe=10, i07=.5, nombre="Q2"), c.R("y", "ee", 2.74), c.R("o", "0", RL)
    return _res(c, desde)


def limites3(vi, R5=840, desde=None):
    """Límites III, ±15 V. C1 va como una fuente: guarda la caída de reposo de R5."""
    c = _base(15, vi)
    c.pnp("a", "a", "cc", hfe=1e5, i07=1e-3, nombre="Q3"), c.pnp("a", "d", "cc", hfe=1e5, i07=1e-3, nombre="Q4")
    c.npn("f", "a", "t", hfe=500, i07=1e-3, nombre="Q1"), c.npn("i", "d", "t", hfe=500, i07=1e-3, nombre="Q2"), c.I("t", "ee", 2e-3)
    c.R("f", "o", 10e3), c.R("f", "0", 1e3)
    c.npn("d", "cc", "g", hfe=500, i07=.05, nombre="Q7"), c.R("g", "0", 261)
    c.V("cc", "s", 1.43e-3 * R5), c.pnp("g", "b9", "s", hfe=500, i07=2e-3, nombre="Q8")
    c.R("b9", "m", 2.2e3), c.R("m", "b12", 1e3), c.npn("m", "b9", "b12", hfe=500, i07=1e-3, nombre="Q11"), c.R("b12", "ee", 10e3)
    c.npn("b9", "cc", "e9", hfe=70, i07=.05, nombre="Q9"), c.npn("e9", "cc", "o", hfe=20, i07=1, nombre="Q10")
    c.pnp("b12", "k", "o", hfe=70, i07=.02, nombre="Q12"), c.R("k", "ee", 100), c.npn("k", "o", "ee", hfe=20, i07=1, nombre="Q13")
    c.R("o", "0", 5)
    return _res(c, desde)


def clase10_rx(vi, Rx=960, desde=None):
    """Clase 10, ejercicio 1, ±15 V. Ganancia -9. El operacional entrega hasta 30 mA y no absorbe en el límite."""
    c = _base(15, vi)
    c.R("i", "f", 1e3), c.R("f", "o", 9e3)
    c.ao("0", "f", "u", A=1e4, vmax=13, vmin=-13)
    c.I("cc", "b1", 30e-3), c.D("b1", "u", i07=.02)     # el operacional absorbe por el diodo, pero entrega 30 mA como mucho
    c.npn("b1", "cc", "x", hfe=200, i07=1, nombre="Q1"), c.D("b1", "d", i07=.02), c.D("d", "b2", i07=.02), c.R("b2", "ee", Rx)
    c.pnp("b2", "ee", "y", hfe=200, i07=1, nombre="Q2"), c.R("x", "o", 1), c.R("o", "y", 1), c.R("o", "0", 10)
    return _res(c, desde)


def clase10_r(vi, R=14.3e3, variante=False, desde=None):
    """Clase 10, ejercicio 2, ±15 V. Ganancia 11. variante: R3 al riel negativo y sin Q5."""
    c = _base(15, vi)
    esp = dict(hfe=1e5, i07=2e-3)
    c.pnp("a", "a", "cc", nombre="Q7", **esp), c.pnp("a", "n", "cc", nombre="Q9", **esp)
    if not variante:
        c.pnp("a", "b3", "cc", nombre="Q5", **esp)
    c.R("a", "ee" if variante else "d", R), c.npn("d", "d", "ee", nombre="Q8", **esp)
    c.R("cc", "m", 3.2e3), c.R("m", "d", 26.1e3)
    c.npn("d", "t", "ee", nombre="Q10", **esp), c.npn("d", "b4", "ee", nombre="Q6", **esp)
    c.npn("i", "cc", "t", nombre="Q12", **esp), c.npn("f", "n", "t", nombre="Q11", **esp), c.R("f", "o", 10e3), c.R("f", "0", 1e3)
    c.pnp("m", "b3", "n", nombre="Q13", **esp)
    c.R("b3", "p", 1e3), c.R("p", "b4", 1e3), c.pnp("p", "b4", "b3", hfe=1e5, i07=1e-3, nombre="Q14")
    c.npn("b3", "cc", "e3", hfe=50, i07=.05, nombre="Q3"), c.npn("e3", "cc", "x", hfe=20, i07=1, nombre="Q1"), c.R("x", "o", 1)
    c.pnp("b4", "ee", "e4", hfe=50, i07=.05, nombre="Q4"), c.pnp("e4", "ee", "y", hfe=20, i07=1, nombre="Q2"), c.R("o", "y", 1)
    c.R("o", "0", 8)
    return _res(c, desde)


def clase11(ib):
    """Clase 11, ejercicio 1, ±33 V, a lazo abierto: ib es la corriente de base de Q5, que pone la entrada."""
    x = None
    for Vcc in (3, 5, 8, 12, 18, 25, 33):              # sube la alimentación de a poco, para que converja
        c = _base(Vcc, 0)
        c.R("cc", "p", 47), c.R("n", "ee", 47)
        c.D("p", "z", i07=2e-3), c.D("z", "a", i07=2e-3), c.R("a", "0", 15e3), c.I("p", "n", .7e-3)
        c.R("p", "e4", 330), c.pnp("a", "b6", "e4", hfe=300, i07=2e-3, nombre="Q4")
        c.D("b6", "w", i07=2e-3), c.D("w", "b7", i07=2e-3), c.I("n", "s", ib), c.npn("s", "b7", "n", hfe=300, i07=2e-3, nombre="Q5")
        c.npn("b6", "p", "x", hfe=100, i07=.08, nombre="Q6"), c.R("x", "o", 10), c.pnp("p", "o", "cc", hfe=50, i07=3, nombre="Q8")
        c.pnp("b7", "n", "y", hfe=100, i07=.08, nombre="Q7"), c.R("o", "y", 10), c.npn("n", "o", "ee", hfe=50, i07=3, nombre="Q9")
        c.R("o", "0", 8)
        x = _res(c, x)
    return x


GANANCIA = {"lineales": 11, "con_ao": 3, "limites3": 11, "clase10_rx": -9, "clase10_r": 11}


def barrer(nombre, vis, **k):
    f, s, r = globals()[nombre], None, []
    for v in vis:
        s = f(v, desde=s, **k)
        r.append(s)
    return r


def excursion(nombre, tope, **k):
    """(V_o mínima, V_o máxima): empujo la entrada más allá del recorte."""
    v = np.linspace(0, tope / GANANCIA[nombre], 30)
    r = [s["o"] for signo in (-1, 1) for s in barrer(nombre, signo * v, **k)]
    return min(r), max(r)
