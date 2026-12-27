"""Circuitos de la unidad 6 resueltos con transistores exponenciales (continua.py)."""
from functools import lru_cache

import numpy as np

from continua import Continua


def overflow(RL, k=0.5455, R3=500, R2=15e3, R4=0.67, prot=True, Vx=0.0, hfe4=1e5, R9=270, R6=100, V1=12, V2=15):
    """El regulador del Overflow del abecedario. hfe4 enorme desprecia la base de Q4, como la cátedra.

    R3 = 0 da la protección lineal; prot=False la saca."""
    c = Continua()
    c.V("v2", "0", V2), c.V("vn", "0", -V1)
    c.D("v2", "d1"), c.D("d1", "d2"), c.R("d2", "0", 820), c.R("v2", "e6", R6), c.pnp("d2", "b2", "e6", hfe=100, i07=7e-3, nombre="Q6")
    c.npn("b2", "v2", "b1", hfe=20, i07=.07, nombre="Q2"), c.npn("b1", "v2", "s", hfe=20, i07=1.5, nombre="Q1"), c.R("s", "o", R4)
    if prot:
        c.R("s", "x", max(R3, .1)), c.V("vx", "0", Vx), c.R("x", "vx", R2 if R3 else 1e9)
        c.npn("x", "b2", "o", hfe=80, i07=5e-3, nombre="Q3")
    c.R("o", "m", k * 50e3), c.R("m", "z", 10e3)
    c.npn("m", "b2", "e", hfe=hfe4, nombre="Q4"), c.R("0", "b5", 4.7e3), c.npn("b5", "v2", "e", hfe=hfe4, nombre="Q5")
    c.R("e", "z", R9), c.R("z", "vn", 270), c.D("z", "0", vz=3.3, rz=.01), c.R("o", "0", RL)
    return c.resolver()


def ejemplo(RL, tipo="foldback", vg=12, Rs=None):
    """Regulador de 5 V con Darlington y 20 mA, para comparar protecciones."""
    c = Continua()
    c.V("g", "0", vg), c.I("g", "b", 12e-3), c.V("ref", "0", 3.3)
    c.npn("ref", "g", "e", hfe=1e4, nombre="Q4"), c.npn("m", "b", "e", hfe=1e4, nombre="Q2"), c.I("e", "0", 24e-3)
    c.npn("b", "g", "b1", hfe=40, i07=.2, nombre="Q3"), c.npn("b1", "g", "s", hfe=10, i07=2, nombre="Q1")
    c.R("o", "m", 1000 * (5 / 3.3 - 1)), c.R("m", "0", 1000), c.R("o", "0", RL)
    if tipo == "nada":
        c.R("s", "o", 1e-3)
    elif tipo == "lineal":
        c.R("s", "o", .35), c.npn("s", "b", "o", hfe=100, i07=7e-3, nombre="Qp")
    else:
        c.R("s", "o", 1.108), c.R("s", "x", 100), c.R("x", "0", 376), c.npn("x", "b", "o", hfe=100, i07=7e-3, nombre="Qp")
    return c.resolver()


def clase6_2(RL, prot="cola"):
    """Segundo circuito de la clase 6 con protección de 1 A. prot: "nada", "base" (PNP a la base de Q1) o "cola"."""
    c = Continua()
    s = dict(hfe=1e4, i07=7e-3)
    c.V("g", "0", 15), c.pnp("p", "p", "g", nombre="Q7", **s), c.pnp("p", "t", "g", nombre="Q5", **s), c.pnp("p", "t", "g", nombre="Q6", **s)
    c.R("p", "z", 1428.8), c.D("0", "z", vz=4.7, rz=.01), c.R("z", "0", 47e3), c.R("z", "b3", 47e3)
    c.pnp("b3", "0", "t", nombre="Q3", **s), c.pnp("o", "x", "t", nombre="Q4", **s), c.R("x", "0", 150)
    c.npn("x", "y", "0", hfe=19, i07=50e-3, nombre="Q2")
    c.R("g", "ea", .7 if prot == "base" else 1e-4), c.pnp("y", "s", "ea", hfe=9, i07=.5, nombre="Q1"), c.R("s", "o", .7 if prot == "cola" else 1e-4), c.R("o", "0", RL)
    if prot == "base":
        c.pnp("ea", "y", "g", nombre="Qp", **s)
    elif prot == "cola":
        c.npn("s", "t", "o", nombre="Qp", **s)
    return c.resolver()


def clase6_mos(RL, prot="zener", vg=20):
    """PMOS de la clase 6. prot: "nada", "gate" (como está dibujada), "zener" (la que funciona) o "surtidor" (PNP a la compuerta)."""
    c = Continua()
    c.V("g", "0", vg), c.R("g", "z", 330), c.D("0", "z", vz=5.7, rz=.01), c.R("g", "x", 10e3), c.npn("z", "x", "o", hfe=500, i07=.5e-3, nombre="Q1")
    c.R("g", "sm", .7 if prot == "surtidor" else 1e-4), c.mos("x", "d", "sm", 3.0, 4, "p", nombre="M1"), c.R("d", "o", .7 if prot in ("gate", "zener") else 1e-4), c.R("o", "0", RL)
    if prot in ("gate", "zener"):
        c.npn("d", "x" if prot == "gate" else "z", "o", hfe=200, i07=40e-3, nombre="Qp")
    elif prot == "surtidor":
        c.pnp("sm", "x", "g", hfe=200, i07=10e-3, nombre="Qp")
    return c.resolver()


CARGAS = np.concatenate([[1e5, 50], np.geomspace(20, 1.5, 36), np.geomspace(1.4, .01, 22)])


@lru_cache
def curva(nombre, **kw):
    """Vo e Io al barrer la carga hasta el cortocircuito."""
    f = globals()[nombre]
    vo = np.array([f(r, **kw)["o"] for r in CARGAS])
    return vo / CARGAS, vo
