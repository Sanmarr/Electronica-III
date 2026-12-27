"""Unidad 9: fully differential y offset."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon

import diferencial as DF
from diagramas_u3 import ROJO, _coma, _ejes_t, _lado, _listo
from diagramas_u7 import _par_bajo
from diagramas_u8 import _ent
from estilo import AZUL, AZUL_SUAVE, FONDO, GRIS, NARANJA, TINTA
from placa import Placa, _fin


def _fd(c, x, y, nombre="", arriba="−", x2=None):
    """Amplificador con dos entradas (x, y ± 0.6) y dos salidas, que llegan hasta x2."""
    x2 = x2 or x + 2.4
    for s in (.6, -.6):
        c.cable((x + 1.0, y + s), (x2, y + s))
    c.ax.add_patch(Polygon([(x, y + 1.2), (x + 2.0, y), (x, y - 1.2)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, joinstyle="round", zorder=3))
    b = "+" if arriba == "−" else "−"
    c.texto(x + .22, y + .6, arriba, fontsize=11), c.texto(x + .22, y - .6, b, fontsize=11), c.texto(x + .92, y + .32, b, fontsize=10), c.texto(x + .92, y - .32, arriba, fontsize=10), c.texto(x + .62, y, nombre, fontsize=9)


def _pila(c, x1, x2, y, nombre="", mas="der", color=NARANJA):
    """Batería horizontal entre x1 y x2. mas: lado del terminal positivo."""
    xm, s = (x1 + x2) / 2, 1 if mas == "der" else -1
    c.cable((x1, y), (xm - .08, y)), c.cable((x2, y), (xm + .08, y))
    c.cable((xm + s * .08, y - .3), (xm + s * .08, y + .3), color=color, lw=1.8), c.cable((xm - s * .08, y - .16), (xm - s * .08, y + .16), color=color, lw=3)
    c.texto(xm + s * .3, y + .25, "+", color=color, fontsize=9), c.texto(xm, y + .55, nombre, color=color)


def _mezcla(c, x, y):
    c.ax.add_patch(Circle((x, y), .3, fc=FONDO, ec=TINTA, lw=1.6, zorder=3))
    for s in (1, -1):
        c.ax.plot([x - .2, x + .2], [y - s * .2, y + s * .2], color=TINTA, lw=1.6, zorder=4)


# ---------------------------------------------------------------- modos
def descomponer():
    t = np.linspace(0, 2, 400)
    s = np.sin(2 * np.pi * t)
    fig, ax = plt.subplots(1, 3, figsize=(9.6, 2.7), sharey=True, layout="constrained")
    for a, u, v, ti in ((ax[0], 5 * s, 0 * s, "lo que entra"), (ax[1], 2.5 * s, -2.5 * s, "parte diferencial"), (ax[2], 2.5 * s, 2.5 * s, "parte común")):
        a.plot(t, u, color=AZUL, label="$v_1$"), a.plot(t, v, color=NARANJA, ls="--", label="$v_2$"), a.set(title=ti, xticks=[], xlabel="tiempo"), _ejes_t(a), a.set_xticks([])
    ax[0].set_ylabel("[mV]"), ax[0].legend(fontsize=9, loc="lower left"), ax[0].text(2.1, 5.2, "=", fontsize=16, clip_on=False), ax[1].text(2.1, 5.2, "+", fontsize=16, clip_on=False)
    return _listo(fig)


def red():
    """Red de entrada de la Recopilación y sus dos semicircuitos."""
    c = Placa((-.7, 13.6), (-1.4, 4.6), escala=.6)
    c.texto(1.8, 4.3, "la red", weight="bold")
    c.borne(0, 3.4), c.texto(-.2, 3.4, "1", ha="right"), c.borne(0, .6), c.texto(-.2, .6, "2", ha="right")
    c.cable((.07, 3.4), (1.0, 3.4)), c.cable((.07, .6), (1.0, .6)), c.nudo(1.0, 3.4), c.nudo(1.0, .6), c.rv(1.0, 3.4, .6, "$R_d$", lado="izq"), c.rh(1.0, 3.0, 3.4, "$R_1$"), c.rh(1.0, 3.0, .6, "$R_1$", abajo=True)
    c.cable((3.0, 3.4), (3.0, .6)), c.nudo(3.0, 2.0), c.cable((3.0, 2.0), (3.9, 2.0)), c.rv(3.9, 2.0, .2, "$R_2$"), c.gnd(3.9, .2), c.texto(3.2, 2.3, "$c$", color=GRIS)
    x = 6.0
    c.texto(x + 1.3, 4.3, "modo diferencial", weight="bold", color=AZUL), _ent(c, x, 3.0, "$v_d/2$"), c.cable((x + .07, 3.0), (x + .8, 3.0)), c.nudo(x + .8, 3.0), c.rv(x + .8, 3.0, 1.0, "$R_d/2$", lado="der"), c.gnd(x + .8, 1.0), c.rh(x + .8, x + 2.6, 3.0, "$R_1$"), c.cable((x + 2.6, 3.0), (x + 2.6, 1.0)), c.gnd(x + 2.6, 1.0)
    c.texto(x + 1.4, -.35, "$c$ no se mueve: es una masa", fontsize=9, color=GRIS)
    x = 10.4
    c.texto(x + 1.4, 4.3, "modo común", weight="bold", color=NARANJA), _ent(c, x, 3.0, "$v_c$"), c.cable((x + .07, 3.0), (x + .3, 3.0)), c.rh(x + .3, x + 2.3, 3.0, "$R_1$"), c.rv(x + 2.3, 3.0, 1.0, "$2R_2$", lado="izq"), c.gnd(x + 2.3, 1.0)
    c.texto(x + 1.3, -.35, "por $R_d$ no va corriente:\n$R_2$ se parte en dos de $2R_2$", fontsize=9, color=GRIS)
    return _fin()


def par_fd():
    """Par con dos salidas y sus semicircuitos."""
    c = Placa((-1.2, 14.2), (-.6, 7.4), escala=.58)
    x, xr = 1.4, 3.8
    c.riel(x - .6, 4.4, 6.6, "$V_{CC}$"), c.q(x, 5.2, "pnp", "", True), c.q(xr, 5.2, "pnp", ""), c.cable((x + .7, 5.2), (xr - .7, 5.2)), c.cable((x, 5.9), (x, 6.6)), c.cable((xr, 5.9), (xr, 6.6))
    c.nudo(2.6, 5.2), c.cable((2.6, 5.2), (2.6, 5.45)), c.borne(2.6, 5.52), c.texto(2.75, 5.8, "$V_{BP}$ fija", ha="left", fontsize=9)
    c.cable((x, 4.5), (x, 3.3)), c.cable((xr, 4.5), (xr, 3.3)), _par_bajo(c, x, xr, 2.6, "$Q_1$", "$Q_2$"), _ent(c, x - .77, 2.6, "$v_1$"), c.borne(xr + .77, 2.6), c.texto(xr + .95, 2.6, "$v_2$", ha="left")
    c.nudo(x, 3.9), c.cable((x, 3.9), (x - .7, 3.9)), _ent(c, x - .77, 3.9, "$v_{o1}$"), c.nudo(xr, 3.9), c.cable((xr, 3.9), (xr + .7, 3.9)), _ent(c, xr + .77, 3.9, "$v_{o2}$", "der")
    c.nudo(2.6, 1.9), c.fi(2.6, 1.9, .3, "$I_T$"), c.gnd(2.6, .3), c.cable((2.6, 1.6), (1.3, 1.6)), c.nudo(2.6, 1.6), c.rv(1.3, 1.6, .3, "$R_o$", lado="izq"), c.gnd(1.3, .3)
    for x, ti, col, k in ((8.2, "modo diferencial\n(una mitad)", AZUL, 0), (11.8, "modo común\n(las dos mitades juntas)", NARANJA, 1)):
        c.texto(x + .2, 7.0, ti, weight="bold", color=col, fontsize=9.5), c.q(x, 2.8, "npn", ""), _ent(c, x - .77, 2.8, "$v_c$" if k else "$v_d/2$"), c.rv(x, 5.8, 4.0, "$r_{ce}/2$"), c.cable((x - .3, 5.8), (x + .3, 5.8), lw=2.2), c.cable((x, 4.0), (x, 3.5)), c.nudo(x, 3.8), c.salida(x, x + 1.0, 3.8, "$v_{oc}$" if k else "$v_{o1}$"), c.cable((x, 2.1), (x, 1.7))
        if k:
            c.rv(x, 1.7, .3, "$R_o$"), c.gnd(x, .3)
        else:
            c.gnd(x, 1.7)
    return _fin()


def realimentado(valores=False):
    c = Placa((-1.6, 9.4), (-.1, 5.3), escala=.62)
    y = 2.6
    _fd(c, 3.4, y, "$A$", x2=7.6)
    a, b = ("$R_1$", "$R_2$") if valores else ("$R_a$", "$R_b$")
    for s, v, n, o in ((1, "$v_1$", "$a$", "$v_{o1}$"), (-1, "$v_2$", "$b$", "$v_{o2}$")):
        yy = y + s * .6
        _ent(c, 0, yy, v), c.cable((.07, yy), (.4, yy)), c.rh(.4, 2.2, yy, a, abajo=s < 0), c.cable((2.2, yy), (3.4, yy)), c.nudo(2.7, yy), c.texto(2.45, yy - s * .3, n, color=GRIS)
        c.cable((2.7, yy), (2.7, y + s * 2.1), (3.6, y + s * 2.1)), c.rh(3.6, 5.6, y + s * 2.1, b, abajo=s < 0), c.cable((5.6, y + s * 2.1), (6.7, y + s * 2.1), (6.7, yy)), c.nudo(6.7, yy), _ent(c, 7.67, yy, o, "der")
    c.cable((4.1, y - .78), (4.1, y - 1.15)), c.texto(4.1, y - 1.4, "$V_{OCM}$", color=NARANJA, fontsize=9.5)
    return _fin()


# ---------------------------------------------------------------- con transistores
def dos_etapas():
    c = Placa((-3.6, 9.6), (-.6, 8.2), escala=.6)
    xl, xr, x7, x6 = 2.0, 4.0, -.6, 6.6
    c.riel(x7 - .5, x6 + .5, 7.4, "$V_{DD}$")
    c.m(xl, 6.4, "p", "$M_5$", True), c.m(xr, 6.4, "p", "$M_4$"), c.cable((xl + .8, 6.4), (xr - .8, 6.4)), c.nudo(3.0, 6.4), c.cable((3.0, 6.4), (3.0, 6.7)), c.texto(3.0, 6.95, "$V_{biasP}$", fontsize=9)
    c.m(xl, 3.6, "n", "$M_1$"), c.m(xr, 3.6, "n", "$M_2$", True), c.cable((xl, 3.0), (xr, 3.0)), c.nudo(3.0, 3.0), _ent(c, xl - .87, 3.6, "$V_{in-}$"), _ent(c, xr + .87, 3.6, "$V_{in+}$", "der")
    for x in (xl, xr):
        c.cable((x, 7.0), (x, 7.4)), c.cable((x, 5.8), (x, 4.2)), c.nudo(x, 5.0)
    c.m(x7, 5.0, "p", "$M_7$", True), c.cable((x7 + .8, 5.0), (xl, 5.0)), c.m(x6, 5.0, "p", "$M_6$"), c.cable((x6 - .8, 5.0), (xr, 5.0))
    c.m(x7, 1.2, "n", "$M_8$", True), c.m(x6, 1.2, "n", "$M_9$"), c.m(3.0, 1.2, "n", "$M_3$"), c.cable((3.0, 1.8), (3.0, 3.0)), c.cable((x7 + .8, 1.2), (2.2, 1.2)), c.nudo(1.2, 1.2), c.cable((1.2, 1.2), (1.2, 1.5)), c.texto(1.2, 1.75, "$V_{biasN}$", fontsize=9)
    c.nudo(1.9, 1.2), c.cable((1.9, 1.2), (1.9, .2), (4.6, .2), (4.6, 1.2), (x6 - .8, 1.2))
    for x, s, n in ((x7, -1, "$V_{o-}$"), (x6, 1, "$V_{o+}$")):
        c.cable((x, 5.6), (x, 7.4)), c.cable((x, 4.4), (x, 1.8)), c.nudo(x, 3.1), c.cable((x, 3.1), (x + s, 3.1)), _ent(c, x + s * 1.07, 3.1, n, "der" if s > 0 else "izq")
    for x in (x7, 3.0, x6):
        c.gnd(x, .6)
    c.texto(xl + .15, 5.25, "$X$", color=NARANJA, ha="left"), c.texto(xr - .15, 5.25, "$Y$", color=NARANJA, ha="right")
    return _fin()


def telescopico():
    c = Placa((-3.4, 11.2), (-.8, 10.6), escala=.6)
    xl, xr, xm = 1.4, 6.6, 4.0
    c.riel(xl - .6, xr + .6, 9.9, "2,5 V")
    c.m(xl, 8.9, "p", "$M_3$", True), c.m(xr, 8.9, "p", "$M_4$"), c.m(xl, 7.2, "p", "$M_{3C}$"), c.m(xr, 7.2, "p", "$M_{4C}$", True), c.m(xl, 3.6, "n", "$M_{1C}$"), c.m(xr, 3.6, "n", "$M_{2C}$", True), c.m(xl, 1.9, "n", "$M_1$"), c.m(xr, 1.9, "n", "$M_2$", True)
    for x, s, o, i in ((xl, -1, "$V_{o1}$", "$V_{in+}$"), (xr, 1, "$V_{o2}$", "$V_{in-}$")):
        l = "izq" if s < 0 else "der"
        c.cable((x, 9.5), (x, 9.9)), c.cable((x, 8.3), (x, 7.8)), c.cable((x, 6.6), (x, 4.2)), c.cable((x, 3.0), (x, 2.5)), c.nudo(x, 5.9), c.cable((x, 5.9), (x + s * .8, 5.9)), _ent(c, x + s * .87, 5.9, o, l)
        _ent(c, x + s * .87, 7.2, "$V_{CASP}$", l), _ent(c, x + s * .87, 3.6, "$V_{CASN}$", l), _ent(c, x + s * .87, 1.9, i, l), c.nudo(x, 4.7)
    c.cable((xl, 1.3), (xr, 1.3)), c.nudo(xm, 1.3), c.m(xm, .5, "n", "$M_5$"), c.cable((xm, 1.1), (xm, 1.3)), c.gnd(xm, -.1), _ent(c, xm - .87, .5, "$V_B$"), c.texto(xm + .2, 1.6, "$V_x$", color=NARANJA)
    c.rh(xl, xm, 4.7, "$R_S$", abajo=True), c.rh(xm, xr, 4.7, "$R_S$", abajo=True), c.nudo(xm, 4.7), c.texto(xm, 4.35, "$V_{sense}$", fontsize=9, color=GRIS)
    up, dn, out = c.ao(3.2, 6.6, "−", "$A_E$")
    c.cable(dn, (2.8, dn[1]), (2.8, 5.4), (xm, 5.4), (xm, 4.7), color=NARANJA), c.cable(up, (2.75, up[1])), c.borne(2.68, up[1]), c.texto(2.7, 7.35, "$V_{REF}$", fontsize=9)
    c.cable(out, (5.1, out[1]), (5.1, 8.9), color=NARANJA), c.cable((xl + .8, 8.9), (xr - .8, 8.9), color=NARANJA), c.nudo(5.1, 8.9, NARANJA), c.texto(3.6, 9.2, "$V_{CMFB}$", color=NARANJA)
    return _fin()


def cmfb_simulado():
    di = np.round(np.sort(np.r_[np.linspace(-2, 2, 41), np.linspace(-.2, .2, 41)[1::2]]), 4) * 1e-6
    fig, ax = plt.subplots(figsize=(7.2, 3.2), layout="constrained")
    for lazo, col, n in ((False, NARANJA, "sin lazo"), (True, AZUL, "con lazo, $A_E$ = 10")):
        ax.plot(di * 1e6, DF.barrido_cmfb(lazo, di), color=col, label=n)
    ax.axhspan(.7, 1.9, color=AZUL_SUAVE, alpha=.45, zorder=0), ax.text(-1.95, 1.75, "zona útil de la salida", color=GRIS, fontsize=9, va="center")
    ax.set(xlabel="corriente de más en $M_3$ y en $M_4$ [µA]", ylabel="modo común de salida [V]", ylim=(0, 2.5)), _ejes_t(ax), ax.legend(fontsize=9, loc="lower right")
    return _listo(fig)


def excursion():
    fig, ax = plt.subplots(figsize=(7.2, 2.9), layout="constrained")
    v = np.linspace(.7, 1.9, 200)
    ax.plot(v, 2 * np.minimum(1.9 - v, v - .7), color=AZUL), ax.plot(1.3, 1.2, "o", color=NARANJA), ax.text(1.33, 1.2, "$V_{REF}$ = 1,3 V", color=NARANJA, va="center")
    ax.text(.86, .75, "limita abajo", color=GRIS, ha="center", fontsize=9), ax.text(1.75, .75, "limita arriba", color=GRIS, ha="center", fontsize=9)
    ax.set(xlabel="$V_{REF}$ [V]", ylabel="amplitud de $v_{od}$ [V]", ylim=(0, 1.35)), _ejes_t(ax)
    return _listo(fig)


def parcial_1c():
    c = Placa((-1.4, 13.4), (-1.6, 8.0), escala=.58)
    xl, xr = .8, 3.4
    c.riel(xl - .5, xr + .5, 7.3, "15 V"), c.q(xl, 6.1, "pnp", "$Q_3$", True), c.q(xr, 6.1, "pnp", "$Q_4$"), c.cable((xl + .7, 6.1), (xr - .7, 6.1)), c.nudo(2.1, 6.1, NARANJA)
    _par_bajo(c, xl, xr, 2.0, "$Q_1$", "$Q_2$"), _ent(c, xl - .77, 2.0, "$V_{i+}$"), c.borne(xr + .77, 2.0), c.texto(xr + .8, 1.65, "$V_{i-}$"), c.nudo(2.1, 1.3), c.fi(2.1, 1.3, -.1, "1 mA"), c.gnd(2.1, -.1)
    for x in (xl, xr):
        c.cable((x, 6.8), (x, 7.3)), c.cable((x, 5.4), (x, 2.7))
    def buf(x, y, s):
        c.ax.add_patch(Polygon([(x, y + .45), (x + s * .9, y), (x, y - .45)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(x + s * .32, y, "K=1", fontsize=7)
    c.nudo(xr, 3.8), c.cable((xr, 3.8), (5.2, 3.8)), buf(5.2, 3.8, 1), c.cable((6.1, 3.8), (7.0, 3.8)), c.rh(7.0, 9.4, 3.8, "$R_L$"), c.cable((9.4, 3.8), (10.3, 3.8)), buf(11.2, 3.8, -1)
    c.nudo(xl, 4.8), c.cable((xl, 4.8), (xr - .16, 4.8)), c.salto(xr, 4.8), c.cable((xr + .16, 4.8), (11.8, 4.8), (11.8, 3.8), (11.2, 3.8))
    c.nudo(6.7, 3.8), c.nudo(9.7, 3.8), c.cable((6.7, 3.8), (6.7, 2.7)), c.cable((9.7, 3.8), (9.7, 2.7)), c.rh(6.7, 8.2, 2.7, "$R$"), c.rh(8.2, 9.7, 2.7, "$R$"), c.nudo(8.2, 2.7)
    up, dn, out = c.ao(9.0, .7, "+", "$U_1$")
    c.cable((8.2, 2.7), (8.2, up[1]), up), c.cable(dn, (6.4, dn[1])), c.nudo(6.4, dn[1]), c.rv(6.4, 1.9, dn[1], "$R$", lado="izq"), c.rv(6.4, dn[1], -1.1, "$R$", lado="izq"), c.gnd(6.4, -1.1), c.alim(6.4, 1.9, "15 V"), c.texto(7.6, .05, "7,5 V", fontsize=9, color=GRIS)
    c.cable(out, (12.6, .7), (12.6, 5.6), (xr + .16, 5.6), color=NARANJA)
    c.salto(xr, 5.6, NARANJA), c.cable((xr - .16, 5.6), (2.1, 5.6), (2.1, 6.1), color=NARANJA), c.texto(11.5, .95, "$V_x$", color=NARANJA), c.texto(8.6, 5.85, "la conexión que falta", color=NARANJA)
    return _fin()


# ---------------------------------------------------------------- offset
def offset():
    c = Placa((-1.2, 9.6), (.3, 4.4), escala=.62)
    up, dn, out = c.ao(4.4, 2.0, "−", "$A$")
    _pila(c, 2.4, 3.8, dn[1], "$V_{off}$", "der"), c.cable((3.8, dn[1]), dn), c.cable((2.4, dn[1]), (2.4, .9)), c.gnd(2.4, .9)
    c.cable(up, (2.2, up[1])), c.nudo(3.4, up[1]), c.rh(.4, 2.2, up[1], "$R_1$"), c.cable((.4, up[1]), (.4, 1.9)), c.gnd(.4, 1.9), c.cable((3.4, up[1]), (3.4, 3.7), (4.2, 3.7)), c.rh(4.2, 6.0, 3.7, "$R_2$"), c.cable((6.0, 3.7), (6.8, 3.7), (6.8, 2.0)), c.nudo(6.8, 2.0), c.cable(out, (6.8, 2.0)), c.salida(6.8, 7.6, 2.0, "")
    c.texto(7.2, 1.3, "$V_{off}\\,(1+\\dfrac{R_2}{R_1})$", ha="left", color=NARANJA)
    return _fin()


def anchos():
    v = np.linspace(.5, 1.3, 400)
    fig, ax = plt.subplots(figsize=(6.8, 3.1), layout="constrained")
    for vo, col, n in ((.1, AZUL, "ancho: $W/L$ = 267"), (.4, NARANJA, "angosto: $W/L$ = 16,7")):
        i = 100 * (np.clip(v - .7, 0, None) / vo) ** 2
        ax.plot(v, i, color=col, label=n), ax.plot([.7 + vo] * 2, [0, 100], color=col, ls=":", lw=1.3)
    ax.axhline(100, color=GRIS, ls="--", lw=1), ax.text(.5, 104, "misma corriente", color=GRIS, fontsize=9)
    ax.set(xlabel="$V_{GS}$ [V]", ylabel="$I_D$ [µA]", ylim=(0, 200)), _ejes_t(ax), ax.legend(fontsize=9, loc="upper left")
    return _listo(fig)


def histogramas():
    fig, (a, b) = _lado(3.0)
    for vo, col in ((.1, AZUL), (.4, NARANJA)):
        p, e = DF.montecarlo(vo)
        n = f"$V_{{ov}}$ = {_coma(vo)} V"
        a.hist(1e3 * p, np.linspace(-5, 5, 61), color=col, histtype="step", lw=1.8, label=n), b.hist(100 * e, np.linspace(-7, 7, 61), color=col, histtype="step", lw=1.8, label=n)
    a.set(title="par: offset", xlabel="[mV]", yticks=[]), b.set(title="espejo: error de copia", xlabel="[%]", yticks=[])
    for q in (a, b):
        q.xaxis.set_major_formatter(_coma), q.legend(fontsize=8.5)
    return _listo(fig)


def autozero():
    c = Placa((-1.0, 15.0), (.3, 5.0), escala=.55)
    for x, k in ((0, 0), (8.0, 1)):
        c.texto(x + 3.0, 4.75, ("1 · medir", "2 · usar")[k], weight="bold")
        up, dn, out = c.ao(x + 4.2, 2.2, "−")
        c.cable(up, (x + 2.0, up[1])), c.nudo(x + 3.4, up[1]), c.cable((x + 3.4, up[1]), (x + 3.4, 3.9), (x + 3.7, 3.9)), c.rh(x + 3.7, x + 5.4, 3.9, "$R_2$"), c.cable((x + 5.4, 3.9), (x + 6.0, 3.9), (x + 6.0, 2.2), out)
        c.nudo(x + 6.0, 2.2), c.cable((x + 6.0, 2.2), (x + 6.3, 2.2)), c.borne(x + 6.37, 2.2), _pila(c, x + 3.0, x + 4.0, dn[1], "", "der"), c.cable((x + 4.0, dn[1]), dn), c.texto(x + 3.5, dn[1] - .5, "$V_{off}$", color=NARANJA)
        if k:
            c.rh(x + .2, x + 2.0, up[1], "$R_1$"), _ent(c, x + .1, up[1], "$V_i$"), c.cable((x + 3.0, dn[1]), (x + 2.6, dn[1])), c.cap_h(x + 1.2, x + 2.6, dn[1], ""), c.cable((x + 1.2, dn[1]), (x + .8, dn[1]), (x + .8, 1.0)), c.gnd(x + .8, 1.0), c.texto(x + 1.9, 1.2, "+ $V_{off}$ −", color=AZUL, fontsize=9)
        else:
            c.nudo(x + 2.0, up[1]), c.cable((x + 2.0, up[1]), (x + 2.0, 2.3)), c.capacitor(x + 2.0, 1.7), c.gnd(x + 2.0, 1.1), c.texto(x + 1.6, 1.95, "+", color=AZUL), c.texto(x + 1.6, 1.45, "−", color=AZUL), c.texto(x + 1.3, 1.7, "$V_{off}$", color=AZUL, ha="right"), c.cable((x + 3.0, dn[1]), (x + 3.0, 1.1)), c.gnd(x + 3.0, 1.1)
            c.rh(x - .6, x + 1.2, up[1], "$R_1$"), c.borne(x + 1.27, up[1]), c.texto(x - .75, 3.45, "$V_i$ desconectada", fontsize=9, color=GRIS, ha="left"), c.texto(x + 6.4, 2.6, "$V_{off}$", color=NARANJA)
    return _fin()


def chopper():
    c = Placa((-1.2, 11.6), (-1.6, 2.6), escala=.62)
    _ent(c, 0, 1.4, "$V_i$"), c.flecha((.07, 1.4), (1.2, 1.4)), _mezcla(c, 1.5, 1.4), c.flecha((1.8, 1.4), (3.4, 1.4))
    c.ax.add_patch(Polygon([(3.4, 2.3), (5.0, 1.4), (3.4, .5)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(3.95, 1.4, "$A$"), c.texto(4.4, 2.35, "offset + 1/f", color=NARANJA, ha="left", fontsize=9)
    c.flecha((5.0, 1.4), (6.6, 1.4)), _mezcla(c, 6.9, 1.4), c.flecha((7.2, 1.4), (8.3, 1.4)), c.cable((8.3, .8), (8.3, 2.0), (9.7, 2.0), (9.7, .8), (8.3, .8)), c.cable((8.5, 1.65), (9.0, 1.65), (9.4, 1.0), color=AZUL), c.texto(9.0, .5, "pasabajos", fontsize=9, color=GRIS), c.flecha((9.7, 1.4), (10.7, 1.4)), c.texto(10.9, 1.4, "$V_o$", ha="left")
    c.cable((4.2, -.4), (1.5, -.4)), c.flecha((1.5, -.4), (1.5, 1.1)), c.cable((4.2, -.4), (6.9, -.4)), c.flecha((6.9, -.4), (6.9, 1.1))
    x, y = 3.5, -1.0
    c.cable((x, y - .25), (x, y + .25), (x + .35, y + .25), (x + .35, y - .25), (x + .7, y - .25), (x + .7, y + .25), (x + 1.05, y + .25), (x + 1.05, y - .25), (x + 1.4, y - .25), color=AZUL), c.texto(x + 1.6, y, "±1, frecuencia $f_s$", ha="left", fontsize=9)
    for xx, n in ((.7, "①"), (2.6, "②"), (5.8, "③"), (7.75, "④"), (10.2, "⑤")):
        c.texto(xx, 1.75, n, color=AZUL, fontsize=11)
    return _fin()


def chopper_senales():
    t, x, y, z, o = DF.chopper()
    fig, ax = plt.subplots(2, 2, figsize=(9.4, 4.6), sharex=True, layout="constrained")
    T = 1e3 * t
    ax[0, 0].plot(T, 1e3 * x, color=AZUL), ax[0, 0].set(title="① entra (1 mV)", ylabel="[mV]")
    ax[0, 1].plot(T, 1e3 * y, color=AZUL, lw=.9), ax[0, 1].axhline(500, color=NARANJA, ls="--"), ax[0, 1].set(title="③ sale del amplificador: la señal va montada en 500 mV", ylabel="[mV]", ylim=(300, 700))
    ax[1, 0].plot(T, 1e3 * z, color=AZUL, lw=.7), ax[1, 0].set(title="④ después del segundo producto", ylabel="[mV]", xlabel="[ms]")
    ax[1, 1].plot(T, 1e3 * o, color=AZUL, label="con chopper"), ax[1, 1].plot(T, 1e5 * x + 500, color=NARANJA, ls="--", label="sin chopper"), ax[1, 1].set(title="⑤ después del filtro", ylabel="[mV]", xlabel="[ms]", ylim=(-200, 800)), ax[1, 1].legend(fontsize=9, loc="center right")
    for a in ax.flat:
        a.title.set_fontsize(9.5), a.set_xlim(0, 40), _ejes_t(a)
    return _listo(fig)


def espectros():
    """Dónde está cada cosa en frecuencia."""
    f = np.linspace(-1.6, 1.6, 1200)
    s = lambda c, w=.16: np.clip(1 - np.abs(f - c) / w, 0, None)
    r = .06 / (np.abs(f) + .05)
    fig, ax = plt.subplots(1, 3, figsize=(9.6, 2.5), sharey=True, layout="constrained")
    for a, ti in zip(ax, ("② antes de amplificar", "③ se suma la basura de $A$", "④ después del segundo producto")):
        a.set(title=ti, xticks=[-1, 0, 1], yticks=[], ylim=(0, 1.35)), a.set_xticklabels(["$-f_s$", "0", "$f_s$"]), a.title.set_fontsize(9.5)
    lado = .6 * (s(1) + s(-1))
    ax[0].fill_between(f, lado, color=AZUL, alpha=.5), ax[1].fill_between(f, lado, color=AZUL, alpha=.5), ax[1].fill_between(f, r, color=NARANJA, alpha=.6), ax[1].text(.12, 1.05, "offset y 1/f", color=NARANJA, fontsize=9)
    g = .6 * (.06 / (np.abs(f - 1) + .05) + .06 / (np.abs(f + 1) + .05))
    ax[2].fill_between(f, s(0), color=AZUL, alpha=.5), ax[2].fill_between(f, g, color=NARANJA, alpha=.6), ax[2].plot([-.5, -.3, .3, .5], [0, 1.15, 1.15, 0], color=TINTA, ls="--", lw=1.3), ax[2].text(0, 1.2, "filtro", ha="center", fontsize=9)
    return _listo(fig)


def ib():
    c = Placa((-1.2, 9.6), (-.6, 4.6), escala=.62)
    up, dn, out = c.ao(4.4, 2.0, "−")
    c.cable(up, (2.2, up[1])), c.nudo(3.2, up[1]), c.rh(.4, 2.2, up[1], "$R_1$"), c.cable((.4, up[1]), (.4, 1.9)), c.gnd(.4, 1.9), c.cable((3.2, up[1]), (3.2, 3.8), (4.2, 3.8)), c.rh(4.2, 6.0, 3.8, "$R_2$"), c.cable((6.0, 3.8), (6.8, 3.8), (6.8, 2.0)), c.nudo(6.8, 2.0), c.cable(out, (6.8, 2.0)), c.salida(6.8, 7.6, 2.0)
    c.cable(dn, (3.2, dn[1])), c.rv(3.2, dn[1], .1, "$R_3$", lado="izq"), c.gnd(3.2, .1), c.flecha((3.5, up[1] + .3), (4.2, up[1] + .3), color=NARANJA), c.texto(3.85, up[1] + .6, "$I_b^-$", color=NARANJA), c.flecha((3.5, dn[1] - .3), (4.2, dn[1] - .3), color=NARANJA), c.texto(3.85, dn[1] - .65, "$I_b^+$", color=NARANJA)
    return _fin()
