"""Figuras propias del libro de práctica: los circuitos como vienen en el enunciado y los gráficos de los finales."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

import examenes as X
from diagramas_u10 import _bob, _entrada_pareja
from diagramas_u3 import ROJO, _ejes_t, _lado, _listo
from diagramas_u7 import _carga, _par_bajo
from diagramas_u8 import _ent
from estilo import AGUA, AZUL, AZUL_SUAVE, GRIS, NARANJA, NARANJA_SUAVE, TINTA
from placa import Placa, _fin


# ---------------------------------------------------------------- final 15/12/2026
def dic26_b():
    c = Placa((-1.6, 13.0), (-.6, 10.6), escala=.58)
    c.riel(0, 10.6, 10, "10 V"), c.riel(0, 10.6, 0, "−10 V")
    c.q(.6, 8.6, "pnp", "$Q_7$", True), c.q(2.6, 8.6, "pnp", "$Q_6$"), c.cable((1.3, 8.6), (1.9, 8.6)), c.nudo(1.6, 8.6), c.cable((1.6, 8.6), (1.6, 7.5), (2.6, 7.5)), c.nudo(2.6, 7.5)
    for x in (.6, 2.6):
        c.cable((x, 9.3), (x, 10)), c.nudo(x, 10)
    c.cable((2.6, 7.9), (2.6, 6.2)), _par_bajo(c, 2.6, 4.8, 5.5, "$Q_1$", "$Q_2$"), c.nudo(3.7, 4.8), c.rv(3.7, 4.8, 3.2, "$R_1$ 100"), c.cable((3.44, 3.2), (3.96, 3.2), lw=2.2), c.texto(3.7, 2.9, "−10 V", fontsize=9.5)
    c.borne(1.83, 5.5), c.texto(1.75, 5.85, "$V_o$", color=AZUL), c.cable((5.5, 5.5), (5.9, 5.5), (5.9, 5.2)), c.vg(5.9, 5.2, "$V_1$", lado="der")
    c.rv(4.8, 10, 8.4, "$R_2$ 10", NARANJA), c.nudo(4.8, 10), c.nudo(4.8, 8.4), c.cable((4.8, 8.4), (4.8, 6.2)), c.cable((4.8, 8.4), (7.1, 8.4))
    c.q(7.8, 8.4, "pnp", "$Q_3$"), c.cable((7.8, 9.1), (7.8, 10)), c.nudo(7.8, 10), c.cable((7.8, 7.7), (7.8, 6.6)), c.nudo(7.8, 6.6), c.rv(7.8, 6.6, 3.6, "$R_3$ 25", lado="izq"), c.nudo(7.8, 3.6)
    c.cable((7.8, 3.6), (7.8, 1.9)), c.q(7.8, 1.2, "npn", "$Q_9$"), c.cable((7.8, .5), (7.8, 0)), c.nudo(7.8, 0)
    c.cable((.6, 7.9), (.6, 1.9)), c.q(.6, 1.2, "npn", "$Q_8$", True), c.cable((.6, .5), (.6, 0)), c.nudo(.6, 0), c.cable((1.3, 1.2), (7.1, 1.2)), c.nudo(.6, 2.2), c.cable((.6, 2.2), (1.6, 2.2), (1.6, 1.2)), c.nudo(1.6, 1.2)
    c.cable((7.8, 6.6), (9.3, 6.6)), c.q(10.0, 6.6, "npn", "$Q_4$"), c.cable((10.0, 7.3), (10.0, 10)), c.nudo(10, 10), c.cable((10, 5.9), (10, 4.3)), c.nudo(10, 5.1), c.cable((7.8, 3.6), (9.3, 3.6)), c.q(10, 3.6, "pnp", "$Q_5$"), c.cable((10, 2.9), (10, 0)), c.nudo(10, 0)
    _carga(c, 10, 11.6, 5.1, "$R_4$ 10")
    return _fin()


def dic26_caminos():
    """Quién alimenta cada base en cada límite."""
    fig, ejes = plt.subplots(1, 2, figsize=(9.8, 3.7), layout="constrained")
    for ax, t, col in zip(ejes, ("Semiciclo positivo", "Semiciclo negativo"), (ROJO, AZUL)):
        c = Placa((-.3, 7.3), (-.2, 5.2), ax=ax)
        c.texto(3.5, 5.0, t, weight="bold", color=col)
        if t.endswith("positivo"):
            c.riel(0, 6.6, 4.3, ""), c.texto(.3, 4.55, "10 V", fontsize=9), c.q(2.2, 3.4, "pnp", "$Q_3$"), c.cable((2.2, 4.1), (2.2, 4.3)), c.corriente(.5, 3.4, "$I_{B3}$", .95, color=col), c.cable((2.2, 2.7), (2.2, 2.2), (3.8, 2.2)), c.corriente(2.5, 2.4, "$5\\,I_{B3}$", 1.0, color=col)
            c.q(4.5, 2.2, "npn", "$Q_4$"), c.cable((4.5, 2.9), (4.5, 4.3)), c.cable((4.5, 1.5), (4.5, 1.1), (5.4, 1.1)), c.rv(5.4, 1.1, .1, "10"), c.gnd(5.4, .1), c.texto(5.75, 1.2, "$V_o$", color=AZUL)
        else:
            c.riel(0, 6.6, .1, ""), c.texto(.3, -.1, "−10 V", fontsize=9), c.q(2.2, 1.0, "npn", "$Q_9$"), c.cable((2.2, .3), (2.2, .1)), c.cable((2.2, 1.7), (2.2, 2.3), (3.8, 2.3)), c.corriente(3.5, 2.5, "$I_{C9} = I_{R1}$", -1.0, color=col), c.texto(.2, 1.35, "espejo de $I_{C1}$", ha="left", fontsize=8.5, color=GRIS)
            c.q(4.5, 2.3, "pnp", "$Q_5$"), c.cable((4.5, 1.6), (4.5, .1)), c.cable((4.5, 3.0), (4.5, 3.6), (5.4, 3.6)), c.rv(5.4, 3.6, 2.6, "10"), c.gnd(5.4, 2.6), c.texto(5.75, 3.7, "$V_o$", color=AZUL)
    return _fin()


def dic26_transferencia():
    v = np.linspace(0, 9.8, 41)
    fig, ax = plt.subplots(figsize=(6.8, 3.6), layout="constrained")
    for s in (-1, 1):
        ax.plot(s * v, [r["o"] for r in X.barrer(X.dic26, s * v)], color=AZUL)
    ax.plot([-10.5, 10.5], [-10.5, 10.5], color=GRIS, lw=1, ls=":")
    for y, t in ((9, "9 V: satura $Q_3$"), (-3.49, "−3,49 V: falta corriente")):
        ax.axhline(y, color=NARANJA, lw=1.2, ls="--"), ax.text(-10.2 if y > 0 else 10.2, y + (.3 if y > 0 else -.3), t, color=NARANJA, fontsize=9.5, ha="left" if y > 0 else "right", va="bottom" if y > 0 else "top")
    ax.set(xlabel="$V_1$ [V]", ylabel="$V_o$ [V]", xlim=(-10.5, 10.5), ylim=(-10.5, 11)), _ejes_t(ax)
    return _listo(fig)


def dic26_rango_r2():
    R = np.linspace(5, 45, 400)
    i = np.maximum(0, (93 - 700 / R) / 1.2)
    fig, ax = plt.subplots(figsize=(6.8, 3.4), layout="constrained")
    ax.axvspan(7.53, 27.1, color=AZUL_SUAVE, zorder=0), ax.plot(R, i, color=AZUL), ax.axhline(56, color=NARANJA, ls="--", lw=1.2)
    ax.text(44.5, 54.5, "56 mA: caen 1,4 V en $R_3$", color=NARANJA, ha="right", va="top", fontsize=9.5), ax.plot(10, 19.17, "o", color=TINTA), ax.annotate("el del enunciado: 19,2 mA", (10, 19.17), xytext=(13, 10), fontsize=9.5)
    ax.text(17.3, 70, "clase B", color=AZUL, weight="bold", ha="center"), ax.text(36, 70, "clase AB", color=GRIS, ha="center"), ax.text(5.2, 30, "$Q_3$\ncortado", color=GRIS, fontsize=9)
    ax.set(xlabel="$R_2$ [Ω]", ylabel="$I_{R3}$ en reposo [mA]", ylim=(0, 78), xlim=(5, 45)), _ejes_t(ax)
    return _listo(fig)


def dic26_ao(bloques=False):
    c = Placa((-2.2, 9.6), (-1.6, 4.6), escala=.62)
    if bloques:
        c.ax.add_patch(Polygon([(1.55, -.2), (7.15, -.2), (7.15, 2.35), (1.55, 2.35)], closed=True, fc=AZUL_SUAVE, ec="none", zorder=0)), c.texto(1.75, .02, "A", color=AZUL, weight="bold", ha="left")
        c.ax.add_patch(Polygon([(-1.6, 2.6), (7.15, 2.6), (7.15, 4.3), (-1.6, 4.3)], closed=True, fc=NARANJA_SUAVE, ec="none", zorder=0)), c.texto(6.8, 4.05, "β", color=NARANJA, weight="bold")
    a, b, o = c.ao(2.2, 1.4, "−", "$U_1$")
    col = NARANJA if bloques else TINTA
    c.cable(a, (1.0, 1.8), (1.0, 3.4)), c.nudo(1.0, 3.4), c.rh(-.9, 1.0, 3.4, "$R_6$ 1k", col), c.cable((-.9, 3.4), (-1.2, 3.4), (-1.2, 3.1)), c.gnd(-1.2, 3.1), c.rh(1.0, 6.4, 3.4, "$R_5$ 9k", col), c.cable((6.4, 3.4), (6.4, 1.4)), c.nudo(6.4, 1.4)
    c.cable(b, (.2, 1.0), (.2, .7)), c.vg(.2, .7, "$V_2$"), c.cable(o, (3.9, 1.4)), c.rh(3.9, 5.9, 1.4, "$R_7$ 5k"), c.cable((5.9, 1.4), (8.6, 1.4)), c.borne(8.67, 1.4), c.texto(8.7, 1.75, "$V_o$", color=AZUL)
    c.capacitor(6.4, .8, "$C_1$"), c.cable((6.4, .2), (6.4, .0)), c.gnd(6.4, 0), c.texto(6.76, .45, "10 nF", ha="left", fontsize=9) if not bloques else None, c.rv(8.0, 1.4, 0, "$R_L$ 10k"), c.nudo(8.0, 1.4), c.gnd(8.0, 0)
    return _fin()


def dic26_respuesta():
    t = np.linspace(0, 500e-6, 1500)
    y = X.dic26_escalon(t)
    fig, ax = plt.subplots(figsize=(6.8, 3.5), layout="constrained")
    ax.plot(1e6 * t, y, color=AZUL), ax.axhline(8, color=GRIS, ls="--", lw=1), ax.plot(85, 8.96, "o", color=NARANJA)
    ax.annotate("8,96 V a los 85 µs", (85, 8.96), xytext=(120, 9.35), color=NARANJA, fontsize=9.5), ax.text(495, 7.55, "valor final: 8 V", ha="right", color=GRIS, fontsize=9.5)
    ax.set(xlabel="tiempo [µs]", ylabel="$V_o$ [V]", ylim=(0, 10.2), xlim=(0, 500)), _ejes_t(ax)
    return _listo(fig)


def dic26_c1():
    fig, (a, b) = _lado(3.5, 9.8)
    for C, col, lab in ((10e-9, NARANJA, "10 nF (original)"), (2.2e-9, AZUL, "2,2 nF"), (1e-9, AGUA, "1 nF")):
        t = np.linspace(0, 400e-6, 1200)
        a.plot(1e6 * t, X.dic26_escalon(t, C), color=col, label=lab)
    for C, col, lab in ((100e-9, NARANJA, "0,1 µF"), (.73e-6, AZUL, "0,73 µF"), (2e-6, AGUA, "2 µF")):
        t = np.linspace(0, 8e-3, 1200)
        b.plot(1e3 * t, X.dic26_escalon(t, C), color=col, label=lab)
    for ax, tit, u in ((a, "Achicar $C_1$: rápido", "µs"), (b, "Agrandar $C_1$: lento", "ms")):
        ax.axhline(8, color=GRIS, ls="--", lw=1), ax.set(xlabel=f"tiempo [{u}]", ylabel="$V_o$ [V]", ylim=(0, 13.2)), ax.set_title(tit), ax.legend(fontsize=9, loc="lower right"), _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- final 4/7/2024
def jul24_sintonizado():
    """Con la bobina suelta, como en la hoja."""
    c = Placa((-1.4, 12.6), (-1.0, 6.6), escala=.58)
    _entrada_pareja(c, "$R_g$ = 77,8k", "$C_2$ 2 pF")
    c.cable((2.4, 3.4), (2.9, 3.4))
    _bob(c, 4.3, 3.4, 2.2, "", vueltas=3), _bob(c, 4.3, 2.2, .4, "", vueltas=4), c.gnd(4.3, .4), c.nudo(4.3, 2.2), c.cable((4.3, 2.2), (4.8, 2.2)), c.texto(4.55, 1.3, "227 µH, $n$ = 2", ha="left", fontsize=9), c.texto(4.0, .65, "c", fontsize=9.5)
    x = 7.3
    c.cable((x - 1.1, 2.2), (x - .7, 2.2)), c.q(x, 2.2, "npn", "$Q_1$"), c.q(x + 2, 2.2, "npn", "$Q_2$", True), c.cable((x, 1.5), (x + 2, 1.5)), c.nudo(x + 1, 1.5), c.fi(x + 1, 1.5, .1, "550 µA"), c.texto(x + 1, -.2, "−2 V", fontsize=9), c.cable((x + 2.7, 2.2), (x + 3, 2.2), (x + 3, 1.7)), c.gnd(x + 3, 1.7)
    c.cable((x, 2.9), (x, 5.6)), c.alim(x, 5.6, "35 V"), c.rv(x + 2, 5.6, 4.0, "$R_C$ 100k", lado="izq"), c.alim(x + 2, 5.6, "35 V"), c.cable((x + 2, 4.0), (x + 2, 2.9)), c.nudo(x + 2, 3.7), c.cap_h(x + 2, x + 3.6, 3.7, "$C_1$ 10 µF"), c.rv(x + 3.8, 3.7, 2.0, "$R_L$ 10k"), c.cable((x + 3.6, 3.7), (x + 3.8, 3.7)), c.gnd(x + 3.8, 2.0)
    return _fin()


def jul24_clase_b():
    """Tal como está en la hoja, con las entradas del par cruzadas."""
    c = Placa((-1.6, 12.6), (-.4, 10.4), escala=.58)
    c.riel(1.0, 10.6, 10, "15 V"), c.riel(1.0, 10.6, 0, "−15 V")
    _par_bajo(c, 1.0, 2.6, 5.3, "$Q_1$", "$Q_2$"), c.cable((1.0, 6.0), (1.0, 10)), c.nudo(1.0, 10), c.rv(2.6, 10, 8.2, "$R_1$ 300k"), c.nudo(2.6, 10), c.cable((2.6, 8.2), (2.6, 6.0)), c.nudo(2.6, 8.2), c.cable((2.6, 8.2), (5.1, 8.2)), c.fi(1.8, 4.6, 0, "15,5 µA", "der"), c.nudo(1.8, 0)
    c.cable((.3, 5.3), (-.3, 5.3), (-.3, 4.9)), c.vg(-.3, 4.9, "$V_i$"), c.cable((3.3, 5.3), (3.7, 5.3)), c.nudo(3.7, 5.3), c.rv(3.7, 5.3, 3.7, "$R_{f2}$ 1k", lado="der"), c.gnd(3.7, 3.7)
    x = 5.8
    c.rh(3.7, 5.3, 5.3, "$R_{f1}$ 22k"), c.cable((5.3, 5.3), (x - .16, 5.3)), c.salto(x, 5.3), c.cable((x + .16, 5.3), (8.3, 5.3))
    c.q(x, 8.2, "pnp", "$Q_4$"), c.cable((x, 8.9), (x, 10)), c.nudo(x, 10), c.cable((x, 7.5), (x, 7.2)), c.nudo(x, 7.2), c.cable((x, 7.2), (7.6, 7.2)), c.diodo(x, 7.2, 5.6, "$D_1$"), c.cable((x, 5.6), (x, 5.0)), c.diodo(x, 5.0, 3.4, "$D_2$"), c.nudo(x, 3.4), c.cable((x, 3.4), (7.6, 3.4)), c.rv(x, 3.4, 0, "$R_3$ 8,25k"), c.nudo(x, 0)
    X0 = 8.3
    c.q(X0, 7.2, "npn", "$Q_5$"), c.cable((X0, 7.9), (X0, 10)), c.nudo(X0, 10), c.rv(X0, 6.5, 5.3, "$R_a$ 2"), c.nudo(X0, 5.3), c.cable((X0, 5.3), (X0, 4.1)), c.q(X0, 3.4, "pnp", "$Q_6$"), c.cable((X0, 2.7), (X0, 2.0)), c.nudo(X0, 2), c.rv(X0, 2, 0, "$R_4$ 14", lado="izq"), c.nudo(X0, 0)
    c.cable((X0, 2), (9.3, 2)), c.q(10, 2, "npn", "$Q_7$"), c.cable((10, 1.3), (10, 0)), c.nudo(10, 0), c.cable((10, 2.7), (10, 5.3)), c.nudo(10, 5.3), c.cable((X0, 5.3), (10, 5.3)), _carga(c, 10, 11.4, 5.3, "10")
    return _fin()


# ---------------------------------------------------------------- 2.º parcial 2026
def parcial_1a():
    """Con las compuertas y el tipo de M9 y M10 sin definir, como en la hoja."""
    c = Placa((-4.6, 9.0), (-1.6, 9.3), escala=.58)
    xl, xr = 3.0, 6.0
    for x, e in ((xl, True), (xr, False)):
        c.m(x, 7.7, "p", "", e), c.m(x, 6.1, "p", "", e), c.m(x, 3.4, "n", "", e), c.cable((x, 8.3), (x, 8.8)), c.cable((x, 7.1), (x, 6.7)), c.cable((x, 5.5), (x, 4.0)), c.cable((x, 2.8), (x, 2.0))
    c.riel(xl - .5, xr + .5, 8.8, "3 V")
    for x, k, h in ((xl, 7, "right"), (xr, 8, "left"), (xl, 5, "right"), (xr, 6, "left"), (xl, 3, "right"), (xr, 4, "left"), (xl, 9, "right"), (xr, 10, "left")):
        y = {7: 7.7, 8: 7.7, 5: 6.1, 6: 6.1, 3: 3.4, 4: 3.4, 9: 1.4, 10: 1.4}[k]
        c.texto(x + (-.2 if h == "right" else .2), y, f"$M_{{{k}}}$", ha=h, fontsize=9, color=GRIS)
    for y, n in ((7.7, "$V_{gD}$"), (6.1, "$V_{gC}$"), (3.4, "$V_{gB}$"), (1.4, "$V_{gA}$")):
        c.cable((xl + .8, y), (xr - .8, y)), c.nudo(4.5, y, NARANJA), c.cable((4.5, y), (4.5, y + .28), color=NARANJA), c.borne(4.5, y + .35), c.texto(4.66, y + .42, n, ha="left", color=NARANJA)
    for x, s in ((xl, 1), (xr, -1)):          # sin flecha: el tipo lo tenés que decidir vos
        c.cable((x, 2.0), (x, 1.68), (x + s * .2, 1.68)), c.cable((x, .8), (x, 1.12), (x + s * .2, 1.12)), c.cable((x + s * .2, 1.76), (x + s * .2, 1.04), lw=2.4), c.cable((x + s * .34, 1.68), (x + s * .34, 1.12), lw=2.4), c.cable((x + s * .34, 1.4), (x + s * .8, 1.4)), c.gnd(x, .8)
    c.nudo(xr, 4.8), c.cable((xr, 4.8), (7.6, 4.8)), c.borne(7.67, 4.8), c.texto(7.95, 4.8, "$V_o$", ha="left", color=AZUL), c.corriente(xl - .35, 5.2, "300 µA", 0, -.8, sep=-.2)
    ya, yb, x1, x2 = 2.65, 2.25, -2.6, -.6
    c.m(x1, 5.6, "p", "$M_1$"), c.m(x2, 5.6, "p", "$M_2$", True), c.cable((x1, 6.2), (x2, 6.2)), c.nudo(-1.6, 6.2), c.fi(-1.6, 7.9, 6.2, "200 µA"), c.cable((-1.86, 7.9), (-1.34, 7.9), lw=2.2), c.texto(-1.6, 8.15, "3 V", fontsize=9.5), c.texto(-1.6, 5.9, "0,75 V", fontsize=9)
    _ent(c, x1 - .87, 5.6, "$V_{i1}$"), c.borne(x2 + .87, 5.6), c.texto(x2 + .9, 5.95, "$V_{i2}$")
    c.cable((x2, 5.0), (x2, ya), (xl, ya)), c.nudo(xl, ya), c.cable((x1, 5.0), (x1, yb), (xl - .16, yb)), c.salto(xl, yb), c.cable((xl + .16, yb), (xr, yb)), c.nudo(xr, yb)
    for x, n in ((-3.0, "0,8 V"), (-.9, "$V_x$")):
        c.vg(x, 1.0, n), c.borne(x, 1.0)
    c.texto(-1.9, 1.5, "dos fuentes disponibles", fontsize=9, color=GRIS)
    return _fin()


def parcial_1c():
    """Con V_x sin conectar, como en la hoja."""
    c = Placa((-1.4, 13.4), (-1.6, 8.0), escala=.58)
    xl, xr = .8, 3.4
    c.riel(xl - .5, xr + .5, 7.3, "15 V"), c.q(xl, 6.1, "pnp", "$Q_3$", True), c.q(xr, 6.1, "pnp", "$Q_4$"), c.cable((xl + .7, 6.1), (xr - .7, 6.1))
    _par_bajo(c, xl, xr, 2.0, "$Q_1$", "$Q_2$"), _ent(c, xl - .77, 2.0, "$V_{i+}$"), c.borne(xr + .77, 2.0), c.texto(xr + .8, 1.65, "$V_{i-}$"), c.nudo(2.1, 1.3), c.fi(2.1, 1.3, -.1, "1 mA"), c.gnd(2.1, -.1)
    for x in (xl, xr):
        c.cable((x, 6.8), (x, 7.3)), c.cable((x, 5.4), (x, 2.7))

    def buf(x, y, s):
        c.ax.add_patch(Polygon([(x, y + .45), (x + s * .9, y), (x, y - .45)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(x + s * .32, y, "K=1", fontsize=7)
    c.nudo(xr, 3.8), c.cable((xr, 3.8), (5.2, 3.8)), buf(5.2, 3.8, 1), c.cable((6.1, 3.8), (7.0, 3.8)), c.rh(7.0, 9.4, 3.8, "$R_L$"), c.cable((9.4, 3.8), (10.3, 3.8)), buf(11.2, 3.8, -1)
    c.nudo(xl, 4.8), c.cable((xl, 4.8), (xr - .16, 4.8)), c.salto(xr, 4.8), c.cable((xr + .16, 4.8), (11.8, 4.8), (11.8, 3.8), (11.2, 3.8))
    c.nudo(6.7, 3.8), c.nudo(9.7, 3.8), c.cable((6.7, 3.8), (6.7, 2.7)), c.cable((9.7, 3.8), (9.7, 2.7)), c.rh(6.7, 8.2, 2.7, "$R_1 = R$"), c.rh(8.2, 9.7, 2.7, "$R_2 = R$"), c.nudo(8.2, 2.7)
    up, dn, out = c.ao(9.0, .7, "+", "$U_1$")
    c.cable((8.2, 2.7), (8.2, up[1]), up), c.cable(dn, (6.4, dn[1])), c.nudo(6.4, dn[1]), c.rv(6.4, 1.9, dn[1], "$R_3 = R$", lado="izq"), c.rv(6.4, dn[1], -1.1, "$R_4 = R$", lado="izq"), c.gnd(6.4, -1.1), c.alim(6.4, 1.9, "15 V")
    c.cable(out, (11.9, .7)), c.borne(11.97, .7), c.texto(12.3, .7, "$V_x$", ha="left", color=NARANJA)
    return _fin()


def chopper():
    c = Placa((-1.2, 11.2), (-2.6, 1.6), escala=.62)
    from diagramas import bloque
    from matplotlib.patches import Circle

    def por(x):
        c.ax.add_patch(Circle((x, 0), .3, fc="#fff", ec=TINTA, lw=1.6, zorder=3)), c.texto(x, 0, "×", fontsize=13)
    c.texto(-.5, 0, "$V_i$"), c.flecha((-.2, 0), (1.2, 0)), por(1.5), c.flecha((1.8, 0), (3.6, 0)), c.ax.add_patch(Polygon([(3.6, .8), (5.1, 0), (3.6, -.8)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(4.1, 0, "$A$"), c.flecha((5.1, 0), (6.4, 0)), por(6.7), c.flecha((7.0, 0), (7.7, 0)), bloque(c, 8.65, 0, 1.9, 1.0, "pasabajos"), c.flecha((9.6, 0), (10.5, 0)), c.texto(10.8, 0, "$V_o$", color=AZUL)
    c.cable((1.5, -1.4), (6.7, -1.4)), c.flecha((1.5, -1.4), (1.5, -.3)), c.flecha((6.7, -1.4), (6.7, -.3)), c.nudo(4.1, -1.4), c.cable((4.1, -1.4), (4.1, -1.7))
    c.cable((3.0, -2.4), (3.0, -1.9), (3.5, -1.9), (3.5, -2.4), (4.0, -2.4), (4.0, -1.9), (4.5, -1.9), (4.5, -2.4), (5.0, -2.4), color=NARANJA), c.texto(5.2, -2.15, "cuadrada de −1 a 1", ha="left", color=NARANJA, fontsize=9.5)
    return _fin()


# ---------------------------------------------------------------- ejercicios de examen sueltos
def clase_b20():
    """Sin los signos del operacional: los pide el enunciado."""
    c = Placa((-3.4, 11.0), (-3.0, 8.4), escala=.58)
    c.riel(4.6, 8.4, 8, "$V^+$"), c.riel(2.4, 8.4, -2.2, "$V^-$")
    c.ax.add_patch(Polygon([(.6, 6.8), (2.0, 6), (.6, 5.2)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(1.1, 6, "$U_1$", fontsize=9)
    c.cable((2.0, 6), (2.9, 6)), c.cable((.6, 6.4), (-1.0, 6.4), (-1.0, 7.4)), c.nudo(-1.0, 6.4), c.rh(-1.0, 1.4, 7.4, "$R_3$ 7k"), c.borne(1.47, 7.4), c.texto(1.8, 7.4, "$V_o$", color=AZUL, ha="left"), c.cable((-1.0, 6.4), (-2.0, 6.4)), c.rv(-2.0, 6.4, 4.8, "$R_1$ 2k", lado="izq"), c.gnd(-2.0, 4.8)
    c.cable((.6, 5.6), (-.1, 5.6)), c.rv(-.1, 5.6, 4.3, "$R_2$ 2k", lado="izq"), c.vg(-.1, 4.3, "$V_g$")
    c.paso(3.6, 6, "pnp", "$Q_6$"), c.nudo(3.6, 5.2), c.rv(3.6, 5.2, 3.6, "$R_6$ 3826"), c.gnd(3.6, 3.6), c.rh(1.8, 3.6, 5.2, "", ), c.texto(2.7, 4.85, "$R_5$ 1k", fontsize=9.5), c.borne(1.73, 5.2), c.texto(1.5, 4.9, "$V^+$", fontsize=9)
    c.cable((4.3, 6), (7.3, 6)), c.nudo(5.8, 6), c.rv(5.8, 6, 1.6, "$R_4$ 151"), c.nudo(5.8, 1.6), c.cable((5.8, 1.6), (5.8, -.2)), c.q(5.8, -.9, "npn", "$Q_4$"), c.cable((5.8, -1.6), (5.8, -2.2)), c.nudo(5.8, -2.2)
    c.q(3.4, -.9, "npn", "$Q_5$", True), c.cable((4.1, -.9), (5.1, -.9)), c.cable((3.4, -1.6), (3.4, -2.2)), c.nudo(3.4, -2.2), c.cable((3.4, -.2), (3.4, .4)), c.nudo(3.4, .2), c.cable((3.4, .2), (4.5, .2), (4.5, -.9)), c.nudo(4.5, -.9), c.rh(1.4, 3.0, .4, "$R_{44}$ 2829"), c.cable((3.0, .4), (3.4, .4)), c.borne(1.33, .4), c.texto(1.0, .4, "$V^+$", fontsize=9.5)
    c.cable((5.8, 1.6), (6.2, 1.6)), c.q(6.9, 1.6, "pnp", "$Q_2$"), c.cable((6.9, .9), (6.9, -2.2)), c.nudo(6.9, -2.2), c.cable((6.9, 2.3), (7.3, 2.3)), c.q(8.0, 2.3, "pnp", "$Q_3$"), c.cable((8.0, 1.6), (8.0, -2.2)), c.nudo(8.0, -2.2)
    c.q(8.0, 6, "npn", "$Q_1$"), c.cable((8.0, 6.7), (8.0, 8)), c.nudo(8.0, 8), c.rv(8.0, 5.3, 4.15, "$R_{e1}$ 1"), c.rv(8.0, 4.15, 3.0, "$R_{e2}$ 1"), c.nudo(8.0, 4.15), _carga(c, 8.0, 9.8, 4.15, "9")
    return _fin()


def disenar_ab():
    """Ej_E3.pdf: clase AB con operacional, R_L y R_1 a elegir."""
    c = Placa((-2.6, 10.6), (-.4, 9.4), escala=.58)
    c.riel(2.6, 8.2, 9, "$V_{CC}$"), c.riel(2.6, 8.2, 0, "$-V_{CC}$")
    a, b, o = c.ao(1.0, 7.4, "−", "$U_1$")
    c.cable(a, (-1.6, 7.8), (-1.6, 7.0)), c.vg(-1.6, 7.0, "$V_1$"), c.cable(b, (.2, 7.0), (.2, 6.0)), c.nudo(.2, 6.0), c.rv(.2, 6.0, 4.6, "$R_4$ 2k", lado="izq"), c.gnd(.2, 4.6), c.rh(.2, 2.2, 6.0, "$R_3$ 10k"), c.borne(2.27, 6.0), c.texto(2.55, 6.0, "$V_o$", color=AZUL, ha="left")
    x = 5
    c.cable(o, (x - .7, 7.4)), c.q(x, 7.4, "pnp", "$Q_4$"), c.cable((x, 8.1), (x, 9)), c.nudo(x, 9), c.cable((x, 6.7), (x, 6.2)), c.nudo(x, 6.2), c.cable((x, 6.2), (6.5, 6.2)), c.diodo(x, 6.2, 4.6, "$D_1$"), c.diodo(x, 4.6, 3.0, "$D_2$"), c.nudo(x, 3.0), c.cable((x, 3.0), (6.5, 3.0)), c.cable((x, 3.0), (x, 2.6)), c.q(x, 1.9, "npn", "$Q_3$"), c.rv(x, 1.2, 0, "$R_1$", NARANJA), c.nudo(x, 0)
    c.cable((x - .7, 1.9), (3.4, 1.9)), c.nudo(3.4, 1.9), c.diodo(3.4, 1.9, .95, "$D_4$", "izq"), c.diodo(3.4, .95, 0, "$D_3$", "izq"), c.nudo(3.4, 0), c.rh(1.4, 3.4, 1.9, "$R_2$ 10k"), c.gnd(1.4, 1.9)
    c.q(7.2, 6.2, "npn", "$Q_2$"), c.cable((7.2, 6.9), (7.2, 9)), c.nudo(7.2, 9), c.rv(7.2, 5.5, 4.6, "$R_e$ 1,4"), c.rv(7.2, 4.6, 3.7, "$R_e$ 1,4"), c.nudo(7.2, 4.6), c.q(7.2, 3.0, "pnp", "$Q_1$"), c.cable((7.2, 2.3), (7.2, 0)), c.nudo(7.2, 0), _carga(c, 7.2, 9.2, 4.6)
    return _fin()


def potencia_disenar():
    R = np.linspace(.1, 12, 300)
    fig, ax = plt.subplots(figsize=(6.6, 3.2), layout="constrained")
    ax.plot(R, 50 * R / (R + 1.4)**2, color=AZUL, label="$R_1$ acompaña")
    ax.plot(R, np.minimum(50 * R / (R + 1.4)**2, R * 1.0**2 / 2), color=NARANJA, ls="--", label="$R_1$ clavada en 35,7 Ω (1 A)")
    ax.plot(1.4, 8.93, "o", color=AZUL), ax.annotate("1,4 Ω y 8,93 W", (1.4, 8.93), xytext=(2.6, 8.6), color=AZUL)
    ax.plot(8.6, 4.3, "o", color=NARANJA), ax.set(xlabel="$R_L$ [Ω]", ylabel="$P_o$ [W]", ylim=(0, 10), xlim=(0, 12)), ax.legend(fontsize=9, loc="upper right"), _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- circuitos de clase que no están en la teoría
def _pila_dio(c, x, y1, y2, n, nombres=None):
    p = (y1 - y2) / n
    for k in range(n):
        c.diodo(x, y1 - p * k, y1 - p * (k + 1), nombres[k] if nombres else "")


def _ra(c, x, y1, y2, a, b, rl, xl):
    """Las dos resistencias de emisor con la carga en el medio."""
    ym = (y1 + y2) / 2
    c.rv(x, y1, ym, a), c.rv(x, ym, y2, b), c.nudo(x, ym), _carga(c, x, xl, ym, rl)


def limites1():
    c = Placa((-1.6, 13.0), (-1.6, 10.4), escala=.58)
    c.riel(1.9, 11.0, 10, "23 V"), c.riel(1.9, 11.0, -1.2, "−23 V")
    _par_bajo(c, 2.3, 3.9, 6.2, "$Q_1$", "$Q_2$"), c.cable((2.3, 6.9), (2.3, 10)), c.nudo(2.3, 10), c.rv(3.9, 10, 8.6, "$R_4$ 636"), c.nudo(3.9, 10), c.cable((3.9, 8.6), (3.9, 6.9)), c.nudo(3.9, 8.6), c.cable((3.9, 8.6), (6.3, 8.6)), c.cable((4.6, 6.2), (4.9, 6.2), (4.9, 5.9)), c.gnd(4.9, 5.9)
    c.fi(3.1, 5.5, 3.7, "2 mA", "izq"), c.cable((2.84, 3.7), (3.36, 3.7), lw=2.2), c.texto(3.1, 3.4, "−23 V", fontsize=9)
    c.rh(-.6, 1.1, 6.2, "1k"), c.borne(-.67, 6.2), c.texto(-.7, 6.55, "$V_i$"), c.cable((1.1, 6.2), (1.6, 6.2)), c.nudo(1.1, 6.2), c.rv(1.1, 6.2, 4.4, "20k", lado="izq"), c.borne(1.1, 4.33), c.texto(1.1, 4.0, "$V_o$", color=AZUL)
    c.q(7, 8.6, "pnp", "$Q_3$"), c.cable((7, 9.3), (7, 10)), c.nudo(7, 10), c.cable((7, 7.9), (7, 7.5)), c.nudo(7, 7.5), _pila_dio(c, 7, 7.5, 2.5, 4, ["$D_4$", "$D_5$", "$D_6$", "$D_7$"]), c.nudo(7, 2.5)
    c.cable((7, 7.5), (8.2, 7.5)), c.q(8.9, 7.5, "npn", "$Q_5$"), c.cable((8.9, 8.2), (8.9, 10)), c.nudo(8.9, 10), c.cable((8.9, 6.8), (9.6, 6.8)), c.q(10.3, 6.8, "npn", "$Q_7$"), c.cable((10.3, 7.5), (10.3, 10)), c.nudo(10.3, 10)
    _ra(c, 10.3, 6.1, 3.9, "2,5", "2,5", "10", 11.9)
    c.cable((7, 2.5), (8.2, 2.5)), c.q(8.9, 2.5, "pnp", "$Q_6$"), c.cable((8.9, 3.2), (9.6, 3.2)), c.q(10.3, 3.2, "pnp", "$Q_8$"), c.cable((10.3, 2.5), (10.3, -1.2)), c.cable((8.9, 1.8), (8.9, -1.2)), c.nudo(8.9, -1.2), c.nudo(10.3, -1.2)
    c.nudo(8.9, 6.8), c.nudo(8.9, 3.2), c.rv(8.9, 6.8, 3.2, "$R_x$", GRIS, "izq")
    c.cable((7, 2.5), (7, 2.1)), c.q(7, 1.4, "npn", "$Q_4$"), c.rv(7, .7, -1.2, "$R_7$ 1785"), c.nudo(7, -1.2), c.cable((6.3, 1.4), (5.2, 1.4)), c.nudo(5.2, 1.4), c.rh(3.6, 5.2, 1.4, "10k"), c.gnd(3.6, 1.4)
    _pila_dio(c, 5.2, 1.4, -1.2, 3), c.nudo(5.2, -1.2)
    return _fin()


def _q8(c, x, y):
    """NPN acostado, base arriba, emisor a la izquierda."""
    c.cable((x - .7, y), (x - .36, y)), c.cable((x + .36, y), (x + .7, y)), c.cable((x - .32, y + .28), (x + .32, y + .28), lw=2.6), c.cable((x, y + .28), (x, y + .8))
    c.flecha((x - .13, y + .28), (x - .38, y)), c.cable((x + .36, y), (x + .13, y + .28)), c.texto(x, y - .35, "$Q_8$", fontsize=9, color=GRIS)


def lineales():
    c = Placa((-1.9, 14.4), (-.6, 11.4), escala=.56)
    c.riel(.3, 12.4, 11, "18 V"), c.riel(.3, 12.4, 0, "−18 V")
    # arriba: el espejo
    c.q(.8, 9.8, "pnp", "$Q_3$", True), c.q(2.8, 9.8, "pnp", "$Q_4$", True), c.q(6.2, 9.8, "pnp", "$Q_5$", True), c.q(7.6, 9.8, "pnp", "$Q_6$"), c.q(9.2, 9.8, "pnp", "$Q_7$")
    for x in (.8, 2.8, 6.2, 7.6, 9.2):
        c.cable((x, 10.5), (x, 11)), c.nudo(x, 11)
    c.cable((1.5, 9.8), (1.5, 10.25), (3.5, 10.25), (3.5, 9.8)), c.cable((3.5, 10.25), (6.9, 10.25), (6.9, 9.8)), c.nudo(3.5, 10.25), c.cable((6.9, 10.25), (8.5, 10.25), (8.5, 9.8)), c.nudo(6.9, 10.25)
    c.cable((5.4, 10.25), (5.4, 8.8), (6.2, 8.8)), c.nudo(5.4, 10.25), c.nudo(6.2, 8.8)
    c.cable((.8, 9.1), (.8, 8.8), (2.8, 8.8), (2.8, 9.1)), c.nudo(1.8, 8.8), c.cable((1.8, 8.8), (1.8, 8.1)), c.nudo(1.8, 8.1), c.cable((.8, 7.7), (.8, 8.1), (2.8, 8.1), (2.8, 7.7))
    c.q(.8, 7.0, "pnp", "$Q_1$"), c.cable((.1, 7), (-.9, 7), (-.9, 6.6)), c.vg(-.9, 6.6, "$V_i$"), c.cable((.8, 6.3), (.8, 0)), c.nudo(.8, 0)
    c.q(2.8, 7.0, "pnp", "$Q_2$", True), c.nudo(3.7, 7), c.cable((3.5, 7), (3.7, 7)), c.rh(3.7, 5.0, 7, "10k"), c.borne(5.07, 7), c.texto(5.1, 7.35, "$V_o$", color=AZUL), c.rv(3.7, 7, 5.7, "1k"), c.gnd(3.7, 5.7)
    # la rama de R3 y R4
    c.cable((6.2, 9.1), (6.2, 8.5)), c.rv(6.2, 8.5, 6.4, "10k", NARANJA), c.texto(5.95, 7.45, "$R_3$", ha="right", color=NARANJA, fontsize=9.5), c.nudo(6.2, 6.4), c.cable((6.2, 6.4), (4.9, 6.4), (4.9, 4.0)), c.rv(6.2, 6.4, 4.2, "4,4k", NARANJA), c.texto(5.95, 5.3, "$R_4$", ha="right", color=NARANJA, fontsize=9.5), c.cable((6.2, 4.2), (6.2, 1.9))
    c.cable((2.8, 6.3), (2.8, 1.9)), c.nudo(2.8, 3.2), c.cable((2.8, 3.2), (4.2, 3.2)), c.nudo(4.0, 3.2), c.cable((4.0, 3.2), (4.0, 1.9)), _q8(c, 4.9, 3.2)
    c.cable((5.6, 3.2), (6.04, 3.2)), c.salto(6.2, 3.2), c.cable((6.36, 3.2), (9.9, 3.2)), c.nudo(7.6, 3.2)
    # abajo: el otro espejo
    c.q(2.8, 1.2, "npn", "$Q_9$", True), c.q(4.0, 1.2, "npn", "", True), c.texto(3.62, 1.95, "$Q_{10}$", fontsize=9, color=GRIS), c.q(6.2, 1.2, "npn", "$Q_{11}$", True), c.q(7.6, 1.2, "npn", "$Q_{12}$")
    for x in (2.8, 4.0, 6.2, 7.6):
        c.cable((x, .5), (x, 0)), c.nudo(x, 0)
    c.cable((3.5, 1.2), (3.5, .75), (4.7, .75), (4.7, 1.2)), c.cable((4.7, .75), (6.9, .75), (6.9, 1.2)), c.nudo(4.7, .75), c.cable((6.2, 2.3), (6.9, 2.3), (6.9, 1.2)), c.nudo(6.2, 2.3)
    c.cable((7.6, 1.9), (7.6, 3.2))
    # multiplicador y salida
    c.cable((7.6, 9.1), (7.6, 8.6)), c.nudo(7.6, 8.6), c.cable((9.2, 9.1), (9.2, 8.6), (7.6, 8.6)), c.cable((7.6, 8.6), (7.6, 8.1)), c.nudo(7.6, 8.1), c.rv(7.6, 8.1, 5.9, "2k", lado="izq"), c.nudo(7.6, 5.9), c.rv(7.6, 5.9, 3.2, "1k", lado="izq"), c.cable((7.6, 5.9), (7.8, 5.9)), c.q(8.5, 5.9, "npn", "$Q_{13}$"), c.cable((8.5, 6.6), (8.5, 8.1)), c.nudo(8.5, 8.1), c.cable((8.5, 5.2), (8.5, 3.2)), c.nudo(8.5, 3.2)
    c.cable((7.6, 8.1), (9.9, 8.1)), c.q(10.6, 8.1, "npn", "$Q_{14}$"), c.cable((10.6, 8.8), (10.6, 11)), c.nudo(10.6, 11), c.cable((10.6, 7.4), (11.1, 7.4)), c.q(11.8, 7.4, "npn", "$Q_{15}$"), c.cable((11.8, 8.1), (11.8, 11)), c.nudo(11.8, 11)
    c.rv(11.8, 6.7, 5.5, "2"), c.rv(11.8, 5.5, 4.2, "1"), c.nudo(11.8, 5.5), _carga(c, 11.8, 13.3, 5.5, "8"), c.nudo(11.8, 4.2)
    c.q(10.6, 3.2, "pnp", "$Q_{16}$"), c.cable((10.6, 3.9), (10.6, 4.2), (11.8, 4.2)), c.cable((10.6, 2.5), (10.6, 1.9), (11.1, 1.9)), c.q(11.8, 1.9, "npn", "$Q_{17}$"), c.cable((11.8, 2.6), (11.8, 4.2)), c.cable((11.8, 1.2), (11.8, 0)), c.nudo(11.8, 0)
    return _fin()


def con_ao():
    c = Placa((-1.8, 10.6), (-.4, 10.4), escala=.6)
    c.riel(4.2, 9.2, 10, "$V_{CC}$"), c.riel(5.6, 9.2, 0, "$V_{EE}$")
    a, b, s = c.ao(1.6, 2.6, "−", "$U_1$")
    c.nudo(.2, 3.0), c.cable((.2, 3.0), a), c.rv(.2, 4.6, 3.0, "2k", lado="izq"), c.borne(.2, 4.67), c.texto(.2, 5.0, "$V_o$", color=AZUL), c.rv(.2, 3.0, 1.5, "1k", lado="izq"), c.gnd(.2, 1.5), c.cable(b, (1.3, 2.2), (1.3, 1.6)), c.vg(1.3, 1.6, "$V_i$", lado="der")
    c.cable(s, (4.2, 2.6), (4.2, 3.6)), c.nudo(4.2, 3.6), c.cable((4.2, 3.6), (5.4, 3.6))
    c.rv(4.2, 10, 8.2, "$R_6$ 350", lado="izq"), c.nudo(4.2, 8.2), c.cable((4.2, 8.2), (5.4, 8.2)), c.cable((4.2, 8.2), (4.2, 7.6)), c.nudo(4.2, 7.6), c.cable((3.4, 7.6), (4.2, 7.6)), c.rv(3.4, 7.6, 5.9, "2273", lado="izq"), c.nudo(3.4, 5.9), c.rv(3.4, 5.9, 4.2, "1k", lado="izq"), c.cable((3.4, 4.2), (4.2, 4.2)), c.nudo(4.2, 4.2), c.cable((4.2, 4.2), (4.2, 3.6)), c.cable((3.4, 5.9), (3.5, 5.9)), c.q(4.2, 5.9, "npn", "$Q_5$"), c.cable((4.2, 6.6), (4.2, 7.6)), c.cable((4.2, 5.2), (4.2, 4.2))
    c.q(6.1, 8.2, "npn", "$Q_3$"), c.cable((6.1, 8.9), (6.1, 10)), c.nudo(6.1, 10), c.nudo(6.1, 7.5), c.rv(6.1, 7.5, 5.7, "$R_3$ 100", lado="izq"), c.cable((6.1, 7.5), (7.2, 7.5)), c.q(7.9, 7.5, "npn", "$Q_1$"), c.cable((7.9, 8.2), (7.9, 10)), c.nudo(7.9, 10), c.rv(7.9, 6.8, 5.7, "$R_1$ 1"), c.nudo(7.9, 5.7), c.nudo(6.1, 5.7), c.cable((6.1, 5.7), (7.9, 5.7)), _carga(c, 7.9, 9.5, 5.7, "10")
    c.cable((6.1, 5.7), (6.1, 4.3)), c.q(6.1, 3.6, "pnp", "$Q_4$"), c.cable((6.1, 2.9), (6.1, 2.5)), c.nudo(6.1, 2.5), c.rv(6.1, 2.5, 0, "$R_5$ 100", lado="izq"), c.nudo(6.1, 0), c.cable((6.1, 2.5), (7.2, 2.5)), c.q(7.9, 2.5, "npn", "$Q_2$"), c.cable((7.9, 3.2), (7.9, 5.7)), c.rv(7.9, 1.8, 0, "$R_2$ 2,74"), c.nudo(7.9, 0)
    return _fin()


def limites3():
    c = Placa((-2.0, 14.2), (-.6, 10.6), escala=.56)
    c.riel(-1.0, 12.4, 10, "15 V"), c.riel(-1.0, 12.4, 0, "−15 V")
    c.fi(-.6, 10, 2.6, "2 mA"), c.nudo(-.6, 10), c.nudo(-.6, 2.6), c.cable((-.6, 2.6), (-.6, 2.1)), c.q(-.6, 1.4, "npn", "$Q_5$", True), c.cable((-.6, .7), (-.6, 0)), c.nudo(-.6, 0), c.cable((-.6, 2.6), (.5, 2.6), (.5, 1.4)), c.nudo(.5, 1.4), c.cable((.1, 1.4), (2.5, 1.4)), c.q(3.2, 1.4, "npn", "$Q_6$"), c.cable((3.2, .7), (3.2, 0)), c.nudo(3.2, 0)
    c.cable((3.2, 2.1), (3.2, 2.9)), _par_bajo(c, 2.4, 4.0, 3.6, "$Q_1$", "$Q_2$")
    c.nudo(1.4, 3.6), c.cable((1.4, 3.6), (1.7, 3.6)), c.rh(.1, 1.4, 3.6, "10k"), c.borne(.03, 3.6), c.texto(.05, 3.95, "$V_o$", color=AZUL), c.cable((1.4, 3.6), (1.4, 3.4)), c.rv(1.4, 3.4, 2.2, "1k", lado="izq"), c.gnd(1.4, 2.2)
    c.rh(4.7, 6.0, 3.6, "1k"), c.vg(6.0, 3.6, "$V_i$", lado="izq")
    c.q(2.4, 8.6, "pnp", "$Q_3$", True), c.q(4.0, 8.6, "pnp", "$Q_4$"), c.nudo(3.2, 8.6), c.cable((3.1, 8.6), (3.3, 8.6)), c.cable((3.2, 8.6), (3.2, 7.6), (2.4, 7.6)), c.nudo(2.4, 7.6)
    for x in (2.4, 4.0):
        c.cable((x, 9.3), (x, 10)), c.nudo(x, 10), c.cable((x, 7.9), (x, 4.3))
    c.nudo(4.0, 7.4), c.cable((4.0, 7.4), (5.6, 7.4)), c.q(6.3, 7.4, "npn", "$Q_7$"), c.cable((6.3, 8.1), (6.3, 10)), c.nudo(6.3, 10), c.nudo(6.3, 6.6), c.cable((6.3, 6.7), (6.3, 6.6)), c.rv(6.3, 6.6, 4.8, "$R_4$ 261", lado="izq"), c.gnd(6.3, 4.8), c.cable((6.3, 6.6), (7.6, 6.6))
    c.rv(8.3, 10, 8.0, "$R_5$ 840", NARANJA), c.nudo(8.3, 10), c.nudo(8.3, 8.0), c.cable((8.3, 8.0), (8.3, 7.3)), c.cable((7.4, 10), (7.4, 9.4)), c.nudo(7.4, 10), c.capacitor(7.4, 9.0, ""), c.texto(7.05, 9.0, "$C_1$", ha="right", fontsize=9.5), c.cable((7.4, 8.6), (7.4, 8.0), (8.3, 8.0))
    c.q(8.3, 6.6, "pnp", "$Q_8$"), c.nudo(8.3, 5.7), c.cable((8.3, 5.9), (8.3, 4.7)), c.cable((8.3, 5.7), (9.2, 5.7)), c.nudo(9.2, 5.7), c.rv(9.2, 5.7, 4.0, "2,2k"), c.nudo(9.2, 4.0), c.rv(9.2, 4.0, 2.3, "1k"), c.q(8.3, 4.0, "npn", "$Q_{11}$", True), c.cable((9.0, 4.0), (9.2, 4.0)), c.cable((8.3, 3.3), (8.3, 2.3)), c.nudo(8.3, 2.3), c.nudo(9.2, 2.3), c.cable((8.3, 2.3), (10.1, 2.3)), c.rv(8.3, 2.3, 0, "$R_8$ 10k", lado="izq"), c.nudo(8.3, 0)
    c.cable((9.2, 5.7), (10.1, 5.7)), c.q(10.8, 5.7, "npn", "$Q_9$"), c.cable((10.8, 6.4), (10.8, 10)), c.nudo(10.8, 10), c.cable((10.8, 5.0), (11.3, 5.0)), c.q(12.0, 5.0, "npn", "$Q_{10}$"), c.cable((12.0, 5.7), (12.0, 10)), c.nudo(12.0, 10), c.cable((12.0, 4.3), (12.0, 2.0)), c.nudo(12.0, 3.9), _carga(c, 12.0, 13.4, 3.9, "5")
    c.q(10.8, 2.3, "pnp", "$Q_{12}$"), c.cable((10.8, 3.0), (10.8, 3.3), (12.0, 3.3)), c.nudo(12.0, 3.3), c.cable((10.8, 1.6), (10.8, 1.3)), c.nudo(10.8, 1.3), c.rv(10.8, 1.3, 0, "100", lado="izq"), c.nudo(10.8, 0), c.cable((10.8, 1.3), (11.3, 1.3)), c.q(12.0, 1.3, "npn", "$Q_{13}$"), c.cable((12.0, .6), (12.0, 0)), c.nudo(12.0, 0)
    return _fin()


def clase10_rx():
    c = Placa((-2.6, 8.4), (-.6, 9.2), escala=.62)
    a, b, s = c.ao(0, 7.0, "+", "$U_1$")
    c.cable(a, (-1.6, 7.4), (-1.6, 7.1)), c.gnd(-1.6, 7.1), c.cable(b, (-.8, 6.6), (-.8, 4.4)), c.nudo(-.8, 4.4), c.rh(-.8, 2.4, 4.4, "9k"), c.salto(2.6 + .1, 4.4), c.cable((2.4, 4.4), (2.54, 4.4)), c.cable((2.86, 4.4), (4.6, 4.4)), c.rv(-.8, 4.4, 2.8, "1k", lado="izq"), c.vg(-.8, 2.8, "$V_i$")
    c.cable(s, (3.9, 7.0)), c.nudo(2.7, 7.0), _pila_dio(c, 2.7, 7.0, 1.8, 2, ["$D_1$", "$D_2$"]), c.nudo(2.7, 1.8), c.rv(2.7, 1.8, 0, "$R_x$", NARANJA, "izq"), c.cable((2.44, 0), (2.96, 0), lw=2.2), c.texto(2.7, -.3, "−15 V", fontsize=9.5), c.cable((2.7, 1.8), (3.9, 1.8))
    c.q(4.6, 7.0, "npn", "$Q_1$"), c.cable((4.6, 7.7), (4.6, 8.3)), c.alim(4.6, 8.3, "15 V"), _ra(c, 4.6, 6.3, 2.5, "1", "1", "$R_L$ 10", 6.6), c.q(4.6, 1.8, "pnp", "$Q_2$"), c.cable((4.6, 1.1), (4.6, 0)), c.cable((4.34, 0), (4.86, 0), lw=2.2), c.texto(4.6, -.3, "−15 V", fontsize=9.5)
    return _fin()


def clase10_r():
    c = Placa((-2.6, 14.0), (-.6, 10.6), escala=.56)
    c.riel(-.4, 12.2, 10, "15 V"), c.riel(-.4, 12.2, 0, "−15 V")
    c.q(0, 4.8, "npn", "$Q_{12}$"), c.cable((0, 5.5), (0, 10)), c.nudo(0, 10), c.cable((-.7, 4.8), (-1.6, 4.8), (-1.6, 4.5)), c.vg(-1.6, 4.5, "$V_i$"), c.q(1.8, 4.8, "npn", "$Q_{11}$", True), c.cable((0, 4.1), (0, 3.7), (1.8, 3.7), (1.8, 4.1)), c.nudo(.9, 3.7), c.cable((.9, 3.7), (.9, 2.3)), c.q(.9, 1.6, "npn", "$Q_{10}$", True), c.cable((.9, .9), (.9, 0)), c.nudo(.9, 0)
    c.nudo(2.7, 4.8), c.cable((2.5, 4.8), (2.7, 4.8)), c.rh(2.7, 4.0, 4.8, "10k"), c.borne(4.07, 4.8), c.texto(4.1, 5.15, "$V_o$", color=AZUL), c.rv(2.7, 4.8, 3.5, "1k"), c.gnd(2.7, 3.5)
    c.q(1.8, 9.0, "pnp", "$Q_9$", True), c.q(5.0, 9.0, "pnp", "$Q_7$"), c.cable((2.5, 9.0), (4.3, 9.0)), c.nudo(3.8, 9.0), c.cable((3.8, 9.0), (3.8, 8.1), (5.0, 8.1)), c.nudo(5.0, 8.1), c.cable((4.3, 9.0), (4.3, 9.55), (8.3, 9.55), (8.3, 9.0)), c.nudo(4.3, 9.0), c.q(9.0, 9.0, "pnp", "$Q_5$")
    for x in (1.8, 5.0, 9.0):
        c.cable((x, 9.7), (x, 10)), c.nudo(x, 10)
    c.cable((1.8, 8.3), (1.8, 5.5)), c.nudo(1.8, 7.4), c.cable((1.8, 7.4), (4.84, 7.4)), c.salto(5.0, 7.4), c.cable((5.16, 7.4), (6.24, 7.4)), c.salto(6.4, 7.4), c.cable((6.56, 7.4), (6.7, 7.4)), c.paso(7.4, 7.4, "pnp", "$Q_{13}$"), c.cable((8.1, 7.4), (10.1, 7.4)), c.nudo(9.0, 7.4)
    c.cable((5.0, 8.3), (5.0, 5.2)), c.rv(5.0, 5.2, 2.6, "$R_3 = R$", NARANJA, "izq"), c.cable((5.0, 2.6), (5.0, 1.6)), c.cable((6.4, 10), (6.4, 7.0)), c.nudo(6.4, 10), c.rv(6.4, 7.0, 5.4, "3,2k", lado="izq"), c.nudo(6.4, 5.4), c.cable((6.4, 5.4), (7.4, 5.4), (7.4, 6.6)), c.rv(6.4, 5.4, 2.6, "26,1k"), c.cable((6.4, 2.6), (6.4, 2.3))
    c.cable((1.6, 1.6), (4.9, 1.6)), c.cable((4.9, 1.6), (5.4, 1.6)), c.nudo(5.0, 1.6), c.cable((5.4, 1.6), (5.4, 2.4), (7.3, 2.4), (7.3, 1.6)), c.nudo(6.4, 2.4), c.q(6.4, 1.6, "npn", "$Q_8$", True), c.cable((6.4, .9), (6.4, 0)), c.nudo(6.4, 0), c.cable((7.1, 1.6), (8.3, 1.6)), c.nudo(7.3, 1.6), c.q(9.0, 1.6, "npn", "$Q_6$"), c.cable((9.0, .9), (9.0, 0)), c.nudo(9.0, 0)
    c.cable((9.0, 8.3), (9.0, 6.9)), _mult_izq(c, 9.0, 6.9, 3.4), c.cable((9.0, 3.4), (9.0, 2.3)), c.nudo(9.0, 2.8), c.cable((9.0, 2.8), (10.1, 2.8))
    c.q(10.8, 7.4, "npn", "$Q_3$"), c.cable((10.8, 8.1), (10.8, 10)), c.nudo(10.8, 10), c.cable((10.8, 6.7), (11.3, 6.7)), c.q(12.0, 6.7, "npn", "$Q_1$"), c.cable((12.0, 7.4), (12.0, 10)), c.nudo(12.0, 10), _ra(c, 12.0, 6.0, 4.2, "", "", "8", 13.3), c.texto(12.24, 5.5, "1", ha="left", fontsize=9.5), c.texto(12.24, 4.6, "1", ha="left", fontsize=9.5)
    c.q(12.0, 3.5, "pnp", "$Q_2$"), c.cable((12.0, 2.8), (12.0, 0)), c.nudo(12.0, 0), c.cable((11.3, 3.5), (10.8, 3.5)), c.q(10.8, 2.8, "pnp", "$Q_4$"), c.cable((10.8, 2.1), (10.8, 0)), c.nudo(10.8, 0)
    return _fin()


def _mult_izq(c, x, y1, y2):
    ym, a, b, xr = (y1 + y2) / 2, y1 - .1, y2 + .1, x - .75
    c.cable((x, y1), (x, ym + .7)), c.cable((x, y2), (x, ym - .7)), c.q(x, ym, "pnp", "$Q_{14}$"), c.cable((x, a), (xr, a)), c.cable((x, b), (xr, b)), c.nudo(x, a), c.nudo(x, b), c.nudo(xr, ym), c.cable((xr, ym), (x - .7, ym))
    c.rv(xr, a, ym, "1k", lado="izq"), c.rv(xr, ym, b, "1k", lado="izq")


def clase11():
    c = Placa((-3.0, 13.2), (-.6, 11.4), escala=.56)
    c.riel(1.0, 8.7, 10, ""), c.riel(1.0, 8.7, 0, "")
    c.rh(8.7, 10.6, 10, "$R_{11}$ 47"), c.nudo(10.6, 10), c.cable((10.6, 10), (10.6, 10.7)), c.alim(10.6, 10.7, "33 V"), c.rh(8.7, 10.6, 0, "$R_{12}$ 47"), c.nudo(10.6, 0), c.cable((10.6, 0), (10.6, -.3)), c.cable((10.34, -.3), (10.86, -.3), lw=2.2), c.texto(11.0, -.3, "−33 V", ha="left", fontsize=9.5)
    c.rv(1.6, 10, 8.4, "1k", lado="izq"), c.q(1.6, 7.7, "pnp", "$Q_3$", True), c.cable((2.3, 7.7), (5.3, 7.7)), c.cable((1.6, 7.0), (1.6, 6.4)), c.nudo(1.6, 6.4), c.cable((.8, 5.9), (.8, 6.4), (2.4, 6.4), (2.4, 5.9))
    _pila_dio(c, 3.8, 10, 7.7, 2), c.nudo(3.8, 10), c.nudo(3.8, 7.7), c.rv(3.8, 7.7, 6.4, "15k"), c.gnd(3.8, 6.4)
    c.rv(6.0, 10, 8.4, "$R_8$ 330"), c.nudo(6.0, 10), c.q(6.0, 7.7, "pnp", "$Q_4$"), c.nudo(6.0, 6.8), c.cable((6.0, 7.0), (6.0, 6.5)), c.diodo(6.0, 6.5, 5.3, "$D_3$", "izq"), c.cable((6.0, 5.3), (6.0, 4.9)), c.diodo(6.0, 4.9, 3.5, "$D_4$", "izq"), c.nudo(6.0, 3.2), c.cable((6.0, 3.5), (6.0, 2.4)), c.q(6.0, 1.7, "npn", "$Q_5$"), c.cable((6.0, 1.0), (6.0, 0)), c.nudo(6.0, 0)
    c.q(.8, 5.2, "pnp", "$Q_1$"), c.rh(-1.2, .1, 5.2, "3,9k"), c.nudo(-1.2, 5.2), c.cap_h(-2.4, -1.2, 5.2, "1 µF"), c.vg(-2.4, 5.2, "", ), c.texto(-2.4, 3.55, "$V_i$", fontsize=9.5), c.rv(-1.2, 5.2, 3.7, "18k"), c.gnd(-1.2, 3.7)
    c.q(2.4, 5.2, "pnp", "$Q_2$", True), c.nudo(3.5, 5.2), c.cable((3.1, 5.2), (3.5, 5.2)), c.rh(3.5, 5.3, 5.2, "22k"), c.cable((5.3, 5.2), (5.84, 5.2)), c.salto(6.0, 5.2), c.cable((6.16, 5.2), (10.6, 5.2)), c.rv(3.5, 5.2, 3.9, "1k"), c.capacitor(3.5, 3.4, ""), c.texto(3.9, 3.4, "47 µF", ha="left", fontsize=9.5), c.gnd(3.5, 2.8)
    c.cable((.8, 4.5), (.8, 1.7)), c.nudo(.8, 1.7), c.rv(.8, 1.7, 0, "2,2k", lado="izq"), c.cable((.8, 0), (1.0, 0), lw=2.2), c.cable((.8, 1.7), (2.24, 1.7)), c.salto(2.4, 1.7), c.cable((2.56, 1.7), (5.3, 1.7)), c.cable((2.4, 4.5), (2.4, 0)), c.nudo(2.4, 0)
    c.cable((6.0, 6.8), (7.4, 6.8)), c.q(8.1, 6.8, "npn", "$Q_6$"), c.cable((8.1, 7.5), (8.1, 10)), c.nudo(8.1, 10), c.nudo(8.1, 8.2), c.cable((8.1, 8.2), (9.9, 8.2)), c.q(10.6, 8.2, "pnp", "$Q_8$"), c.cable((10.6, 8.9), (10.6, 10)), c.cable((10.6, 7.5), (10.6, 2.5)), c.nudo(10.6, 5.2), c.rv(8.1, 6.1, 5.2, ""), c.texto(8.35, 5.65, "$R_9$ 10", ha="left", fontsize=9.5), c.nudo(8.1, 5.2), c.rv(8.1, 5.2, 3.9, "$R_{10}$ 10")
    c.cable((6.0, 3.2), (7.4, 3.2)), c.q(8.1, 3.2, "pnp", "$Q_7$"), c.cable((8.1, 2.5), (8.1, 0)), c.nudo(8.1, 0), c.nudo(8.1, 1.8), c.cable((8.1, 1.8), (9.9, 1.8)), c.q(10.6, 1.8, "npn", "$Q_9$"), c.cable((10.6, 1.1), (10.6, 0)), _carga(c, 10.6, 12.1, 5.2, "8")
    return _fin()


def sin(fig, *textos, **cambios):
    """Saca de una figura de la teoría los textos que contestan el enunciado."""
    for ax in fig.axes:
        for t in list(ax.texts):
            if any(x in t.get_text() for x in textos):
                t.remove()
    return fig


def red_sola():
    c = Placa((-.6, 5.6), (-.4, 4.0), escala=.62)
    c.borne(0, 3.2), c.texto(-.3, 3.2, "1"), c.borne(0, .6), c.texto(-.3, .6, "2")
    c.cable((.07, 3.2), (1.2, 3.2)), c.nudo(1.2, 3.2), c.rh(1.2, 3.4, 3.2, "$R_1$ 10k"), c.cable((3.4, 3.2), (3.4, .6)), c.nudo(3.4, 1.9), c.cable((.07, .6), (1.2, .6)), c.nudo(1.2, .6), c.rh(1.2, 3.4, .6, "$R_1$ 10k"), c.rv(1.2, 3.2, .6, "$R_d$ 20k")
    c.cable((3.4, 1.9), (4.4, 1.9)), c.texto(3.65, 2.2, "c", color=GRIS), c.rv(4.4, 1.9, .5, "$R_2$ 100k"), c.gnd(4.4, .5)
    return _fin()


def dos_etapas_gm(r1="100k", c1="100 pF", r2="10k", c2="1 nF"):
    """El modelo de dos etapas del ejercicio de Ahuja, sin compensar."""
    c = Placa((-.6, 12.6), (-.6, 3.4), escala=.6)
    for x, g, r, k, n in ((1.2, "$-g_{m1}V_i$", f"$R_1$ {r1}", f"$C_1$ {c1}", "$V_1$"), (7.6, "$-g_{m2}V_1$", f"$R_2$ {r2}", f"$C_2$ {c2}", "$V_o$")):
        c.fi(x, 2.4, .4, g, "izq", arriba=True)
        c.gnd(x, .4), c.cable((x, 2.4), (x + 2.6, 2.4)), c.nudo(x + 1.0, 2.4), c.rv(x + 1.0, 2.4, .4, ""), c.texto(x + .8, 2.75, r, fontsize=9.5), c.gnd(x + 1.0, .4)
        c.nudo(x + 2.4, 2.4), c.cable((x + 2.4, 2.4), (x + 2.4, 1.8)), c.capacitor(x + 2.4, 1.4, ""), c.texto(x + 2.75, 1.4, k, ha="left", fontsize=9.5), c.cable((x + 2.4, 1.0), (x + 2.4, .4)), c.gnd(x + 2.4, .4), c.borne(x + 2.67, 2.4), c.texto(x + 2.67, 2.8, n, color=AZUL)
    return _fin()


def titulos(fig, *nuevos):
    """Cambia los títulos de los ejes, para las figuras que nombran ejemplos de la teoría."""
    for ax, t in zip(fig.axes, nuevos):
        for loc in ("left", "center", "right"):
            if ax.get_title(loc=loc):
                ax.set_title(t, loc=loc)
    return fig
