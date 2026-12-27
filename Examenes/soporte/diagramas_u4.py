"""Unidad 4: compensación avanzada y slew rate."""
import matplotlib.pyplot as plt
import numpy as np

from analogico import Analogico, _fin
from diagramas import bloque
from diagramas_u3 import ROJO, _coma, _db, _dos, _ejes_f, _ejes_t, _lado, _listo, _npn_esp
from estilo import AGUA, AZUL, AZUL_SUAVE, GRIS, NARANJA, NARANJA_SUAVE, TINTA
from slew import cruce, dos_bloques, escalon_slew, rec_ahuja, seno_slew, simular_clase


def _cap_h(c, x1, x2, y, nombre="", dy=0.45):
    m = (x1 + x2) / 2
    c.cable((x1, y), (m - 0.07, y), color=NARANJA), c.cable((m + 0.07, y), (x2, y), color=NARANJA)
    for d in (-0.07, 0.07):
        c.cable((m + d, y - 0.24), (m + d, y + 0.24), lw=2.4, color=NARANJA)
    c.texto(m, y + dy, nombre, color=NARANJA)


# ---------------------------------------------------------------- Ahuja
def _etapas(c, y=1.8, x2=8.6):
    """Las dos etapas en señal; la primera entrega corriente, como en la recopilación."""
    c.rombo(0, y - 0.2, r"$g_{m1}V_i$", "i", AZUL, lado="izq", arriba=True)
    c.cable((0, y - 0.2), (0, y), (3.4, y)), c.texto(0.6, y + 0.3, "$V_1$", color=AZUL)
    c.nudo(1.3, y), c.rv(1.3, y, 0.4, "$R_1$"), c.gnd(1.3, 0.4)
    c.nudo(3.4, y), c.cable((3.4, y), (3.4, y - 0.2)), c.capacitor(3.4, y - 0.8, "$C_1$"), c.gnd(3.4, y - 1.4)
    c.rombo(x2, y - 0.2, r"$g_{m2}V_1$", "i", AZUL, lado="izq")
    c.cable((x2, y - 0.2), (x2, y), (x2 + 3.8, y)), c.borne(x2 + 3.87, y), c.texto(x2 + 3.9, y + 0.33, "$V_o$", color=AZUL)
    c.nudo(x2 + 1.1, y), c.rv(x2 + 1.1, y, 0.4, "$R_2$"), c.gnd(x2 + 1.1, 0.4)
    c.nudo(x2 + 2.8, y), c.cable((x2 + 2.8, y), (x2 + 2.8, y - 0.2)), c.capacitor(x2 + 2.8, y - 0.8, "$C_2$"), c.gnd(x2 + 2.8, y - 1.4)


def dos_caminos():
    """Las dos corrientes que pasan por C_M."""
    c = Analogico((-1.2, 10.8), (-1.0, 3.3), escala=0.6)
    c.cable((0, 0.6), (3.2, 0.6)), bloque(c, 4.6, 0.6, 2.8, 1.1, r"$-g_{m2}$", "segunda etapa"), c.cable((6.0, 0.6), (9.6, 0.6))
    c.borne(-0.07, 0.6), c.borne(9.67, 0.6), c.texto(-0.4, 0.95, "$V_1$", color=AZUL), c.texto(10.0, 0.95, "$V_o$", color=AZUL)
    c.nudo(1.6, 0.6), c.nudo(7.8, 0.6), c.cable((1.6, 0.6), (1.6, 2.0), color=NARANJA), c.cable((7.8, 0.6), (7.8, 2.0), color=NARANJA)
    _cap_h(c, 1.6, 7.8, 2.0, "$C_M$")
    c.flecha((7.3, 2.35), (5.3, 2.35), color=AGUA, lw=2), c.texto(7.2, 2.85, "$sC_MV_o$: compensa. La quiero.", color=AGUA, fontsize=9.5)
    c.flecha((2.1, 1.65), (4.1, 1.65), color=ROJO, lw=2), c.texto(4.7, -0.55, "$sC_MV_1$: se saltea la etapa y crea el cero. No la quiero.", color=ROJO, fontsize=9.5)
    c.texto(3.1, 1.36, "$sC_MV_1$", color=ROJO, fontsize=9)
    return _fin()


def ahuja():
    c = Analogico((-1.9, 13.4), (-0.4, 4.1), escala=0.58)
    y, h = 1.8, 3.1
    _etapas(c)
    bloque(c, 5.4, h, 2.0, 1.1, "copia $i$", "entrada a 0 V", NARANJA_SUAVE, NARANJA)
    c.cable((8.6, y), (8.6, h), color=NARANJA), c.nudo(8.6, y), _cap_h(c, 6.4, 8.6, h, "$C_A$")
    c.cable((4.4, h), (3.4, h), color=NARANJA), c.flecha((3.4, h), (3.4, y + 0.05), color=NARANJA)
    c.texto(3.2, 2.6, "$i = sC_AV_o$", color=NARANJA, ha="right", fontsize=9.5)
    c.texto(8.9, h + 0.35, "$C_A$ no ve a $V_1$:\nve una masa virtual", ha="left", color=GRIS, fontsize=9)
    return _fin()


def _nmos(c, x, y, nombre, vb=None):
    c.mos(x, y, "n", nombre)
    if vb:
        c.borne(x - 0.87, y), c.texto(x - 1.0, y, vb, ha="right", color=GRIS, fontsize=9.5)


def implementacion():
    """Compuerta común agregada (Ahuja) y cascode de la entrada reutilizado (Ribner y Copeland)."""
    c = Analogico((-2.3, 16.6), (-0.7, 7.5), escala=0.52)
    for x, rib in ((0, False), (9.4, True)):
        c.texto(x + 2.5, 7.2, "Reusar el cascode de la entrada" if rib else "Agregar una compuerta común", weight="bold")
        c.vdd(x + 0.8, 6.3), c.cable((x + 0.8, 6.3), (x + 0.8, 6.1)), c.ig(x + 0.8, 6.1, "", masa=False, arriba=False)
        c.cable((x + 0.8, 4.9), (x + 0.8, 3.9)), c.nudo(x + 0.8, 4.5), c.texto(x + 1.2, 4.8, "$V_1$", color=AZUL)
        _nmos(c, x + 0.8, 3.3, "$M_C$", "$V_B$")
        c.cable((x + 0.8, 2.7), (x + 0.8, 1.6)), c.nudo(x + 0.8, 2.1, NARANJA), c.texto(x + 0.5, 2.1, "X", color=NARANJA, weight="bold")
        if rib:
            _nmos(c, x + 0.8, 1.0, "$M_1$", "$V_i$"), c.gnd(x + 0.8, 0.4)
        else:
            c.ig(x + 0.8, 1.6, "", arriba=False)
            c.cable((x - 1.3, 4.5), (x + 0.8, 4.5)), c.flecha((x - 1.6, 4.5), (x - 0.5, 4.5), color=AZUL), c.texto(x - 1.0, 4.85, r"$g_{m1}V_i$", color=AZUL, fontsize=9.5)
        # segunda etapa
        c.vdd(x + 4.6, 6.3), c.cable((x + 4.6, 6.3), (x + 4.6, 6.1)), c.ig(x + 4.6, 6.1, "", masa=False, arriba=False)
        c.cable((x + 4.6, 4.9), (x + 4.6, 1.6)), c.mos(x + 4.6, 1.0, "n", "$M_2$"), c.gnd(x + 4.6, 0.4)
        c.cable((x + 0.8, 4.5), (x + 2.9, 4.5), (x + 2.9, 1.0), (x + 3.8, 1.0))
        c.nudo(x + 4.6, 4.0), c.cable((x + 4.6, 4.0), (x + 5.6, 4.0)), c.borne(x + 5.67, 4.0), c.texto(x + 6.0, 4.3, "$V_o$", color=AZUL)
        # C_A de X a V_o, cruza el cable de compuerta sin tocarlo
        c.nudo(x + 4.6, 2.1, NARANJA), c.cable((x + 0.8, 2.1), (x + 2.74, 2.1), color=NARANJA)
        t = np.linspace(np.pi, 0, 20)
        c.ax.plot(x + 2.9 + 0.16 * np.cos(t), 2.1 + 0.16 * np.sin(t), color=NARANJA, lw=1.6, zorder=3)
        _cap_h(c, x + 3.06, x + 4.6, 2.1, "$C_A$")
    return _fin()


C1, C2, G1, G2 = 100e-12, 1e-9, 10e-3, 20e-3


def minimo():
    """f2 compensado contra 10 ft, en función del capacitor."""
    C = np.logspace(-10.3, -7.7, 300)
    q = 2 * np.pi
    fig, ax = plt.subplots(figsize=(7.4, 3.9), layout="constrained")
    ax.loglog(C * 1e12, 10 * G1 / (q * C), color=GRIS, ls="--", label="$10f_t$: lo que hay que superar")
    ax.loglog(C * 1e12, G2 * C / (q * (C1 * C2 + C * (C1 + C2))), color=AZUL, label="$f_2^c$ con Miller")
    ax.loglog(C * 1e12, G2 * C / (q * C1 * (C2 + C)), color=NARANJA, label="$f_2^c$ con Ahuja")
    ax.plot(1000, 15.9e6, "o", color=NARANJA), ax.text(1080, 2.05e7, "1000 pF", color=NARANJA)
    ax.plot(5589, 2.85e6, "o", color=AZUL), ax.text(5589, 3.7e6, "5589 pF", color=AZUL, ha="center")
    ax.axhline(G2 / (q * C1), color=NARANJA, lw=0.8, ls=":"), ax.text(55, 3.5e7, r"techo de Ahuja: $g_{m2}/2\pi C_1$", color=NARANJA, fontsize=9)
    ax.axhline(G2 / (q * (C1 + C2)), color=AZUL, lw=0.8, ls=":"), ax.text(260, 1.5e6, r"techo de Miller: $g_{m2}/2\pi(C_1+C_2)$", color=AZUL, fontsize=9, va="top")
    ax.set(xlabel="capacitor de compensación [pF]", ylabel="frecuencia", ylim=(5e5, 4e8), xlim=(50, 2e4))
    ax.yaxis.set_major_formatter(_mhz), ax.xaxis.set_major_formatter(_miles), ax.minorticks_off(), ax.legend(fontsize=9)
    return _listo(fig)


def _mhz(v, _=None):
    return f"{v / 1e6:g} MHz".replace(".", ",")


def _miles(v, _=None):
    return f"{v:g}" if v < 1e4 else f"{v / 1e3:g} 000"


def _bode(casos, f, yl, fl):
    fig, (a, b) = _dos(5.4)
    for C, modo, kw, col, lab, ls in casos:
        T = -np.array([rec_ahuja(x, C, modo, **kw) for x in f])
        fa = np.degrees(np.unwrap(np.angle(T))) - 180
        ft, pm = cruce(f, T)
        a.plot(f, _db(T), color=col, ls=ls, label=lab), b.plot(f, fa, color=col, ls=ls)
        a.plot(ft, 0, "o", color=col, ms=5), b.plot(ft, pm - 360, "o", color=col, ms=5)
    a.axhline(0, color=GRIS, lw=1), b.axhline(-360, color=ROJO, lw=1, ls="--"), a.legend(fontsize=9)
    a.set(ylabel="$|T|$ [dB]", ylim=yl), b.set(ylabel="fase de $T$ [°]", xlabel="frecuencia [Hz]", ylim=fl)
    _ejes_f(a, b), b.yaxis.set_major_locator(plt.MultipleLocator(90))
    return fig, a, b


def bode_ahuja():
    fig, a, _ = _bode([(0, "nada", {}, GRIS, "sin compensar", "-"), (5589.4e-12, "miller", {}, AZUL, "Miller, 5589 pF", "-"),
                       (5589.4e-12, "miller", {"RM": 50}, AZUL, "Miller y $R_M$ = 50 Ω", "--"), (1e-9, "ahuja", {}, NARANJA, "Ahuja, 1000 pF", "-")],
                      np.logspace(0, 8.3, 500), (-60, 115), (-460, -172))
    a.yaxis.set_major_locator(plt.MultipleLocator(40))
    return _listo(fig)


def bode_gmc():
    fig, a, b = _bode([(1e-9, "ahuja", {}, GRIS, "copia ideal", "--"), (1e-9, "ahuja", {"gmc": 0.1}, AGUA, "$g_{mc}$ = 100 mA/V", "-"),
                       (1e-9, "ahuja", {"gmc": 0.02}, AZUL, "$g_{mc}$ = 20 mA/V", "-"), (1e-9, "ahuja", {"gmc": 0.005}, NARANJA, "$g_{mc}$ = 5 mA/V", "-")],
                      np.logspace(4.5, 8, 500), (-50, 35), (-370, -172))
    b.text(4e4, -352, "límite", color=ROJO, fontsize=9)
    return _listo(fig)


def alimentacion():
    """Por qué Miller deja pasar el ruido de la fuente en alta frecuencia."""
    c = Analogico((-1.6, 14.4), (-1.0, 5.4), escala=0.56)
    for x, ah in ((0, False), (8.2, True)):
        c.texto(x + 2.4, 5.1, "Ahuja: $C_A$ va a X" if ah else "Miller: $C_M$ une compuerta y drenaje", weight="bold", color=NARANJA if ah else TINTA)
        c.cable((x + 1.4, 4.1), (x + 3.4, 4.1), lw=2.2), c.texto(x + 3.6, 4.1, "$V_{DD}$ + ruido", ha="left", color=ROJO, fontsize=9.5)
        c.cable((x + 2.4, 4.1), (x + 2.4, 3.6)), c.mos(x + 2.4, 3.0, "p", "$M_2$")
        c.cable((x + 1.6, 3.0), (x + 0.2, 3.0)), c.texto(x - 0.1, 3.0, "$V_1$", color=AZUL, ha="right")
        c.cable((x + 2.4, 2.4), (x + 2.4, 1.6)), c.ig(x + 2.4, 1.6, "", arriba=False)
        c.nudo(x + 2.4, 1.9), c.cable((x + 2.4, 1.9), (x + 3.6, 1.9)), c.borne(x + 3.67, 1.9), c.texto(x + 4.0, 1.9, "$V_o$", color=AZUL, ha="left")
        if ah:
            _cap_h(c, x + 0.4, x + 2.4, 1.9, "$C_A$"), c.borne(x + 0.33, 1.9), c.texto(x + 0.1, 1.9, "X", color=NARANJA, weight="bold", ha="right")
            c.texto(x + 2.4, -0.5, "la compuerta sigue a la fuente:\n$V_{GS}$ no cambia, el ruido no pasa", color=AGUA, fontsize=9)
        else:
            c.nudo(x + 0.9, 3.0), c.cable((x + 0.9, 3.0), (x + 0.9, 1.9), color=NARANJA), _cap_h(c, x + 0.9, x + 2.4, 1.9, "$C_M$", -0.45)
            c.texto(x + 2.4, -0.5, "arriba de $f_t$, $C_M$ es un corto:\n$M_2$ es un diodo y $V_o$ copia el ruido", color=ROJO, fontsize=9)
    return _fin()


# ---------------------------------------------------------------- slew rate: el origen
def origen():
    c = Analogico((-1.6, 11.6), (-1.6, 5.2), escala=0.6)
    bloque(c, 1.9, 4.2, 3.6, 0.9, "espejo de corriente")
    c.cable((0.7, 3.75), (0.7, 2.5), color=NARANJA, lw=2.4), c.npn(0.7, 1.8, "$Q_1$", NARANJA), c.cable((3.1, 3.75), (3.1, 2.5)), _npn_esp(c, 3.1, 1.8, "$Q_2$")
    c.texto(-0.55, 1.35, "conduce\ntodo", color=NARANJA, fontsize=9), c.texto(4.3, 1.35, "cortado", color=GRIS, fontsize=9)
    c.cable((0.7, 1.1), (0.7, 0.7), (1.9, 0.7), color=NARANJA, lw=2.4), c.cable((1.9, 0.7), (3.1, 0.7), (3.1, 1.1)), c.nudo(1.9, 0.7)
    c.ig(1.9, 0.7, "$I$", arriba=False, lado="der"), c.borne(-0.07, 1.8), c.borne(3.87, 1.8)
    c.nudo(3.1, 3.0), c.cable((3.1, 3.0), (6.6, 3.0)), c.corriente(4.0, 3.2, "$I$, como mucho", 1.2)
    c.nudo(6.0, 3.0), c.cable((6.0, 3.0), (6.0, 4.4), color=NARANJA), c.cable((9.2, 3.0), (9.2, 4.4), color=NARANJA), c.nudo(9.2, 3.0), _cap_h(c, 6.0, 9.2, 4.4, "$C_M$")
    bloque(c, 7.6, 3.0, 2.0, 1.0, "$-K$"), c.cable((8.6, 3.0), (10.6, 3.0)), c.borne(10.67, 3.0), c.texto(10.9, 3.35, "$V_o$", color=AZUL)
    c.texto(8.1, 1.4, r"$\left|\dfrac{dV_o}{dt}\right|_{máx} = \dfrac{I}{C_M}$", fontsize=14, color=NARANJA)
    return _fin()


def tanh_par():
    fig, ax = plt.subplots(figsize=(7.2, 3.2), layout="constrained")
    v = np.linspace(-250, 250, 500)
    ax.plot(v, np.tanh(v / 50), color=AZUL), ax.plot([-62, 62], [-1.24, 1.24], color=GRIS, ls="--", lw=1.2)
    ax.axvspan(-25, 25, color=AZUL_SUAVE, zorder=0)
    ax.text(0, -1.42, "zona lineal", ha="center", color=AZUL, fontsize=9), ax.text(70, 1.24, r"$g_{m1}v_d$", color=GRIS)
    ax.text(165, 0.35, "acá pedir más no da más:\nmanda el slew rate", color=NARANJA, ha="center", fontsize=9.5)
    ax.plot(v[v > 100], np.tanh(v[v > 100] / 50), color=NARANJA, lw=3), ax.plot(v[v < -100], np.tanh(v[v < -100] / 50), color=NARANJA, lw=3)
    ax.set(xlabel="$v_d$ entre las dos entradas [mV]", ylabel="corriente de salida / $I$", ylim=(-1.6, 1.5))
    _ejes_t(ax)
    return _listo(fig)


# ---------------------------------------------------------------- slew rate: las formas de onda
def senos():
    fig, ejes = plt.subplots(1, 3, figsize=(9.8, 3.1), sharey=True, layout="constrained")
    for ax, r, t in zip(ejes, (1.2, 0.8, 0.4), ("$SR$ = 1,2 · $2\\pi fA$\nno se entera", "$SR$ = 0,8 · $2\\pi fA$\nrecta y seno", "$SR$ = 0,4 · $2\\pi fA$\ntriangular")):
        x, u, y = seno_slew(r)
        x, u, y = x[8000:] - 2, u[8000:], y[8000:]
        ax.plot(x, u, color=GRIS, ls="--", lw=1.2, label="sin límite"), ax.plot(x, y, color=AZUL if r > 1 else NARANJA, label="salida")
        ax.set_title(t, fontsize=10), ax.set(xlabel="tiempo / período"), ax.xaxis.set_major_formatter(_coma)
    p = 0.4 * np.pi / 2
    ejes[2].axhline(p, color=ROJO, lw=0.9, ls=":"), ejes[2].text(1.98, p + 0.04, "$SR/4f$", color=ROJO, ha="right")
    ejes[0].set_ylabel("salida / $A$"), ejes[0].yaxis.set_major_formatter(_coma), ejes[0].set_ylim(-1.15, 1.3)
    return _listo(fig)


def limite_potencia(sr=0.5e6, gbw=1e6, vmax=10):
    """Amplitud máxima de salida contra frecuencia, para un seguidor."""
    f = np.logspace(2, 6.5, 300)
    fig, ax = plt.subplots(figsize=(7.2, 3.3), layout="constrained")
    y = np.minimum(vmax, sr / (2 * np.pi * f))
    ax.loglog(f, y, color=NARANJA), ax.fill_between(f, 0.01, y, color=AZUL_SUAVE)
    ax.axvline(gbw, color=GRIS, ls="--", lw=1.1), ax.text(1.15e6, 6, "$f_c$ = 1 MHz", color=GRIS, fontsize=9)
    fp = sr / (2 * np.pi * vmax)
    ax.plot(fp, vmax, "o", color=NARANJA), ax.text(fp * 1.2, 11.2, "7,96 kHz", color=NARANJA)
    ax.text(700, 0.4, "sin distorsión", color=AZUL, ha="center"), ax.text(1.4e5, 1.2, "$SR/2\\pi f$", color=NARANJA)
    ax.set(xlabel="frecuencia [Hz]", ylabel="amplitud de salida [V]", ylim=(0.03, 25)), _ejes_f(ax, sep=0)
    return _listo(fig)


def escalones(sr=0.5e6, fc=1e6):
    tau = 1 / (2 * np.pi * fc)
    fig, (a, b) = _lado(3.3, 9.8)
    t = np.linspace(0, 3e-6, 900)
    for ax, V, tit in ((a, 0.05, "Escalón de 50 mV: exponencial"), (b, 1.0, "Escalón de 1 V: recta y después exponencial")):
        ax.plot(t * 1e6, V * (1 - np.exp(-t / tau)), color=GRIS, ls="--", lw=1.2, label="sin límite")
        ax.plot(t * 1e6, escalon_slew(V, tau, sr, t), color=AZUL if V < 0.1 else NARANJA, label="salida")
        ax.set_title(tit), ax.set(xlabel="tiempo [µs]"), _ejes_t(ax)
    t1 = 1 / sr - tau
    b.plot(t1 * 1e6, sr * t1, "o", color=NARANJA), b.annotate("acá la exponencial ya pide\nmenos que $SR$ y retoma", (t1 * 1e6, sr * t1), xytext=(1.55, 0.42), color=NARANJA, fontsize=9, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=0.8))
    a.set_ylabel("$v_o$ [V]"), a.legend(fontsize=9, loc="lower right")
    return _listo(fig)


# ---------------------------------------------------------------- slew rate: dos amplificadores
def cascada():
    """El slew rate del primero, visto a la salida del segundo."""
    c = Analogico((-0.8, 13.6), (-1.6, 2.4), escala=0.6)
    bloque(c, 2.8, 0.6, 2.8, 1.3, "$A_1$ = 50", "$SR_1$ = 1 V/µs"), bloque(c, 8.4, 0.6, 2.8, 1.3, "$A_2$ = 25", "$SR_2$ = ?")
    c.cable((0, 0.6), (1.4, 0.6)), c.cable((4.2, 0.6), (7.0, 0.6)), c.cable((9.8, 0.6), (12.2, 0.6))
    c.borne(-0.07, 0.6), c.borne(12.27, 0.6), c.texto(5.6, 0.95, "$V_1$", color=AZUL), c.texto(12.4, 0.95, "$V_o$", color=AZUL)
    c.texto(5.6, 1.9, "acá: hasta 1 V/µs", color=NARANJA, fontsize=9.5), c.texto(11.6, 1.9, "acá: 1 · 25 = 25 V/µs", color=NARANJA, fontsize=9.5)
    c.flecha((6.4, -0.6), (10.6, -0.6), color=NARANJA, curva=0.18), c.texto(8.5, -1.35, "la segunda etapa también multiplica la pendiente por $A_2$", color=NARANJA, fontsize=9.5)
    return _fin()


def lazo_dos(caso):
    """Los circuitos de dos amplificadores: "a", "buffer", "simulacro", "clase" o "final"."""
    inv = caso in ("clase", "final", "simulacro")
    c = Analogico((-1.4, 13.4), (-1.6, 4.5), escala=0.56)
    u1 = {"a": "60 dB", "buffer": "60 dB", "clase": "60 dB", "final": "1100", "simulacro": "500"}[caso]
    u2 = {"a": "20 dB", "buffer": "20 dB", "clase": "40 dB", "final": "10", "simulacro": "$10^4$"}[caso]
    c.nudo(1.6, 2.0)
    if caso == "simulacro":
        ent, otra, s1 = c.ao(2.6, 1.6, "+", u1)
        c.cable((1.6, 2.0), ent), c.cable(otra, (2.3, 1.2), (2.3, 0.4), (4.4, 0.4), (4.4, 1.6)), c.nudo(4.4, 1.6)
    else:
        ent, otra, s1 = c.ao(2.6, 1.6, "−", u1)
        c.cable((1.6, 2.0), ent)
    if inv:
        r1 = {"clase": "50k", "final": "13,2k", "simulacro": "1k"}[caso]
        c.vg(0, 2.0, "$V_i$"), c.rh(0, 1.6, 2.0, r1)
        if caso != "simulacro":
            c.cable(otra, (2.3, 1.2), (2.3, 0.2)), c.gnd(2.3, 0.2)
    else:
        c.cable((1.6, 2.0), (0.4, 2.0)), c.ra_masa(0.4, 2.0, "10k", lado="izq"), c.cable(otra, (2.1, 1.2), (2.1, 0.8)), c.vg(2.1, 0.8, "$V_i$")
    X = 7.4
    if caso == "clase":
        c.rh(4.0, 6.0, 1.6, "$R_a$ 175k"), c.cable((6.0, 1.6), (6.6, 1.6)), c.nudo(6.3, 1.6), c.rv(6.3, 1.6, 0.2, "75k", GRIS, "izq"), c.gnd(6.3, 0.2)
    else:
        c.cable(s1, (6.0, 1.6)), c.cable((6.0, 1.6), (6.6, 1.6))
    if caso == "simulacro":
        e2, o2, s2 = c.ao(X, 1.2, "−", u2)
    else:
        e2, o2, s2 = c.ao(X, 1.2, "+", u2)
    c.cable((6.6, 1.6), e2)
    if caso == "buffer":
        c.cable(o2, (7.1, 0.8), (7.1, 0.0), (9.4, 0.0), (9.4, 1.2)), c.nudo(9.4, 1.2)
    else:
        c.cable(o2, (7.1, 0.8), (7.1, 0.3)), c.gnd(7.1, 0.3)
    c.cable(s2, (11.4, 1.2)), c.borne(11.47, 1.2), c.texto(11.8, 1.5, "$V_o$", color=AZUL), c.nudo(10.2, 1.2)
    r2 = {"a": "100k", "buffer": "100k", "clase": "60k", "final": "132k", "simulacro": "9k"}[caso]
    c.cable((1.6, 2.0), (1.6, 3.4)), c.cable((10.2, 1.2), (10.2, 3.4)), c.rh(1.6, 10.2, 3.4, r2)
    c.texto(5.0 if caso != "clase" else 4.25, 1.95 if caso != "clase" else 1.25, "$V_1$", color=NARANJA, fontsize=11)
    if caso == "clase":
        c.texto(6.35, 1.95, "$V_x$", color=NARANJA, fontsize=11)
        c.texto(3.3, -1.0, "$f_1$ = 10 kHz\n$SR_1$ = 1 V/µs", color=GRIS, fontsize=9), c.texto(8.4, -1.0, "$f_2$ = 100 kHz\n$SR_2$ = 10 V/µs", color=GRIS, fontsize=9)
        c.nudo(1.9, 2.0), c.rv(1.9, 2.0, 0.6, "75k", GRIS, "izq"), c.gnd(1.9, 0.6)
    if caso == "final":
        c.texto(3.3, -0.7, "$f_1$ = 1,5 MHz\n$SR_1$ = 20 000 V/s", color=GRIS, fontsize=9), c.texto(8.4, -0.7, "$f_2$ = 100 Hz\n$SR_2$ = 10 000 V/s", color=GRIS, fontsize=9)
    if caso == "simulacro":
        c.texto(3.3, -0.5, "$f_1$ = 100 Hz", color=GRIS, fontsize=9), c.texto(8.4, -0.5, "$f_2$ = 50 Hz", color=GRIS, fontsize=9)
    return _fin()


def reparto():
    """Amplitudes en V_1 y V_o del ejercicio de la recopilación, con y sin polos."""
    f = np.logspace(1, 5.3, 400)
    fig, (a, b) = _lado(3.4, 9.8)
    for ax, f1, f2, tit in ((a, np.inf, np.inf, "Sin polos"), (b, 1e4, 10.0, "Con $f_1$ = 10 kHz y $f_2$ = 10 Hz")):
        H, V1, _ = np.array([dos_bloques(x, 1000, 10, 1, 1 / 11, 11, f1, f2) for x in f]).T
        ax.loglog(f, 2 * H, color=AZUL, label="$V_o$"), ax.loglog(f, 2 * V1, color=NARANJA, label="$V_1$")
        ax.set_title(tit), ax.set(xlabel="frecuencia [Hz]", ylim=(0.05, 6000)), _ejes_f(ax, sep=0)
        for x in (1e3, 95e3):
            ax.axvline(x, color=GRIS, lw=0.8, ls=":")
    a.set_ylabel("amplitud [V] con $V_i$ = 2 V"), a.legend(fontsize=9)
    b.plot(1e3, 220.9, "o", color=NARANJA), b.text(800, 300, "220 V\na 1 kHz", color=NARANJA, fontsize=9, ha="right")
    return _listo(fig)


def clase_tiempo():
    fig, (a, b) = _lado(3.4, 9.8)
    for ax, Vi, tit in ((a, 1.5, "$V_i$ = 1,5 V: abajo del límite"), (b, 1.9, "$V_i$ = 1,9 V: arriba del límite")):
        t, v1, vo = simular_clase(Vi)
        u = t > t[-1] - 2.5 / 483e3
        x = (t[u] - t[u][0]) * 1e6
        ax.plot(x, vo[u], color=AZUL, label="$V_o$"), ax.plot(x, 6 * v1[u], color=NARANJA, label="$V_1$ (ampliada 6 veces)")
        ax.set_title(tit), ax.set(xlabel="tiempo [µs]"), _ejes_t(ax)
    a.set_ylabel("[V]"), a.set_ylim(-3.2, 2.2), a.legend(fontsize=9, loc="lower left")
    return _listo(fig)


def quien_limita():
    """Pregunta de final: los dos límites, medidos a la salida."""
    f = np.logspace(1, 5, 400)
    A2 = 10 / np.sqrt(1 + (f / 100)**2)
    fig, ax = plt.subplots(figsize=(7.4, 3.6), layout="constrained")
    ax.loglog(f, 2e4 * A2, color=NARANJA, label=r"$SR_1\cdot|A_2(f)|$"), ax.loglog(f, 1e4 + 0 * f, color=AZUL, label="$SR_2$")
    ax.loglog(f, np.minimum(1e4, 2e4 * A2), color=TINTA, lw=5, alpha=0.18, label="el que manda")
    ax.plot(1997.5, 1e4, "o", color=ROJO), ax.annotate("1997 Hz", (1997.5, 1e4), xytext=(2600, 1.8e4), color=ROJO)
    ax.text(100, 6.2e3, "limita $U_2$", color=AZUL, ha="center"), ax.text(9e3, 7e2, "limita $U_1$", color=NARANJA, ha="center")
    ax.set(xlabel="frecuencia [Hz]", ylabel="pendiente máxima de $V_o$ [V/s]", ylim=(1e2, 5e5)), _ejes_f(ax, sep=0)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}".replace(",", " ")), ax.legend(fontsize=9)
    return _listo(fig)
