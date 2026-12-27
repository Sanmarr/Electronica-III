"""Unidad 10: circuitos sintonizados."""
import matplotlib.pyplot as plt
import numpy as np

import sintonizados as SI
from diagramas_u3 import _coma, _db, _ejes_f, _ejes_t, _lado, _listo
from diagramas_u8 import _ent
from estilo import AZUL, AZUL_SUAVE, GRIS, NARANJA, TINTA
from placa import Placa, _fin
from matplotlib.patches import Polygon


def _bob(c, x, y1, y2, nombre="", lado="der", color=TINTA, vueltas=6):
    """Bobina vertical de y1 (arriba) a y2 (abajo), con vueltas hacia el lado contrario del nombre."""
    s = -1 if lado == "der" else 1
    a, b = y1 - .2, y2 + .2
    t = np.linspace(0, 1, 60 * vueltas)
    c.cable((x, y1), (x, a), color=color), c.cable((x, b), (x, y2), color=color)
    c.ax.plot(x + s * .2 * np.abs(np.sin(vueltas * np.pi * t)), a + (b - a) * t, color=color, lw=1.6, zorder=3)
    c.texto(x - s * .25, (y1 + y2) / 2, nombre, ha="left" if lado == "der" else "right", fontsize=9.5, color=color)


def _cm(c, x, y1, y2, nombre="", color=TINTA):
    ym = (y1 + y2) / 2
    c.cable((x, y1), (x, ym + .6), color=color), c.capacitor(x, ym, nombre, color=color), c.cable((x, ym - .6), (x, y2), color=color)


def _gen(c, x, y1, y2, nombre="$V_i$"):
    c.cable((x, y1), (x, (y1 + y2) / 2 + .6)), c.vg(x, (y1 + y2) / 2 + .6, nombre, masa=False), c.cable((x, (y1 + y2) / 2 - .6), (x, y2)), c.gnd(x, y2)


# ---------------------------------------------------------------- el tanque
def tanque():
    c = Placa((-1.2, 9.2), (-.6, 4.0), escala=.62)
    _gen(c, 0, 3, .4), c.cable((0, 3), (.6, 3)), c.rh(.6, 2.4, 3, "$R$"), c.cable((2.4, 3), (5.6, 3))
    c.nudo(3.2, 3), _bob(c, 3.2, 3, .4, "$L$"), c.gnd(3.2, .4), c.nudo(4.6, 3), _cm(c, 4.6, 3, .4, "$C$"), c.gnd(4.6, .4)
    c.ax.add_patch(Polygon([(5.6, 3.55), (6.6, 3), (5.6, 2.45)], closed=True, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(5.92, 3, "$K$"), c.salida(6.6, 7.6, 3)
    return _fin()


def resonancia():
    fig, (a, b) = _lado(3.2)
    f = np.linspace(.8, 1.2, 800)
    for Q, col in ((10, GRIS), (30, NARANJA), (100, AZUL)):
        a.plot(f, np.abs(SI.rlc(f, 1, Q)), color=col, label=f"Q = {Q}")
    a.axhline(.7071, color=TINTA, ls=":", lw=1), a.text(.803, .725, "−3 dB", fontsize=8.5, color=TINTA)
    a.set(xlabel="$f/f_0$", ylabel="$|V_o/V_i|/K$", ylim=(0, 1.08)), _ejes_t(a), a.legend(fontsize=8.5, loc="upper right")
    f = np.logspace(-2, 2, 800)
    for Q, col in ((10, GRIS), (30, NARANJA), (100, AZUL)):
        b.plot(f, _db(SI.rlc(f, 1, Q)), color=col)
    _ejes_f(b), b.set(xlabel="$f/f_0$", ylabel="[dB]", ylim=(-85, 5)), b.text(8, -14, "−20 dB/dec", color=GRIS, fontsize=9)
    b.set_xticks([.01, .1, 1, 10, 100]), b.set_xticklabels(["0,01", "0,1", "1", "10", "100"])
    return _listo(fig)


def perdidas():
    c = Placa((-1.0, 9.4), (-.8, 4.2), escala=.62)
    c.texto(.6, 3.9, "lo que es", weight="bold"), c.borne(.6, 3.4), c.cable((.6, 3.33), (.6, 3.2)), c.rv(.6, 3.2, 2.0, "$R_S$", color=NARANJA), _bob(c, .6, 2.0, .2, "$L$"), c.gnd(.6, .2)
    c.flecha((2.4, 1.9), (4.0, 1.9)), c.texto(3.2, 2.25, "cerca de $\\omega_0$", fontsize=9, color=GRIS)
    c.texto(6.2, 3.9, "lo que conviene dibujar", weight="bold"), c.borne(6.2, 3.4), c.cable((6.2, 3.33), (6.2, 2.8)), c.nudo(6.2, 2.8), c.cable((5.4, 2.8), (7.0, 2.8)), _bob(c, 5.4, 2.8, .2, "$L$", "izq"), c.gnd(5.4, .2), c.rv(7.0, 2.8, .2, "$R_P = Q_L\\,\\omega_0L$", color=NARANJA), c.gnd(7.0, .2)
    return _fin()


def con_perdidas():
    f = np.linspace(1.45e6, 1.75e6, 700)
    fig, ax = plt.subplots(figsize=(7, 3.1), layout="constrained")
    for rs, col, n in ((0, GRIS, "bobina ideal"), (10, AZUL, "con $R_S$ = 10 Ω")):
        ax.plot(f / 1e6, np.abs(SI.tanque(RS=rs).resolver(f, "o")), color=col, label=n)
    ax.set(xlabel="f [MHz]", ylabel="$|V_o/V_i|$", ylim=(0, 1.08)), _ejes_t(ax), ax.legend(fontsize=9)
    return _listo(fig)


def cascada():
    f = np.linspace(.97, 1.03, 900)
    fig, (a, b) = _lado(3.1)
    for n, col in ((1, GRIS), (2, NARANJA), (3, AZUL)):
        a.plot(f, np.abs(SI.rlc(f, 1, 50, n)), color=col, label=f"{n} etapa{'s' * (n > 1)}")
    a.axhline(.7071, color=TINTA, ls=":", lw=1), a.set(xlabel="$f/f_0$", ylabel="módulo", ylim=(0, 1.08)), _ejes_t(a), a.legend(fontsize=8.5)
    f = np.logspace(-1, 1, 900)
    for n, col in ((1, GRIS), (2, NARANJA), (3, AZUL)):
        b.plot(f, _db(SI.rlc(f, 1, 50, n)), color=col)
    _ejes_f(b), b.set(xlabel="$f/f_0$", ylabel="[dB]", ylim=(-165, 8)), b.yaxis.set_major_locator(plt.MultipleLocator(40)), b.set_xticks([.1, 1, 10]), b.set_xticklabels(["0,1", "1", "10"])
    return _listo(fig)


# ---------------------------------------------------------------- derivación
def derivacion():
    c = Placa((-1.0, 13.6), (-.8, 5.0), escala=.6)
    _bob(c, 2.0, 4.2, 2.0, "", "der", vueltas=5), _bob(c, 2.0, 2.0, .4, "", "der", vueltas=3), c.gnd(2.0, .4), c.nudo(2.0, 2.0)
    c.cable((.4, 2.0), (2.0, 2.0)), _ent(c, .33, 2.0, "$V_1$"), c.cable((2.0, 4.2), (4.4, 4.2)), c.nudo(4.4, 4.2), c.cable((4.4, 4.2), (5.0, 4.2)), _ent(c, 5.07, 4.2, "$V_2$", "der"), c.rv(4.4, 4.2, .4, "$Z_2$"), c.gnd(4.4, .4)
    c.flecha((.7, 2.25), (1.4, 2.25), color=NARANJA), c.texto(1.05, 2.55, "$I_1$", color=NARANJA), c.flecha((2.7, 4.45), (3.4, 4.45), color=NARANJA), c.texto(3.05, 4.75, "$I_2$", color=NARANJA)
    c.flecha((2.5, .5), (2.5, 1.9), color=AZUL), c.flecha((2.5, 1.9), (2.5, .5), color=AZUL), c.texto(2.65, 1.2, "$n_1$", color=AZUL, ha="left"), c.flecha((3.3, .5), (3.3, 4.1), color=AZUL), c.flecha((3.3, 4.1), (3.3, .5), color=AZUL), c.texto(3.45, 2.6, "$n_2$", color=AZUL, ha="left")
    c.texto(6.9, 2.4, "=", fontsize=18)
    _ent(c, 8.6, 3.4, "$V_1$"), c.cable((8.67, 3.4), (11.4, 3.4)), c.nudo(9.8, 3.4), _bob(c, 9.8, 3.4, .4, "$L/n^2$"), c.gnd(9.8, .4), c.rv(11.4, 3.4, .4, "$Z_2/n^2$"), c.gnd(11.4, .4)
    return _fin()


def clase(modelo=False):
    if modelo:
        c = Placa((-1.4, 12.6), (-1.4, 4.4), escala=.58)
        _gen(c, 0, 3, .4), c.rh(0, 1.9, 3, "120k"), c.cable((1.9, 3), (9.6, 3)), c.nudo(2.3, 3), _cm(c, 2.3, 3, .4, "$C_e$"), c.nudo(4.0, 3), _bob(c, 4.0, 3, .4, "$L$"), c.nudo(5.6, 3), c.rv(5.6, 3, .4, "$n^2r_\\pi$\n120k", color=NARANJA), _cm(c, 7.7, 3, .4, "$\\dfrac{C_\\pi + C_\\mu(1+g_mR_L)}{n^2}$", color=NARANJA), c.nudo(7.7, 3)
        for x in (2.3, 4.0, 5.6, 7.7):
            c.gnd(x, .4)
        c.borne(9.67, 3), c.texto(9.85, 3, "$V_a$;  la base ve $V_a/n$", ha="left", fontsize=9.5), c.texto(4.5, -.7, "todo llevado a la punta del inductor", color=GRIS, fontsize=9)
        return _fin()
    c = Placa((-1.4, 9.8), (-.6, 6.4), escala=.6)
    _gen(c, 0, 3, .4), c.rh(0, 1.9, 3, "$R_g$ = 120k"), c.cable((1.9, 3), (3.8, 3)), c.nudo(2.4, 3), _cm(c, 2.4, 3, .4, "$C_e$"), c.gnd(2.4, .4)
    _bob(c, 3.8, 3, 2.0, "", vueltas=3), _bob(c, 3.8, 2.0, .4, "", vueltas=4), c.gnd(3.8, .4), c.nudo(3.8, 2.0), c.cap_h(3.8, 5.2, 2.0, "$C_{RF}$"), c.cable((5.2, 2.0), (7.0, 2.0)), c.nudo(5.8, 2.0), c.texto(3.45, 2.65, "$L$", ha="right")
    _bob(c, 5.8, 3.8, 2.0, "$L_{RF}$", "der"), c.rv(5.8, 5.4, 3.8, "$R_b$", lado="izq"), c.alim(5.8, 5.4, "10 V"), c.q(7.7, 2.0, "npn", "$Q_1$"), c.gnd(7.7, 1.3), c.rv(7.7, 5.4, 3.4, "$R_L$ = 2,5k"), c.alim(7.7, 5.4, "10 V"), c.cable((7.7, 3.4), (7.7, 2.7)), c.nudo(7.7, 3.1), c.salida(7.7, 8.7, 3.1)
    return _fin()


def clase_respuesta():
    f = np.linspace(1.3e6, 1.48e6, 700)
    r = SI.clase()
    s = SI.clase()
    s.y = [(a, b, g, 0 if q == 1e-12 else q) for a, b, g, q in s.y]
    s.C("b", "0", 101e-12)
    fig, ax = plt.subplots(figsize=(7, 3.1), layout="constrained")
    ax.plot(f / 1e6, np.abs(s.resolver(f, "c")), color=GRIS, ls="--", label="Miller como capacitor: la cuenta"), ax.plot(f / 1e6, np.abs(r.resolver(f, "c")), color=AZUL, label="circuito completo")
    ax.set(xlabel="f [MHz]", ylabel="$|V_o/V_i|$", ylim=(0, 18)), _ejes_t(ax), ax.legend(fontsize=9, loc="upper right")
    return _listo(fig)


def desintonia():
    f = np.linspace(.5e6, 1.15e6, 900)
    fig, ax = plt.subplots(figsize=(7.2, 3.1), layout="constrained")
    for a, col in ((0, AZUL), (50, "#f8b796"), (100, NARANJA), (200, "#b34a16")):
        ax.plot(f / 1e6, 1e3 * np.abs(SI.emisor_comun(a).resolver(f, "b")), color=col, label="sin Miller" if not a else f"$g_mR$ = {a}")
    ax.set(xlabel="f [MHz]", ylabel="en la base [mV por V]"), _ejes_t(ax), ax.legend(fontsize=9, loc="upper left", ncols=2), ax.set_ylim(0, 330)
    return _listo(fig)


def salida_con_toma():
    c = Placa((-1.2, 10.4), (-.7, 6.0), escala=.6)
    c.riel(.6, 5.0, 5.2, "$V_{CC}$"), c.q(1.4, 1.4, "npn", "$Q_1$"), c.gnd(1.4, .7), _ent(c, .63, 1.4, "$V_i$"), c.cable((1.4, 2.1), (1.4, 2.4), (4.2, 2.4)), c.cable((1.4, 2.4), (1.4, 2.4))
    c.nudo(2.8, 2.4), _cm(c, 2.8, 5.2, 2.4, "$C$"), c.nudo(2.8, 5.2), _bob(c, 4.2, 5.2, 3.8, "", vueltas=3), _bob(c, 4.2, 3.8, 2.4, "", vueltas=4), c.nudo(4.2, 5.2), c.nudo(4.2, 3.8), c.texto(3.85, 3.2, "$L$", ha="right")
    c.cap_h(4.2, 6.4, 3.8, "acople"), c.nudo(6.4, 3.8), c.rv(6.4, 3.8, 1.6, "600 Ω"), c.gnd(6.4, 1.6), c.salida(6.4, 7.4, 3.8)
    return _fin()


def salida_respuesta():
    f = np.linspace(1.5e6, 2.6e6, 900)
    fig, ax = plt.subplots(figsize=(7, 3.0), layout="constrained")
    for n, col, t in ((8.02, AZUL, "con derivación, n = 8"), (1, NARANJA, "carga directo en el colector")):
        ax.plot(f / 1e6, np.abs(SI.salida_con_toma(n).resolver(f, "b")), color=col, label=t)
    ax.set(xlabel="f [MHz]", ylabel="$|V_o/V_i|$", ylim=(0, 54)), _ejes_t(ax), ax.legend(fontsize=9)
    return _listo(fig)


def _entrada_pareja(c, rg, c1, x0=0, tap_y=2.0):
    """Generador, tanque con derivación y par acoplado por emisor. Devuelve x del colector de Q2."""
    _gen(c, x0, 3.4, .4), c.rh(x0, x0 + 1.9, 3.4, rg), c.cable((x0 + 1.9, 3.4), (x0 + 3.8, 3.4)), c.nudo(x0 + 2.4, 3.4), _cm(c, x0 + 2.4, 3.4, .4, c1), c.gnd(x0 + 2.4, .4)


def final_2024():
    c = Placa((-1.4, 11.8), (-1.0, 6.6), escala=.6)
    _entrada_pareja(c, "$R_g$ = 77,8k", "2 pF")
    _bob(c, 3.8, 3.4, 2.2, "", vueltas=3), _bob(c, 3.8, 2.2, .4, "", vueltas=4), c.gnd(3.8, .4), c.nudo(3.8, 2.2), c.texto(4.05, 1.3, "227 µH", ha="left", fontsize=9)
    c.cable((2.4, 3.4), (3.8, 3.4), color=NARANJA), c.nudo(2.4, 3.4), c.cable((3.8, 2.2), (5.3, 2.2), color=NARANJA), c.texto(4.6, 2.5, "a)", color=NARANJA)
    c.q(6.0, 2.2, "npn", "$Q_1$"), c.q(8.0, 2.2, "npn", "$Q_2$", True), c.cable((6.0, 1.5), (8.0, 1.5)), c.nudo(7.0, 1.5), c.fi(7.0, 1.5, .1, "550 µA"), c.texto(7.0, -.2, "−2 V", fontsize=9), c.cable((8.7, 2.2), (9.0, 2.2), (9.0, 1.7)), c.gnd(9.0, 1.7)
    c.cable((6.0, 2.9), (6.0, 5.6)), c.alim(6.0, 5.6, "35 V"), c.rv(8.0, 5.6, 4.0, "100k", lado="izq"), c.alim(8.0, 5.6, "35 V"), c.cable((8.0, 4.0), (8.0, 2.9)), c.nudo(8.0, 3.7), c.cap_h(8.0, 9.6, 3.7, "10 µF"), c.nudo(9.8, 3.7), c.cable((9.6, 3.7), (9.8, 3.7)), c.rv(9.8, 3.7, 2.0, "$R_L$ = 10k"), c.gnd(9.8, 2.0), c.salida(9.8, 10.6, 3.7)
    return _fin()


def potencia_carga():
    f0 = 5.75003e6
    R = np.logspace(3.5, 5.7, 60)
    p = np.array([abs(SI.final_2024(r).resolver(f0, "c")[0]) ** 2 / r for r in R])
    q = np.array([abs(SI.final_2024(r, cmu2=0).resolver(f0, "c")[0]) ** 2 / r for r in R])
    fig, ax = plt.subplots(figsize=(7, 3.1), layout="constrained")
    ax.plot(R / 1e3, 1e3 * q, color=GRIS, ls="--", label="sin $C_\\mu$"), ax.plot(R / 1e3, 1e3 * p, color=AZUL, label="con $C_\\mu$ = 1 pF")
    ax.set_xscale("log"), ax.set_xticks([10, 26.7, 100]), ax.set_xticklabels(["10k", "26,7k", "100k"]), ax.minorticks_off(), ax.axvline(26.7, color=AZUL, ls=":", lw=1), ax.axvline(100, color=GRIS, ls=":", lw=1)
    ax.set(xlabel="$R_L$", ylabel="potencia en la carga\n[mW por V² de $V_i$]"), ax.legend(fontsize=9, loc="upper left")
    ax.yaxis.set_major_formatter(_coma)
    return _listo(fig)


def diseno():
    c = Placa((-1.4, 13.6), (-1.0, 6.8), escala=.58)
    _entrada_pareja(c, "$R_g$ = 200k", "$C_1$"), c.nudo(2.4, 3.4)
    _bob(c, 3.8, 3.4, 2.2, "", vueltas=3), _bob(c, 3.8, 2.2, .4, "", vueltas=4), c.gnd(3.8, .4), c.nudo(3.8, 2.2), c.texto(3.45, 1.4, "$L_1$", ha="right"), c.cap_h(3.8, 5.3, 2.2, "1 µF")
    c.q(6.0, 2.2, "npn", "$Q_1$"), c.q(8.0, 2.2, "npn", "$Q_2$", True), c.cable((6.0, 1.5), (8.0, 1.5)), c.nudo(7.0, 1.5), c.fi(7.0, 1.5, .1, "$I_T$"), c.texto(7.0, -.2, "$-V_{CC}$", fontsize=9), c.cable((8.7, 2.2), (9.0, 2.2), (9.0, 1.7)), c.gnd(9.0, 1.7)
    c.cable((6.0, 2.9), (6.0, 5.8)), c.alim(6.0, 5.8, "20 V"), c.rv(8.0, 5.8, 4.4, "$R_C$", lado="izq"), c.alim(8.0, 5.8, "20 V"), c.cable((8.0, 4.4), (8.0, 2.9)), c.nudo(8.0, 4.0), c.cap_h(8.0, 9.5, 4.0, "1 µF"), c.cable((9.5, 4.0), (12.4, 4.0)), c.nudo(9.8, 4.0), _cm(c, 9.8, 4.0, 1.6, "$C_2$"), c.nudo(11.1, 4.0), _bob(c, 11.1, 4.0, 1.6, "$L_2$"), c.nudo(12.4, 4.0), c.rv(12.4, 4.0, 1.6, "$R_L$\n60k"), c.texto(12.4, 4.35, "$V_o$")
    for x in (9.8, 11.1, 12.4):
        c.gnd(x, 1.6)
    return _fin()


def diseno_respuesta():
    r = SI.diseno()
    fig, (a, b) = _lado(3.1)
    f = np.linspace(.96e6, 1.04e6, 900)
    h = np.abs(r.resolver(f, "c"))
    f0, bw, p = SI.medir(r, "c", .95e6, 1.05e6)
    a.plot(f / 1e6, h, color=AZUL), a.axhline(p / 2**.5, color=GRIS, ls=":", lw=1.2), a.text(.961, p / 2**.5 + .4, "−3 dB", color=GRIS, fontsize=9), a.axvspan(f0 / 1e6 - .00645, f0 / 1e6 + .00645, color=AZUL_SUAVE, alpha=.6, zorder=0), a.text(1.009, 1, "12,9 kHz\npedidos", color=GRIS, fontsize=8.5)
    a.set(xlabel="f [MHz]", ylabel="$|V_o/V_i|$"), _ejes_t(a), a.set_ylim(0, 23)
    f = np.logspace(4.7, 7.7, 900)
    b.plot(f, _db(r.resolver(f, "c") / p), color=AZUL), _ejes_f(b), b.set(xlabel="f [Hz]", ylabel="[dB respecto del máximo]", ylim=(-150, 8)), b.yaxis.set_major_locator(plt.MultipleLocator(40)), b.text(5e6, -72, "−40 dB/dec", color=GRIS, fontsize=9)
    return _listo(fig)
