"""Simulaciones de los ejercicios nuevos y de los simulacros."""
import numpy as np

from continua import Continua
from salidas import _res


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


# ---------------------------------------------------------------- reguladores y protecciones
def ldo_pmos(io, vin=5.0, A0=500):
    """PMOS de paso con operacional, 3,3 V."""
    c = Continua()
    c.V("in", "0", vin), c.V("r", "0", 1.2), c.ao("f", "r", "g", A=A0, vmax=vin, vmin=.2)
    c.mos("g", "o", "in", 2.0, .8, "p", nombre="M1"), c.R("o", "f", 17.5e3), c.R("f", "0", 10e3), c.I("o", "0", io)
    return c.resolver()


def foldback(RL, Rs=1.7, R1=175, R2=825, vin=18.0):
    """Regulador de 12 V con protección foldback."""
    c = Continua()
    c.V("in", "0", vin), c.V("r", "0", 12), c.ao("r", "o", "x", A=1e3, vmax=vin, vmin=0), c.R("x", "b", 300)
    c.npn("b", "in", "e", hfe=500, i07=1, nombre="Q1"), c.R("e", "o", Rs), c.R("e", "m", R1), c.R("m", "0", R2)
    c.npn("m", "b", "o", hfe=1e4, i07=.03, nombre="Qp"), c.R("o", "0", RL)
    return c.resolver()


# ---------------------------------------------------------------- etapas de salida
def darlington_npn(vi, RL=8, desde=None):
    """Gray-Meyer 5.18, ±12 V. vi es la corriente de base de Q2."""
    c = Continua()
    c.V("cc", "0", 12), c.V("ee", "0", -12), c.I("0", "g", vi), c.R("g", "ee", 1e8)
    c.V("cc", "eb", 0.0), c.R("eb", "e3", 1), c.pnp("b3", "b4", "e3", hfe=1e4, i07=2e-3, nombre="Q3"), c.V("cc", "b3", .702)
    c.npn("b4", "cc", "b5", hfe=100, i07=.01, nombre="Q4"), c.npn("b5", "cc", "o", hfe=100, i07=1, nombre="Q5")
    c.D("b4", "d", i07=.01), c.D("d", "n", i07=.01), c.D("o", "n", i07=1)
    c.npn("g", "n", "b1", hfe=100, i07=.01, nombre="Q2"), c.npn("b1", "n", "ee", hfe=100, i07=1, nombre="Q1"), c.R("o", "0", RL)
    return _res(c, desde)


def salida_carga(vi, arriba="fuente", R=259.0, I=5e-3, RL=50, desde=None):
    """Clase AB de ±15 V con driver NPN. arriba: "fuente", "resistencia" o "bootstrap" (R es la total)."""
    c = Continua()
    c.V("cc", "0", 15), c.V("ee", "0", -15), c.V("i", "0", vi)
    if arriba == "fuente":
        c.V("cc", "bq", .7), c.pnp("bq", "b1", "cc", hfe=1e4, i07=I, nombre="Qf")
    elif arriba == "resistencia":
        c.R("cc", "b1", R)
    else:
        c.R("cc", "m", R / 2), c.V("m", "o", 15 - 5e-3 * R / 2), c.R("m", "b1", R / 2)      # el capacitor, como una fuente
    c.npn("b1", "cc", "x", hfe=50, i07=.1, nombre="Q1"), c.pnp("b2", "ee", "y", hfe=50, i07=.1, nombre="Q2")
    c.D("b1", "d", i07=.05), c.D("d", "b2", i07=.05), c.R("x", "o", 1), c.R("o", "y", 1), c.R("o", "0", RL)
    c.ao("o", "i", "g", A=1e4, vmax=15, vmin=-15), c.R("g", "b3", 1e3), c.npn("b3", "b2", "ee", hfe=200, i07=5e-3, nombre="Q3")
    return _res(c, desde)


def limitador_vi(RL, inclinado=True, Re=.166, R1=1e3, R2=36.1e3, vcc=20.0):
    """Mitad de arriba de una salida con la entrada a fondo. inclinado: con R2 al riel."""
    c = Continua()
    c.V("cc", "0", vcc), c.I("cc", "b", 60e-3), c.D("b", "cc", i07=.05)
    c.npn("b", "cc", "e", hfe=100, i07=1, nombre="Q1"), c.R("e", "o", Re if inclinado else .175), c.R("e", "m", R1 if inclinado else 1)
    if inclinado:
        c.R("m", "cc", R2)
    c.npn("m", "b", "o", hfe=1e5, i07=.03, nombre="Qp"), c.R("o", "0", RL)
    return c.resolver()


# ---------------------------------------------------------------- simulacros
def sim1(vi, I=1.5e-3, RL=8, desde=None):
    """Simulacro 1, ejercicio 1: Darlington arriba y Sziklai abajo, ±20 V. Seguidor."""
    c = Continua()
    c.V("cc", "0", 20), c.V("ee", "0", -20), c.V("i", "0", vi)
    c.npn("o", "cc", "t", hfe=1e4, i07=1e-3, nombre="Q1"), c.npn("i", "b3", "t", hfe=1e4, i07=1e-3, nombre="Q2"), c.I("t", "ee", 2e-3)
    c.R("cc", "b3", 700), c.pnp("b3", "b4", "cc", hfe=500, i07=1.5e-3, nombre="Q3")
    c.R("b4", "m", 1.4e3), c.R("m", "b5", 700), c.npn("m", "b4", "b5", hfe=500, i07=1e-3, nombre="Qm")
    c.V("ee", "bf", -.7), c.npn("bf", "b5", "ee", hfe=1e4, i07=I, nombre="Qf")
    c.npn("b4", "cc", "b6", hfe=50, i07=.05, nombre="Q4"), c.npn("b6", "cc", "x", hfe=20, i07=2, nombre="Q6"), c.R("x", "o", .5)
    c.pnp("b5", "b7", "y", hfe=50, i07=.05, nombre="Q5"), c.npn("b7", "y", "ee", hfe=20, i07=2, nombre="Q7"), c.R("o", "y", .5), c.R("o", "0", RL)
    return _res(c, desde)


def sim2(vi, RL=10, Rb=100, desde=None):
    """Simulacro 2, ejercicio 1: operacional de 20 mA y clase B, ±15 V. Ganancia 10."""
    c = Continua()
    c.V("cc", "0", 15), c.V("ee", "0", -15), c.V("i", "0", vi), c.R("f", "o", 9e3), c.R("f", "0", 1e3)
    c.ao("i", "f", "u", A=1e4, vmax=13.5, vmin=-13.5)
    # limitador de 20 mA: dos fuentes y cuatro diodos
    c.I("cc", "p", 20e-3), c.I("q", "ee", 20e-3), c.D("p", "u", i07=.02), c.D("p", "b", i07=.02), c.D("u", "q", i07=.02), c.D("b", "q", i07=.02)
    c.R("b", "o", Rb), c.npn("b", "cc", "o", hfe=50, i07=.5, nombre="Q1"), c.pnp("b", "ee", "o", hfe=40, i07=.5, nombre="Q2"), c.R("o", "0", RL)
    return _res(c, desde)


def sim3(vi, N=5, RL=20, desde=None):
    """Simulacro 3, ejercicio 1: los dos lados comandados con espejos 1:N, ±15 V. Seguidor."""
    c = Continua()
    c.V("cc", "0", 15), c.V("ee", "0", -15), c.V("i", "0", vi)
    c.npn("i", "a", "t", hfe=1e4, i07=1e-3, nombre="Q1"), c.npn("o", "d", "t", hfe=1e4, i07=1e-3, nombre="Q2"), c.I("t", "ee", 2e-3)
    c.pnp("a", "a", "cc", hfe=1e4, i07=1e-3, nombre="Q3"), c.pnp("a", "b9", "cc", hfe=1e4, i07=N * 1e-3, nombre="Q4")
    c.pnp("d", "d", "cc", hfe=1e4, i07=1e-3, nombre="Q5"), c.pnp("d", "g", "cc", hfe=1e4, i07=1e-3, nombre="Q6")
    c.npn("g", "g", "ee", hfe=1e4, i07=1e-3, nombre="Q7"), c.npn("g", "b10", "ee", hfe=1e4, i07=N * 1e-3, nombre="Q8")
    c.D("b9", "m", i07=.05), c.D("m", "b10", i07=.05)
    c.npn("b9", "cc", "x", hfe=40, i07=.2, nombre="Q9"), c.pnp("b10", "ee", "y", hfe=30, i07=.2, nombre="Q10"), c.R("x", "o", .5), c.R("o", "y", .5), c.R("o", "0", RL)
    return _res(c, desde)


# ---------------------------------------------------------------- unidad 8
def cinco_transistores(vi, abierto=False, vd=0.0, desde=None):
    """Par NMOS con espejo, 1,8 V. abierto: con la salida suelta y vd de diferencia."""
    c = Continua()
    c.V("dd", "0", 1.8), c.V("i", "0", vi + (vd if abierto else 0)), c.V("i2", "0", vi)
    c.mos("i", "o1", "t", 3e-3, .45, "n", nombre="M1", lam=.1), c.mos("i2" if abierto else "o", "o", "t", 3e-3, .45, "n", nombre="M2", lam=.1)
    c.mos("o1", "o1", "dd", 1.5e-3, .45, "p", nombre="M3", lam=.1), c.mos("o1", "o", "dd", 1.5e-3, .45, "p", nombre="M4", lam=.1)
    c.V("b", "0", .6), c.mos("b", "t", "0", 100e-6 / .0225, .45, "n", nombre="M5", lam=.0)
    c.R("o", "0", 1e9)
    return _res(c, desde)


# ---------------------------------------------------------------- unidad 10
def cascode_fi(n=12.44, C=220.2e-12, L=1e-6, QL=100, f0=10.7e6):
    """Cascode con tanque y derivación, señal desde 50 Ω."""
    from sintonizados import Red
    r = Red()
    r.V("i"), r.R("i", "b", 50.0), r.bjt("b", "m", "0", .04, 2500, 15e-12, 1e-12), r.bjt("0", "a", "m", .04, 2500, 15e-12, 1e-12)
    r.C("a", "0", C), r.R("a", "0", QL * 2 * np.pi * f0 * L), r.toma("a", "s", "0", L, n), r.R("s", "0", 50.0)
    return r


def tanque_toma(n=9.36, C=489.4e-12, L=250e-6, QL=150, f0=455e3):
    """Fuente de 1 mA/V con 100k, tanque con derivación y 1k."""
    from sintonizados import Red
    r = Red()
    r.V("i"), r.G("a", "0", "i", "0", 1e-3), r.R("a", "0", 100e3), r.R("a", "0", QL * 2 * np.pi * f0 * L), r.C("a", "0", C)
    if n == 1:
        r.L("a", "0", L), r.R("a", "0", 1e3)
    else:
        r.toma("a", "s", "0", L, n), r.R("s", "0", 1e3)
    return r
