"""Unidad 7: etapas de salida de las clases y los finales, simuladas con continua.py."""
import numpy as np

from continua import Continua


def _res(c, desde):
    """desde: resultado anterior de un barrido, para no arrancar de cero."""
    s = c.resolver(None if desde is None else desde.x)
    s.x = c.x
    return s


# -- potencias de una clase B con senoidal de pico Ve sobre una resistencia total R
def potencias(Ve, Vcc, R):
    """Devuelve (carga total, fuentes, los dos transistores)."""
    return Ve**2 / (2 * R), 2 * Vcc * Ve / (np.pi * R), Ve * (2 * Vcc / np.pi - Ve / 2) / R


def seguidor_b(vi, RL=8, Vcc=12, lazo=False, polar=0.0, desde=None):
    """Seguidor complementario. polar: tensión fija entre las bases. lazo: con operacional."""
    c = Continua()
    c.V("cc", "0", Vcc), c.V("ee", "0", -Vcc)
    c.V("i", "0", vi)
    if lazo:
        c.ao("i", "o", "m", vmax=Vcc, vmin=-Vcc)
    else:
        c.R("i", "m", 1e-2)
    c.V("b1", "m", polar / 2), c.V("m", "b2", polar / 2)
    c.npn("b1", "cc", "o", hfe=100, i07=.1, nombre="Q1"), c.pnp("b2", "ee", "o", hfe=100, i07=.1, nombre="Q2")
    c.R("o", "0", RL)
    return _res(c, desde)


def limites2(vi, RL=8, R3=60, hfe5=500, desde=None):
    """Límites II, ±8 V."""
    c = Continua()
    c.V("cc", "0", 8), c.V("ee", "0", -8), c.V("i", "0", vi)
    c.I("cc", "t", 2e-3)
    c.pnp("i", "a", "t", hfe=500, i07=1e-3), c.pnp("f", "ee", "t", hfe=500, i07=1e-3)
    c.R("a", "ee", 636), c.R("f", "o", 20e3), c.R("f", "0", 1e3)
    c.npn("a", "b2", "ee", hfe=hfe5, i07=.1, nombre="Q5")
    c.R("cc", "b1", R3), c.D("b1", "d", i07=.1), c.D("d", "b2", i07=.1)
    c.npn("b1", "cc", "x", hfe=155, i07=.5, nombre="Q1"), c.pnp("b2", "ee", "y", hfe=10, i07=.5, nombre="Q2")
    c.R("x", "o", 1), c.R("o", "y", 1), c.R("o", "0", RL)
    return _res(c, desde)


def final_ab(vi, RL=10, R4=3e3, desde=None):
    """Ejemplo de final, ±23 V. La entrada va con ganancia -20."""
    c = Continua()
    c.V("cc", "0", 23), c.V("ee", "0", -23), c.V("i", "0", vi)
    c.R("i", "f", 1e3), c.R("f", "o", 20e3)
    c.npn("f", "cc", "t", hfe=500, i07=1e-3), c.npn("0", "a", "t", hfe=500, i07=1e-3), c.I("t", "ee", 2e-3)
    c.R("cc", "a", 636), c.pnp("a", "b3", "cc", hfe=500, i07=1e-3, nombre="Q7")
    c.R("b3", "m", 1e3), c.R("m", "b4", R4), c.pnp("m", "b4", "b3", hfe=500, i07=1e-4, nombre="Q5")
    c.R("0", "z", 1e4)
    for a, b in (("z", "z1"), ("z1", "z2"), ("z2", "ee")):
        c.D(a, b, i07=2e-3)
    c.npn("z", "b4", "w", hfe=500, i07=.8e-3, nombre="Q6"), c.R("w", "ee", 1785)
    c.npn("b3", "cc", "p", hfe=50, i07=.05, nombre="Q3"), c.npn("p", "cc", "x", hfe=24, i07=1, nombre="Q1")
    c.pnp("b4", "ee", "n", hfe=50, i07=.05, nombre="Q4"), c.pnp("n", "ee", "y", hfe=24, i07=1, nombre="Q2")
    c.R("x", "o", 2.5), c.R("o", "y", 2.5), c.R("o", "0", RL)
    return _res(c, desde)


def ab_operacional(vi, RL=10, R2=177.5, Re=1.0, desde=None):
    """Amplificador lineal con salida clase AB, ±15 V."""
    c = Continua()
    c.V("cc", "0", 15), c.V("ee", "0", -15), c.V("i", "0", vi)
    c.ao("f", "i", "g", A=1e4, vmax=14.9, vmin=-14.9), c.R("f", "o", 1e4), c.R("f", "0", 500)
    c.R("cc", "e4", 28.8), c.pnp("g", "b2", "e4", hfe=800, i07=.1, nombre="Q4")
    c.D("b2", "d", i07=.1), c.D("d", "b1", i07=.1), c.R("b1", "ee", R2)
    c.R("cc", "c2", 14), c.npn("b2", "c2", "o", hfe=50, i07=.1, nombre="Q2"), c.pnp("c2", "o", "cc", hfe=20, i07=1, nombre="Q3")
    c.R("o", "y", max(Re, 1e-3)), c.pnp("b1", "ee", "y", hfe=70, i07=1, nombre="Q1"), c.R("o", "0", RL)
    return _res(c, desde)


def ab_a_mano(R2, RL=10.0, Re=1.0):
    """(límite positivo, límite negativo) del circuito anterior, con las cuentas del capítulo."""
    # 14 - V = 28,8 [(V + 14,3)/R2 + (V/RL + 1)/1051]
    p = (14 - 28.8 * (14.3 / R2 + 1 / 1051)) / (1 + 28.8 * (1 / R2 + 1 / (1051 * RL)))
    ve = 14.3 / R2 / (1 / R2 + 1 / (71 * (RL + Re)))
    return p, ve * RL / (RL + Re)


def limites4(vi, R3=300, R4=1600, desde=None):
    """Límites IV, ±15 V. Los espejos van como fuentes ideales de valor I."""
    I = 29.3 / (R3 + R4)
    c = Continua()
    c.V("cc", "0", 15), c.V("ee", "0", -15), c.V("i", "0", vi)
    c.npn("i", "a", "t", hfe=1e4, i07=.01), c.npn("f", "u", "t", hfe=1e4, i07=.01), c.I("t", "ee", 2 * I)
    c.R("f", "o", 9e3), c.R("f", "0", 1e3)
    c.pnp("a", "a", "cc", hfe=1e4, i07=.01), c.pnp("a", "u", "cc", hfe=1e4, i07=.01)
    c.R("cc", "v", R3), c.I("v", "ee", I), c.pnp("v", "b3", "u", hfe=1e4, i07=.01, nombre="Q12")
    c.R("b3", "m", 1e3), c.R("m", "b2", 1e3), c.pnp("m", "b2", "b3", hfe=1e4, i07=.01), c.I("b2", "ee", I)
    c.npn("b3", "k", "x", hfe=100, i07=.05, nombre="Q3"), c.pnp("k", "x", "cc", hfe=50, i07=1, nombre="Q1")
    c.R("x", "o", 1), c.R("o", "y", 1), c.pnp("b2", "ee", "y", hfe=50, i07=1, nombre="Q2"), c.R("o", "0", 10)
    return _res(c, desde)


def final24(vi, RL=10, desde=None):
    """Final del 4/7/2024, ejercicio 2, ±15 V. Con las entradas del par corregidas (realimentación negativa)."""
    c = Continua()
    c.V("cc", "0", 15), c.V("ee", "0", -15), c.V("i", "0", vi)
    c.npn("f", "cc", "t", hfe=620, i07=1e-5), c.npn("i", "a", "t", hfe=620, i07=1e-5), c.I("t", "ee", 15.5e-6)
    c.R("cc", "a", 300e3), c.pnp("a", "b5", "cc", hfe=620, i07=2e-3, nombre="Q4")
    c.R("f", "o", 22e3), c.R("f", "0", 1e3)
    c.D("b5", "d", i07=2e-3), c.D("d", "b6", i07=2e-3), c.R("b6", "ee", 8.25e3)
    c.npn("b5", "cc", "x", hfe=200, i07=1, nombre="Q5"), c.R("x", "o", 2)
    c.pnp("b6", "k", "o", hfe=250, i07=.05, nombre="Q6"), c.R("k", "ee", 14), c.npn("k", "o", "ee", hfe=20, i07=1, nombre="Q7")
    c.R("o", "0", RL)
    return _res(c, desde)


def clase_b20(vi, R4=151, desde=None):
    """Ejercicio clase B, ±20 V."""
    c = Continua()
    c.V("cc", "0", 20), c.V("ee", "0", -20), c.V("i", "0", vi)
    c.R("f", "o", 7e3), c.R("f", "0", 2e3), c.ao("i", "f", "u", A=1e4, vmax=20, vmin=-20)
    c.R("cc", "v", 1e3), c.R("v", "0", 3826), c.pnp("v", "b1", "u", hfe=800, i07=.05, nombre="Q6")
    c.R("b1", "b2", R4), c.I("b2", "ee", 39.3 / 2829)
    c.npn("b1", "cc", "x", hfe=80, i07=1, nombre="Q1"), c.R("x", "o", 1), c.R("o", "y", 1)
    c.pnp("b2", "ee", "n", hfe=11, i07=.1, nombre="Q2"), c.pnp("n", "ee", "y", hfe=9, i07=1, nombre="Q3"), c.R("o", "0", 9)
    return _res(c, desde)


GANANCIA = {"limites2": 21, "final_ab": -20, "ab_operacional": 21, "limites4": 10, "final24": 23, "clase_b20": 4.5}


def barrer(nombre, vis, **k):
    """Resuelve el circuito para cada entrada, arrancando cada vez del punto anterior."""
    f, s, r = globals()[nombre], None, []
    for v in vis:
        s = f(v, desde=s, **k)
        r.append(s)
    return r


def excursion(nombre, tope=16, **k):
    """(V_o mínima, V_o máxima) simuladas: empujo la entrada más allá del recorte."""
    v = np.linspace(0, tope / GANANCIA[nombre], 25)
    r = [s["o"] for signo in (-1, 1) for s in barrer(nombre, signo * v, **k)]
    return min(r), max(r)
