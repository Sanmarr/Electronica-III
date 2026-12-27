"""Unidad 3: respuesta en frecuencia, estabilidad y compensación."""
import matplotlib.pyplot as plt
import numpy as np

from analogico import Analogico, _fin
from diagramas import bloque
from diagramas_u1 import _inversor, _no_inversor
from diagramas_u2 import _suma
from estilo import AGUA, AZUL, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA
from lazo import cerrado, dos_polos, escalon, ganancia, hoja, margen

ROJO = "#c0392b"


# ---------------------------------------------------------------- ayudas para los gráficos
def _hz(v, _=None):
    for u, n in ((1e9, " G"), (1e6, " M"), (1e3, " k")):
        if v >= u:
            return f"{v / u:g}{n}".replace(".", ",")
    return f"{v:g}".replace(".", ",")


def _coma(v, _=None):
    return f"{v:g}".replace(".", ",").replace("-", "−")


def _db(x):
    return 20 * np.log10(np.abs(x))


def _ejes_f(*ejes, sep=20):
    for ax in ejes:
        ax.set_xscale("log")
        ax.xaxis.set_major_formatter(_hz)
        ax.yaxis.set_major_formatter(_coma)
        if sep:
            ax.yaxis.set_major_locator(plt.MultipleLocator(sep))
        ax.minorticks_off()


def _ejes_t(*ejes):
    for ax in ejes:
        ax.xaxis.set_major_formatter(_coma), ax.yaxis.set_major_formatter(_coma)


def _dos(alto=5.2, comparte=True, prop=(1, 1), ancho=7.4):
    return plt.subplots(2, 1, figsize=(ancho, alto), sharex=comparte, height_ratios=prop, layout="constrained")


def _lado(alto=3.2, ancho=9.4):
    return plt.subplots(1, 2, figsize=(ancho, alto), layout="constrained")


def _fase(T):
    """Fase con el signo menos de la realimentación: arranca en -180."""
    return np.degrees(np.unwrap(np.angle(T))) - 180


def _listo(fig):
    plt.close(fig)
    return fig


# ---------------------------------------------------------------- un polo
def polo():
    f = np.logspace(0, 5, 500)
    H = 100 / (1 + 1j * f / 1e2)
    fig, (a, b) = _dos(4.4)
    a.plot(f, _db(H), color=AZUL)
    a.plot([1, 1e2, 1e5], [40, 40, -20], color=GRIS, ls="--", lw=1.2)
    a.plot(1e2, 40 - 3.01, "o", color=NARANJA), a.annotate("en el polo ya cayó 3 dB", (1e2, 37), xytext=(170, 41), color=NARANJA)
    a.text(4.2e3, 14, "−20 dB por década:\n10 veces más frecuencia,\n10 veces menos ganancia", color=GRIS, fontsize=9)
    a.set(ylabel="módulo [dB]", ylim=(-22, 50))
    b.plot(f, np.degrees(np.angle(H)), color=AZUL)
    b.plot([1, 10, 1e3, 1e5], [0, 0, -90, -90], color=GRIS, ls="--", lw=1.2)
    b.plot(1e2, -45, "o", color=NARANJA), b.text(140, -42, "−45° justo en el polo", color=NARANJA)
    b.text(12, -24, "una década antes, −5,7°", color=GRIS, fontsize=9, ha="right"), b.text(1.1e3, -73, "una década después, −84,3°", color=GRIS, fontsize=9)
    b.set(ylabel="fase [°]", xlabel="frecuencia [Hz]", ylim=(-98, 8))
    _ejes_f(a, b), b.yaxis.set_major_locator(plt.MultipleLocator(45))
    return _listo(fig)


def ganancia_banda():
    """|T| y ganancia cerrada para tres realimentadores, con Avol = 100 dB y f1 = 10 Hz."""
    f = np.logspace(0, 7, 700)
    fig, (a, b) = _dos(5.4)
    b.plot(f, _db(ganancia(f, 1e5, [10])), color=GRIS, ls="--", lw=1.2, label="$A_{vol}$, sin realimentar")
    for g, col in ((1, NARANJA), (10, AZUL), (100, AGUA)):
        T = ganancia(f, 1e5 / g, [10])
        a.plot(f, _db(T), color=col, label=f"ganancia {g}"), b.plot(f, _db(g * T / (1 + T)), color=col)
        for ax, y in ((a, 0), (b, _db(g))):
            ax.plot(1e6 / g, y, "o", color=col, ms=5)
        for ax in (a, b):
            ax.axvline(1e6 / g, color=col, lw=0.8, ls=":")
    a.axhline(0, color=GRIS, lw=1), a.set(ylabel="$|T|$ [dB]", ylim=(-22, 110)), a.legend(fontsize=9)
    a.text(1.3, 4, "acá $|T| = 1$: es el cruce", fontsize=9, color=GRIS)
    b.set(ylabel="$|V_o/V_i|$ [dB]", xlabel="frecuencia [Hz]", ylim=(-22, 110)), b.legend(fontsize=9)
    _ejes_f(a, b, sep=40)
    return _listo(fig)


# ---------------------------------------------------------------- por qué oscila
def vuelta_mala():
    """El lazo en continua y a la frecuencia donde el desfasaje llega a 180°."""
    c = Analogico((-1.2, 14.6), (-3.1, 1.7), escala=0.56)
    for x, t, sub, col in ((0, "En baja frecuencia", "lo que vuelve se RESTA", AZUL), (7.6, "Donde $A$ atrasa 180°", "lo que vuelve se SUMA", NARANJA)):
        c.texto(x + 2.8, 1.4, t, weight="bold")
        c.flecha((x - 0.8, 0), (x + 0.5, 0)), _suma(c, x + 0.8, 0), c.flecha((x + 1.1, 0), (x + 2.2, 0))
        bloque(c, x + 3.1, 0, 1.8, 1.0, "$A$", "" if x == 0 else "−180°")
        c.cable((x + 4.0, 0), (x + 5.6, 0)), c.flecha((x + 5.6, 0), (x + 6.2, 0)), c.nudo(x + 5.0, 0)
        c.cable((x + 5.0, 0), (x + 5.0, -1.8)), c.flecha((x + 5.0, -1.8), (x + 4.0, -1.8))
        bloque(c, x + 3.1, -1.8, 1.8, 1.0, r"$\beta$", relleno=NARANJA_SUAVE, borde=NARANJA)
        c.cable((x + 2.2, -1.8), (x + 0.8, -1.8)), c.flecha((x + 0.8, -1.8), (x + 0.8, -0.3))
        t = np.linspace(0, 2, 80)
        s = 1 if x == 0 else -1
        c.ax.plot(x - 0.95 + 0.45 * t, 0.62 + 0.28 * np.sin(np.pi * 2 * t), color=GRIS, lw=1.3)
        c.ax.plot(x - 0.95 + 0.45 * t, -1.35 + s * 0.28 * np.sin(np.pi * 2 * t), color=col, lw=1.6)
        c.texto(x + 2.8, -2.8, sub, color=col, weight="bold")
    return _fin()


def margenes(T0=150, polos=(1e2, 2e4, 2e5)):
    """Bode de un lazo de tres polos con PM y GM marcados."""
    from scipy.optimize import brentq
    f = np.logspace(1, 6.3, 800)
    T = ganancia(f, T0, polos)
    ft, pm = margen(T0, polos)
    fu = 10**brentq(lambda x: sum(np.degrees(np.arctan(10**x / p)) for p in polos) - 180, 3, 7)
    gm = -_db(ganancia(fu, T0, polos))
    fig, (a, b) = _dos(5.2)
    a.plot(f, _db(T), color=AZUL), a.axhline(0, color=GRIS, lw=1)
    b.plot(f, _fase(T), color=AZUL), b.axhline(-360, color=ROJO, lw=1, ls="--")
    for ax in (a, b):
        ax.axvline(ft, color=NARANJA, lw=1, ls=":"), ax.axvline(fu, color=AGUA, lw=1, ls=":")
    a.annotate("", (fu, 0), xytext=(fu, -gm), arrowprops=dict(arrowstyle="<->", color=AGUA, lw=2))
    a.text(fu * 1.15, 6, "margen de\nganancia, GM", color=AGUA, va="bottom")
    b.annotate("", (ft, -360), xytext=(ft, pm - 360), arrowprops=dict(arrowstyle="<->", color=NARANJA, lw=2))
    b.text(ft / 1.15, pm / 2 - 360, "margen de\nfase, PM", color=NARANJA, va="center", ha="right")
    a.text(ft / 1.1, 4, "$f_t$", color=NARANJA, ha="right", fontsize=11), b.text(12, -352, "−360°: lo que vuelve se suma", color=ROJO, fontsize=9)
    a.set(ylabel="$|T|$ [dB]", ylim=(-55, 62)), b.set(ylabel="fase de $T$ [°]", xlabel="frecuencia [Hz]", ylim=(-440, -170))
    _ejes_f(a, b), b.yaxis.set_major_locator(plt.MultipleLocator(90))
    return _listo(fig)


def tres_polos():
    polos = (1e4, 1e5, 1e6)
    fig, ejes = plt.subplots(1, 3, figsize=(9.6, 2.7), layout="constrained")
    t = np.linspace(0, 30e-6, 1500)
    for ax, T0, tit, col in zip(ejes, (30, 122.21, 180), ("$|T_0| = 30$: PM = 27°", "$|T_0| = 122$: PM = 0°", "$|T_0| = 180$: PM < 0"), (AZUL, NARANJA, ROJO)):
        ax.plot(t * 1e6, escalon(*cerrado(T0, polos), t), color=col, lw=1.6)
        ax.set_title(tit), ax.set(xlabel="tiempo [µs]"), ax.axhline(1, color=GRIS, lw=0.8, ls="--")
    ejes[2].set_ylim(-12, 14), ejes[0].set_ylabel("salida / valor final")
    _ejes_t(*ejes)
    return _listo(fig)


# ---------------------------------------------------------------- dos polos
def plano_s():
    fig, (a, b) = _lado(3.6)
    for ax in (a, b):
        ax.axhline(0, color=GRIS, lw=1), ax.axvline(0, color=GRIS, lw=1), ax.grid(False)
        ax.set(xlim=(-2.5, 0.9), ylim=(-1.9, 1.9), xticks=[], yticks=[], aspect="equal")
        ax.text(0.82, 0.1, r"$\sigma$", color=GRIS), ax.text(0.08, 1.68, r"$j\omega$", color=GRIS)
        for s in ax.spines.values():
            s.set_visible(False)
    a.set_title("Al subir $|T_0|$, los polos viajan")
    a.plot([-1.9, -0.3], [0, 0], "x", color=TINTA, ms=9, mew=2)
    a.text(-1.9, -0.28, r"$-\omega_2$", ha="center"), a.text(-0.3, -0.28, r"$-\omega_1$", ha="center")
    k = dict(arrowstyle="-|>", color=AZUL, lw=2)
    for p, q in (((-1.9, 0), (-1.2, 0)), ((-0.3, 0), (-1.0, 0)), ((-1.1, 0), (-1.1, 1.3)), ((-1.1, 0), (-1.1, -1.3))):
        a.annotate("", q, xytext=p, arrowprops=k)
    a.text(-1.2, 1.1, "primero se\njuntan, después\nse separan", fontsize=8.5, color=AZUL, ha="right"), a.text(-1.1, -1.65, r"$-(\omega_1+\omega_2)/2$", ha="center", fontsize=9)
    b.set_title("Qué se lee en el plano")
    p = (-1.1, 1.2)
    b.plot([p[0]] * 2, [p[1], -p[1]], "x", color=AZUL, ms=9, mew=2), b.plot([0, p[0]], [0, p[1]], color=NARANJA, lw=1.8)
    b.text(-0.42, 0.72, r"$\omega_n$: distancia" + "\nal origen", color=NARANJA, fontsize=9,
           bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    b.plot([p[0], p[0]], [0, p[1]], color=GRIS, lw=1, ls=":"), b.plot([p[0], 0], [p[1]] * 2, color=GRIS, lw=1, ls=":")
    b.text(0.05, p[1] - 0.05, r"$\omega_d$", color=GRIS), b.text(p[0], -0.27, r"$\xi\omega_n$", ha="center", color=GRIS)
    q = np.linspace(np.pi - np.arctan2(p[1], -p[0]), np.pi, 30)
    b.plot(0.42 * np.cos(q), 0.42 * np.sin(q), color=VIOLETA), b.text(-0.66, 0.14, r"$\alpha$", color=VIOLETA)
    b.text(-2.45, -1.7, r"$\xi = \cos\alpha$", color=VIOLETA, fontsize=11)
    return _listo(fig)


def familia():
    fig, (a, b) = _lado(3.4)
    f, t = np.logspace(-1, 1, 400), np.linspace(0, 4, 800)
    w = 2 * np.pi
    for xi, col in ((0.1, ROJO), (0.25, NARANJA), (0.5, VIOLETA), (0.7, AZUL), (1.0, AGUA)):
        a.plot(f, _db(1 / (1 - f**2 + 2j * xi * f)), color=col)
        b.plot(t, escalon([1.0], [1 / w**2, 2 * xi / w, 1.0], t), color=col, label=r"$\xi$ = " + _coma(xi))
    a.axhline(-3.01, color=GRIS, lw=0.8, ls="--"), a.text(0.105, -6.2, "−3 dB", color=GRIS, fontsize=9)
    a.set(xlabel="$f/f_n$", ylabel="ganancia, relativa a $H_0$ [dB]", ylim=(-30, 16)), _ejes_f(a, sep=10)
    b.set(xlabel="$t \\cdot f_n$", ylabel="salida / valor final"), b.legend(fontsize=9, ncols=2, loc="lower right"), _ejes_t(b)
    return _listo(fig)


def curvas_xi():
    fig, (a, b) = _lado(3.0)
    x = np.linspace(0.001, 0.999, 300)
    h = [hoja(v) for v in x]
    a.plot(x, [q["PM"] for q in h], color=AZUL), a.plot([0, 0.75], [0, 75], color=NARANJA, ls="--", lw=1.4)
    a.text(0.42, 71, r"PM $\approx 100\,\xi$", color=NARANJA, ha="right"), a.set(xlabel=r"$\xi$", ylabel="margen de fase [°]", ylim=(0, 90))
    b.plot(x, [100 * (q["Mpt"] - 1) for q in h], color=AZUL)
    b.plot([0.69, 0.69, 0], [0, 5, 5], color=NARANJA, ls=":", lw=1.4), b.text(0.71, 8, "5 %: ξ = 0,69", color=NARANJA)
    b.set(xlabel=r"$\xi$", ylabel="sobrepico al escalón [%]", ylim=(0, 100))
    _ejes_t(a, b)
    return _listo(fig)


# ---------------------------------------------------------------- el circuito de la recopilación
def rec_7(cf=False, inversor=True):
    """Ejercicios 7 y 9 de la recopilación: dos etapas en modelo de señal, realimentadas."""
    c = Analogico((-1.2, 14.4), (-0.6 if inversor else -1.4, 4.6 if cf else 3.5), escala=0.56)
    y = 1.8
    if inversor:
        c.vg(0, y, "$V_i$"), c.rh(0, 1.8, y, "$R_i$ 20k")
    else:
        c.gnd(0, y - 1.2), c.cable((0, y - 1.2), (0, y)), c.rh(0, 1.8, y, "$R_i$ 20k")
    c.cable((1.8, y), (2.5, y)), c.nudo(1.8, y), c.borne(2.57, y), c.texto(2.55, y + 0.3, "$v^-$", color=GRIS)
    if not inversor:
        c.borne(2.57, 0.5), c.texto(2.55, 0.85, "$v^+$", color=GRIS)
        c.cable((2.5, 0.5), (2.0, 0.5), (2.0, 0.2)), c.vg(2.0, 0.2, "$V_i$")
    ctl = r"$G_a\,v^-$" if inversor else r"$G_a\,v_d$"
    if not inversor:
        c.texto(4.6, -0.4, "$v_d = v^- - v^+$", color=AZUL, fontsize=9.5)
    c.rombo(4.6, y - 0.4, ctl, "i", AZUL, lado="izq"), c.cable((4.6, y - 0.4), (4.6, y), (7.0, y))
    c.nudo(5.4, y), c.rv(5.4, y, 0.2, "$R_a$"), c.gnd(5.4, 0.2)
    c.cable((7.0, y), (7.0, y - 0.4)), c.capacitor(7.0, y - 1.0, "$C_a$"), c.gnd(7.0, y - 1.6), c.texto(6.2, y + 0.3, "$V_a$", color=AZUL)
    c.cable((7.0, y - 0.4), (7.0, y))
    c.rombo(9.2, y - 0.4, r"$G_b\,V_a$", "i", AZUL, lado="izq", arriba=True), c.cable((9.2, y - 0.4), (9.2, y), (12.0, y))
    c.nudo(9.8, y), c.rv(9.8, y, 0.2, "$R_b$"), c.gnd(9.8, 0.2)
    c.nudo(11.2, y), c.cable((11.2, y), (11.2, y - 0.4)), c.capacitor(11.2, y - 1.0, "$C_b$"), c.gnd(11.2, y - 1.6)
    bloque(c, 12.6, y, 1.2, 0.8, "×1"), c.cable((13.2, y), (14.0, y)), c.borne(14.07, y), c.texto(14.05, y - 0.35, "$V_o$", color=AZUL)
    c.nudo(13.6, y), c.cable((1.8, y), (1.8, y + 1.2)), c.cable((13.6, y), (13.6, y + 1.2)), c.rh(1.8, 13.6, y + 1.2, "$R_f$ 60k")
    if cf:
        c.cable((1.8, y + 1.2), (1.8, y + 2.2)), c.cable((13.6, y + 1.2), (13.6, y + 2.2)), c.nudo(1.8, y + 1.2), c.nudo(13.6, y + 1.2)
        c.cable((1.8, y + 2.2), (7.63, y + 2.2), color=NARANJA), c.cable((7.77, y + 2.2), (13.6, y + 2.2), color=NARANJA)
        for d in (-0.07, 0.07):
            c.cable((7.7 + d, y + 1.96), (7.7 + d, y + 2.44), lw=2.4, color=NARANJA)
        c.texto(8.0, y + 2.45, "$C$", color=NARANJA, ha="left")
    return _fin()


ORIG = (4000, (100.0, 1e5))


def original():
    """H(f) y el escalón del circuito sin compensar, con los valores marcados."""
    fig, (a, b) = _lado(3.6, 9.8)
    f, t = np.logspace(3.5, 6.2, 500), np.linspace(0, 20e-6, 1500)
    T0, p = ORIG
    fn, xi = dos_polos(T0, *p)
    h = hoja(xi, fn)
    T = ganancia(f, T0, p)
    a.plot(f, _db(3 * T / (1 + T)), color=AZUL), a.plot([10**3.5, fn, 10**6.2], [9.54, 9.54, 9.54 - 40 * np.log10(10**6.2 / fn)], color=GRIS, ls="--", lw=1.1)
    fp = fn * np.sqrt(1 - 2 * xi**2)
    a.plot(fp, 9.54 + _db(h["Mpf"]), "o", color=NARANJA), a.text(fp / 1.15, 17, "$H_0 M_{pf}$: 6,19\n(15,8 dB)", color=NARANJA, ha="right", fontsize=9)
    a.plot(h["fc"], 6.53, "o", color=AGUA), a.text(h["fc"] * 1.1, 7, "$f_c$ = 297 kHz", color=AGUA, fontsize=9)
    a.plot(fn, 9.54, "o", color=GRIS), a.text(fn / 1.1, -4, "$f_n$ = 200 kHz\n(quiebre de la\nasíntota)", color=GRIS, ha="right", fontsize=9), a.plot([fn, fn], [-8, 9.54], color=GRIS, lw=0.8, ls=":")
    a.text(3.6e3, 11, "$H_0$: 3 (9,54 dB)", fontsize=9), a.set(xlabel="frecuencia [Hz]", ylabel="$|V_o/V_i|$ [dB]", ylim=(-30, 22)), _ejes_f(a, sep=10)
    b.plot(t * 1e6, -3 * escalon(*cerrado(T0, p), t), color=AZUL), b.axhline(-3, color=GRIS, lw=0.8, ls="--")
    b.plot(2.58, -3 * 1.444, "o", color=NARANJA), b.text(3.1, -4.42, "−4,33 en 2,58 µs (44 % de más)", color=NARANJA, fontsize=9, va="center")
    b.set(xlabel="tiempo [µs]", ylabel="$v_o$ con escalón de 1 V [V]", ylim=(-4.8, 0.2)), _ejes_t(b)
    return _listo(fig)


def _bode_comp(casos, rango=(0, 6.5), yl=(-30, 80)):
    f = np.logspace(*rango, 700)
    fig, (a, b) = _dos(5.2)
    for T0, polos, ceros, col, lab, ls in casos:
        T = ganancia(f, T0, polos, ceros)
        ft, pm = margen(T0, polos, ceros)
        a.plot(f, _db(T), color=col, ls=ls, label=lab), b.plot(f, _fase(T), color=col, ls=ls)
        a.plot(ft, 0, "o", color=col, ms=5), b.plot(ft, pm - 360, "o", color=col, ms=5)
        izq = col == GRIS
        b.text(ft / 1.15 if izq else ft * 1.15, pm - (363 if izq else 357), f"{pm:.0f}°", color=col, va="top" if izq else "bottom", ha="right" if izq else "left")
    a.axhline(0, color=GRIS, lw=1), b.axhline(-360, color=ROJO, lw=1, ls="--")
    a.set(ylabel="$|T|$ [dB]", ylim=yl), b.set(ylabel="fase de $T$ [°]", xlabel="frecuencia [Hz]", ylim=(-370, -172)), a.legend(fontsize=9)
    _ejes_f(a, b), b.yaxis.set_major_locator(plt.MultipleLocator(90))
    return a, b, fig


def perillas():
    """Las tres formas de llegar al mismo amortiguamiento."""
    *_, fig = _bode_comp([(4000, (100, 1e5), (), GRIS, "original", "-"), (525, (100, 1e5), (), NARANJA, "bajar $|T_0|$", "-"),
                          (4000, (13.12, 1e5), (), AZUL, "bajar $f_1$", "-"), (4000, (100, 7.62e5), (), AGUA, "subir $f_2$", "-")])
    return _listo(fig)


def antes_despues():
    fig, ax = plt.subplots(figsize=(7.2, 3.0), layout="constrained")
    t = np.linspace(0, 20e-6, 1500)
    ax.plot(t * 1e6, escalon(*cerrado(*ORIG), t), color=GRIS, label="original")
    ax.plot(t * 1e6, escalon(*cerrado(4000, (13.12, 1e5)), t), color=AZUL, label="$|T_0|$ o $f_1$ bajados (salen iguales)")
    ax.plot(t * 1e6, escalon(*cerrado(4000, (100, 7.62e5)), t), color=AGUA, label="$f_2$ subida")
    ax.axhline(1, color=GRIS, lw=0.8, ls="--"), ax.set(xlabel="tiempo [µs]", ylabel="salida / valor final"), ax.legend(fontsize=9), _ejes_t(ax)
    return _listo(fig)


def donde_van():
    """Resistencia en serie con la salida y capacitor externo en el nodo del polo."""
    c = Analogico((-1.2, 15.0), (-2.0, 3.4), escala=0.56)
    c.texto(2.6, 3.1, "Bajar $A_0$: $R$ a la salida, ADENTRO del lazo", weight="bold", fontsize=9.5)
    mas, men, sal = c.ao(1.4, 1.6, "+")
    c.vg(0, 1.6, "$V_i$"), c.cable((0, 1.6), (0, 2.0), mas)
    c.rh(2.8, 4.4, 1.6, "$R$", NARANJA), c.cable((4.4, 1.6), (6.0, 1.6)), c.borne(6.07, 1.6), c.texto(6.05, 1.95, "$V_o$", color=AZUL), c.nudo(4.8, 1.6)
    c.cable(men, (1.0, 1.2), (1.0, 0.1)), c.nudo(1.0, 0.1), c.ra_masa(1.0, 0.1, "$R_1$", lado="izq"), c.rh(1.0, 4.8, 0.1, "$R_2$"), c.cable((4.8, 0.1), (4.8, 1.6))
    x = 8.4
    c.texto(x + 2.8, 3.1, "Bajar $f_1$: $C_{ext}$ en el nodo del polo", weight="bold", fontsize=9.5)
    c.rombo(x, 1.6, "", "i", AZUL), c.cable((x, 1.6), (x, 2.0), (x + 4.6, 2.0))
    c.nudo(x + 1.2, 2.0), c.rv(x + 1.2, 2.0, 0.4, "$R_{int}$"), c.gnd(x + 1.2, 0.4)
    c.nudo(x + 2.8, 2.0), c.cable((x + 2.8, 2.0), (x + 2.8, 1.8)), c.capacitor(x + 2.8, 1.2, "$C_{int}$"), c.gnd(x + 2.8, 0.6)
    c.cable((x + 4.6, 2.0), (x + 4.6, 1.8), color=NARANJA), c.capacitor(x + 4.6, 1.2, "$C_{ext}$", NARANJA), c.gnd(x + 4.6, 0.6)
    return _fin()


# ---------------------------------------------------------------- Miller
def dos_etapas(modo="cm"):
    """Dos etapas en señal. modo: 'cm' (con C_M), 'rm' (C_M y R_M), 'cero' (la corriente del cero)."""
    c = Analogico((-1.6, 10.2), (-0.9, 4.0), escala=0.58)
    y = 1.8
    c.rombo(0, y - 0.2, r"$g_{m1}v_d$", "i", AZUL, lado="izq"), c.cable((0, y - 0.2), (0, y), (3.2, y)), c.texto(0.7, y + 0.3, "$V_1$", color=AZUL)
    c.nudo(1.4, y), c.rv(1.4, y, 0.4, "$R_1$"), c.gnd(1.4, 0.4)
    c.nudo(3.2, y), c.cable((3.2, y), (3.2, y - 0.2)), c.capacitor(3.2, y - 0.8, "$C_1$"), c.gnd(3.2, y - 1.4)
    c.rombo(5.8, y - 0.2, r"$g_{m2}V_1$", "i", AZUL, lado="izq"), c.cable((5.8, y - 0.2), (5.8, y), (9.4, y)), c.borne(9.47, y), c.texto(9.5, y + 0.33, "$V_o$", color=AZUL)
    c.nudo(6.9, y), c.rv(6.9, y, 0.4, "$R_2$"), c.gnd(6.9, 0.4)
    c.nudo(8.5, y), c.cable((8.5, y), (8.5, y - 0.2)), c.capacitor(8.5, y - 0.8, "$C_2$"), c.gnd(8.5, y - 1.4)
    h = y + 1.3
    c.cable((3.2, y), (3.2, h), color=NARANJA), c.cable((5.8, y), (5.8, h), color=NARANJA), c.nudo(5.8, y)
    if modo == "rm":
        c.rh(3.2, 4.6, h, "$R_M$", NARANJA)
    a = 4.6 if modo == "rm" else 3.2
    m = (a + 5.8) / 2
    c.cable((a, h), (m - 0.07, h), color=NARANJA), c.cable((m + 0.07, h), (5.8, h), color=NARANJA)
    for d in (-0.07, 0.07):
        c.cable((m + d, h - 0.24), (m + d, h + 0.24), lw=2.4, color=NARANJA)
    c.texto(m, h + 0.45, "$C_M$", color=NARANJA)
    if modo == "cero":
        c.corriente(3.6, h - 0.42, "", 0.7, color=ROJO), c.texto(3.95, h - 0.75, "$sC_MV_1$", color=ROJO, fontsize=9.5)
        c.texto(8.4, h - 0.1, "si todo lo que llega por $C_M$\nse lo lleva la fuente, $V_o = 0$", color=ROJO, fontsize=9)
    return _fin()


def miller():
    """Un capacitor entre entrada y salida de una ganancia -K, y sus dos equivalentes a masa."""
    c = Analogico((-1.2, 13.6), (-1.5, 3.0), escala=0.56)
    for x, eq in ((0, False), (7.6, True)):
        c.cable((x, 0.6), (x + 1.6, 0.6)), bloque(c, x + 2.5, 0.6, 1.8, 1.0, "$-K$"), c.cable((x + 3.4, 0.6), (x + 5.0, 0.6))
        c.borne(x - 0.07, 0.6), c.borne(x + 5.07, 0.6), c.texto(x - 0.1, 0.95, "$V_1$", color=AZUL), c.texto(x + 5.1, 0.95, "$-KV_1$", color=AZUL)
        if eq:
            for xx, t in ((x + 0.8, "$C(1+K)$"), (x + 4.2, r"$C(1+\frac{1}{K})$")):
                c.nudo(xx, 0.6), c.capacitor(xx, 0.0, "", NARANJA), c.gnd(xx, -0.6), c.texto(xx, -1.2, t, color=NARANJA)
        else:
            c.nudo(x + 0.8, 0.6), c.nudo(x + 4.2, 0.6), c.cable((x + 0.8, 0.6), (x + 0.8, 1.9), color=NARANJA), c.cable((x + 4.2, 0.6), (x + 4.2, 1.9), color=NARANJA)
            _cap_color(c, x + 0.8, x + 4.2, 1.9, "$C$")
    c.texto(6.3, 0.6, r"$\equiv$", fontsize=18)
    return _fin()


def separar_polos(CM=1549e-12):
    """Bode con y sin C_M para el ejercicio 8, con sus polos exactos."""
    R1, R2, g1, g2 = 3019.4, 7317.1, 40e-3, 80e-3
    C1, C2 = 91.7e-12, 206e-12
    f = np.logspace(0.5, 9, 900)
    s = 2j * np.pi * f

    def T(cm, rm=0.0):
        ym = s * cm / (1 + s * cm * rm)
        a, b = 1 / R1 + s * C1 + ym, 1 / R2 + s * C2 + ym
        return g1 * (g2 - ym) / (a * b + ym * (g2 - ym))
    fig, (a, b) = _dos(5.4)
    for cm, rm, col, lab, ls in ((3e-12, 0, GRIS, "sin compensar (solo $C_{\\mu8}$ = 3 pF)", "-"), (CM, 0, NARANJA, "con $C_M$ = 1,55 nF", "-"),
                                 (CM, 12.5, AZUL, "con $C_M$ y $R_M$ = 12,5 Ω", "--")):
        q = T(cm, rm)
        a.plot(f, _db(q), color=col, ls=ls, label=lab)
        fa = _fase(q)
        b.plot(f, fa, color=col, ls=ls)
        i = np.argmax(np.abs(q) < 1)
        a.plot(f[i], 0, "o", color=col, ms=5), b.plot(f[i], fa[i], "o", color=col, ms=5)
    a.axhline(0, color=GRIS, lw=1), b.axhline(-360, color=ROJO, lw=1, ls="--"), a.legend(fontsize=9)
    a.set(ylabel="$|T|$ [dB]", ylim=(-50, 110)), b.set(ylabel="fase de $T$ [°]", xlabel="frecuencia [Hz]", ylim=(-460, -172))
    a.annotate("", (120, 88), xytext=(1.8e4, 88), arrowprops=dict(arrowstyle="-|>", color=VIOLETA, lw=1.8)), a.text(2.6e5, 92, "$f_1$ baja", color=VIOLETA)
    a.annotate("", (3.4e7, -36), xytext=(2.3e6, -36), arrowprops=dict(arrowstyle="-|>", color=VIOLETA, lw=1.8)), a.text(1.6e6, -36, "$f_2$ sube", color=VIOLETA, ha="right", va="center")
    b.text(3.2, -352, "sin margen", color=ROJO, fontsize=9)
    _ejes_f(a, b, sep=40), b.yaxis.set_major_locator(plt.MultipleLocator(90))
    return _listo(fig)


def _pnp(c, x, y, nombre="", espejo=False, lado=None):
    """Emisor arriba (x, y + 0.7), colector abajo (x, y - 0.7), base (x -+ 0.7, y)."""
    s = 1 if espejo else -1
    c.cable((x + s * 0.7, y), (x + s * 0.25, y)), c.cable((x + s * 0.25, y + 0.32), (x + s * 0.25, y - 0.32), lw=2.6)
    c.cable((x, y + 0.36), (x, y + 0.7)), c.flecha((x, y + 0.38), (x + s * 0.24, y + 0.13))
    c.cable((x + s * 0.25, y - 0.13), (x, y - 0.36), (x, y - 0.7))
    c.texto(x - s * 0.14, y, nombre, ha="left" if s < 0 else "right", fontsize=9, color=GRIS)


def _npn_esp(c, x, y, nombre=""):
    """NPN con la base a la derecha."""
    c.cable((x + 0.7, y), (x + 0.25, y)), c.cable((x + 0.25, y + 0.32), (x + 0.25, y - 0.32), lw=2.6)
    c.cable((x + 0.25, y + 0.13), (x, y + 0.36), (x, y + 0.7)), c.cable((x, y - 0.36), (x, y - 0.7))
    c.flecha((x + 0.25, y - 0.13), (x - 0.01, y - 0.38)), c.texto(x - 0.14, y, nombre, ha="right", fontsize=9, color=GRIS)


def rec_8():
    c = Analogico((-1.0, 12.4), (-0.8, 8.2), escala=0.56)
    c.cable((0.4, 7.4), (8.6, 7.4), lw=2.2), c.texto(4.5, 7.75, "15 V")
    c.cable((0.4, 7.4), (0.4, 5.4)), c.ig(0.4, 5.4, "2 mA", masa=False, arriba=False), c.cable((0.4, 4.2), (0.4, 1.4))
    c.nudo(0.4, 1.4), c.cable((0.4, 1.4), (1.1, 1.4), (1.1, 0.7))
    _npn_esp(c, 0.4, 0.7, "$Q_5$"), c.gnd(0.4, 0), c.nudo(1.1, 0.7)
    _pnp(c, 3.0, 6.3, "$Q_3$", espejo=True), _pnp(c, 5.6, 6.3, "$Q_4$")
    c.cable((3.0, 7.0), (3.0, 7.4)), c.cable((5.6, 7.0), (5.6, 7.4)), c.nudo(3.0, 7.4), c.nudo(5.6, 7.4)
    c.cable((3.7, 6.3), (4.9, 6.3)), c.nudo(4.1, 6.3), c.cable((4.1, 6.3), (4.1, 5.4), (3.0, 5.4)), c.nudo(3.0, 5.4)
    c.cable((3.0, 5.6), (3.0, 4.3)), c.cable((5.6, 5.6), (5.6, 4.3))
    c.npn(3.0, 3.6, "$Q_1$"), _npn_esp(c, 5.6, 3.6, "$Q_2$")
    c.borne(2.23, 3.6), c.texto(1.9, 3.6, "−", fontsize=13, color=NARANJA), c.borne(6.37, 3.6), c.texto(6.7, 3.6, "+", fontsize=13, color=NARANJA)
    c.cable((3.0, 2.9), (3.0, 2.5), (5.6, 2.5), (5.6, 2.9)), c.nudo(4.3, 2.5), c.cable((4.3, 2.5), (4.3, 1.4))
    c.npn(4.3, 0.7, "$Q_6$"), c.gnd(4.3, 0), c.cable((1.1, 0.7), (3.6, 0.7))
    _pnp(c, 8.6, 5.4, "$Q_8$"), c.cable((8.6, 6.1), (8.6, 7.4)), c.cable((5.6, 5.4), (7.9, 5.4)), c.nudo(5.6, 5.4), c.texto(6.6, 5.7, "$V_1$", color=AZUL)
    c.cable((8.6, 4.7), (8.6, 1.4)), c.npn(8.6, 0.7, "$Q_7$"), c.gnd(8.6, 0)
    c.cable((3.6, 0.7), (3.6, -0.55), (7.4, -0.55), (7.4, 0.7), (7.9, 0.7)), c.nudo(3.6, 0.7)
    c.nudo(8.6, 3.3), c.cable((8.6, 3.3), (11.8, 3.3)), c.borne(11.87, 3.3), c.texto(11.85, 3.65, "$V_o$", color=AZUL)
    c.nudo(9.8, 3.3), c.capacitor(9.8, 2.7, "$C_L$"), c.texto(10.15, 2.35, "200p", fontsize=8.5, ha="left", color=GRIS), c.gnd(9.8, 2.1), c.nudo(11.2, 3.3), c.rv(11.2, 3.3, 2.1, "$R_L$ 10k"), c.gnd(11.2, 2.1)
    # capacitor de compensación
    c.cable((7.2, 5.4), (7.2, 4.0), (7.73, 4.0), color=NARANJA), c.cable((7.87, 4.0), (8.6, 4.0), color=NARANJA), c.nudo(7.2, 5.4, NARANJA), c.nudo(8.6, 4.0, NARANJA)
    for d in (-0.07, 0.07):
        c.cable((7.8 + d, 3.76), (7.8 + d, 4.24), lw=2.4, color=NARANJA)
    c.texto(7.8, 3.5, "$C_M$", color=NARANJA)
    return _fin()


# ---------------------------------------------------------------- compensación en el realimentador
def _cap_color(c, x1, x2, y, nombre):
    xm = (x1 + x2) / 2
    c.cable((x1, y), (xm - 0.07, y), color=NARANJA), c.cable((xm + 0.07, y), (x2, y), color=NARANJA)
    for d in (-0.07, 0.07):
        c.cable((xm + d, y - 0.24), (xm + d, y + 0.24), lw=2.4, color=NARANJA)
    c.texto(xm, y + 0.42, nombre, color=NARANJA)


def con_capacitor():
    c = Analogico((-1.2, 15.2), (-1.9, 4.6), escala=0.56)
    c.texto(2.8, 4.3, "Inversor", weight="bold"), _inversor(c, 0, 0, rg="$R_1$", rf="$R_2$")
    c.cable((1.8, 2.6), (1.8, 3.4), color=NARANJA), c.cable((4.4, 2.6), (4.4, 3.4), color=NARANJA), _cap_color(c, 1.8, 4.4, 3.4, "$C$"), c.nudo(1.8, 2.6), c.nudo(4.4, 2.6)
    x = 8.4
    c.texto(x + 2.8, 4.3, "No inversor", weight="bold"), _no_inversor(c, x, 0.8, rg=None)
    c.cable((x + 1.6, 1.0), (x + 2.0, 1.0)), c.cable((x + 2.1, 1.0), (x + 2.1, 0), color=NARANJA), c.cable((x + 3.9, 1.0), (x + 3.9, 0), color=NARANJA)
    c.nudo(x + 2.1, 1.0), c.nudo(x + 3.9, 1.0), _cap_color(c, x + 2.1, x + 3.9, 0, ""), c.texto(x + 3.3, -0.35, "$C$", color=NARANJA)
    return _fin()


def beta_y_ganancia(R1=20e3, R2=60e3, C=89.3e-12):
    """Lo que hace C en el lazo (igual en los dos) y en 1/beta (distinto)."""
    fz, fp = 1 / (2 * np.pi * R2 * C), 1 / (2 * np.pi * R1 * R2 / (R1 + R2) * C)
    f = np.logspace(3, 7, 500)
    fig, (a, b) = _lado(3.3)
    a.plot(f, _db((1 + 1j * f / fz) / (1 + 1j * f / fp)), color=VIOLETA), a.plot([1e3, fz, fp, 1e7], [0, 0, 12.04, 12.04], color=GRIS, ls="--", lw=1.1)
    a.set_title("Lo que multiplica a $T$: igual en los dos")
    b.plot(f, _db(3 / (1 + 1j * f / fz)), color=AZUL, label="inversor: sigue bajando"), b.plot(f, _db(4 * (1 + 1j * f / fp) / (1 + 1j * f / fz)), color=NARANJA, label="no inversor: se queda en 1")
    b.set_title("Ganancia ideal, con $|T|$ infinita"), b.legend(fontsize=9, loc="lower left")
    for ax in (a, b):
        ax.axvline(fz, color=GRIS, lw=0.8, ls=":"), ax.axvline(fp, color=GRIS, lw=0.8, ls=":")
        ax.set(xlabel="frecuencia [Hz]")
    a.text(fz / 1.15, 9, "$f_z$", ha="right"), a.text(fp * 1.15, 4, "$f_p$"), a.set(ylabel="[dB]", ylim=(-2, 14)), b.set(ylabel="[dB]", ylim=(-36, 16))
    _ejes_f(a, b, sep=0)
    return _listo(fig)


def _con_c(C, R1=20e3, R2=60e3):
    return 1 / (2 * np.pi * R2 * C), 1 / (2 * np.pi * (R1 * R2 / (R1 + R2)) * C)


def bode_casos():
    casos = [(4000, (100, 1e5), (), GRIS, "sin $C$", "-")]
    for C, col, lab in ((14.1e-12, AGUA, "caso II: $C$ = 14,1 pF"), (89.3e-12, NARANJA, "caso I: $C$ = 89,3 pF")):
        fz, fp = _con_c(C)
        casos.append((4000, (100, 1e5, fp), (fz,), col, lab, "-"))
    *_, fig = _bode_comp(casos, (2.5, 6.8), (-40, 65))
    return _listo(fig)


def casos_escalon():
    fig, (a, b) = _lado(3.4, 9.8)
    for ax, tmax, inv in ((a, 40e-6, True), (b, 40e-6, False)):
        t = np.linspace(0, tmax, 6000)
        ax.plot(t * 1e6, escalon(*cerrado(*ORIG), t), color=GRIS, lw=1.3, label="sin $C$")
        for C, col, lab in ((14.1e-12, AGUA, "caso II: 14,1 pF"), (89.3e-12, NARANJA, "caso I: 89,3 pF")):
            fz, fp = _con_c(C)
            ax.plot(t * 1e6, escalon(*cerrado(4000, (100, 1e5, fp), (fz,), num=() if inv else (fp,)), t), color=col, lw=1.8, label=lab)
        ax.set(xlabel="tiempo [µs]", ylim=(0, 1.5)), ax.set_title("Inversor" if inv else "No inversor"), _ejes_t(ax)
    a.set_ylabel("salida / valor final"), a.legend(fontsize=9, loc="lower right")
    b.annotate("arranca de un salto:\nel $C$ es un corto", (0.6, 0.27), xytext=(9, 0.18), color=NARANJA, fontsize=9, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=0.8))
    return _listo(fig)


def decidir():
    """Qué compensación elegir."""
    c = Analogico((-0.2, 15.2), (-0.3, 5.6), escala=0.6)
    bloque(c, 7.5, 4.9, 5.6, 1.0, "¿Podés tocar el amplificador?")
    for x, t, s in ((3.4, "sí", "adentro del lazo"), (11.6, "no", "solo la red")):
        c.flecha((7.5 + (-1.6 if x < 7 else 1.6), 4.4), (x, 3.55)), c.texto((7.5 + x) / 2 + (-1.0 if x < 7 else 1.0), 4.2, t, weight="bold", color=NARANJA)
    bloque(c, 3.4, 3.0, 5.4, 1.1, "¿Te sobra $|T_0|$?", "si no, no la bajes"), bloque(c, 11.6, 3.0, 5.8, 1.1, "¿Qué importa más?", "$C$ en paralelo con $R_2$")
    for x, xx, t, u in ((3.4, 1.55, "Por ganancia", "sobra y es simple"), (3.4, 5.35, "Por polo o Miller", "conserva $|T_0|$"), (11.6, 9.75, "Caso I", "sin sobrepico, lento"), (11.6, 13.45, "Caso II", "rápido, algo de pico")):
        c.flecha((x + (-0.8 if xx < x else 0.8), 2.45), (xx, 1.45)), bloque(c, xx, 0.85, 3.4, 1.15, t, u, NARANJA_SUAVE, NARANJA)
    return _fin()
