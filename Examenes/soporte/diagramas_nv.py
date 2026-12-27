"""Figuras de los ejercicios nuevos y de los simulacros."""
import matplotlib.pyplot as plt
import numpy as np

from diagramas_u3 import _ejes_t, _listo
from diagramas_u7 import _carga
from estilo import AGUA, AZUL, GRIS, NARANJA, TINTA
from lazo import cerrado, escalon
from placa import Placa, _fin


# ---------------------------------------------------------------- unidades 1 y 2
def par_corriente():
    """Gray-Meyer, figura 8.31, modelo de señal con transistores."""
    c = Placa((-1.2, 9.4), (-3.0, 3.6), escala=.62)
    c.ig(0, 1.2, "$I_i$"), c.cable((0, 1.2), (3.1, 1.2)), c.nudo(1.3, 1.2), c.ra_masa(1.3, 1.2, "$R_S$ 1k"), c.nudo(2.6, 1.2)
    c.q(3.8, 1.2, "npn", "$Q_1$"), c.gnd(3.8, .5), c.cable((3.8, 1.9), (3.8, 2.3), (6.1, 2.3)), c.nudo(4.9, 2.3), c.cable((4.9, 2.3), (4.9, 1.9)), c.ra_masa(4.9, 1.9, "$R_{L1}$ 4k")
    c.q(6.8, 2.3, "npn", "$Q_2$"), c.cable((6.8, 3.0), (6.8, 3.4), (8.3, 3.4), (8.3, 2.2)), c.gnd(8.3, 2.2), c.corriente(8.55, 3.2, "$I_o$", 0, -.7, sep=.18)
    c.cable((6.8, 1.6), (6.8, -.8)), c.nudo(6.8, -.8), c.rv(6.8, -.8, -2.2, "$R_E$ 100", NARANJA), c.gnd(6.8, -2.2)
    c.cable((2.6, 1.2), (2.6, -.8), (3.6, -.8), color=NARANJA), c.rh(3.6, 5.6, -.8, "$R_F$ 1k", NARANJA), c.cable((5.6, -.8), (6.8, -.8), color=NARANJA)
    return _fin()


def transimpedancia():
    c = Placa((-1.4, 7.2), (-1.4, 3.6), escala=.66)
    a, b, o = c.ao(2.2, 1.2, "−", "$U_1$")
    c.ig(0, 1.6, "$I_i$"), c.cable((0, 1.6), a), c.nudo(1.2, 1.6), c.cable((1.2, 1.6), (1.2, 2.9)), c.rh(1.2, 4.6, 2.9, "$R_F$ 100k", NARANJA), c.cable((4.6, 2.9), (4.6, 1.2)), c.nudo(4.6, 1.2)
    c.cable(b, (1.7, .8), (1.7, .4)), c.gnd(1.7, .4), c.cable(o, (6.3, 1.2)), c.borne(6.37, 1.2), c.texto(6.4, 1.55, "$V_o$", color=AZUL), c.nudo(5.4, 1.2), c.ra_masa(5.4, 1.2, "$R_L$ 2k")
    return _fin()


def fuente_corriente():
    c = Placa((-1.6, 6.6), (-1.6, 4.6), escala=.66)
    a, b, o = c.ao(1.2, 1.9, "+", "$U_1$")
    c.cable((0, 2.3), a), c.vg(0, 2.3, "$V_i$"), c.cable(o, (3.3, 1.9)), c.q(4.0, 1.9, "npn", "$Q_1$"), c.cable((4.0, 1.2), (4.0, .4)), c.nudo(4.0, .8), c.cable((4.0, .8), (.8, .8), (.8, 1.5), b, color=NARANJA)
    c.rv(4.0, .4, -.8, "$R_s$ 100 Ω", NARANJA), c.gnd(4.0, -.8), c.cable((4.0, 2.6), (4.0, 3.0)), c.rv(4.0, 3.0, 4.0, "carga"), c.alim(4.0, 4.0, "15 V"), c.corriente(5.2, 3.9, "$I_o$", 0, -.8)
    return _fin()


# ---------------------------------------------------------------- unidades 3 y 4
def pantalla(p=.45, tp=1.2, vf=-2.0, f1=1759.8, f2=210051, T0=499):
    """Lo que se ve en el osciloscopio."""
    t = np.linspace(0, 8e-6, 1500)
    y = vf * escalon(*cerrado(T0, (f1, f2)), t)
    fig, ax = plt.subplots(figsize=(6.8, 3.3), layout="constrained")
    ax.plot(1e6 * t, y, color=AZUL), ax.axhline(vf, color=GRIS, lw=1, ls="--"), ax.plot(tp, vf * (1 + p), "o", color=NARANJA)
    ax.annotate(f"{vf * (1 + p):.1f} V a los {tp} µs".replace(".", ","), (tp, vf * (1 + p)), xytext=(2.0, vf * (1 + p) - .02), color=NARANJA, fontsize=9.5, va="center")
    ax.set(xlabel="tiempo [µs]", ylabel="$V_o$ [V]", xlim=(0, 8), ylim=(-3.2, .1)), _ejes_t(ax)
    return _listo(fig)


def inversor(r1="10k", r2="40k", cap=False):
    c = Placa((-1.6, 6.4), (-1.0, 4.4 if cap else 3.5), escala=.66)
    a, b, o = c.ao(2.2, 1.2, "−", "$U_1$")
    c.cable((-.6, 1.6), (-.6, 1.3)), c.vg(-.6, 1.3, "$V_i$"), c.rh(-.6, 1.2, 1.6, f"$R_1$ {r1}"), c.cable((1.2, 1.6), a), c.nudo(1.2, 1.6), c.cable((1.2, 1.6), (1.2, 2.9)), c.rh(1.2, 4.6, 2.9, f"$R_2$ {r2}"), c.cable((4.6, 2.9), (4.6, 1.2)), c.nudo(4.6, 1.2)
    if cap:
        c.nudo(1.2, 2.9), c.nudo(4.6, 2.9), c.cable((1.2, 2.9), (1.2, 3.8)), c.cap_h(1.2, 4.6, 3.8, "$C$"), c.cable((4.6, 3.8), (4.6, 2.9))
    c.cable(b, (1.7, .8), (1.7, .4)), c.gnd(1.7, .4), c.cable(o, (5.6, 1.2)), c.borne(5.67, 1.2), c.texto(5.7, 1.55, "$V_o$", color=AZUL)
    return _fin()


def cmos_dos_etapas():
    c = Placa((-1.6, 9.6), (-.6, 7.9), escala=.6)
    c.riel(.4, 8.0, 7.2, "$V_{DD}$"), c.riel(.4, 8.0, 0, "$-V_{SS}$")
    c.m(1.4, 6.2, "p", "$M_3$", True), c.m(3.8, 6.2, "p", "$M_4$"), c.cable((2.2, 6.2), (3.0, 6.2)), c.nudo(2.6, 6.2), c.cable((2.6, 6.2), (2.6, 5.2), (1.4, 5.2)), c.nudo(1.4, 5.2)
    for x in (1.4, 3.8):
        c.cable((x, 6.8), (x, 7.2)), c.nudo(x, 7.2), c.cable((x, 5.6), (x, 4.2))
    c.m(1.4, 3.6, "n", "$M_1$"), c.m(3.8, 3.6, "n", "$M_2$", True), c.cable((1.4, 3.0), (1.4, 2.6), (3.8, 2.6), (3.8, 3.0)), c.nudo(2.6, 2.6), c.fi(2.6, 2.6, 0, "$I_1$ 20 µA"), c.nudo(2.6, 0)
    c.cable((.6, 3.6), (.2, 3.6), (.2, 1.5), (1.6, 1.5)), c.texto(1.65, 1.5, "a $V_o$", ha="left", fontsize=9.5, color=AZUL), c.cable((4.6, 3.6), (5.0, 3.6)), c.borne(5.07, 3.6), c.texto(5.1, 3.25, "$V_i$")
    c.nudo(3.8, 5.0), c.cable((3.8, 5.0), (5.4, 5.0), (5.4, 6.2), (5.8, 6.2)), c.nudo(5.4, 5.0), c.m(6.6, 6.2, "p", "$M_5$"), c.cable((6.6, 6.8), (6.6, 7.2)), c.nudo(6.6, 7.2), c.cable((6.6, 5.6), (6.6, 3.0)), c.cap_h(5.4, 6.6, 5.0, ""), c.texto(6.0, 4.5, "$C_c$ 10 pF", fontsize=9.5), c.nudo(6.6, 5.0)
    c.fi(6.6, 3.0, 0, "$I_2$ 150 µA"), c.nudo(6.6, 0), c.nudo(6.6, 4.0), c.salida(6.6, 9.0, 4.0), c.nudo(8.4, 4.0), c.cable((8.4, 4.0), (8.4, 3.8)), c.capacitor(8.4, 3.4, "$C_L$"), c.cable((8.4, 3.0), (8.4, 2.6)), c.gnd(8.4, 2.6), c.texto(8.8, 2.75, "100 pF", ha="left", fontsize=9)
    return _fin()


# ---------------------------------------------------------------- unidades 5 y 6
def ldo_pmos():
    c = Placa((-1.6, 9.8), (-1.0, 5.0), escala=.62)
    c.texto(-.5, 4.35, "$V_g$"), c.borne(-.37, 4), c.cable((-.3, 4), (3.3, 4)), c.paso_mos(4.0, 4, "p", "$M_1$"), c.cable((4.7, 4), (9.0, 4)), c.borne(9.07, 4), c.texto(9.1, 4.35, "$V_o$", color=AZUL)
    a, b, o = c.ao(1.6, 2.2, "−", "$U_1$")
    c.cable(o, (4.0, 2.2), (4.0, 3.2)), c.cable((.6, 2.6), a), c.vg(.6, 2.6, "1,2 V")
    c.nudo(5.6, 4), c.rv(5.6, 4, 2.4, "$R_1$ 17,5k", NARANJA), c.nudo(5.6, 1.4), c.cable((5.6, 2.4), (5.6, 1.4), color=NARANJA), c.rv(5.6, 1.4, 0, "$R_2$ 10k", NARANJA), c.gnd(5.6, 0)
    c.cable((5.6, 1.4), (1.2, 1.4), (1.2, 1.8), b, color=NARANJA), c.nudo(8.2, 4), c.rv(8.2, 4, 2.6, "$R_L$"), c.gnd(8.2, 2.6)
    return _fin()


def foldback():
    c = Placa((-1.0, 8.6), (-.6, 5.6), escala=.64)
    c.texto(-.5, 5.0, "18 V"), c.borne(-.37, 4.6), c.cable((-.3, 4.6), (1.3, 4.6)), c.paso(2.0, 4.6, "npn", "$Q_1$"), c.cable((2.7, 4.6), (4.0, 4.6)), c.rh(4.0, 6.0, 4.6, "$R_s$", NARANJA), c.cable((6.0, 4.6), (7.6, 4.6)), c.borne(7.67, 4.6), c.texto(7.7, 4.95, "$V_o$", color=AZUL)
    c.nudo(3.6, 4.6), c.cable((3.6, 4.6), (3.6, 4.31), color=NARANJA), c.cable((3.6, 3.99), (3.6, 3.85), color=NARANJA), c.rv(3.6, 3.85, 2.9, "$R_1$", NARANJA, "izq"), c.nudo(3.6, 2.9), c.rv(3.6, 2.9, 1.3, "$R_2$", NARANJA, "izq"), c.gnd(3.6, 1.3)
    c.cable((3.6, 2.9), (4.7, 2.9), color=NARANJA), c.q(5.4, 2.9, "npn", "$Q_p$", color=NARANJA), c.cable((5.4, 2.2), (5.4, 1.9), (6.4, 1.9), (6.4, 4.6), color=NARANJA), c.nudo(6.4, 4.6)
    c.cable((5.4, 3.6), (5.4, 4.15), (2.0, 4.15), color=NARANJA), c.nudo(2.0, 4.15), c.cable((2.0, 3.8), (2.0, 2.6)), c.ax.plot(3.6 + .16 * np.sin(np.linspace(0, np.pi, 20)), 4.15 + .16 * np.cos(np.linspace(0, np.pi, 20)), color=NARANJA, lw=1.6, zorder=3), c.texto(2.0, 2.3, "del lazo", fontsize=9, color=GRIS), c.nudo(7.2, 4.6), c.rv(7.2, 4.6, 3.0, "$R_L$"), c.gnd(7.2, 3.0)
    return _fin()


def limitador_vi():
    c = Placa((-1.4, 7.4), (-.4, 7.6), escala=.62)
    c.alim(4.4, 7.0, "20 V"), c.cable((4.4, 7.0), (4.4, 5.7)), c.q(4.4, 5.0, "npn", "$Q_1$"), c.cable((4.4, 4.3), (4.4, 3.9)), c.nudo(4.4, 3.9), c.rv(4.4, 3.9, 2.0, "$R_e$"), c.nudo(4.4, 1.7), c.cable((4.4, 2.0), (4.4, 1.7)), c.cable((4.4, 1.7), (6.2, 1.7)), c.borne(6.27, 1.7), c.texto(6.3, 2.05, "$V_o$", color=AZUL)
    c.cable((-.6, 5.0), (3.7, 5.0)), c.texto(-.7, 5.0, "del driver", ha="right", fontsize=9, color=GRIS), c.nudo(.9, 5.0), c.cable((.9, 5.0), (.9, 3.7), color=NARANJA), c.q(.9, 3.0, "npn", "$Q_p$", True, color=NARANJA), c.cable((.9, 2.3), (.9, 1.7), (4.4, 1.7), color=NARANJA)
    c.nudo(2.2, 3.0), c.cable((1.6, 3.0), (2.2, 3.0), color=NARANJA), c.cable((2.2, 3.0), (2.2, 3.0)), c.rh(2.2, 3.7, 3.0, "$R_1$ 1k", NARANJA, abajo=True), c.cable((3.7, 3.0), (3.7, 3.9), (4.4, 3.9), color=NARANJA)
    c.cable((2.2, 3.0), (2.2, 4.84), color=NARANJA), c.cable((2.2, 5.16), (2.2, 5.3), color=NARANJA), c.rv(2.2, 5.3, 6.6, "$R_2$", NARANJA, "izq"), c.cable((2.2, 6.6), (4.4, 6.6), color=NARANJA), c.nudo(4.4, 6.6)
    c.ax.plot(2.2 + .16 * np.sin(np.linspace(0, np.pi, 20)), 5 + .16 * np.cos(np.linspace(0, np.pi, 20)), color=NARANJA, lw=1.6, zorder=3)
    return _fin()


def curva_foldback():
    import nuevos as V
    R = np.concatenate([[1e4, 40, 20, 12, 9, 7, 6.4], np.linspace(6.2, 1, 25), np.geomspace(.9, .01, 12)])
    s = [V.foldback(r) for r in R]
    io, vo, p = np.array([x["o"] / r for x, r in zip(s, R)]), np.array([x["o"] for x in s]), np.array([(18 - x["e"]) * x["o"] / r for x, r in zip(s, R)])
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.5), layout="constrained")
    v = np.linspace(0, 12, 50)
    a.plot(io, vo, color=AZUL, label="simulado"), a.plot(.5 + .125 * v, v, color=NARANJA, ls="--", lw=1.2, label="cuenta a mano"), a.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", xlim=(0, 2.4), ylim=(0, 13.5)), a.legend(fontsize=9, loc="lower right")
    b.plot(vo, p, color=AZUL), b.plot(v, (18 - v - 1.7 * (.5 + .125 * v)) * (.5 + .125 * v), color=NARANJA, ls="--", lw=1.2), b.set(xlabel="$V_o$ durante la sobrecarga [V]", ylabel="potencia en $Q_1$ [W]", xlim=(0, 12), ylim=(0, 14)), _ejes_t(a, b)
    return _listo(fig)


def curva_vi():
    import nuevos as V
    R = np.geomspace(60, .01, 60)
    fig, ax = plt.subplots(figsize=(6.8, 3.7), layout="constrained")
    for inc, col, t in ((False, GRIS, "límite fijo de 4 A"), (True, NARANJA, "con $R_2$: límite inclinado")):
        s = [V.limitador_vi(r, inc) for r in R]
        ax.plot([20 - x["e"] for x in s], [x["o"] / r for x, r in zip(s, R)], color=col, label=t)
    v = np.linspace(2, 20, 50)
    ax.plot(v, 40 / v, color=AZUL, ls=":", label="hipérbola de 40 W"), ax.set(xlabel="$V_{CE}$ de $Q_1$ [V]", ylabel="$I_C$ [A]", xlim=(0, 20), ylim=(0, 6)), ax.legend(fontsize=9), _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- unidad 7
def darlington_npn():
    """Gray-Meyer, figura 5.42."""
    c = Placa((-1.4, 9.4), (-.6, 8.9), escala=.62)
    c.riel(1, 7.4, 8.2, "12 V"), c.riel(1, 7.4, 0, "−12 V")
    c.q(1.8, 7.0, "pnp", "$Q_3$"), c.cable((1.8, 7.7), (1.8, 8.2)), c.nudo(1.8, 8.2), c.texto(.95, 7.0, "polarización", ha="right", fontsize=9, color=GRIS), c.cable((1.8, 6.3), (1.8, 5.7)), c.corriente(1.55, 6.35, "2 mA", 0, -.6, sep=-.2), c.nudo(1.8, 5.9), c.cable((1.8, 5.9), (3.9, 5.9))
    c.diodo(1.8, 5.7, 4.6, "$D_3$", "izq"), c.diodo(1.8, 4.6, 3.5, "$D_2$", "izq"), c.cable((1.8, 3.5), (1.8, 3.1), (6.4, 3.1)), c.nudo(4.6, 3.1), c.nudo(6.4, 3.1)
    c.q(4.6, 5.9, "npn", "$Q_4$"), c.cable((4.6, 6.6), (4.6, 8.2)), c.nudo(4.6, 8.2), c.cable((4.6, 5.2), (5.7, 5.2)), c.q(6.4, 5.2, "npn", "$Q_5$"), c.cable((6.4, 5.9), (6.4, 8.2)), c.nudo(6.4, 8.2), c.cable((6.4, 4.5), (6.4, 4.2)), c.diodo(6.4, 4.2, 3.1, "$D_1$"), c.nudo(6.4, 4.35)
    _carga(c, 6.4, 8.2, 4.35, "$R_L$ 8"), c.q(4.6, 2.2, "npn", "$Q_2$"), c.cable((4.6, 2.9), (4.6, 3.1)), c.cable((4.6, 1.5), (4.6, 1.3), (5.7, 1.3)), c.q(6.4, 1.3, "npn", "$Q_1$"), c.cable((6.4, 2.0), (6.4, 3.1)), c.cable((6.4, .6), (6.4, 0)), c.nudo(6.4, 0), c.cable((3.0, 2.2), (3.9, 2.2)), c.borne(2.93, 2.2), c.texto(2.6, 2.2, "$V_i$")
    return _fin()


def salida_carga(arriba="fuente"):
    c = Placa((-1.6, 8.6), (-.6, 9.2), escala=.6)
    c.riel(.6, 6.6, 8.4, "15 V"), c.riel(.6, 6.6, 0, "−15 V"), c.nudo(2.4, 8.4)
    if arriba == "fuente":
        c.fi(2.4, 8.4, 6.2, "5 mA", "izq")
    else:
        c.rv(2.4, 8.4, 7.3, "$R_a$", NARANJA, "izq"), c.rv(2.4, 7.3, 6.2, "$R_b$", NARANJA, "izq"), c.nudo(2.4, 7.3), c.cap_h(2.4, 4.0, 7.3, "$C$"), c.cable((4.0, 7.3), (7.0, 7.3), (7.0, 4.4)), c.nudo(7.0, 4.4)
    c.nudo(2.4, 6.2), c.cable((2.4, 6.2), (4.7, 6.2)), c.q(5.4, 6.2, "npn", "$Q_1$"), c.cable((5.4, 6.9), (5.4, 7.14 if arriba != "fuente" else 8.4)), c.nudo(5.4, 8.4)
    if arriba != "fuente":
        c.ax.plot(5.4 + .16 * np.sin(np.linspace(0, np.pi, 20)), 7.3 + .16 * np.cos(np.linspace(0, np.pi, 20)), color=TINTA, lw=1.6), c.cable((5.4, 7.46), (5.4, 8.4))
    c.diodo(2.4, 6.2, 4.6, "$D_1$", "izq"), c.diodo(2.4, 4.6, 2.6, "$D_2$", "izq"), c.nudo(2.4, 2.6), c.cable((2.4, 2.6), (4.7, 2.6)), c.q(5.4, 2.6, "pnp", "$Q_2$"), c.cable((5.4, 1.9), (5.4, 0)), c.nudo(5.4, 0)
    c.rv(5.4, 5.5, 4.4, "1", lado="izq"), c.rv(5.4, 4.4, 3.3, "1", lado="izq"), c.nudo(5.4, 4.4), _carga(c, 5.4, 7.6, 4.4, "$R_L$ 50")
    c.cable((2.4, 2.6), (2.4, 1.7)), c.q(2.4, 1.0, "npn", "$Q_3$"), c.cable((2.4, .3), (2.4, 0)), c.nudo(2.4, 0), c.cable((.6, 1.0), (1.7, 1.0)), c.borne(.53, 1.0), c.texto(.3, 1.35, "del par")
    return _fin()


def potencias_b(Vcc=25.0):
    v = np.linspace(0, Vcc - 2.2, 200)
    fig, ax = plt.subplots(figsize=(6.8, 3.6), layout="constrained")
    for RL, col in ((8, AZUL), (4, NARANJA)):
        ax.plot(v, (Vcc * v / np.pi - v * v / 4) / RL, color=col, label=f"cada transistor, {RL} Ω"), ax.plot(v, v * v / 2 / RL, color=col, ls=":", lw=1.3, label=f"en la carga, {RL} Ω")
    ax.axvline(2 * Vcc / np.pi, color=GRIS, lw=1, ls="--"), ax.text(2 * Vcc / np.pi - .3, 34, "$2V_{CC}/\\pi$", ha="right", color=GRIS), ax.set(xlabel="amplitud de la senoidal [V]", ylabel="potencia [W]", xlim=(0, Vcc - 2), ylim=(0, 40)), ax.legend(fontsize=9, loc="upper left"), _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- unidades 8 a 10
def cinco_transistores():
    c = Placa((-1.6, 7.4), (-.8, 7.6), escala=.62)
    c.riel(.4, 5.4, 6.8, "1,8 V"), c.m(1.4, 5.8, "p", "$M_3$", True), c.m(4.2, 5.8, "p", "$M_4$"), c.cable((2.2, 5.8), (3.4, 5.8)), c.nudo(2.6, 5.8), c.cable((2.6, 5.8), (2.6, 4.8), (1.4, 4.8)), c.nudo(1.4, 4.8)
    for x in (1.4, 4.2):
        c.cable((x, 6.4), (x, 6.8)), c.nudo(x, 6.8), c.cable((x, 5.2), (x, 3.9))
    c.m(1.4, 3.3, "n", "$M_1$"), c.m(4.2, 3.3, "n", "$M_2$", True), c.cable((1.4, 2.7), (1.4, 2.2), (4.2, 2.2), (4.2, 2.7)), c.nudo(2.8, 2.2), c.cable((2.8, 2.2), (2.8, 1.8)), c.m(2.8, 1.2, "n", "$M_5$"), c.cable((2.8, .6), (2.8, .2)), c.gnd(2.8, .2), c.borne(1.93, 1.2), c.texto(1.55, 1.2, "$V_B$")
    c.borne(.53, 3.3), c.texto(.15, 3.3, "$V_i$"), c.nudo(4.2, 4.5), c.cable((4.2, 4.5), (6.2, 4.5)), c.borne(6.27, 4.5), c.texto(6.3, 4.85, "$V_o$", color=AZUL), c.nudo(5.6, 4.5), c.cable((5.0, 3.3), (5.6, 3.3), (5.6, 4.5), color=NARANJA)
    return _fin()


def offset_ao():
    c = Placa((-2.4, 6.6), (-1.4, 4.2), escala=.66)
    a, b, o = c.ao(2.2, 1.6, "+", "$U_1$")
    c.cable((-1.4, 2.0), (-1.4, 1.7)), c.vg(-1.4, 1.7, "$V_i$"), c.rh(-1.4, 1.0, 2.0, "$R_3$", NARANJA), c.cable((1.0, 2.0), a), c.cable(b, (1.6, 1.2), (1.6, 0)), c.nudo(1.6, 0), c.rh(-.4, 1.6, 0, "$R_1$ 1k"), c.cable((-.4, 0), (-.4, -.3)), c.gnd(-.4, -.3)
    c.rh(1.6, 4.6, 0, "$R_2$ 99k", abajo=True), c.cable((4.6, 0), (4.6, 1.6)), c.nudo(4.6, 1.6), c.cable(o, (5.6, 1.6)), c.borne(5.67, 1.6), c.texto(5.7, 1.95, "$V_o$", color=AZUL)
    return _fin()


def fd_simple():
    c = Placa((-2.4, 7.2), (-1.4, 4.8), escala=.64)
    c.ax.add_patch(plt.Polygon([(2.0, 2.9), (4.4, 1.7), (2.0, .5)], closed=True, fc="#e2eefc", ec=TINTA, lw=1.6, zorder=3))
    for x, y, s in ((2.25, 2.3, "−"), (2.25, 1.1, "+"), (3.15, 2.05, "+"), (3.15, 1.35, "−")):
        c.texto(x, y, s, fontsize=11)
    c.rh(-1.4, 1.2, 2.3, "$R_1$ 1k"), c.cable((1.2, 2.3), (2.0, 2.3)), c.nudo(1.2, 2.3), c.texto(1.5, 2.55, "a", color=GRIS, fontsize=9.5), c.cable((-1.4, 2.3), (-1.4, 2.0)), c.vg(-1.4, 2.0, "$v_1$"), c.rh(-.4, 1.2, 1.1, "$R_1$ 1k", abajo=True), c.cable((1.2, 1.1), (2.0, 1.1)), c.nudo(1.2, 1.1), c.texto(1.5, .85, "b", color=GRIS, fontsize=9.5), c.cable((-.4, 1.1), (-.4, .5)), c.gnd(-.4, .5)
    c.cable((1.2, 2.3), (1.2, 3.8)), c.rh(1.2, 5.4, 3.8, "$R_2$ 2k"), c.cable((5.4, 3.8), (5.4, 2.2)), c.nudo(5.4, 2.2), c.cable((3.4, 2.2), (6.4, 2.2)), c.borne(6.47, 2.2), c.texto(6.5, 2.55, "$v_{o1}$", color=AZUL)
    c.cable((1.2, 1.1), (1.2, -.4)), c.rh(1.2, 5.4, -.4, "$R_2$ 2k", abajo=True), c.cable((5.4, -.4), (5.4, 1.2)), c.nudo(5.4, 1.2), c.cable((3.4, 1.2), (6.4, 1.2)), c.borne(6.47, 1.2), c.texto(6.5, .85, "$v_{o2}$", color=AZUL)
    c.cable((2.6, .8), (2.6, .3)), c.texto(3.2, .3, "$V_{OCM}$ 2,5 V", fontsize=9.5, color=NARANJA, ha="left"), c.cable((2.6, .3), (3.1, .3))
    return _fin()


def _bobina(c, x, y1, y2, toma=None, n=8):
    """Bobina vertical. toma: altura de la derivación."""
    t = np.linspace(0, np.pi, 14)
    h = (y1 - y2) / n
    for k in range(n):
        c.ax.plot(x + .2 * np.sin(t), y1 - h * k - h / 2 + h / 2 * np.cos(t), color=TINTA, lw=1.6)
    if toma is not None:
        c.nudo(x, toma)


def sintonizado_cascode():
    c = Placa((-1.8, 9.4), (-.8, 7.0), escala=.62)
    c.riel(1.4, 6.6, 6.2, "12 V"), c.cable((-.6, 1.6), (-.6, 1.4)), c.vg(-.6, 1.4, "$V_i$"), c.cable((-.6, 1.6), (.9, 1.6)), c.q(1.6 + .6, 1.6, "npn", "$Q_1$"), c.cable((.9, 1.6), (1.5, 1.6)), c.gnd(2.2, .9), c.cable((2.2, 2.3), (2.2, 2.6)), c.q(2.2, 3.3, "npn", "$Q_2$"), c.cable((1.5, 3.3), (.9, 3.3)), c.borne(.83, 3.3), c.texto(.5, 3.3, "$V_B$")
    c.cable((2.2, 4.0), (2.2, 4.3), (5.4, 4.3)), c.nudo(3.6, 4.3), c.cable((3.6, 4.3), (3.6, 4.85)), c.capacitor(3.6, 5.25, "$C$"), c.cable((3.6, 5.65), (3.6, 6.2)), c.nudo(3.6, 6.2), c.cable((5.4, 4.3), (5.4, 4.5)), _bobina(c, 5.4, 5.9, 4.5, 5.55), c.cable((5.4, 5.9), (5.4, 6.2)), c.nudo(5.4, 6.2),  c.texto(5.75, 4.85, "$L$ 1 µH", ha="left", fontsize=9.5)
    c.cable((5.4, 5.55), (6.6, 5.55)), c.cap_h(6.6, 7.4, 5.55, "$\\infty$"), c.cable((7.4, 5.55), (8.4, 5.55)), c.borne(8.47, 5.55), c.texto(8.5, 5.9, "$V_o$", color=AZUL), c.nudo(7.8, 5.55), c.rv(7.8, 5.55, 4.0, "$R_L$ 50"), c.gnd(7.8, 4.0)
    return _fin()


# ---------------------------------------------------------------- simulacros
def sim1():
    c = Placa((-1.6, 12.2), (-.6, 10.6), escala=.58)
    c.riel(.6, 9.8, 9.8, "20 V"), c.riel(.6, 9.8, 0, "−20 V")
    c.q(1.0, 5.2, "npn", "$Q_1$"), c.q(3.0, 5.2, "npn", "$Q_2$", True), c.cable((1.0, 4.5), (3.0, 4.5)), c.nudo(2.0, 4.5), c.fi(2.0, 4.5, 0, "2 mA"), c.nudo(2.0, 0), c.cable((1.0, 5.9), (1.0, 9.8)), c.nudo(1.0, 9.8), c.borne(.23, 5.2), c.texto(-.1, 5.2, "$V_o$", color=AZUL), c.borne(3.77, 5.2), c.texto(3.85, 4.85, "$V_i$")
    c.cable((3.0, 5.9), (3.0, 8.3)), c.rv(3.0, 9.8, 8.3, "$R_1$ 700", lado="izq"), c.nudo(3.0, 9.8), c.nudo(3.0, 8.3), c.cable((3.0, 8.3), (4.5, 8.3)), c.q(5.2, 8.3, "pnp", "$Q_3$"), c.cable((5.2, 9.0), (5.2, 9.8)), c.nudo(5.2, 9.8), c.cable((5.2, 7.6), (5.2, 6.8)), c.nudo(5.2, 6.8)
    c.cable((5.2, 6.8), (5.2, 5.6)), c.q(5.2, 4.9, "npn", "$Q_8$"), c.cable((5.2, 4.2), (5.2, 3.0)), c.nudo(5.2, 3.0), c.nudo(5.2, 6.5), c.nudo(5.2, 3.3), c.cable((5.2, 6.5), (4.4, 6.5)), c.cable((5.2, 3.3), (4.4, 3.3)), c.rv(4.4, 6.5, 4.9, "$R_a$", NARANJA, "izq"), c.rv(4.4, 4.9, 3.3, "$R_b$ 700", lado="izq"), c.nudo(4.4, 4.9), c.cable((4.4, 4.9), (4.5, 4.9)), c.fi(5.2, 3.0, 0, "$I$ 1,5 mA", "izq"), c.nudo(5.2, 0)
    c.cable((5.2, 6.8), (6.6, 6.8)), c.q(7.3, 6.8, "npn", "$Q_4$"), c.cable((7.3, 7.5), (7.3, 9.8)), c.nudo(7.3, 9.8), c.cable((7.3, 6.1), (8.4, 6.1)), c.q(9.1, 6.1, "npn", "$Q_6$"), c.cable((9.1, 6.8), (9.1, 9.8)), c.nudo(9.1, 9.8), c.rv(9.1, 5.4, 4.5, "0,5", lado="izq"), c.rv(9.1, 4.5, 3.6, "0,5", lado="izq"), c.nudo(9.1, 4.5), _carga(c, 9.1, 10.6, 4.5, "$R_L$ 8")
    c.nudo(9.1, 3.5), c.cable((9.1, 3.6), (9.1, 2.0)), c.cable((9.1, 3.5), (7.3, 3.5)), c.cable((5.2, 3.0), (6.6, 3.0)), c.q(7.3, 2.8, "pnp", "$Q_5$"), c.cable((6.6, 3.0), (6.6, 2.8)), c.cable((7.3, 2.1), (7.3, 1.3), (8.4, 1.3)), c.q(9.1, 1.3, "npn", "$Q_7$"), c.cable((9.1, .6), (9.1, 0)), c.nudo(9.1, 0)
    return _fin()


def sim2():
    c = Placa((-2.4, 8.4), (-2.6, 5.4), escala=.62)
    a, b, o = c.ao(.6, 1.4, "+", "$U_1$")
    c.cable((-1.0, 1.8), a), c.vg(-1.0, 1.8, "$V_i$"), c.cable(b, (.2, 1.0), (.2, -1.0)), c.nudo(.2, -1.0), c.rh(-1.6, .2, -1.0, "$R_1$ 1k"), c.cable((-1.6, -1.0), (-1.6, -1.3)), c.gnd(-1.6, -1.3), c.rh(.2, 5.6, -1.0, "$R_2$ 9k", abajo=True), c.cable((5.6, -1.0), (5.6, 1.4)), c.nudo(5.6, 1.4)
    c.cable(o, (3.0, 1.4)), c.nudo(3.0, 1.4), c.rh(3.0, 4.5, 1.4, "$R_b$ 100", NARANJA), c.cable((4.5, 1.4), (5.6, 1.4)), c.nudo(4.7, 1.4), c.cable((3.0, 1.4), (3.0, 3.3), (4.0, 3.3)), c.cable((3.0, 1.4), (3.0, -.2), (4.0, -.2)), c.q(4.7, 3.3, "npn", "$Q_1$"), c.q(4.7, -.2, "pnp", "$Q_2$"), c.cable((4.7, 2.6), (4.7, .5)), c.cable((4.7, 4.0), (4.7, 4.5)), c.alim(4.7, 4.5, "15 V")
    c.cable((4.7, -.9), (4.7, -.84)), c.cable((4.7, -1.16), (4.7, -1.8)), c.ax.plot(4.7 + .16 * np.sin(np.linspace(0, np.pi, 20)), -1.0 + .16 * np.cos(np.linspace(0, np.pi, 20)), color=TINTA, lw=1.6), c.cable((4.44, -1.8), (4.96, -1.8), lw=2.2), c.texto(4.7, -2.1, "−15 V", fontsize=9.5), _carga(c, 5.6, 6.8, 1.4, "$R_L$ 10")
    return _fin()


def sim3():
    c = Placa((-1.4, 11.4), (-.6, 10.4), escala=.58)
    c.riel(.2, 9.4, 9.6, "15 V"), c.riel(.2, 9.4, 0, "−15 V")
    for x, e, n in ((.6, True, "$Q_6$"), (2.2, False, "$Q_5$"), (4.2, True, "$Q_3$"), (6.2, False, "$Q_4$ ×5")):
        c.q(x, 8.2, "pnp", n, e), c.cable((x, 8.9), (x, 9.6)), c.nudo(x, 9.6)
    c.cable((1.3, 8.2), (1.5, 8.2)), c.nudo(1.4, 8.2), c.cable((1.4, 8.2), (1.4, 7.1), (2.2, 7.1)), c.nudo(2.2, 7.1), c.cable((4.9, 8.2), (5.5, 8.2)), c.nudo(5.2, 8.2), c.cable((5.2, 8.2), (5.2, 7.1), (4.2, 7.1)), c.nudo(4.2, 7.1)
    c.cable((2.2, 7.5), (2.2, 5.9)), c.cable((4.2, 7.5), (4.2, 5.9)), c.q(2.2, 5.2, "npn", "$Q_2$"), c.q(4.2, 5.2, "npn", "$Q_1$", True), c.cable((2.2, 4.5), (4.2, 4.5)), c.nudo(3.2, 4.5), c.fi(3.2, 4.5, 3.0, "2 mA"), c.cable((2.94, 3.0), (3.46, 3.0), lw=2.2), c.texto(3.2, 2.72, "−15 V", fontsize=9), c.borne(1.43, 5.2), c.texto(1.2, 5.55, "$V_o$", color=AZUL), c.borne(4.97, 5.2), c.texto(5.1, 5.55, "$V_i$")
    c.cable((.6, 7.5), (.6, 1.9)), c.q(.6, 1.2, "npn", "$Q_7$", True), c.cable((.6, .5), (.6, 0)), c.nudo(.6, 0), c.cable((1.3, 1.2), (5.5, 1.2)), c.nudo(1.6, 1.2), c.cable((1.6, 1.2), (1.6, 2.2), (.6, 2.2)), c.nudo(.6, 2.2), c.q(6.2, 1.2, "npn", "$Q_8$ ×5"), c.cable((6.2, .5), (6.2, 0)), c.nudo(6.2, 0)
    c.cable((6.2, 7.5), (6.2, 6.2)), c.nudo(6.2, 6.2), c.diodo(6.2, 6.2, 4.8, "$D_1$", "izq"), c.diodo(6.2, 4.8, 3.0, "$D_2$", "izq"), c.nudo(6.2, 3.0), c.cable((6.2, 3.0), (6.2, 1.9)), c.cable((6.2, 6.2), (7.7, 6.2)), c.cable((6.2, 3.0), (7.7, 3.0)), c.q(8.4, 6.2, "npn", "$Q_9$"), c.q(8.4, 3.0, "pnp", "$Q_{10}$"), c.cable((8.4, 6.9), (8.4, 9.6)), c.nudo(8.4, 9.6), c.cable((8.4, 2.3), (8.4, 0)), c.nudo(8.4, 0)
    c.rv(8.4, 5.5, 4.6, "0,5", lado="izq"), c.rv(8.4, 4.6, 3.7, "0,5", lado="izq"), c.nudo(8.4, 4.6), _carga(c, 8.4, 9.9, 4.6, "$R_L$ 20")
    return _fin()


def _integrado(c, x, y):
    c.ax.add_patch(plt.Polygon([(x - .9, y - .45), (x + .9, y - .45), (x + .9, y + .45), (x - .9, y + .45)], closed=True, fc="#e2eefc", ec=TINTA, lw=1.6, zorder=3))
    c.texto(x, y + .12, "317", weight="bold"), c.texto(x - .85, y - .2, " IN", ha="left", fontsize=8), c.texto(x + .85, y - .2, "OUT ", ha="right", fontsize=8), c.texto(x, y - .3, "ADJ", fontsize=8)


def ajustable():
    fig, ejes = plt.subplots(1, 2, figsize=(9.6, 3.3), layout="constrained")
    c = Placa((-1.0, 6.4), (-.9, 3.9), ax=ejes[0])
    c.borne(-.37, 3), c.texto(-.4, 3.35, "15 V"), c.cable((-.3, 3), (.9, 3)), _integrado(c, 1.8, 3), c.cable((2.7, 3), (5.6, 3)), c.borne(5.67, 3), c.texto(5.7, 3.35, "$V_o$", color=AZUL), c.nudo(3.5, 3), c.rv(3.5, 3, 1.5, "$R_1$ 240"), c.nudo(3.5, 1.4), c.cable((3.5, 1.5), (3.5, 1.4)), c.cable((1.8, 2.55), (1.8, 1.4), (3.5, 1.4)), c.rv(3.5, 1.4, -.1, "$R_2$", NARANJA), c.gnd(3.5, -.1), c.nudo(4.9, 3), c.rv(4.9, 3, 1.5, "$R_L$"), c.gnd(4.9, 1.5)
    c = Placa((-1.0, 6.4), (-.9, 3.9), ax=ejes[1])
    c.borne(-.37, 3), c.texto(-.4, 3.35, "15 V"), c.cable((-.3, 3), (.9, 3)), _integrado(c, 1.8, 3), c.rh(2.7, 4.3, 3, "$R$", NARANJA), c.nudo(4.3, 3), c.cable((1.8, 2.55), (1.8, 2.0), (4.3, 2.0), (4.3, 3)), c.cable((4.3, 3), (5.4, 3), (5.4, 2.6)), c.rv(5.4, 2.6, 1.2, "batería", lado="izq"), c.gnd(5.4, 1.2)
    return _fin()


def tanque_toma():
    c = Placa((-1.6, 7.4), (-.9, 3.9), escala=.64)
    c.ig(0, 2.4, "$I_i$", masa=False), c.gnd(0, 1.2), c.cable((0, 2.4), (0, 3.0), (4.4, 3.0)), c.nudo(1.2, 3.0), c.rv(1.2, 3.0, 1.2, "100k"), c.gnd(1.2, 1.2), c.nudo(2.7, 3.0), c.cable((2.7, 3.0), (2.7, 2.5)), c.capacitor(2.7, 2.1, "$C$"), c.cable((2.7, 1.7), (2.7, 1.2)), c.gnd(2.7, 1.2)
    c.cable((4.4, 3.0), (4.4, 2.8)), _bobina(c, 4.4, 2.8, 1.2, 1.6), c.gnd(4.4, 1.2), c.texto(4.1, 2.2, "$L$", ha="right"), c.cable((4.4, 1.6), (6.4, 1.6)), c.borne(6.47, 1.6), c.texto(6.5, 1.95, "$V_o$", color=AZUL), c.nudo(5.8, 1.6), c.rv(5.8, 1.6, .2, "$R_L$ 1k"), c.gnd(5.8, .2)
    return _fin()


def ldo_esr():
    c = Placa((-1.6, 10.6), (-1.0, 5.0), escala=.6)
    c.texto(-.5, 4.35, "$V_g$"), c.borne(-.37, 4), c.cable((-.3, 4), (3.3, 4)), c.paso_mos(4.0, 4, "p", "$M_1$"), c.cable((4.7, 4), (9.8, 4)), c.borne(9.87, 4), c.texto(9.9, 4.35, "$V_o$", color=AZUL)
    a, b, o = c.ao(1.6, 2.2, "−", "$U_1$")
    c.cable(o, (4.0, 2.2), (4.0, 3.2)), c.cable((.6, 2.6), a), c.vg(.6, 2.6, "1,25 V"), c.nudo(3.5, 2.2), c.capacitor(3.5, 1.6, ""), c.cable((3.5, 2.2), (3.5, 2.0)), c.gnd(3.5, 1.2), c.texto(3.1, 1.2, "1 nF", ha="right", fontsize=9)
    c.nudo(5.4, 4), c.rv(5.4, 4, 2.4, "30k"), c.nudo(5.4, .6), c.cable((5.4, 2.4), (5.4, .6)), c.rv(5.4, .6, -.6, "10k"), c.gnd(5.4, -.6), c.cable((5.4, .6), (1.2, .6), (1.2, 1.8), b)
    c.nudo(7.2, 4), c.cable((7.2, 4), (7.2, 3.85)), c.capacitor(7.2, 3.45, "$C_o$"), c.texto(7.55, 3.05, "10 µF", ha="left", fontsize=9), c.rv(7.2, 3.05, 1.8, "$R_{ESR}$", NARANJA), c.gnd(7.2, 1.8), c.nudo(9.2, 4), c.rv(9.2, 4, 2.6, "$R_L$"), c.gnd(9.2, 2.6)
    return _fin()


def par_desapareado():
    c = Placa((-1.6, 6.6), (-.6, 7.0), escala=.62)
    c.riel(.8, 4.6, 6.2, "$V_{DD}$")
    for x, e, n, r in ((1.4, False, "$M_1$", "5,05k"), (4.0, True, "$M_2$", "4,95k")):
        c.rv(x, 6.2, 4.4, r, NARANJA, "izq" if not e else "der"), c.nudo(x, 6.2), c.cable((x, 4.4), (x, 3.2)), c.m(x, 2.6, "n", n, e), c.cable((x, 2.0), (x, 1.6))
    c.nudo(1.4, 4.0), c.cable((1.4, 4.0), (2.0, 4.0)), c.borne(2.07, 4.0), c.nudo(4.0, 4.0), c.cable((4.0, 4.0), (3.4, 4.0)), c.borne(3.33, 4.0), c.texto(2.7, 4.0, "$v_{od}$", color=AZUL), c.borne(.53, 2.6), c.texto(.1, 2.6, "$v_1$"), c.borne(4.87, 2.6), c.texto(5.3, 2.6, "$v_2$")
    c.cable((1.4, 1.6), (4.0, 1.6)), c.nudo(2.2, 1.6), c.fi(2.2, 1.6, .2, "0,4 mA", "izq"), c.gnd(2.2, .2), c.nudo(3.4, 1.6), c.rv(3.4, 1.6, .2, "50k"), c.gnd(3.4, .2)
    return _fin()
