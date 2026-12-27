"""Unidad 6: protecciones contra cortocircuito."""
import matplotlib.pyplot as plt
import numpy as np

from diagramas_u3 import ROJO, _coma, _ejes_t, _lado, _listo
from diagramas_u5 import ldo2, ldo_mos  # noqa: F401  (los mismos circuitos, con prot=...)
from estilo import AGUA, AZUL, AZUL_SUAVE, GRIS, NARANJA, NARANJA_SUAVE, TINTA
from placa import Placa, _fin
import protecciones as PR


def _paso(c, tipo="lineal", y=5.0):
    """El Darlington se dibuja como un solo transistor de paso."""
    c.borne(-.07, y), c.texto(-.3, y + .3, "$V_g$"), c.cable((0, y), (1.5, y)), c.nudo(.6, y), c.fi(.6, y, 3.4, "$I_x$", "izq"), c.cable((.6, 3.4), (.6, 2.2), (3.0, 2.2))
    c.paso(2.2, y, "npn", "$Q_1$"), c.cable((2.2, 4.2), (2.2, 2.2)), c.nudo(2.2, 2.2), c.cable((2.9, y), (4.2, y))
    c.rh(4.2, 6.0, y, "$R_s$", NARANJA), c.cable((6.0, y), (7.8, y)), c.borne(7.87, y), c.texto(7.9, y + .33, "$V_o$", color=AZUL)
    c.nudo(3.7, y), c.techo(3.7, 2.2, "npn", "$Q_p$", NARANJA), c.cable((4.4, 2.2), (6.6, 2.2), (6.6, y)), c.nudo(6.6, y), c.rv(7.4, y, 1.2, "$R_L$"), c.nudo(7.4, y), c.gnd(7.4, 1.2)
    c.nudo(1.4, 2.2), c.cable((1.4, 2.2), (1.4, 1.4)), c.flecha((1.4, 1.4), (1.4, .9)), c.texto(1.4, .6, "restador", color=GRIS, fontsize=9)


def lineal():
    c = Placa((-1.2, 8.8), (.2, 5.9), escala=0.6)
    _paso(c), c.cable((3.7, 3.0), (3.7, 5.0))
    c.corriente(4.7, 5.62, "$I_o$", .8), c.corriente(2.5, 2.42, "", .5, color=ROJO), c.texto(5.1, 4.45, "≤ 0,7 V", color=NARANJA, fontsize=9)
    return _fin()


def foldback():
    c = Placa((-1.2, 8.8), (.2, 5.9), escala=0.6)
    _paso(c), c.rv(3.7, 5.0, 3.3, "$R_3$", NARANJA, "izq"), c.cable((3.7, 3.3), (3.7, 3.0)), c.nudo(3.7, 3.3), c.rh(3.7, 5.6, 3.3, "$R_2$", NARANJA), c.gnd(5.6, 3.3)
    c.corriente(4.7, 5.62, "$I_o$", .8), c.corriente(2.5, 2.42, "", .5, color=ROJO)
    return _fin()


def tres_curvas():
    fig, (a, b) = _lado(3.6, 9.8)
    for t, col, lab in (("nada", GRIS, "sin protección"), ("lineal", AZUL, "lineal"), ("foldback", NARANJA, "foldback")):
        io, vo = PR.curva("ejemplo", tipo=t)
        rs = {"nada": 0, "lineal": .35, "foldback": 1.108}[t]
        a.plot(io, vo, color=col, label=lab), b.plot(vo, io * (12 - vo - rs * io), color=col)
    a.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", xlim=(0, 5.8), ylim=(0, 6)), a.set_title("Salida"), a.legend(fontsize=9, loc="center", bbox_to_anchor=(.66, .5))
    b.set(xlabel="$V_o$ [V] (0 = cortocircuito)", ylabel="potencia en $Q_1$ [W]", ylim=(0, 62)), b.set_title("Calor en el transistor de paso"), b.invert_xaxis()
    for v, s, col in ((59, "59 W", GRIS), (23.5, "22 W", AZUL), (10.2, "9 W", NARANJA)):
        b.text(.1, v - 1, s, color=col, ha="right", va="top" if v > 50 else "bottom", weight="bold")
    _ejes_t(a, b)
    return _listo(fig)


def plano():
    """Recorrido de Q1 en el plano V_CE - I_C, con hipérbolas de potencia."""
    fig, ax = plt.subplots(figsize=(7.4, 3.7), layout="constrained")
    v = np.linspace(.8, 13, 300)
    for p in (5, 10, 20, 40):
        ax.plot(v, p / v, color=GRIS, lw=.9, ls=":"), ax.text(12.9, p / 12.9 + .05, f"{p} W", color=GRIS, fontsize=8.5, ha="right")
    for t, col, lab, rs in (("lineal", AZUL, "lineal", .35), ("foldback", NARANJA, "foldback", 1.108)):
        io, vo = PR.curva("ejemplo", tipo=t)
        vce = 12 - vo - rs * io
        ax.plot(vce, io, color=col, label=lab), ax.plot(vce[-1], io[-1], "o", color=col)
    ax.annotate("cortocircuito", (11.3, 2.01), xytext=(9.2, 2.75), color=AZUL, fontsize=9, arrowprops=dict(arrowstyle="-", color=AZUL, lw=.8))
    ax.annotate("cortocircuito", (11.08, .83), xytext=(8.6, .35), color=NARANJA, fontsize=9, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=.8))
    ax.set(xlabel="$V_{CE}$ de $Q_1$ [V]", ylabel="$I_C$ [A]", ylim=(0, 4), xlim=(3, 13)), _ejes_t(ax), ax.legend(fontsize=9)
    return _listo(fig)


def recta(imax=2.0, icc=.8, vo=5):
    """La ecuación del foldback, con sus rectas de carga."""
    fig, ax = plt.subplots(figsize=(7.4, 3.6), layout="constrained")
    ax.plot([0, imax], [vo, vo], color=AZUL), ax.plot([imax, icc], [vo, 0], color=NARANJA)
    for r, n in ((5, "5 Ω"), (2.5, "2,5 Ω: la mínima"), (1.2, "1,2 Ω")):
        i = np.array([0, min(6 / r, 2.45)])
        ax.plot(i, r * i, color=GRIS, lw=1, ls="--"), ax.text(i[1], r * i[1] + .08, n, color=GRIS, fontsize=9, ha="center")
    for r in (5, 2.5):
        ax.plot(5 / r, 5, "o", color=AZUL)
    m = vo / (imax - icc)
    i = m * icc / (m - 1.2)
    ax.plot(i, 1.2 * i, "o", color=NARANJA), ax.plot(icc, 0, "o", color=NARANJA, clip_on=False)
    ax.text(icc - .03, .25, "$I_{cc}$", ha="right", color=NARANJA), ax.text(imax + .05, 5.05, "$I_{o,máx}$", color=NARANJA)
    ax.text(.62, 5.12, "regula", color=AZUL), ax.text(1.62, 2.55, "manda la\nprotección", color=NARANJA, fontsize=9.5)
    ax.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", ylim=(0, 6.5), xlim=(0, 2.7)), _ejes_t(ax)
    return _listo(fig)


def precio():
    """Caída en R_s contra Icc/Imax."""
    fig, ax = plt.subplots(figsize=(7.4, 3.3), layout="constrained")
    s = np.linspace(.05, 1, 800)
    for vo, col in ((5, AZUL), (9, NARANJA), (15, AGUA)):
        y = 1 / (s * (vo / .7 + 1) - 1)
        y[y < 0] = np.nan
        ax.plot(s, 100 * y, color=col, label=f"$V_o$ = {vo} V")
    ax.plot(.3, 31.67, "o", color=NARANJA), ax.annotate("Overflow, ítem z: 31,7 %", (.3, 31.67), xytext=(.47, 62), color=NARANJA, fontsize=9, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=.8))
    ax.set(xlabel="$I_{cc} / I_{o,máx}$ (1 es la protección lineal)", ylabel="$P_{R_s}/P_{R_L}$ [%]", ylim=(0, 100), xlim=(0, 1)), _ejes_t(ax), ax.legend(fontsize=9)
    return _listo(fig)


def traba():
    fig, ax = plt.subplots(figsize=(7.4, 3.4), layout="constrained")
    ax.plot([0, 2], [5, 5], color=AZUL), ax.plot([2, .8], [5, 0], color=NARANJA)
    v = np.linspace(0, 6, 200)
    ax.plot(1.3 * (1 - np.exp(-v / .35)), v, color=GRIS, ls="--"), ax.text(1.28, 5.6, "carga que pide 1,3 A", color=GRIS, fontsize=9, ha="right")
    ax.plot(1.3, 5, "o", color=AZUL), ax.annotate("acá debería trabajar", (1.3, 5), xytext=(.35, 4.1), color=AZUL, fontsize=9, arrowprops=dict(arrowstyle="-", color=AZUL, lw=.8))
    from scipy.optimize import brentq
    f = lambda q: .8 + 1.2 * q / 5 - 1.3 * (1 - np.exp(-q / .35))
    q = brentq(f, .2, .9)
    ax.plot(.8 + .24 * q, q, "o", color=ROJO), ax.annotate("acá se traba al arrancar", (.8 + .24 * q, q), xytext=(1.35, .5), color=ROJO, fontsize=9, arrowprops=dict(arrowstyle="-", color=ROJO, lw=.8))
    ax.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", ylim=(0, 6), xlim=(0, 2.4)), _ejes_t(ax)
    return _listo(fig)


def curvas_clase6():
    fig, (a, b) = _lado(3.4, 9.8)
    for p, col, lab in (("nada", GRIS, "sin protección"), ("cola", NARANJA, "con $Q_p$")):
        io, vo = PR.curva("clase6_2", prot=p)
        a.plot(io, vo, color=col, label=lab)
    for p, col, lab in (("gate", ROJO, "$Q_2$ a la compuerta"), ("zener", NARANJA, "$Q_2$ al zener")):
        io, vo = PR.curva("clase6_mos", prot=p)
        b.plot(io, vo, color=col, label=lab)
    a.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", xlim=(0, 1.8), ylim=(0, 6)), a.set_title("Ejemplo 41"), a.legend(fontsize=9, loc="lower left")
    b.set(xlabel="$I_o$ [A]", xlim=(0, 5), ylim=(0, 17)), b.set_title("Ejemplo 42"), b.legend(fontsize=9, loc="center right")
    b.annotate("se dispara:\n15 V en la carga", (2.7, 15), xytext=(.35, 11.6), color=ROJO, fontsize=9)
    _ejes_t(a, b)
    return _listo(fig)


def overflow():
    c = Placa((-1.2, 14.6), (-1.5, 9.0), escala=0.56)
    y = 8.0
    c.borne(-.07, y), c.texto(-.2, y + .35, "$V_2$ 15 V"), c.cable((0, y), (8.5, y))
    c.nudo(1.0, y), c.diodo(1.0, y, 6.9, "$D_1$", "izq"), c.diodo(1.0, 6.9, 5.8, "$D_2$", "izq"), c.nudo(1.0, 5.8), c.rv(1.0, 5.8, 4.3, "$R_7$ 820", lado="izq"), c.gnd(1.0, 4.3), c.cable((1.0, 5.8), (2.2, 5.8))
    c.nudo(2.9, y), c.rv(2.9, y, 6.5, "$R_6$ 100", lado="izq"), c.q(2.9, 5.8, "pnp", "$Q_6$"), c.cable((2.9, 5.1), (2.9, 5.0), (3.84, 5.0)), c.salto(4.0, 5.0), c.cable((4.16, 5.0), (8.9, 5.0)), c.nudo(6.0, 5.0), c.nudo(7.6, 5.0)
    c.q(4.0, 2.6, "npn", "$Q_5$"), c.cable((4.0, 3.3), (4.0, y)), c.nudo(4.0, y), c.rh(1.5, 3.3, 2.6, "$R_8$ 4,7k"), c.gnd(1.5, 2.6)
    c.q(6.0, 2.6, "npn", "$Q_4$", esp=True), c.cable((6.0, 3.3), (6.0, 5.0)), c.cable((4.0, 1.9), (4.0, 1.7), (6.0, 1.7), (6.0, 1.9)), c.nudo(5.0, 1.7), c.rv(5.0, 1.7, .1, "$R_9$ 270"), c.nudo(5.0, .1)
    c.zener(5.0, .1, -1.1, "3,3 V", "izq", catodo_abajo=True), c.gnd(5.0, -1.1), c.rh(2.6, 5.0, .1, "$R_1$ 270"), c.cable((2.6, .1), (2.0, .1)), c.borne(1.93, .1), c.texto(1.7, .1, "$-V_1$ −12 V", ha="right", fontsize=9.5)
    c.cable((6.7, 2.6), (7.3, 2.6)), c.nudo(7.3, 2.6), c.rv(7.3, 2.6, .1, "$R_{10}$ 10k"), c.cable((7.3, .1), (5.0, .1)), c.rh(7.3, 9.6, 2.6, "$R_5$ (50k, ajuste)"), c.cable((9.6, 2.6), (12.0, 2.6))
    c.paso(7.6, 7.0, "npn", "$Q_2$"), c.cable((6.9, 7.0), (6.9, y)), c.nudo(6.9, y), c.cable((7.6, 6.2), (7.6, 5.0)), c.cable((8.3, 7.0), (9.2, 7.0), (9.2, 7.2)), c.paso(9.2, y, "npn", "$Q_1$"), c.cable((9.9, y), (12.0, y))
    c.rv(12.0, y, 6.3, "$R_4$ 0,67", NARANJA), c.cable((12.0, 6.3), (12.0, 2.6)), c.nudo(10.7, y), c.rv(10.7, y, 6.3, "$R_3$ 500", NARANJA, "izq"), c.cable((10.7, 6.3), (10.7, 6.1), (9.6, 6.1)), c.nudo(9.6, 6.1), c.rh(8.1, 9.6, 6.1, "", NARANJA), c.texto(8.85, 6.42, "$R_2$ 15k", color=NARANJA, fontsize=9.5), c.gnd(8.1, 6.1)
    c.techo(9.6, 5.0, "npn", "$Q_3$", NARANJA), c.cable((9.6, 5.8), (9.6, 6.1)), c.cable((10.3, 5.0), (12.0, 5.0)), c.nudo(12.0, 5.0), c.nudo(12.0, 4.0), c.cable((12.0, 4.0), (13.4, 4.0)), c.texto(12.8, 4.33, "$V_o$", color=AZUL), c.rv(13.4, 4.0, 2.4, "$R_L$"), c.gnd(13.4, 2.4)
    return _fin()


def overflow_curvas():
    fig, (a, b) = _lado(3.6, 9.8)
    io, vo = PR.curva("overflow")
    a.plot(io, vo, color=AZUL, label="simulado"), a.plot([0, 1.5274, 1.0797], [9, 9, 0], color=NARANJA, ls="--", lw=1.4, label="con $V_{BE}$ = 0,7 V")
    a.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", xlim=(0, 1.9), ylim=(0, 10.5)), a.legend(fontsize=9, loc="lower left"), a.set_title("Ítem d")
    x = np.linspace(0, 1.767, 300)
    b.plot(x, 36.7 * x - 20.77 * x**2, color=GRIS, ls=":", lw=1.4), b.plot([0], [0])
    r, q = np.linspace(0, 1.5274, 100), np.linspace(1.0797, 1.5274, 100)
    b.plot(r, 6 * r - .67 * r**2, color=AZUL, label="en regulación"), b.plot(q, 36.7 * q - 20.77 * q**2, color=NARANJA, lw=3, label="en protección")
    b.plot(1.0797, 15.41, "o", color=ROJO), b.text(1.12, 15.7, "15,4 W en corto", color=ROJO, fontsize=9), b.text(.883, 16.5, "0,88 A: acá no\nllega nunca", color=GRIS, fontsize=9, ha="center", va="bottom")
    b.set(xlabel="$I_o$ [A]", ylabel="$P_{Q1}$ [W]", ylim=(0, 20), xlim=(0, 1.9)), b.legend(fontsize=9, loc="lower left", bbox_to_anchor=(0, .42)), b.set_title("Ítem g"), _ejes_t(a, b)
    return _listo(fig)


def sensado_arriba():
    """Foldback con PNP del lado de la entrada, y el espejo que hace falta con un paso NPN."""
    c = Placa((-1.0, 9.8), (-.6, 5.9), escala=0.6)
    y = 5.0
    c.borne(-.07, y), c.texto(-.3, y + .3, "$V_g$"), c.cable((0, y), (.9, y)), c.rh(.9, 2.9, y, "$R_4$", NARANJA), c.cable((2.9, y), (5.5, y)), c.paso(6.2, y, "npn", "$Q_1$"), c.cable((6.9, y), (8.8, y)), c.borne(8.87, y), c.texto(8.9, y + .33, "$V_o$", color=AZUL)
    c.nudo(.5, y), c.cable((.5, y), (.5, 2.6), (1.7, 2.6)), c.nudo(3.3, y)
    c.techo(2.4, 2.6, "pnp", "$Q_3$", NARANJA), c.rv(3.3, y, 3.6, "$R_3$", NARANJA), c.cable((3.3, 3.6), (2.4, 3.6), (2.4, 3.4)), c.nudo(3.3, 3.6), c.rh(3.3, 5.6, 3.6, "$R_2$", NARANJA), c.cable((5.6, 3.6), (6.04, 3.6)), c.salto(6.2, 3.6), c.cable((6.36, 3.6), (7.8, 3.6), (7.8, y)), c.nudo(7.8, y)
    c.cable((3.1, 2.6), (3.9, 2.6), (3.9, 1.6)), c.corriente(4.1, 2.5, "$I_f$", 0, -.6), c.q(3.9, .9, "npn", "", esp=True), c.gnd(3.9, .2), c.nudo(3.9, 1.8), c.cable((3.9, 1.8), (4.9, 1.8), (4.9, .9)), c.cable((4.6, .9), (5.5, .9)), c.nudo(4.9, .9), c.q(6.2, .9, "npn", ""), c.gnd(6.2, .2), c.cable((6.2, 1.6), (6.2, 4.2)), c.corriente(6.4, 2.8, "$I_f$", 0, -.6)
    return _fin()
