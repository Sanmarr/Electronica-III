"""Unidad 5: reguladores lineales y LDO."""
import matplotlib.pyplot as plt
import numpy as np

from diagramas import bloque
from diagramas_u3 import ROJO, _coma, _ejes_t, _lado, _listo
from estilo import AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, GRIS_SUAVE, NARANJA, NARANJA_SUAVE, TINTA
from matplotlib.patches import Circle, Rectangle
from placa import Placa, _fin
import reguladores as RG


# ---------------------------------------------------------------- el problema y el zener
def crudo():
    t = np.linspace(0, 60, 1500)
    fase = (t % 10) / 10
    v = np.maximum(15 - 4 * fase, 15 * np.abs(np.cos(np.pi * t / 10)))
    fig, ax = plt.subplots(figsize=(7.4, 3.0), layout="constrained")
    ax.plot(t, v, color=GRIS, label="lo que entrega el rectificador"), ax.plot(t, 5 + 0 * t, color=AZUL, label="lo que quiere la carga")
    ax.fill_between(t, 5, v, color=NARANJA_SUAVE)
    ax.text(30, 8.4, "esta tensión tiene que caer en algún lado:\nel transistor de paso, que se calienta", ha="center", color=NARANJA, fontsize=9.5)
    ax.set(xlabel="tiempo [ms]", ylabel="[V]", ylim=(0, 19)), _ejes_t(ax), ax.legend(ncol=2, loc="upper center", fontsize=9)
    return _listo(fig)


def zener():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 3.5), width_ratios=(1.25, 1), layout="constrained")
    c = Placa((-1.4, 6.6), (-0.7, 3.5), ax=a)
    c.vg(0, 1.6, "$V_g$"), c.cable((0, 1.6), (0, 2.6)), c.rh(0, 2.6, 2.6, "$R_s$"), c.cable((2.6, 2.6), (5.2, 2.6))
    c.nudo(3.0, 2.6), c.zener(3.0, 2.6, 0.4, "$V_Z$", "izq", masa=True), c.ra_masa(5.2, 1.6, "$R_L$"), c.cable((5.2, 1.6), (5.2, 2.6))
    c.corriente(2.05, 2.85, "$I_s$", 0.6), c.corriente(3.3, 2.4, "$I_Z$", 0, -0.7), c.corriente(4.0, 2.85, "$I_o$", 0.6), c.texto(5.6, 2.75, "$V_o$", color=AZUL)
    v = np.linspace(-6.3, 1, 600)
    i = np.where(v < -5, (v + 5) / 0.01, np.where(v > .7, (v - .7) * 200, 0))
    b.plot(v, i, color=AZUL), b.axhline(-5, color=NARANJA, lw=1.2, ls="--"), b.axhline(-50, color=ROJO, lw=1.2, ls="--")
    u = (i < -5) & (i > -50)
    b.plot(v[u], i[u], color=NARANJA, lw=4)
    b.text(-4.5, -11, "$I_{Zmín}$: menos que esto y deja de regular", color=NARANJA, fontsize=9), b.text(-4.5, -57, "$I_{Zmáx}$: más que esto y se quema", color=ROJO, fontsize=9)
    b.text(-5.0, 8, "$-V_Z$", ha="center"), b.set(ylim=(-70, 40), xlim=(-6, 1.2), xlabel="tensión [V]", ylabel="corriente [mA]"), _ejes_t(b)
    plt.close(fig)
    return fig


def seguidor():
    """Zener con seguidor de emisor."""
    c = Placa((-1.6, 8.4), (-0.6, 4.6), escala=0.62)
    c.borne(-0.07, 3.6), c.texto(-0.35, 3.6, "$V_g$", ha="right"), c.cable((0, 3.6), (2.9, 3.6)), c.nudo(1.4, 3.6)
    c.rv(1.4, 3.6, 2.0, "$R_s$", lado="izq"), c.nudo(1.4, 2.0), c.zener(1.4, 2.0, 0.4, "$V_Z$", "izq", masa=True)
    c.paso(3.6, 3.6, "npn", "$Q_1$"), c.cable((3.6, 2.8), (3.6, 2.0), (1.4, 2.0)), c.corriente(2.1, 2.2, r"$\dfrac{I_o}{h_{fe}+1}$", 0.8, sep=.45)
    c.cable((4.3, 3.6), (6.6, 3.6)), c.rv(6.0, 3.6, 0.4, "$R_L$"), c.gnd(6.0, 0.4), c.nudo(6.0, 3.6), c.borne(6.67, 3.6)
    c.texto(7.0, 3.6, "$V_o = V_Z$ − 0,7", ha="left", color=AZUL), c.corriente(4.6, 3.85, "$I_o$", 0.7)
    return _fin()


# ---------------------------------------------------------------- la idea: un seguidor de potencia
def idea():
    c = Placa((-1.2, 13.8), (-1.7, 4.2), escala=0.56)
    c.alim(0.6, 3.6, "$V_g$"), c.fi(0.6, 3.6, 2.2, "", "izq"), c.nudo(0.6, 2.0), c.cable((0.6, 2.2), (0.6, 2.0)), c.zener(0.6, 2.0, 0.4, "$V_{ref}$", "izq", masa=True)
    c.ao(2.6, 1.6, "+")
    c.cable((0.6, 2.0), (2.6, 2.0)), c.cable((2.6, 1.2), (2.2, 1.2), (2.2, -0.2), (4.8, -0.2), (4.8, 1.6)), c.nudo(4.8, 1.6)
    c.cable((4.0, 1.6), (5.8, 1.6)), c.ra_masa(5.8, 1.6, "$R_L$"), c.texto(5.9, 1.95, "$V_o$", color=AZUL)
    c.flecha((6.9, 1.4), (7.9, 1.4), color=GRIS)
    # el mismo, en bloques
    y = 1.6
    c.texto(8.4, y + .35, "$V_{ref}$"), c.flecha((8.1, y), (9.1, y)), c.ax.add_patch(Circle((9.35, y), .25, fc=FONDO, ec=TINTA, lw=1.6, zorder=3)), c.texto(9.15, y - .5, "−")
    c.flecha((9.6, y), (10.1, y)), bloque(c, 11.1, y, 2.0, 1.0, "$A$", "error × paso"), c.cable((12.1, y), (13.4, y)), c.texto(13.2, y + .35, "$V_o$", color=AZUL)
    c.nudo(12.7, y), c.cable((12.7, y), (12.7, -.4), (12.0, -.4)), bloque(c, 11.1, -.4, 1.8, .9, r"$\beta$", "", NARANJA_SUAVE, NARANJA), c.cable((10.2, -.4), (9.35, -.4)), c.flecha((9.35, -.4), (9.35, y - .25))
    c.texto(3.4, -1.3, "un seguidor que aguanta amperes", color=GRIS, fontsize=9.5), c.texto(11.1, -1.3, r"$V_o = V_{ref}/\beta$ si el lazo tiene ganancia", color=GRIS, fontsize=9.5)
    return _fin()


def _base(c, x, dato=None, div=False, darl=False, par=False, rx=False):
    """Regulador serie con NPN de paso. dato: dict con textos de corrientes."""
    y = 5.0
    X = x + (6.2 if darl else 4.8)
    c.cable((x, y), (X - .7, y), lw=1.6), c.borne(x - .07, y), c.texto(x - .3, y + .3, "$V_g$")
    c.nudo(x + .6, y), c.nudo(x + 2.4, y)
    c.fi(x + .6, y, 3.4, "", "izq"), c.cable((x + .6, 3.4), (x + .6, 1.1), (x + 2.4, 1.1)), c.nudo(x + 2.4, 1.1)
    if rx:
        c.rv(x + 2.4, y, 3.4, "$R_x$", NARANJA)
    else:
        c.fi(x + 2.4, y, 3.4, "", "izq")
    c.cable((x + 2.4, 3.4), (x + 2.4, 2.7)), c.nudo(x + 2.4, 3.2)
    c.q(x + 2.4, 2.0, "npn", "$Q_2$", esp=True), c.cable((x + 2.4, 1.3), (x + 2.4, 1.1)), c.zener(x + 2.4, 1.1, -.3, "$V_Z$", masa=True)
    c.paso(X, y, "npn", "$Q_1$", NARANJA if darl else TINTA)
    if darl:
        c.paso(x + 4.3, 4.0, "npn", "$Q_3$", NARANJA), c.cable((x + 3.6, 4.0), (x + 3.6, y)), c.nudo(x + 3.6, y)
        c.cable((x + 5.0, 4.0), (X, 4.0), (X, 4.2)), c.cable((x + 4.3, 3.2), (x + 2.4, 3.2))
    else:
        c.cable((X, 4.2), (X, 3.2), (x + 2.4, 3.2))
    F = X + 1.4
    c.cable((X + .7, y), (F + 1.9, y)), c.nudo(F, y)
    if div:
        c.rv(F, y, 2.0, "$R_a$", NARANJA), c.nudo(F, 2.0), c.rv(F, 2.0, -.3, "$R_b$", NARANJA), c.gnd(F, -.3)
    else:
        c.cable((F, y), (F, 2.0))
    c.cable((F, 2.0), (x + 3.1, 2.0)), c.nudo(F + 1.5, y), c.rv(F + 1.5, y, -.3, "$R_L$"), c.gnd(F + 1.5, -.3), c.borne(F + 1.97, y), c.texto(F + 2.0, y + .33, "$V_o$", color=AZUL)
    return X, F


def clase_basico():
    """El regulador de 10 V a 5 V de la clase, con carga y en vacío."""
    c = Placa((-1.0, 18.6), (-1.6, 6.6), escala=0.5)
    for x, tit, v in ((0, "Con 1 A en la carga", ("30 mA", "30 mA", "20 mA", "10 mA", "40 mA", "1 A")), (9.8, "Sin carga", ("30 mA", "30 mA", "≈ 0", "30 mA", "60 mA", "0"))):
        X, F = _base(c, x)
        col = AZUL if x == 0 else NARANJA
        c.texto(x + 4, 6.2, tit, weight="bold", color=col)
        c.texto(x + .15, 4.2, v[0], fontsize=8.5, color=GRIS, ha="right")
        c.texto(x + 2.85, 4.2, v[1], fontsize=8.5, color=GRIS, ha="left")
        c.corriente(x + 3.1, 3.42, v[2], .8, color=col), c.corriente(x + 2.15, 2.95, v[3], 0, -.75, color=col, sep=-.15)
        c.corriente(x + 2.15, .7, v[4], 0, -.8, color=col, sep=-.15), c.corriente(F + 1.25, 4.4, v[5], 0, -.8, color=col, sep=-.15)
    return _fin()


def mejoras(cual):
    c = Placa((-1.0, 10.2 if cual != "par" else 11.4), (-.9, 6.0), escala=0.52)
    if cual == "divisor":
        _base(c, 0, div=True)
    elif cual == "darlington":
        _base(c, 0, darl=True)
    elif cual == "rx":
        _base(c, 0, rx=True)
    elif cual == "par":
        _par(c, 0)
    return _fin()


def _par(c, x, darl=False, val=None, rs=None):
    """Par diferencial y paso NPN (con Darlington si se pide). val: textos de cada valor."""
    v = dict(iz="", it="$I_T$", ix="$I_x$", vz="$V_Z$", ra="$R_a$", rb="$R_b$", q1="$Q_1$", q3="$Q_3$")
    v.update(val or {})
    y = 5.0
    c.cable((x, y), (x + (6.5 if darl else 5.1), y)), c.borne(x - .07, y), c.texto(x - .3, y + .3, "$V_g$")
    if rs:
        c.rv(x + .6, y, 2.4, rs, lado="izq")
    else:
        c.fi(x + .6, y, 2.4, v["iz"], "izq")
    c.nudo(x + .6, y), c.nudo(x + .6, 2.0), c.cable((x + .6, 2.4), (x + .6, 2.0), (x + 1.1, 2.0)), c.zener(x + .6, 2.0, -.3, v["vz"], "izq", masa=True)
    c.q(x + 1.8, 2.0, "npn", "$Q_4$"), c.cable((x + 1.8, 2.7), (x + 1.8, y)), c.nudo(x + 1.8, y)
    c.q(x + 3.8, 2.0, "npn", "$Q_2$", esp=True), c.cable((x + 1.8, 1.3), (x + 1.8, 1.0), (x + 3.8, 1.0), (x + 3.8, 1.3)), c.nudo(x + 2.8, 1.0), c.fi(x + 2.8, 1.0, -.3, v["it"]), c.gnd(x + 2.8, -.3)
    c.fi(x + 3.8, y, 3.4, v["ix"], "izq"), c.nudo(x + 3.8, y), c.cable((x + 3.8, 3.4), (x + 3.8, 2.7)), c.nudo(x + 3.8, 3.2)
    if darl:
        X = x + 7.2
        c.paso(x + 5.6, 4.0, "npn", v["q3"]), c.cable((x + 4.9, 4.0), (x + 4.9, y)), c.nudo(x + 4.9, y), c.cable((x + 6.3, 4.0), (X, 4.0), (X, 4.2)), c.cable((x + 5.6, 3.2), (x + 3.8, 3.2))
    else:
        X = x + 5.8
        c.cable((X, 4.2), (X, 3.2), (x + 3.8, 3.2))
    c.paso(X, y, "npn", v["q1"])
    F = X + 1.5
    c.cable((X + .7, y), (F + 2.0, y)), c.nudo(F, y), c.rv(F, y, 2.0, v["ra"]), c.nudo(F, 2.0), c.rv(F, 2.0, -.3, v["rb"]), c.gnd(F, -.3), c.cable((F, 2.0), (x + 4.5, 2.0))
    c.nudo(F + 1.6, y), c.rv(F + 1.6, y, -.3, "$R_L$"), c.gnd(F + 1.6, -.3), c.borne(F + 2.07, y), c.texto(F + 2.1, y + .33, "$V_o$", color=AZUL)


def regulacion_carga():
    """Vo contra Io del regulador de clase, simulado."""
    fig, ax = plt.subplots(figsize=(7.4, 3.2), layout="constrained")
    io, vo = RG.barrido_clase()
    ax.plot(io, vo, color=AZUL)
    ax.annotate("cae 40 mV en 1 A:\n$Z_o$ entre 20 y 50 mΩ", (.8, 5.06), xytext=(.55, 3.4), color=AZUL, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=AZUL, lw=.8))
    ax.annotate("se acabaron los 30 mA para la base:\ndeja de regular", (1.47, 3.2), xytext=(1.55, 2.6), color=NARANJA, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=.8))
    ax.axvline(1.5, color=GRIS, lw=1, ls=":"), ax.set(xlabel="$I_o$ [A]", ylabel="$V_o$ [V]", ylim=(0, 6), xlim=(0, 2.3)), _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- diseño
def diseno():
    c = Placa((-1.6, 12.4), (-.9, 6.0), escala=0.56)
    _par(c, 0, True, dict(it="24 mA", ix="12 mA", vz="3,6 V", ra="$R_a$", rb="$R_b$", q1="TIP31C", q3="BD137"), rs="2,28k")
    c.corriente(4.1, 3.42, "5,5 mA", .9), c.corriente(6.35, 3.75, "227 mA", .7, sep=-.3), c.corriente(8.0, 5.25, "2,5 A", .6)
    return _fin()


def espejos():
    c = Placa((-.8, 9.6), (-.6, 4.7), escala=0.56)
    c.alim(.8, 4.0, "15 V"), c.alim(2.9, 4.0, "15 V"), c.q(.8, 3.3, "pnp", "", esp=True), c.q(2.9, 3.3, "pnp", ""), c.cable((1.5, 3.3), (2.2, 3.3)), c.nudo(1.8, 3.3), c.cable((1.8, 3.3), (1.8, 2.4), (.8, 2.4)), c.nudo(.8, 2.4), c.cable((.8, 2.6), (.8, 1.8)), c.rv(.8, 1.8, .2, "1,19k"), c.gnd(.8, .2)
    c.cable((2.9, 2.6), (2.9, 1.9)), c.corriente(3.1, 2.5, "12 mA", 0, -.8)
    c.alim(6.2, 4.0, "15 V"), c.rv(6.2, 4.0, 2.4, "596 Ω", lado="izq"), c.cable((6.2, 2.4), (6.2, 1.5)), c.q(6.2, .8, "npn", "", esp=True), c.q(8.3, .8, "npn", ""), c.cable((6.9, .8), (7.6, .8)), c.nudo(7.2, .8), c.cable((7.2, .8), (7.2, 1.9), (6.2, 1.9)), c.nudo(6.2, 1.9), c.gnd(6.2, .1), c.gnd(8.3, .1)
    c.cable((8.3, 1.5), (8.3, 2.3)), c.corriente(8.5, 2.3, "24 mA", 0, -.8)
    return _fin()


# ---------------------------------------------------------------- LDO
def caidas():
    """Cuánta tensión necesita cada elemento de paso entre la entrada y la salida."""
    fig, ax = plt.subplots(figsize=(8.6, 3.2), layout="constrained")
    casos = [("Darlington con\nfuente de corriente", [(.7, "$R_6$"), (.7, "sat."), (.7, "$V_{BE}$"), (.7, "$V_{BE}$")]),
             ("Darlington con\nespejo", [(.7, "sat."), (.7, "$V_{BE}$"), (.7, "$V_{BE}$")]), ("un NPN\ncon espejo", [(.7, "sat."), (.7, "$V_{BE}$")]),
             ("Sziklai\ncon espejo", [(.7, "sat."), (.7, "$V_{BE}$")]), ("PNP (LDO)", [(.7, "sat.")]), ("PMOS a 3 A\ny 50 mΩ", [(.15, "")])]
    for k, (nom, p) in enumerate(casos):
        b = 0
        for v, s in p:
            ax.bar(k, v, .62, bottom=b, color=NARANJA_SUAVE if k < 4 else AZUL_SUAVE, ec=NARANJA if k < 4 else AZUL, lw=1.4)
            ax.text(k, b + v / 2, s, ha="center", va="center", fontsize=9)
            b += v
        ax.text(k, b + .08, f"{b:.2f} V".replace(".", ",") if b < .5 else f"{b:.1f} V".replace(".", ","), ha="center", weight="bold")
    ax.set_xticks(range(len(casos)), [n for n, _ in casos], fontsize=9), ax.set(ylabel="$V_g - V_o$ mínimo [V]", ylim=(0, 3.3)), ax.grid(axis="x", visible=False), ax.yaxis.set_major_formatter(_coma)
    return _listo(fig)


def signos():
    """El mismo par, con paso NPN y con paso PNP: de qué lado va la salida."""
    c = Placa((-1.0, 16.0), (-1.9, 5.4), escala=0.54)
    for x, tipo in ((0, "npn"), (8.6, "pnp")):
        pn = tipo == "pnp"
        c.texto(x + 3, 5.1, "Paso PNP: invierte una vez más" if pn else "Paso NPN: no invierte", weight="bold", color=NARANJA if pn else AZUL)
        c.cable((x, 4.2), (x + 3.9, 4.2)), c.borne(x - .07, 4.2)
        c.paso(x + 4.6, 4.2, tipo), c.cable((x + 5.3, 4.2), (x + 6.6, 4.2)), c.borne(x + 6.67, 4.2), c.texto(x + 6.6, 4.55, "$V_o$", color=AZUL)
        c.q(x + 1.2, 1.4, "npn", ""), c.q(x + 3.2, 1.4, "npn", "", esp=True), c.cable((x + 1.2, .7), (x + 1.2, .4), (x + 3.2, .4), (x + 3.2, .7)), c.nudo(x + 2.2, .4), c.fi(x + 2.2, .4, -.9), c.gnd(x + 2.2, -.9)
        if pn:
            c.cable((x + 1.2, 2.1), (x + 1.2, 2.8), (x + 4.6, 2.8), (x + 4.6, 3.4)), c.cable((x + 3.2, 2.1), (x + 3.2, 2.64)), c.cable((x + 3.2, 2.96), (x + 3.2, 4.2)), c.nudo(x + 3.2, 4.2)
            c.ax.plot(x + 3.2 + .16 * np.sin(np.linspace(0, np.pi, 20)), 2.8 + .16 * np.cos(np.linspace(0, np.pi, 20)), color=TINTA, lw=1.6)
        else:
            c.cable((x + 1.2, 2.1), (x + 1.2, 4.2)), c.nudo(x + 1.2, 4.2), c.fi(x + 3.2, 4.2, 2.9), c.nudo(x + 3.2, 4.2), c.cable((x + 3.2, 2.9), (x + 3.2, 2.1)), c.nudo(x + 3.2, 2.6), c.cable((x + 3.2, 2.6), (x + 4.6, 2.6), (x + 4.6, 3.4))
        c.borne(x + .43, 1.4), c.texto(x + .15, 1.4, "$V_{ref}$", ha="right", fontsize=9.5)
        c.cable((x + 3.9, 1.4), (x + 5.6, 1.4)), c.rv(x + 5.6, 4.2, 1.4, "", NARANJA), c.nudo(x + 5.6, 4.2), c.nudo(x + 5.6, 1.4), c.rv(x + 5.6, 1.4, -.9), c.gnd(x + 5.6, -.9)
        c.texto(x + 3, -1.6, "la base sale del colector del lado de " + ("$V_{ref}$" if pn else "la salida"), color=GRIS, fontsize=9.5)
    return _fin()


def ldo1():
    """Primer ejercicio de la clase 6."""
    c = Placa((-1.0, 9.6), (-.9, 5.6), escala=0.6)
    y = 4.6
    c.borne(-.07, y), c.texto(-.3, y + .3, "$V^+$"), c.cable((0, y), (3.1, y)), c.paso(3.8, y, "pnp", "$Q_1$"), c.cable((4.5, y), (8.8, y)), c.borne(8.87, y), c.texto(8.9, y + .33, "$V_o$", color=AZUL)
    c.nudo(.8, y), c.rv(.8, y, 1.8, "$R_1$ 1k", lado="izq"), c.nudo(.8, 1.8), c.zener(.8, 1.8, -.2, "2,7 V", "izq", masa=True), c.cable((.8, 1.8), (1.7, 1.8))
    c.q(2.4, 1.8, "npn", "$Q_2$"), c.cable((2.4, 2.5), (2.4, 3.2), (3.8, 3.2), (3.8, 3.8)), c.q(4.8, 1.8, "npn", "$Q_3$", esp=True), c.cable((4.8, 2.5), (4.8, 3.2)), c.alim(4.8, 3.2, "$V^+$")
    c.cable((2.4, 1.1), (2.4, .9), (4.8, .9), (4.8, 1.1)), c.nudo(3.6, .9), c.rv(3.6, .9, -.4, "$R_e$ 100 Ω"), c.gnd(3.6, -.4)
    c.nudo(6.4, y), c.rv(6.4, y, 1.8, "$R_a$ 2,7k"), c.nudo(6.4, 1.8), c.rv(6.4, 1.8, -.2, "$R_b$ 1k"), c.gnd(6.4, -.2), c.cable((5.5, 1.8), (6.4, 1.8))
    c.nudo(8.3, y), c.rv(8.3, y, -.2, "$R_L$"), c.gnd(8.3, -.2)
    c.corriente(3.62, 3.75, "$I_{B1}$", 0, -.5, sep=-.15), c.texto(3.6, 1.15, "2 V", color=AZUL, fontsize=9)
    return _fin()


def desconexion():
    """Vo contra la tensión de entrada: LDO de la clase 6 y regulador con Darlington."""
    fig, ax = plt.subplots(figsize=(7.4, 3.3), layout="constrained")
    vg, a, b = RG.barrido_entrada()
    ax.plot(vg, a, color=AZUL, label="LDO (paso PNP)"), ax.plot(vg, b, color=NARANJA, label="paso Darlington NPN"), ax.plot(vg, vg, color=GRIS, ls="--", lw=1.1)
    ax.text(5.1, 6.0, "$V_o = V_g$", color=GRIS, rotation=38, fontsize=9)
    ax.set(xlabel="tensión de entrada [V]", ylabel="$V_o$ [V]", ylim=(0, 12), xlim=(0, 18)), _ejes_t(ax), ax.legend(fontsize=9, loc="lower right")
    return _listo(fig)


def ldo2(prot=False):
    """Segundo ejercicio de la clase 6. prot agrega la protección de 1 A de la unidad 6."""
    d = 1.8 if prot else 0
    c = Placa((-1.4, 12.8 + d), (-1.3, 8.0), escala=0.56)
    y = 7.2
    c.borne(-.07, y), c.texto(-.3, y + .3, "15 V"), c.cable((0, y), (8.5, y)), c.paso(9.2, y, "pnp", "$Q_1$"), c.cable((9.9 + d, y), (11.9 + d, y)), c.borne(11.97 + d, y), c.texto(12.0 + d, y + .33, "$V_o$", color=AZUL)
    for x, n, e in ((1.2, "$Q_7$", True), (4.0, "$Q_5$", False), (6.2, "$Q_6$", False)):
        c.q(x, 6.0, "pnp", n, esp=e), c.cable((x, 6.7), (x, y)), c.nudo(x, y)
    c.cable((1.9, 6.0), (3.3, 6.0)), c.nudo(2.4, 6.0), c.cable((2.4, 6.0), (2.4, 5.0), (1.2, 5.0)), c.nudo(1.2, 5.0), c.cable((1.2, 5.3), (1.2, 4.8))
    c.cable((3.0, 6.0), (3.0, 6.85), (5.2, 6.85), (5.2, 6.0), (5.5, 6.0)), c.nudo(3.0, 6.0)
    c.rv(1.2, 4.8, 3.2, "$R_2$ 1428,8 Ω", lado="izq"), c.nudo(1.2, 3.2), c.zener(1.2, 3.2, 1.0, "4,7 V", "izq", masa=True), c.rh(1.2, 3.3, 3.2, "$R_a$ 47k")
    c.cable((1.2, 2.9), (2.2, 2.9)), c.rv(2.2, 2.9, 1.0, "47k"), c.gnd(2.2, 1.0), c.nudo(1.2, 2.9)
    c.cable((4.0, 5.3), (4.0, 4.9), (6.2, 4.9), (6.2, 5.3)), c.nudo(5.1, 4.9), c.cable((5.1, 4.9), (5.1, 4.2)), c.nudo(5.1, 4.2), c.cable((4.0, 3.9), (4.0, 4.2), (6.2, 4.2), (6.2, 3.9))
    c.q(4.0, 3.2, "pnp", "$Q_3$"), c.gnd(4.0, 2.5), c.q(6.2, 3.2, "pnp", "$Q_4$", esp=True), c.cable((6.2, 2.5), (6.2, 1.2)), c.nudo(6.2, 1.2), c.rv(6.2, 1.2, -.6, "$R_1$ 150 Ω", lado="izq"), c.gnd(6.2, -.6)
    c.cable((6.2, 1.2), (8.5, 1.2)), c.q(9.2, 1.2, "npn", "$Q_2$"), c.gnd(9.2, .5), c.cable((9.2, 1.9), (9.2, 6.4)), c.nudo(10.6 + d, y), c.cable((10.6 + d, y), (10.6 + d, 3.2), (9.36, 3.2)), c.salto(9.2, 3.2), c.cable((9.04, 3.2), (6.9, 3.2))
    c.nudo(11.5 + d, y), c.rv(11.5 + d, y, .5, "$R_L$" + ("" if prot else " 10 Ω")), c.gnd(11.5 + d, .5)
    c.corriente(4.92 if prot else 5.3, 4.8, "13,44 mA", 0, -.5, sep=-.12 if prot else .18), c.corriente(6.45, 2.5, "$I_{C4}$", 0, -.7), c.corriente(7.3, 1.42, "$I_{B2}$", .7), c.corriente(9.4, 5.9, "$I_{B1}$", 0, -.7)
    if prot:
        c.rh(9.9, 11.9, y, "$R_s$ 0,7 Ω", NARANJA), c.nudo(10.3, y), c.techo(10.3, 4.55, "npn", "$Q_p$", NARANJA), c.cable((10.3, 5.35), (10.3, y), color=NARANJA), c.cable((11.0, 4.55), (12.4, 4.55), color=NARANJA), c.nudo(12.4, 4.55)
        c.cable((9.6, 4.55), (9.36, 4.55), color=NARANJA), c.salto(9.2, 4.55, NARANJA), c.cable((9.04, 4.55), (5.1, 4.55), color=NARANJA), c.nudo(5.1, 4.55, NARANJA)
    return _fin()


def ldo_mos(prot=None):
    """Tercer ejercicio de la clase 6: PMOS de paso. prot: None, "gate" o "zener" (unidad 6)."""
    d = 1.4 if prot else 0
    c = Placa((-1.0, 8.6 + d), (-.9, 5.4), escala=0.6)
    y = 4.6
    F = 6.9 + d
    c.borne(-.07, y), c.texto(-.3, y + .3, "$V_g$ 20 V"), c.cable((0, y), (3.9, y)), c.paso_mos(4.6, y, "p", "$M_1$"), c.cable((5.3 if not prot else 7.9, y), (F + .5, y)), c.borne(F + .57, y), c.texto(F + .6, y + .33, "$V_o$", color=AZUL)
    c.nudo(1.0, y), c.rv(1.0, y, 2.2, "$R_1$ 330 Ω", lado="der"), c.nudo(1.0, 1.9), c.cable((1.0, 2.2), (1.0, 1.9), (3.9, 1.9)), c.zener(1.0, 1.9, -.1, "5,7 V", masa=True)
    c.nudo(3.0, y), c.rv(3.0, y, 3.2, "$R_2$ 10k"), c.cable((3.0, 3.2), (4.6, 3.2)), c.nudo(4.6, 3.2), c.cable((4.6, 3.8), (4.6, 2.6)), c.q(4.6, 1.9, "npn", "$Q_1$"), c.cable((4.6, 1.2), (4.6, 1.0), (F, 1.0)), c.nudo(F, 1.0), c.cable((F, y), (F, 1.0)), c.nudo(F, y), c.rv(F, 1.0, -.4, "$R_L$"), c.gnd(F, -.4)
    if prot:
        c.rh(5.3, 7.9, y, "$R_s$ 0,7 Ω", NARANJA), c.nudo(5.9, y), c.techo(5.9, 2.8, "npn", "$Q_2$", NARANJA), c.cable((5.9, 3.6), (5.9, y), color=NARANJA), c.cable((6.6, 2.8), (F, 2.8), color=NARANJA), c.nudo(F, 2.8)
        if prot == "gate":
            c.cable((5.2, 2.8), (4.6, 2.8), color=NARANJA), c.nudo(4.6, 2.8, NARANJA)
        else:
            c.cable((5.2, 2.8), (4.76, 2.8), color=NARANJA), c.salto(4.6, 2.8, NARANJA), c.cable((4.44, 2.8), (3.5, 2.8), (3.5, 1.9), color=NARANJA), c.nudo(3.5, 1.9, NARANJA)
    return _fin()


# ---------------------------------------------------------------- integrados
def _78(c, x, y, nombre="7805"):
    c.ax.add_patch(Rectangle((x - .8, y - .5), 1.6, 1.0, fc=AZUL_SUAVE, ec=TINTA, lw=1.6, zorder=3)), c.texto(x, y, nombre, fontsize=9.5)
    c.cable((x, y - .5), (x, y - .8))


def usos_7805():
    c = Placa((-.8, 18.4), (-1.6, 4.6), escala=0.5)
    y = 3.0
    # más tensión
    c.texto(2.8, 4.4, "Más de 5 V", weight="bold"), c.borne(-.07, y), c.cable((0, y), (1.0, y)), _78(c, 1.8, y), c.cable((2.6, y), (4.9, y)), c.borne(4.97, y), c.texto(5.0, y + .35, "$V_o$", color=AZUL)
    c.nudo(3.6, y), c.rv(3.6, y, 1.4, "$R_1$"), c.nudo(3.6, 1.4), c.cable((1.8, y - .8), (1.8, 1.4), (3.6, 1.4)), c.rv(3.6, 1.4, -.2, "$R_2$"), c.gnd(3.6, -.2), c.corriente(1.6, 2.0, "$I_Q$", 0, -.5, sep=-.15), c.tension(4.5, 1.5, 2.9, "5 V", NARANJA)
    # corriente constante
    x = 6.6
    c.texto(x + 2.6, 4.4, "Corriente constante", weight="bold"), c.borne(x - .07, y), c.cable((x, y), (x + 1.0, y)), _78(c, x + 1.8, y), c.cable((x + 2.6, y), (x + 3.0, y)), c.rh(x + 3.0, x + 4.6, y, "$R$"), c.cable((x + 4.6, y), (x + 4.6, 1.4)), c.nudo(x + 4.6, 1.4), c.cable((x + 1.8, y - .8), (x + 1.8, 1.4), (x + 4.6, 1.4)), c.rv(x + 4.6, 1.4, -.2, "$R_L$"), c.gnd(x + 4.6, -.2), c.texto(x + 3.8, y - .5, "5 V", color=NARANJA)
    # resistencia de ayuda
    x = 12.9
    c.texto(x + 2.4, 4.4, "Resistencia de ayuda", weight="bold"), c.borne(x - .07, 2.4), c.cable((x, 2.4), (x + 1.0, 2.4)), _78(c, x + 1.8, 2.4, "7810"), c.gnd(x + 1.8, 1.6), c.cable((x + 2.6, 2.4), (x + 4.2, 2.4)), c.cable((x + .5, 2.4), (x + .5, 3.5)), c.rh(x + .5, x + 3.1, 3.5, ""), c.texto(x + 1.8, 3.87, "$R_e$ 10 Ω", color=NARANJA, fontsize=9.5), c.cable((x + 3.1, 3.5), (x + 3.1, 2.4)), c.nudo(x + .5, 2.4), c.nudo(x + 3.1, 2.4), c.rv(x + 4.2, 2.4, -.2, "$R_L$"), c.gnd(x + 4.2, -.2)
    c.texto(2.6, -1.2, r"$V_o = 5\left(1 + \dfrac{R_2}{R_1}\right) + I_QR_2$", color=GRIS), c.texto(9.2, -1.2, r"$I_o = \dfrac{5}{R} + I_Q$", color=GRIS), c.texto(15.3, -1.2, "suma 1 A, pero siempre", color=GRIS, fontsize=9.5)
    return _fin()


def final24(ballast=False):
    """Final del 4/7/2024, ejercicio 3."""
    if not ballast:
        c = Placa((-1.6, 8.8), (-1.3, 4.2), escala=0.6)
        y = 1.6
        c.borne(-.07, y), c.texto(-.2, y + .4, "$V_i$ 10 V", fontsize=9.5), c.cable((0, y), (.6, y)), c.nudo(.6, y), c.rh(.6, 2.6, y, "$R_s$", NARANJA, abajo=True), c.nudo(2.8, y), c.cable((2.6, y), (3.6, y)), _78(c, 4.4, y), c.gnd(4.4, y - .8)
        c.cable((.6, y), (.6, 3.4), (2.1, 3.4)), c.paso(2.8, 3.4, "pnp", "$Q_1$"), c.cable((2.8, 2.6), (2.8, y)), c.cable((3.5, 3.4), (6.6, 3.4), (6.6, y)), c.cable((5.2, y), (7.4, y)), c.nudo(6.6, y), c.rv(7.4, y, -.8, "$R_L$"), c.gnd(7.4, -.8), c.texto(7.6, y + .33, "$V_o$ 5 V", color=AZUL)
        c.corriente(4.6, 3.6, "$I_{Q1}$", .8), c.corriente(5.4, y + .2, "$I_{int}$", .8)
        return _fin()
    c = Placa((-1.0, 9.6), (-.9, 5.6), escala=0.56)
    y = 1.4
    c.borne(-.07, y), c.texto(-.2, y + .4, "$V_i$", fontsize=9.5), c.cable((0, y), (.6, y)), c.nudo(.6, y), c.rh(.6, 3.4, y, "$R_s$", abajo=True), c.cable((3.4, y), (4.6, y)), _78(c, 5.4, y), c.gnd(5.4, y - .8), c.cable((6.2, y), (8.6, y)), c.texto(8.6, y + .35, "$V_o$", color=AZUL), c.borne(8.67, y)
    for k, yy in enumerate((3.0, 4.8)):
        c.cable((.6, yy - 1.8 if k else y), (.6, yy)), c.rh(.6, 2.2, yy, "$r$", NARANJA), c.cable((2.2, yy), (2.4, yy)), c.paso(3.1, yy, "pnp", "$Q_1$" if not k else "$Q_2$"), c.cable((3.8, yy), (7.4, yy))
    c.cable((7.4, 4.8), (7.4, y)), c.nudo(7.4, 3.0), c.nudo(7.4, y), c.nudo(.6, 3.0), c.cable((3.1, 2.2), (3.1, y)), c.nudo(3.1, y)
    c.cable((3.1, 4.0), (4.2, 4.0), (4.2, 3.16)), c.cable((4.2, 2.84), (4.2, y)), c.nudo(4.2, y)
    c.ax.plot(4.2 + .16 * np.sin(np.linspace(0, np.pi, 20)), 3.0 + .16 * np.cos(np.linspace(0, np.pi, 20)), color=TINTA, lw=1.6)
    return _fin()


def reparto():
    """Quién pone la corriente en el circuito del final."""
    io = np.linspace(0, 2.4, 400)
    fig, ax = plt.subplots(figsize=(7.4, 3.2), layout="constrained")
    ii = np.minimum(io, 1.3953)
    ax.plot(io, ii, color=AZUL, label="integrado"), ax.plot(io, io - ii, color=NARANJA, label="$Q_1$")
    ax.axvline(1.9953, color=ROJO, ls="--", lw=1.2), ax.text(2.01, .1, " $Q_1$ llega\n a sus 3 W", color=ROJO, fontsize=9)
    ax.text(.55, .9, "hasta acá trabaja solo\nel integrado", color=AZUL, fontsize=9.5, ha="center"), ax.set(xlabel="$I_o$ [A]", ylabel="corriente [A]", ylim=(0, 1.8), xlim=(0, 2.4)), _ejes_t(ax), ax.legend(fontsize=9, loc="upper left")
    return _listo(fig)


# ---------------------------------------------------------------- calor
def termico():
    c = Placa((-1.4, 10.4), (-.8, 3.0), escala=0.6)
    y = 1.8
    c.fi(0, y, .2, "", arriba=True), c.texto(-.5, 1.0, "$P$", ha="right", color=NARANJA), c.gnd(0, .2)
    c.cable((0, y), (.6, y)), c.rh(.6, 2.8, y, r"$\theta_{jc}$"), c.nudo(3.0, y), c.cable((2.8, y), (3.4, y)), c.rh(3.4, 5.6, y, r"$\theta_{cd}$"), c.cable((5.6, y), (6.2, y)), c.nudo(5.9, y), c.rh(6.2, 8.4, y, r"$\theta_{da}$", NARANJA), c.cable((8.4, y), (8.8, y), (8.8, 1.4)), c.vg(8.8, 1.4, "$T_a$", lado="der")
    for x, s in ((.3, "$T_j$\njuntura"), (3.1, "$T_c$\ncápsula"), (5.9, "$T_d$\ndisipador")):
        c.texto(x, y + .75 if x != .3 else y + .75, s, fontsize=9, color=AZUL)
    c.nudo(.3, y), c.texto(4.4, .75, "la potencia es la corriente, la temperatura es la tensión", color=GRIS, fontsize=9.5)
    return _fin()
