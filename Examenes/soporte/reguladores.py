"""Circuitos de la unidad 5 resueltos con transistores exponenciales (continua.py)."""
from functools import lru_cache

import numpy as np

from continua import Continua


def basico(RL, vg=10):
    """El regulador de la clase: zener de 4,3 V, Q2 de error (870) y Q1 de paso (49)."""
    c = Continua()
    c.V("g", "0", vg), c.I("g", "b", 30e-3), c.I("g", "z", 30e-3), c.D("0", "z", vz=4.3, rz=.01)
    c.npn("o", "b", "z", hfe=870, i07=10e-3, nombre="Q2"), c.npn("b", "g", "o", hfe=49, i07=1, nombre="Q1")
    c.R("o", "0", RL)
    return c.resolver()


def ldo1(RL, vg=15, Re=100):
    """Clase 6, primer circuito."""
    c = Continua()
    c.V("g", "0", vg, "g"), c.R("g", "z", 1e3), c.D("0", "z", vz=2.7, rz=.01)
    c.npn("z", "b", "e", hfe=400, i07=10e-3, nombre="Q2"), c.npn("m", "g", "e", hfe=400, i07=10e-3, nombre="Q3"), c.R("e", "0", Re)
    c.pnp("b", "o", "g", hfe=50, i07=1, nombre="Q1"), c.R("o", "m", 2700), c.R("m", "0", 1000), c.R("o", "0", RL)
    return c.resolver()


def ldo2(RL, R1=150, R2=1428.8, hfe=1e4):
    """Clase 6, segundo circuito. hfe: el de los transistores de señal (I_C = I_E)."""
    c = Continua()
    s = dict(hfe=hfe, i07=7e-3)
    c.V("g", "0", 15), c.pnp("p", "p", "g", nombre="Q7", **s), c.pnp("p", "t", "g", nombre="Q5", **s), c.pnp("p", "t", "g", nombre="Q6", **s)
    c.R("p", "z", R2), c.D("0", "z", vz=4.7, rz=.01), c.R("z", "0", 47e3), c.R("z", "b3", 47e3)
    c.pnp("b3", "0", "t", nombre="Q3", **s), c.pnp("o", "x", "t", nombre="Q4", **s), c.R("x", "0", R1)
    c.npn("x", "y", "0", hfe=19, i07=50e-3, nombre="Q2"), c.pnp("y", "o", "g", hfe=9, i07=.5, nombre="Q1"), c.R("o", "0", RL)
    return c.resolver()


def ldo_mos(RL, vg=20, k=3.0):
    """Clase 6, tercer circuito. k sale de 3 A con V_SG = 5 V y V_T = 4 V."""
    c = Continua()
    c.V("g", "0", vg), c.R("g", "z", 330), c.D("0", "z", vz=5.7, rz=.01), c.R("g", "x", 10e3)
    c.npn("z", "x", "o", hfe=500, i07=.5e-3, nombre="Q1"), c.mos("x", "o", "g", k, 4, "p", nombre="M1"), c.R("o", "0", RL)
    return c.resolver()


def diseno(RL, Ra, vg=15, h1=10, h2=40):
    """El regulador del ejercicio de diseño, con las h_fe mínimas."""
    c = Continua()
    c.V("g", "0", vg), c.R("g", "z", 2280), c.D("0", "z", vz=3.6, rz=.01)
    c.npn("z", "g", "e", hfe=420, nombre="Q4"), c.npn("m", "b", "e", hfe=420, nombre="Q2"), c.I("e", "0", 24e-3)
    # espejo PNP de 12 mA, para que pueda saturar
    c.pnp("p", "p", "g", hfe=420, i07=12e-3), c.pnp("p", "b", "g", hfe=420, i07=12e-3, nombre="Qx"), c.R("p", "0", 1190)
    c.npn("b", "g", "b1", hfe=h2, i07=.23, nombre="Q3"), c.npn("b1", "g", "o", hfe=h1, i07=2.5, nombre="Q1")
    c.R("o", "m", Ra), c.R("m", "0", 1000), c.R("o", "0", RL)
    return c.resolver()


@lru_cache
def barrido_clase():
    RL = np.concatenate([[1e6, 100, 30], 5 / np.linspace(.3, 1.45, 24), np.geomspace(3.4, .02, 30)])
    vo = np.array([basico(r)["o"] for r in RL])
    return vo / RL, vo


@lru_cache
def barrido_entrada():
    vg = np.concatenate([np.linspace(.3, 18, 60)])
    a = np.array([ldo1(20, v)["o"] for v in vg])
    b = np.array([diseno(20, 1000 * (10 / 3.6 - 1), v)["o"] for v in vg])
    return vg, a, b
