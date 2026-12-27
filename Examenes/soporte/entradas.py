"""Unidad 8: etapas de entrada, cascodes y los integrados MC1530 y CA3060, con continua.py."""
import numpy as np

from continua import Continua

# k = (K/2)(W/L) de la Recopilación 2026
KN, KP, VTN, VTP = 75e-6, 22e-6, .7, .8


def vov(i, tipo="n", wl=200):
    return np.sqrt(2 * i / ((KN if tipo == "n" else KP) * wl))


def _res(c, desde=None):
    s = c.resolver(None if desde is None else desde.x)
    s.x = c.x
    return s


def rail_a_rail(vcm, VDD=3.0, vd=1e-3, desde=None):
    """Transconductancia de un par N y un par P en paralelo, con colas reales. Devuelve (g_n, g_p)."""
    c = Continua()
    c.V("dd", "0", VDD), c.V("p", "0", vcm + vd / 2), c.V("n", "0", vcm - vd / 2)
    kn, kp, kt = KN * 50, KP * 50, 40e-6 / .2**2
    c.V("vn", "0", VTN + .2), c.V("dd", "vp", VTP + .2)
    c.mos("vn", "tn", "0", kt, VTN), c.mos("p", "a", "tn", kn, VTN, nombre="N1"), c.mos("n", "b", "tn", kn, VTN, nombre="N2")
    c.mos("vp", "tp", "dd", kt, VTP, "p"), c.mos("p", "d", "tp", kp, VTP, "p", nombre="P1"), c.mos("n", "e", "tp", kp, VTP, "p", nombre="P2")
    c.R("dd", "a", 1e4), c.R("dd", "b", 1e4), c.R("d", "0", 1e4), c.R("e", "0", 1e4)
    s = _res(c, desde)
    return (s.ic["N1"] - s.ic["N2"]) / vd, (s.ic["P2"] - s.ic["P1"]) / vd


def cascode(tipo, vo, vcm, lam=.02, desde=None, **p):
    """Corriente que sale por el terminal de salida, con la salida clavada en vo y las entradas iguales.
    Vale casi 0 mientras todos los transistores trabajan en saturación.
    tipo: "telescopico", "plegado" (Recopilación, ej. 2 y 3) o "parcial" (2P 17/11/2026)."""
    c = Continua()
    c.V("dd", "0", 3), c.V("i", "0", vcm), c.V("o", "0", vo, "O")
    if tipo == "parcial":
        kn = kp = 100e-6 / .05**2
        vn = vp = .7
        i, b1 = 200e-6, p.get("vx", .8866)
    else:
        kn, kp, vn, vp, i = KN * 100, KP * 100, VTN, VTP, 1e-3
        b1 = p.get("vb1", 1.7 if tipo == "telescopico" else 1.4)
    m = lambda *a, t="n", n=None: c.mos(*a, kn if t == "n" else kp, vn if t == "n" else vp, t, n, lam)  # noqa: E731
    c.V("b1", "0", b1)
    if tipo == "telescopico":
        m("i", "a", "t"), m("i", "b", "t"), c.I("t", "0", i)
    else:
        m("i", "a", "t", t="p"), m("i", "b", "t", t="p"), c.I("dd", "t", i)
        c.V("b3", "0", .8 if tipo == "parcial" else VTN + vov(1e-3)), m("b3", "a", "0"), m("b3", "b", "0")
    m("b1", "x", "a"), m("b1", "o", "b")
    if tipo == "parcial":                                     # espejo cascode común
        m("x", "x", "y", t="p"), m("x", "o", "z", t="p"), m("y", "y", "dd", t="p"), m("y", "z", "dd", t="p")
    else:                                                     # espejo de baja tensión
        c.V("b2", "0", p.get("vb2", 1.2))
        m("b2", "x", "y", t="p"), m("b2", "o", "z", t="p"), m("x", "y", "dd", t="p"), m("x", "z", "dd", t="p")
    if desde is None:                                         # un punto de partida razonable ayuda a Newton
        g = dict(dd=3, i=vcm, o=vo, b1=b1, a=.45, b=.45, x=1.7, y=2.4, z=2.4, b2=1.2, b3=1.0, t=vcm - .95 if tipo == "telescopico" else vcm + 1.25)
        c.x = np.array([g.get(k, 0.0) for k in c.n] + [0.0] * len(c.v))
    s = _res(c, desde) if desde is not None else _res(c, c)
    return -s.iv["O"], s


def barrer_salida(tipo, vcm, vs, medio=1.3, **k):
    """Corriente de salida para cada tensión de vs, arrancando del medio hacia los dos lados."""
    vs, y = np.asarray(vs), {}
    for lado in (vs[vs >= medio], vs[vs < medio][::-1]):
        s = None
        for v in lado:
            y[v], s = cascode(tipo, v, vcm, desde=s, **k)
    return np.array([y[v] for v in vs])


def mc1530(vd, hfe=100, desde=None):
    c, k = Continua(), dict(hfe=hfe, i07=5e-4)
    c.V("cc", "0", 6), c.V("ee", "0", -6), c.V("p", "0", vd / 2), c.V("n", "0", -vd / 2)
    c.R("cc", "c1", 7.6e3), c.R("cc", "c2", 7.6e3), c.npn("p", "c1", "t", nombre="Q1", **k), c.npn("n", "c2", "t", nombre="Q2", **k), c.I("t", "ee", 1e-3)
    c.npn("c1", "cc", "e", nombre="Q3", **k), c.npn("c2", "c4", "e", nombre="Q4", **k), c.R("cc", "c4", 3.5e3), c.R("e", "0", 1.5e3)
    c.npn("c4", "cc", "e5", nombre="Q5", **k), c.R("e5", "b8", 6e3), c.R("b8", "o", 30e3)
    c.R("0", "b7", 3.5e3), c.npn("b7", "b7", "ee", nombre="Q7", **k), c.npn("b7", "b8", "ee", nombre="Q6", **k)
    c.R("cc", "c8", 5e3), c.npn("b8", "c8", "b10", nombre="Q8", **k), c.npn("b10", "b10", "ee", nombre="Q10", **k)
    c.npn("b10", "o", "ee", hfe=hfe, i07=1.5e-3, nombre="Q11"), c.npn("c8", "cc", "o", nombre="Q19", **k)
    return _res(c, desde)


def ca3060(vd, I=100e-6, RL=1e4, unido=True, hfe=100, desde=None):
    """unido: Q5 a Q8 con todas las bases en el mismo nodo, como en el esquemático."""
    c, k = Continua(), dict(hfe=hfe, i07=1e-3)
    c.V("cc", "0", 6), c.V("ee", "0", -6), c.V("p", "0", vd / 2), c.V("n", "0", -vd / 2), c.V("cc", "vb", 2.1)
    c.npn("n", "a", "t", nombre="Q1", **k), c.npn("p", "b", "t", nombre="Q2", **k), c.I("t", "ee", I)
    m2 = "m" if unido else "mm"
    c.pnp("m", "a", "cc", nombre="Q5", **k), c.pnp("m", "m", "cc", nombre="Q7", **k), c.pnp(m2, m2, "cc", nombre="Q8", **k), c.pnp(m2, "b", "cc", nombre="Q6", **k)
    c.pnp("a", "x", "m", nombre="Q3", **k), c.pnp("b", "y", m2, nombre="Q4", **k)
    c.pnp("vb", "w", "x", nombre="Q9", **k), c.pnp("vb", "o", "y", nombre="Q10", **k)
    c.npn("w", "w", "ee", nombre="Q11", **k), c.npn("w", "o", "ee", nombre="Q12", **k), c.R("o", "0", RL)
    return _res(c, desde)


def ganancia(f, dv=1e-6, **k):
    """Ganancia de tensión alrededor de cero."""
    return (f(dv, **k)["o"] - f(-dv, **k)["o"]) / (2 * dv)
