"""Unidad 8: etapas de entrada."""
import matplotlib.pyplot as plt
import numpy as np

import entradas as EN
from diagramas_u3 import ROJO, _coma, _ejes_t, _lado, _listo
from diagramas_u7 import _par_bajo
from estilo import AGUA, AZUL, AZUL_SUAVE, GRIS, NARANJA, NARANJA_SUAVE, TINTA
from placa import Placa, _fin


def _ent(c, x, y, nombre, lado="izq"):
    c.borne(x, y), c.texto(x + (-.2 if lado == "izq" else .2), y, nombre, ha="right" if lado == "izq" else "left")


# ---------------------------------------------------------------- el par
def pares():
    """Par bipolar con resistencias y con espejo."""
    c = Placa((-1.0, 11.0), (-.2, 7.0), escala=.62)
    for x, k in ((1.2, 0), (6.8, 1)):
        c.riel(x - .6, x + 2.8, 6.4, "$V_{CC}$" if not k else ""), _par_bajo(c, x, x + 2.2, 2.6, "$Q_1$", "$Q_2$"), c.fi(x + 1.1, 1.9, .6, "$I$"), c.gnd(x + 1.1, .6)
        _ent(c, x - .77, 2.6, "$V_{i+}$"), c.borne(x + 2.97, 2.6), c.texto(x + 3.0, 2.25, "$V_{i-}$")
        c.cable((x, 3.3), (x, 4.6)), c.cable((x + 2.2, 3.3), (x + 2.2, 4.6)), c.nudo(x + 2.2, 4.0), c.salida(x + 2.2, x + 3.0, 4.0)
        if k:
            c.q(x, 5.4, "pnp", "$Q_3$", True), c.q(x + 2.2, 5.4, "pnp", "$Q_4$"), c.nudo(x + 1.1, 5.4), c.cable((x + .7, 5.4), (x + 1.5, 5.4)), c.cable((x + 1.1, 5.4), (x + 1.1, 4.4), (x, 4.4)), c.nudo(x, 4.4)
            for d in (0, 2.2):
                c.cable((x + d, 6.1), (x + d, 6.4)), c.cable((x + d, 4.6), (x + d, 4.7))
        else:
            c.rv(x, 6.4, 4.6, "$R_C$", lado="izq"), c.rv(x + 2.2, 6.4, 4.6, "$R_C$")
    return _fin()


def reparto():
    """Reparto de la corriente de cola."""
    v = np.linspace(-.3, .3, 400)
    fig, ax = plt.subplots(figsize=(7, 3.4), layout="constrained")
    b = .5 * (1 + np.tanh(v / .05))
    ax.plot(1e3 * v, b, color=AZUL), ax.plot(1e3 * v, 1 - b, color=AZUL, ls="--")
    vo = .2
    x = np.clip(v / vo, -np.sqrt(2), np.sqrt(2))
    m = .5 * (1 + x * np.sqrt(1 - x**2 / 4))
    ax.plot(1e3 * v, m, color=NARANJA), ax.plot(1e3 * v, 1 - m, color=NARANJA, ls="--")
    ax.text(72, .95, "bipolar", color=AZUL, ha="left", va="top"), ax.text(118, .72, "MOS con $V_{ov}$ = 0,2 V", color=NARANJA)
    ax.set(xlabel="$V_d$ [mV]", ylabel="fracción de la cola", ylim=(-.03, 1.06)), _ejes_t(ax)
    return _listo(fig)


def modo_comun():
    """Los dos pares de la Recopilación, con lo que se come cada parte."""
    c = Placa((-1.4, 11.8), (-.4, 7.2), escala=.62)
    x = 1.4
    c.riel(x - .8, x + 3.0, 6.6, "$V_{DD}$"), c.riel(x - .8, x + 3.0, 0, "$V_{SS}$")
    c.m(x, 3.2, "n", "$M_1$"), c.m(x + 2.2, 3.2, "n", "$M_2$", True), c.rv(x, 6.6, 4.6, "10k", lado="izq"), c.rv(x + 2.2, 6.6, 4.6, "10k"), c.cable((x, 4.6), (x, 3.8)), c.cable((x + 2.2, 4.6), (x + 2.2, 3.8))
    c.cable((x, 2.6), (x + 2.2, 2.6)), c.nudo(x + 1.1, 2.6), c.fi(x + 1.1, 2.6, 0, "40 µA"), c.nudo(x + 1.1, 0), _ent(c, x - .87, 3.2, "$V_{cm}$"), c.borne(x + 3.07, 3.2)
    c.texto(x + 1.1, 3.75, "drenaje a\n$V_{DD}$ − 0,2 V", fontsize=8.5, color=GRIS), c.texto(x + 1.1, 7.0, "par NMOS", weight="bold")
    x = 7.6
    c.riel(x - .8, x + 3.0, 6.6, ""), c.riel(x - .8, x + 3.0, 0, "")
    c.m(x, 3.4, "p", "$M_3$"), c.m(x + 2.2, 3.4, "p", "$M_4$", True), c.rv(x, 2.0, 0, "10k", lado="izq"), c.rv(x + 2.2, 2.0, 0, "10k"), c.cable((x, 2.0), (x, 2.8)), c.cable((x + 2.2, 2.0), (x + 2.2, 2.8))
    c.cable((x, 4.0), (x + 2.2, 4.0)), c.nudo(x + 1.1, 4.0), c.fi(x + 1.1, 6.6, 4.0, "40 µA"), c.nudo(x + 1.1, 6.6), _ent(c, x - .87, 3.4, "$V_{cm}$"), c.borne(x + 3.07, 3.4)
    c.texto(x + 1.1, 2.9, "drenaje a\n$V_{SS}$ + 0,2 V", fontsize=8.5, color=GRIS), c.texto(x + 1.1, 7.0, "par PMOS", weight="bold")
    return _fin()


def _barras(ax, filas, VDD=3.0):
    for k, (n, a, b, col) in enumerate(filas):
        y = -k
        ax.barh(y, b - a, left=a, color=col, height=.5, zorder=3), ax.text(-.95, y, n, ha="left", va="center", fontsize=9.5)
        ax.text(a - .04, y, _coma(round(a, 2)), ha="right", va="center", fontsize=8.5, color=GRIS), ax.text(b + .04, y, _coma(round(b, 2)), ha="left", va="center", fontsize=8.5, color=GRIS)
    for v, s in ((0, "0"), (VDD, _coma(VDD) + " V")):
        ax.axvline(v, color=TINTA, lw=1.4)
    ax.set(yticks=[], ylim=(-len(filas) + .4, .6))


def rangos():
    fig, ax = plt.subplots(figsize=(7.6, 2.3), layout="constrained")
    _barras(ax, [("par NMOS", .973, 3.5, AZUL), ("par PMOS", -.6, 1.865, NARANJA)])
    ax.set(xlabel="tensión de modo común en la entrada [V], con $V_{SS}$ = 0 y $V_{DD}$ = 3 V", xlim=(-1.9, 4)), ax.texts[0].set_x(-1.85), ax.texts[3].set_x(-1.85), _ejes_t(ax)
    return _listo(fig)


def gm_total():
    v = np.linspace(-.5, 3.5, 161)
    g = 1e3 * np.array([EN.rail_a_rail(x) for x in v])
    fig, ax = plt.subplots(figsize=(7.2, 3.3), layout="constrained")
    ax.plot(v, g[:, 0], color=AZUL, ls="--", label="par NMOS"), ax.plot(v, g[:, 1], color=NARANJA, ls="--", label="par PMOS"), ax.plot(v, g.sum(1), color=TINTA, lw=2.4, label="los dos")
    for x in (0, 3):
        ax.axvline(x, color=GRIS, lw=1, ls=":")
    ax.set(xlabel="$V_{cm}$ [V]", ylabel="$g_m$ [mA/V]", ylim=(0, 1.05)), ax.legend(fontsize=9, ncol=3, loc="upper center"), _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- cascode
def cascode_simple():
    c = Placa((-1.6, 9.6), (-.3, 5.8), escala=.62)
    for x, k in ((1.0, 0), (6.4, 1)):
        c.texto(x + .2, 5.5, ("emisor común", "cascode")[k], weight="bold"), c.q(x, 1.6, "npn", "$Q_1$"), c.gnd(x, .9), _ent(c, x - .77, 1.6, "$V_i$")
        if k:
            c.cable((x, 2.3), (x, 2.7)), c.q(x, 3.4, "npn", "$Q_2$"), _ent(c, x - .77, 3.4, "$V_A$ fija"), c.cable((x, 4.1), (x, 4.5)), c.borne(x, 4.57), c.nudo(x, 2.5, NARANJA), c.texto(x + .2, 2.5, "casi no se mueve", color=NARANJA, ha="left", fontsize=9)
            c.flecha((x + 1.5, 4.55), (x + .5, 4.55), color=AZUL), c.texto(x + 1.6, 4.55, "$Z_o \\approx h_{fe}r_o$", color=AZUL, ha="left")
        else:
            c.cable((x, 2.3), (x, 4.5)), c.borne(x, 4.57), c.flecha((x + 1.5, 4.55), (x + .5, 4.55), color=AZUL), c.texto(x + 1.6, 4.55, "$Z_o = r_o$", color=AZUL, ha="left")
    return _fin()


def _columnas(c, xl, xr, nombres, espejo="ancho", y0=1.0, plegado=False, vb=("$V_{b1}$", "$V_{b2}$"), col=TINTA):
    """Pila de cuatro niveles a cada lado. Devuelve la altura del nodo de salida."""
    xm = (xl + xr) / 2
    b = y0 + 1.2
    n = dict(zip(("1", "2", "3", "4", "5", "6", "7", "8"), nombres))
    if not plegado:
        c.m(xl, b, "n", n["1"]), c.m(xr, b, "n", n["2"], True)
    c.cable((xl, b + .6), (xl, b + 1.0)), c.cable((xr, b + .6), (xr, b + 1.0))
    y3 = b + 1.6
    c.m(xl, y3, "n", n["3"], True), c.m(xr, y3, "n", n["4"]), c.cable((xl + .8, y3), (xr - .8, y3)), c.nudo(xm, y3), c.cable((xm, y3), (xm, y3 + .28)), c.borne(xm, y3 + .35), c.texto(xm + .16, y3 + .42, vb[0], ha="left", fontsize=9.5)
    yo = y3 + 1.1
    c.cable((xl, y3 + .6), (xl, yo + .5)), c.cable((xr, y3 + .6), (xr, yo + .5))
    y5, y7 = yo + 1.1, yo + 2.7
    c.m(xl, y5, "p", n["5"], True), c.m(xr, y5, "p", n["6"]), c.cable((xl, y5 + .6), (xl, y7 - .6)), c.cable((xr, y5 + .6), (xr, y7 - .6)), c.m(xl, y7, "p", n["7"], True), c.m(xr, y7, "p", n["8"]), c.cable((xl + .8, y7), (xr - .8, y7))
    x1 = xl + 1.1
    c.nudo(xl, yo, col if espejo == "comun" else TINTA)
    if espejo == "ancho":
        c.cable((xl + .8, y5), (x1 - .16, y5)), c.salto(x1, y5), c.cable((x1 + .16, y5), (xr - .8, y5)), c.nudo(xm, y5), c.cable((xm, y5), (xm, y5 + .28)), c.borne(xm, y5 + .35), c.texto(xm + .16, y5 + .42, vb[1], ha="left", fontsize=9.5)
        c.nudo(x1, y7), c.cable((x1, y7), (x1, yo), (xl, yo))
    else:
        c.cable((xl + .8, y5), (xr - .8, y5)), c.nudo(x1, y5, col), c.cable((x1, y5), (x1, yo), (xl, yo), color=col), c.nudo(x1, y7, col), c.cable((x1, y7), (x1, y7 - .8), (xl, y7 - .8), color=col), c.nudo(xl, y7 - .8, col)
    c.cable((xl, y7 + .6), (xl, y7 + .9)), c.cable((xr, y7 + .6), (xr, y7 + .9)), c.riel(xl - .5, xr + .5, y7 + .9, "", ), c.texto(xr + .65, y7 + .9, "3 V", ha="left")
    c.nudo(xr, yo), c.salida(xr, xr + 1.2, yo)
    return yo


def telescopico():
    c = Placa((.6, 9.0), (-.5, 9.3), escala=.6)
    xl, xr = 3.0, 6.0
    yo = _columnas(c, xl, xr, [f"$M_{k}$" for k in range(1, 9)])
    c.cable((xl, 1.6), (xr, 1.6)), c.nudo(4.5, 1.6), c.fi(4.5, 1.6, .2, "1 mA"), c.gnd(4.5, .2), _ent(c, xl - .87, 2.2, "$V_{i+}$"), _ent(c, xr + .87, 2.2, "$V_{i-}$", "der"), c.texto(xl - .3, yo, "$X$", color=NARANJA)
    return _fin()


def plegado(parcial=False):
    c = Placa((-4.6, 9.0), (-.3, 9.3), escala=.58)
    xl, xr = 3.0, 6.0
    n = ["", ""] + [f"$M_{k}$" for k in range(3, 9)]
    yo = _columnas(c, xl, xr, n, "comun" if parcial else "ancho", plegado=True, vb=("$V_x$" if parcial else "$V_{b1}$", "$V_{b2}$"), col=NARANJA if parcial else TINTA)
    ya, yb = 3.05, 2.65
    c.cable((xl, 2.8), (xl, 2.0)), c.cable((xr, 2.8), (xr, 2.0)), c.m(xl, 1.4, "n", "$M_9$", True), c.m(xr, 1.4, "n", "$M_{10}$"), c.cable((xl + .8, 1.4), (xr - .8, 1.4)), c.nudo(4.5, 1.4), c.cable((4.5, 1.4), (4.5, 1.68)), c.borne(4.5, 1.75), c.texto(4.66, 1.85, "0,8 V" if parcial else "$V_{b3}$", ha="left", fontsize=9.5), c.gnd(xl, .8), c.gnd(xr, .8)
    c.nudo(xl, ya), c.nudo(xr, yb), c.texto(xl + .28, ya, "$A$", color=NARANJA), c.texto(xr + .28, yb, "$B$", color=NARANJA)
    x2, x1 = -2.6, -.6                                         # el de x1 va al nodo A
    c.m(x2, 5.6, "p", "$M_1$" if parcial else "$M_2$"), c.m(x1, 5.6, "p", "$M_2$" if parcial else "$M_1$", True), c.cable((x2, 6.2), (x1, 6.2)), c.nudo(-1.6, 6.2), c.fi(-1.6, 7.9, 6.2, "0,2 mA" if parcial else "1 mA"), c.cable((-1.86, 7.9), (-1.34, 7.9), lw=2.2), c.texto(-1.6, 8.15, "3 V", fontsize=9.5)
    _ent(c, x2 - .87, 5.6, "$V_{i-}$"), c.borne(x1 + .87, 5.6), c.texto(x1 + .9, 5.95, "$V_{i+}$")
    c.cable((x1, 5.0), (x1, ya), (xl, ya)), c.cable((x2, 5.0), (x2, yb), (xl - .16, yb)), c.salto(xl, yb), c.cable((xl + .16, yb), (xr, yb))
    c.texto(xl - .3, yo, "$X$", color=NARANJA)
    return _fin()


def comparacion():
    """Entrada y salida de los dos cascodes de la Recopilación."""
    fig, ax = plt.subplots(figsize=(7.8, 3.0), layout="constrained")
    _barras(ax, [("telescópico, entrada", 1.158, 1.442, AZUL), ("telescópico, salida", 1.0, 2.0, "#9cc4ef"), ("plegado, entrada", -.358, 1.523, NARANJA), ("plegado, salida", .7, 2.0, "#f8b796")])
    for t in ax.texts[::3]:
        t.set_x(-2.0)
    ax.set(xlabel="tensión [V]", xlim=(-2.05, 3.3)), _ejes_t(ax)
    return _listo(fig)


def corriente_salida(tipos, marcas, tope):
    """Corriente que sale con la salida clavada: plana mientras todo está en saturación."""
    v = np.linspace(.02, 2.98, 240)
    fig, ax = plt.subplots(figsize=(7.2, 3.3), layout="constrained")
    for (t, vcm, lab, col, esc) in tipos:
        ax.plot(v, esc * EN.barrer_salida(t, vcm, v), color=col, label=lab)
    for x, col in marcas:
        ax.axvline(x, color=col, ls="--", lw=1.1)
    ax.axhline(0, color=GRIS, lw=1), ax.set(xlabel="$V_o$ [V]", ylabel="corriente de salida [µA]", ylim=(-tope, tope)), _ejes_t(ax)
    if len(tipos) > 1:
        ax.legend(fontsize=9)
    return _listo(fig)


# ---------------------------------------------------------------- integrados
def mc1530():
    c = Placa((-.9, 15.4), (-.4, 9.5), escala=.56)
    c.riel(.6, 14.0, 9, "6 V"), c.riel(.6, 14.0, 0, "−6 V")
    _par_bajo(c, 1.2, 3.2, 4, "$Q_1$", "$Q_2$"), c.fi(2.2, 3.3, 0, "1 mA"), c.nudo(2.2, 0), _ent(c, .43, 4, "$V_{i+}$"), c.borne(3.97, 4), c.texto(4.2, 4, "$V_{i-}$", ha="left")
    for x, n in ((1.2, "7,6k"), (3.2, "7,6k")):
        c.rv(x, 9, 7.4, n), c.nudo(x, 9), c.cable((x, 7.4), (x, 4.7))
    c.nudo(1.2, 6.6), c.cable((1.2, 6.6), (3.04, 6.6)), c.salto(3.2, 6.6), c.cable((3.36, 6.6), (4.5, 6.6)), c.nudo(3.2, 5.0), c.cable((3.2, 5.0), (5.84, 5.0)), c.salto(6.0, 5.0), c.cable((6.16, 5.0), (7.7, 5.0), (7.7, 6.6), (7.5, 6.6))
    _par_bajo(c, 5.2, 6.8, 6.6, "$Q_3$", "$Q_4$"), c.cable((5.2, 7.3), (5.2, 9)), c.nudo(5.2, 9), c.cable((6, 5.9), (6, 4.6)), c.rv(6, 4.6, 3.1, "1,5k"), c.gnd(6, 3.1), c.rv(6.8, 9, 7.6, "3,5k", lado="izq"), c.nudo(6.8, 9), c.cable((6.8, 7.6), (6.8, 7.3)), c.nudo(6.8, 7.5), c.cable((6.8, 7.5), (8.9, 7.5))
    c.q(9.6, 7.5, "npn", "$Q_5$"), c.cable((9.6, 8.2), (9.6, 9)), c.nudo(9.6, 9), c.rv(9.6, 6.8, 5.2, "$R_6$ 6k"), c.nudo(9.6, 5.2), c.cable((9.6, 5.2), (9.6, 1.9)), c.nudo(9.6, 4.2), c.cable((9.6, 4.2), (10.9, 4.2)), c.q(9.6, 1.2, "npn", "$Q_6$"), c.cable((9.6, .5), (9.6, 0)), c.nudo(9.6, 0)
    c.q(7.8, 1.2, "npn", "$Q_7$", True), c.cable((8.5, 1.2), (8.9, 1.2)), c.nudo(8.6, 1.2), c.cable((8.6, 1.2), (8.6, 2.1), (7.8, 2.1)), c.nudo(7.8, 2.1), c.cable((7.8, 2.1), (7.8, 1.9)), c.cable((7.8, .5), (7.8, 0)), c.nudo(7.8, 0), c.rv(7.8, 3.9, 2.1, "3,5k", lado="der"), c.cable((7.8, 3.9), (7.3, 3.9)), c.gnd(7.3, 3.9)
    c.rh(9.6, 11.44, 5.2, "$R_7$ 30k", NARANJA), c.salto(11.6, 5.2, NARANJA), c.cable((11.76, 5.2), (13.4, 5.2), color=NARANJA), c.nudo(13.4, 5.2), c.salida(13.4, 14.4, 5.2)
    c.rv(11.6, 9, 7.6, "5k"), c.nudo(11.6, 9), c.nudo(11.6, 7.5), c.cable((11.6, 7.6), (11.6, 4.9)), c.cable((11.6, 7.5), (12.7, 7.5)), c.q(13.4, 7.5, "npn", "$Q_{19}$"), c.cable((13.4, 8.2), (13.4, 9)), c.nudo(13.4, 9), c.cable((13.4, 6.8), (13.4, 1.9))
    c.q(11.6, 4.2, "npn", "$Q_8$"), c.cable((11.6, 3.5), (11.6, 1.9)), c.q(11.6, 1.2, "npn", "$Q_{10}$", True), c.cable((12.3, 1.2), (12.7, 1.2)), c.nudo(12.4, 1.2), c.cable((12.4, 1.2), (12.4, 2.1), (11.6, 2.1)), c.nudo(11.6, 2.1), c.cable((11.6, .5), (11.6, 0)), c.nudo(11.6, 0), c.q(13.4, 1.2, "npn", "$Q_{11}$ ×3"), c.cable((13.4, .5), (13.4, 0)), c.nudo(13.4, 0)
    return _fin()


def ca3060():
    c = Placa((-.9, 13.6), (-.4, 10.5), escala=.58)
    c.riel(.4, 11.8, 10, "$V^+$"), c.riel(.4, 11.8, 0, "$V^-$")
    for x, n, e in ((1, "$Q_5$", True), (2.6, "$Q_7$", False), (4.4, "$Q_8$", True), (6, "$Q_6$", False)):
        c.q(x, 9.2, "pnp", n, e), c.cable((x, 9.9), (x, 10)), c.nudo(x, 10)
    for a, b in ((1.7, 1.9), (5.1, 5.3)):
        c.cable((a, 9.2), (b, 9.2))
    c.cable((1.8, 9.2), (1.8, 8.3), (2.6, 8.3)), c.cable((5.2, 9.2), (5.2, 8.3), (4.4, 8.3)), c.cable((2.6, 8.3), (4.4, 8.3), color=NARANJA)
    for p in ((1.8, 9.2), (5.2, 9.2), (2.6, 8.3), (4.4, 8.3)):
        c.nudo(*p)
    for x in (2.6, 4.4):
        c.cable((x, 8.5), (x, 8.1))
    c.q(2.6, 7.4, "pnp", "$Q_3$"), c.q(4.4, 7.4, "pnp", "$Q_4$", True), c.cable((1, 8.5), (1, 3.5)), c.cable((6, 8.5), (6, 3.5)), c.cable((1, 7.4), (1.9, 7.4)), c.nudo(1, 7.4), c.cable((5.1, 7.4), (6, 7.4)), c.nudo(6, 7.4)
    c.q(1, 2.8, "npn", "$Q_1$"), c.q(6, 2.8, "npn", "$Q_2$", True), c.cable((1, 2.1), (6, 2.1)), c.nudo(3.5, 2.1), c.fi(3.5, 2.1, 0, "$I_i$"), c.nudo(3.5, 0), _ent(c, .23, 2.8, "$V_{i-}$"), c.borne(6.77, 2.8), c.texto(6.95, 2.8, "$V_{i+}$", ha="left")
    c.cable((4.4, 6.7), (4.4, 5.6), (5.84, 5.6)), c.salto(6, 5.6), c.cable((6.16, 5.6), (7.5, 5.6)), c.paso(8.2, 5.6, "pnp", "$Q_{10}$"), c.cable((2.6, 6.7), (2.6, 4.0), (5.84, 4.0)), c.salto(6, 4.0), c.cable((6.16, 4.0), (7.5, 4.0)), c.techo(8.2, 4.0, "pnp", "$Q_9$"), c.nudo(8.2, 4.8), c.cable((8.2, 4.8), (9.0, 4.8)), c.borne(9.07, 4.8), c.texto(9.2, 4.8, "$V^+ - 3V_D$", ha="left", fontsize=9, color=GRIS)
    c.cable((8.9, 4.0), (9.4, 4.0), (9.4, 1.9)), c.q(9.4, 1.2, "npn", "$Q_{11}$", True), c.cable((10.1, 1.2), (10.5, 1.2)), c.nudo(10.2, 1.2), c.cable((10.2, 1.2), (10.2, 2.1), (9.4, 2.1)), c.nudo(9.4, 2.1), c.cable((9.4, .5), (9.4, 0)), c.nudo(9.4, 0), c.q(11.2, 1.2, "npn", "$Q_{12}$"), c.cable((11.2, .5), (11.2, 0)), c.nudo(11.2, 0), c.cable((11.2, 1.9), (11.2, 5.6)), c.nudo(11.2, 5.6)
    c.cable((8.9, 5.6), (12.8, 5.6)), c.borne(12.87, 5.6), c.texto(12.9, 5.93, "$V_o$", color=AZUL), c.nudo(12.3, 5.6), c.rv(12.3, 5.6, 4.0, "$R_L$"), c.gnd(12.3, 4.0)
    return _fin()


def ca3060_curva():
    v = np.linspace(0, 4e-3, 60)
    fig, (a, b) = _lado(3.3, 9.6)
    for ax, esc, u, col, t in ((a, 1e3, True, NARANJA, "las cuatro bases unidas (el esquemático)"), (b, 25, False, AZUL, "dos espejos Wilson separados")):
        w = v if u else v * 25
        s, y = None, []
        for x in w:
            s = EN.ca3060(x, unido=u, desde=s)
            y.append(s["o"])
        y0 = y[0]
        ax.plot(np.r_[-w[::-1], w] * 1e3, np.r_[2 * y0 - np.array(y[::-1]), y], color=col), ax.set_title(t, fontsize=10), ax.set(xlabel="$V_d$ [mV]", ylabel="$V_o$ [V]" if u else "", ylim=(-1.6, 1.6))
    _ejes_t(a, b)
    return _listo(fig)
