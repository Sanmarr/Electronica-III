"""Unidad 7: etapas de salida."""
import matplotlib.pyplot as plt
import numpy as np

import salidas as S
from diagramas import bloque
from diagramas_u3 import ROJO, _coma, _ejes_t, _lado, _listo
from estilo import AGUA, AZUL, AZUL_SUAVE, GRIS, NARANJA, NARANJA_SUAVE, TINTA
from placa import Placa, _fin


def _carga(c, x1, x2, y, nombre="$R_L$", h=1.4):
    """Línea de salida desde x1, con la carga a masa en x2."""
    c.cable((x1, y), (x2 + .5, y)), c.borne(x2 + .57, y), c.texto(x2 + .6, y + .33, "$V_o$", color=AZUL)
    c.nudo(x2, y), c.rv(x2, y, y - h, nombre), c.gnd(x2, y - h)


def _mult(c, x, y1, y2, ra, rb, tipo="npn", nombre="", color=TINTA):
    """Multiplicador de V_BE entre y1 (arriba) e y2."""
    ym = (y1 + y2) / 2
    c.cable((x, y1), (x, ym + .7), color=color), c.cable((x, y2), (x, ym - .7), color=color), c.q(x, ym, tipo, nombre, color=color)
    a, b, xr = y1 - .25, y2 + .25, x - .8
    c.cable((x, a), (xr, a), color=color), c.cable((x, b), (xr, b), color=color), c.cable((xr, ym), (x - .7, ym), color=color)
    for p in ((x, a), (x, b), (xr, ym)):
        c.nudo(*p, color=color)
    c.rv(xr, a, ym, ra, color, "izq"), c.rv(xr, ym, b, rb, color, "izq")


# ---------------------------------------------------------------- clases
def clases():
    """Corriente de un transistor en cada clase."""
    t = np.linspace(0, 4 * np.pi, 800)
    fig, ax = plt.subplots(1, 3, figsize=(10, 2.7), layout="constrained", sharey=True)
    for a, n, i, s in zip(ax, ("Clase A", "Clase AB", "Clase B"), (1 + .9 * np.sin(t), np.maximum(0, .15 + 1.6 * np.sin(t)), np.maximum(0, 1.7 * np.sin(t))),
                          ("conduce los 360°", "un poco más de 180°", "180°")):
        a.fill_between(t, i, color=AZUL_SUAVE), a.plot(t, i, color=AZUL), a.axhline(0, color=GRIS, lw=1)
        a.set_title(n), a.set(xticks=[], yticks=[], xlabel=s, ylim=(-.15, 2.1))
    q = ax[0].axhline(1, color=NARANJA, ls="--", lw=1.2)
    del q
    ax[0].text(.2, 1.08, "$I_{CQ}$", color=NARANJA), ax[1].axhline(.15, color=NARANJA, ls="--", lw=1.2), ax[1].text(4.0, .22, "$I_{CQ}$", color=NARANJA)
    ax[0].set_ylabel("$i_C$")
    return _listo(fig)


def tres_a():
    """Las tres etapas clase A."""
    c = Placa((-.6, 12.4), (-.3, 6.6), escala=.62)
    for x0, k in ((0, 0), (4.5, 1), (9, 2)):
        x = x0 + 1.2
        c.alim(x, 5.6, "$+V_{CC}$"), c.cable((x, .5), (x, .5))
        if k == 0:
            c.rv(x, 5.6, 3.9, "$R_C$", lado="izq"), c.q(x, 2.4), c.cable((x, 3.9), (x, 3.1)), c.cable((x, 1.7), (x, .7)), c.nudo(x, 3.5), _carga(c, x, x + 1.3, 3.5)
            c.cable((x - .7, 2.4), (x - 1.0, 2.4)), c.borne(x - 1.07, 2.4), c.texto(x - 1.07, 2.75, "$V_i$")
        else:
            c.q(x, 4.4), c.cable((x, 5.1), (x, 5.6)), c.cable((x, 3.7), (x, 2.5)), c.nudo(x, 3.2), _carga(c, x, x + 1.3, 3.2)
            c.cable((x - .7, 4.4), (x - 1.0, 4.4)), c.borne(x - 1.07, 4.4), c.texto(x - 1.07, 4.75, "$V_i$")
            if k == 1:
                c.rv(x, 2.5, .7, "$R_E$", lado="izq")
            else:
                c.fi(x, 2.5, .7, "$I_{CQ}$", "izq")
        c.cable((x - .26, .7), (x + .26, .7), lw=2.2), c.texto(x, .4, "$-V_{CC}$", fontsize=9.5)
        c.texto(x + .3, 6.3, ("6,25 %", "6,25 %", "25 %")[k], color=NARANJA, weight="bold")
    return _fin()


def par_b(diodos=False, re=False):
    """Seguidor complementario: clase B o AB con diodos."""
    c = Placa((-1.4, 6.2), (-.4, 7.4), escala=.62)
    x = 3.2
    c.riel(0, 4.4, 7.0, "$+V_{CC}$"), c.riel(0, 4.4, 0, "$-V_{CC}$")
    c.q(x, 5.4, "npn", "$Q_1$"), c.cable((x, 6.1), (x, 7)), c.nudo(x, 7), c.q(x, 1.6, "pnp", "$Q_2$"), c.cable((x, .9), (x, 0)), c.nudo(x, 0)
    if re:
        c.rv(x, 4.7, 3.5, "$R_e$", NARANJA), c.rv(x, 3.5, 2.3, "$R_e$", NARANJA)
    else:
        c.cable((x, 4.7), (x, 2.3))
    c.nudo(x, 3.5), _carga(c, x, 5.0, 3.5)
    if diodos:
        c.fi(1.0, 7, 5.4, "$I$", "izq"), c.nudo(1.0, 7), c.cable((1.0, 5.4), (2.5, 5.4)), c.nudo(1.0, 5.4), c.diodo(1.0, 5.4, 3.5, "$D_1$", "izq", NARANJA), c.diodo(1.0, 3.5, 1.6, "$D_2$", "izq", NARANJA)
        c.cable((1.0, 1.6), (2.5, 1.6)), c.nudo(1.0, 1.6), c.q(1.0, .75, "npn", "$Q_3$"), c.cable((1.0, 1.6), (1.0, 1.45)), c.cable((1.0, .05), (1.0, 0)), c.nudo(1.0, 0), c.borne(.23, .75), c.texto(-.1, .75, "$V_i$")
        c.tension(1.55, 1.8, 5.2, "", lado="der"), c.texto(1.7, 5.7, "1,4 V", color=NARANJA, fontsize=9.5)
    else:
        c.cable((2.5, 5.4), (1.4, 5.4), (1.4, 1.6), (2.5, 1.6)), c.nudo(1.4, 3.5), c.cable((1.4, 3.5), (.4, 3.5)), c.borne(.33, 3.5), c.texto(.3, 3.85, "$V_i$")
        c.corriente(3.85, 6.6, "", 0, -.8, color=ROJO), c.corriente(3.85, 1.3, "", 0, -.8, color=AZUL), c.corriente(4.0, 3.75, "", .6, color=ROJO), c.corriente(4.6, 3.25, "", -.6, color=AZUL)
    return _fin()


def cruce():
    """Cruce por cero, simulado."""
    t = np.linspace(0, 1.5, 241)
    fig, (a, b) = _lado(3.4, 9.8)
    v = 3 * np.sin(2 * np.pi * t)
    a.plot(t, v, color=GRIS, ls="--", lw=1.2, label="entrada")
    for kw, col, lab in ((dict(), ROJO, "clase B sola"), (dict(polar=1.4), AZUL, "clase AB")):
        a.plot(t, [S.seguidor_b(x, **kw)["o"] for x in v], color=col, label=lab)
    a.set(xlabel="tiempo [ms]", ylabel="$V_o$ [V]", ylim=(-3.4, 4.9)), a.set_title("Sin realimentar"), a.legend(ncol=3, fontsize=8.5, loc="upper center")
    r = [S.seguidor_b(x, lazo=True) for x in v]
    b.plot(t, [s["o"] for s in r], color=ROJO, label="salida"), b.plot(t, [s["m"] for s in r], color=NARANJA, label="salida del operacional", lw=1.4)
    b.set(xlabel="tiempo [ms]", ylim=(-4.4, 5.4)), b.set_title("Clase B dentro del lazo"), b.legend(ncol=2, fontsize=8.5, loc="upper center")
    b.annotate("salto de 1,4 V", (.5, 0), xytext=(.62, 2.0), color=NARANJA, fontsize=9, arrowprops=dict(arrowstyle="->", color=NARANJA))
    _ejes_t(a, b)
    return _listo(fig)


def potencia():
    """Balance de una clase B."""
    x = np.linspace(0, 1, 200)
    pl, pf, pq = S.potencias(x, 1, 1)
    fig, (a, b) = _lado(3.5, 9.8)
    for y, col, lab in ((pf, GRIS, "entregan las fuentes"), (pl, AZUL, "llega a la carga"), (pq, NARANJA, "calienta los dos transistores")):
        a.plot(x, y / .5, color=col, label=lab)
    a.plot(2 / np.pi, .405, "o", color=NARANJA), a.annotate("máximo: 0,41\nen $\\hat V_o = 0{,}64\\,V_{CC}$", (2 / np.pi, .405), xytext=(.70, .08), color=NARANJA, fontsize=9)
    a.set(xlabel="$\\hat V_o / V_{CC}$", ylabel="potencia / $\\dfrac{V_{CC}^2}{2R_L}$", ylim=(0, 1.45), xlim=(0, 1.02)), a.legend(fontsize=9)
    b.plot(x, 100 * np.pi / 4 * x, color=AZUL, label="clase B"), b.plot(x, 25 * x**2, color=NARANJA, label="clase A, seguidor con fuente")
    b.text(.99, 81, "78,5 %", color=AZUL, ha="right"), b.text(.99, 28, "25 %", color=NARANJA, ha="right")
    b.set(xlabel="$\\hat V_o / V_{CC}$", ylabel="rendimiento [%]", ylim=(0, 100), xlim=(0, 1.02)), b.legend(fontsize=9, loc="upper left")
    _ejes_t(a, b)
    return _listo(fig)


def multiplicador():
    c = Placa((-2.6, 6.0), (-.3, 5.1), escala=.64)
    c.fi(1.6, 5.0, 3.8, "$I$", "izq"), _mult(c, 1.6, 3.8, .9, "$R_a$", "$R_b$", "npn", "", NARANJA), c.cable((1.6, .9), (1.6, .2)), c.flecha((1.6, .5), (1.6, 0))
    c.tension(2.4, .95, 3.75, "  $V_{BE}\\left(1 + \\dfrac{R_a}{R_b}\\right)$"), c.texto(-.55, 1.75, "0,7 V en $R_b$", color=GRIS, fontsize=9, ha="right")
    return _fin()


def termico():
    """Corriente de reposo con la temperatura, a polarización fija."""
    from scipy.optimize import brentq
    T = np.linspace(25, 105, 60)
    fig, ax = plt.subplots(figsize=(7.2, 3.4), layout="constrained")
    for re, col in ((0, ROJO), (.5, NARANJA), (1, AZUL), (2.5, AGUA)):
        def f(i, t, re=re):
            vt = .025 * (t + 273) / 298
            return .7 - 2e-3 * (t - 25) + vt * np.log(i / .05) + re * (i - .05) - .7
        y = [brentq(f, 1e-6, 1e6, args=(t,)) for t in T]
        ax.plot(T, 1e3 * np.array(y), color=col)
        j = np.argmin(abs(np.array(y) - .55)) if y[-1] > .56 else -1
        ax.text(T[j] + (.8 if j == -1 else 1.2), 1e3 * y[j], f"$R_e$ = {_coma(re)} Ω", color=col, va="center", fontsize=9)
    ax.set(xlabel="temperatura de juntura [°C]", ylabel="corriente de reposo [mA]", ylim=(0, 600), xlim=(25, 119)), _ejes_t(ax)
    return _listo(fig)


def compuestos():
    """Darlington y Sziklai."""
    c = Placa((-.8, 11.2), (-.6, 5.2), escala=.62)
    for x, n in ((0, "Darlington"), (6, "Sziklai")):
        c.texto(x + 2, 4.9, n, weight="bold")
        c.borne(x + .03, 3.2), c.texto(x - .1, 3.55, "$i_b$", color=NARANJA), c.cable((x + .1, 3.2), (x + .8, 3.2)), c.q(x + 1.5, 3.2, "npn", "")
    c.cable((1.5, 2.5), (1.5, 1.9), (2.3, 1.9)), c.q(3.0, 1.9, "npn", ""), c.cable((1.5, 3.9), (1.5, 4.3), (3.0, 4.3), (3.0, 2.6)), c.cable((3.0, 1.2), (3.0, .5)), c.borne(3.0, .43), c.nudo(3.0, 4.3), c.cable((3.0, 4.3), (3.0, 4.6))
    c.texto(1.6, -.05, "$i_o = (h_1{+}1)(h_2{+}1)\\,i_b$\n2 $V_{BE}$ de entrada a salida", fontsize=9, color=GRIS)
    c.cable((7.5, 3.9), (7.5, 4.0), (8.3, 4.0)), c.q(9.0, 4.0, "pnp", ""), c.cable((9.0, 4.7), (9.0, 4.9)), c.cable((7.5, 2.5), (7.5, 1.4), (9.0, 1.4)), c.cable((9.0, 3.3), (9.0, .5)), c.nudo(9.0, 1.4), c.borne(9.0, .43)
    c.texto(8.0, -.05, "$i_o = (h_1 + 1 + h_1h_2)\\,i_b$\n1 $V_{BE}$ de entrada a salida", fontsize=9, color=GRIS)
    return _fin()


def dos_limites():
    """Las dos preguntas de cada semiciclo."""
    c = Placa((-1.8, 11.6), (-.3, 7.6), escala=.6)
    x = 2.4
    c.riel(0, 4.4, 7.0, "$+V_{CC}$"), c.fi(.9, 7, 5.2, "$I$", "izq"), c.nudo(.9, 7), c.cable((.9, 5.2), (1.7, 5.2)), c.nudo(.9, 5.2), c.cable((.9, 5.2), (.9, 4.3)), c.texto(.9, 4.1, "···", color=GRIS)
    c.q(x, 5.2, "npn", "$Q_1$"), c.cable((x, 5.9), (x, 7)), c.nudo(x, 7), c.rv(x, 4.5, 3.0, "$R_e$"), c.nudo(x, 3.0), _carga(c, x, 4.2, 3.0), c.cable((x, 3.0), (x, 1.6)), c.texto(x, 1.4, "···", color=GRIS)
    c.corriente(1.05, 4.95, "$I_{B,máx}$", .5, color=ROJO, sep=-.28), c.tension(.25, 5.3, 6.9, "$V_{sat}$", lado="izq"), c.texto(3.2, 4.75, "$V_e$", color=NARANJA), c.nudo(x, 4.5, NARANJA)
    bloque(c, 8.6, 5.7, 5.6, 1.9, relleno=NARANJA_SUAVE, borde=NARANJA), c.texto(8.6, 6.3, "1. ¿Hasta dónde sube el nodo?", weight="bold"), c.texto(8.6, 5.45, "bajar desde el riel: saturaciones y $V_{BE}$\n$V_e = V_{CC} - V_{sat} - V_{BE}$", fontsize=9)
    bloque(c, 8.6, 3.3, 5.6, 1.9, relleno=AZUL_SUAVE, borde=AZUL), c.texto(8.6, 3.9, "2. ¿Alcanza la corriente de base?", weight="bold"), c.texto(8.6, 3.05, "multiplicarla por la ganancia\n$V_e = I_{B,máx}(h_{fe}{+}1)(R_e + R_L)$", fontsize=9)
    c.texto(8.6, 1.5, "manda la menor de las dos;\nal final, $\\hat V_o = V_e\\dfrac{R_L}{R_L + R_e}$", weight="bold")
    return _fin()


# ---------------------------------------------------------------- circuitos de clase y de finales
def _par_bajo(c, x1, x2, y, n1, n2, tipo="npn", tail=None):
    """Par con los emisores juntos."""
    c.q(x1, y, tipo, n1), c.q(x2, y, tipo, n2, True)
    s = -1 if tipo == "npn" else 1
    c.cable((x1, y + s * .7), (x2, y + s * .7)), c.nudo((x1 + x2) / 2, y + s * .7)


def limites2():
    c = Placa((-.9, 12.4), (-.3, 9.4), escala=.6)
    c.riel(1.2, 10.2, 9, "8 V"), c.riel(1.2, 10.2, 0, "−8 V")
    _par_bajo(c, 1.6, 3.6, 6.5, "$Q_3$", "$Q_4$", "pnp"), c.fi(2.6, 9, 7.2, "2 mA", "izq"), c.nudo(2.6, 9), c.borne(.43, 6.5), c.cable((.5, 6.5), (.9, 6.5)), c.texto(.4, 6.85, "$V_i$")
    c.cable((1.6, 5.8), (1.6, 1.9)), c.rv(1.6, 1.9, 0, "$R_1$ 636", lado="izq"), c.nudo(1.6, 1.9), c.nudo(1.6, 0), c.cable((1.6, 1.9), (3.44, 1.9)), c.salto(3.6, 1.9), c.cable((3.76, 1.9), (6.5, 1.9)), c.cable((3.6, 5.8), (3.6, 0)), c.nudo(3.6, 0)
    c.nudo(4.6, 6.5), c.cable((4.3, 6.5), (4.6, 6.5)), c.rv(4.6, 6.5, 4.9, "1k", lado="der"), c.capacitor(4.6, 4.3, "$C_1$"), c.gnd(4.6, 3.7), c.rh(4.6, 6.4, 6.5, "20k"), c.cable((6.4, 6.5), (6.4, 5.6), (7.04, 5.6)), c.salto(7.2, 5.6), c.cable((7.36, 5.6), (9.6, 5.6))
    c.rv(7.2, 9, 7.4, "$R_3$ 60", lado="izq"), c.nudo(7.2, 9), c.nudo(7.2, 7.4), c.cable((7.2, 7.4), (8.9, 7.4)), c.diodo(7.2, 7.4, 5.9, "$D_1$"), c.cable((7.2, 5.9), (7.2, 5.3)), c.diodo(7.2, 5.3, 3.8, "$D_2$"), c.nudo(7.2, 3.8), c.cable((7.2, 3.8), (8.9, 3.8))
    c.cable((7.2, 3.8), (7.2, 2.6)), c.q(7.2, 1.9, "npn", "$Q_5$"), c.cable((7.2, 1.2), (7.2, 0)), c.nudo(7.2, 0)
    c.q(9.6, 7.4, "npn", "$Q_1$"), c.cable((9.6, 8.1), (9.6, 9)), c.nudo(9.6, 9), c.rv(9.6, 6.7, 5.6, "1"), c.rv(9.6, 5.6, 4.5, "1"), c.q(9.6, 3.8, "pnp", "$Q_2$"), c.cable((9.6, 3.1), (9.6, 0)), c.nudo(9.6, 0), c.nudo(9.6, 5.6), _carga(c, 9.6, 11.3, 5.6, "8")
    return _fin()


def final_ab():
    c = Placa((-1.6, 13.0), (-1.6, 10.4), escala=.58)
    c.riel(1.9, 11.0, 10, "23 V"), c.riel(1.9, 11.0, -1.2, "−23 V")
    _par_bajo(c, 2.3, 3.9, 6.2, "$Q_9$", "$Q_8$"), c.cable((2.3, 6.9), (2.3, 10)), c.nudo(2.3, 10), c.rv(3.9, 10, 8.6, "636"), c.nudo(3.9, 10), c.cable((3.9, 8.6), (3.9, 6.9)), c.nudo(3.9, 8.6), c.cable((3.9, 8.6), (6.3, 8.6)), c.cable((4.6, 6.2), (4.9, 6.2), (4.9, 5.9)), c.gnd(4.9, 5.9)
    c.fi(3.1, 5.5, 3.7, "2 mA", "izq"), c.cable((2.84, 3.7), (3.36, 3.7), lw=2.2), c.texto(3.1, 3.4, "−23 V", fontsize=9)
    c.rh(-.6, 1.1, 6.2, "1k"), c.borne(-.67, 6.2), c.texto(-.7, 6.55, "$V_i$"), c.cable((1.1, 6.2), (1.6, 6.2)), c.nudo(1.1, 6.2), c.rv(1.1, 6.2, 4.4, "20k", lado="izq"), c.borne(1.1, 4.33), c.texto(1.1, 4.0, "$V_o$", color=AZUL)
    c.q(7, 8.6, "pnp", "$Q_7$"), c.cable((7, 9.3), (7, 10)), c.nudo(7, 10), c.cable((7, 7.9), (7, 7.5)), c.nudo(7, 7.5), _mult(c, 7, 7.5, 2.5, "$R_3$ 1k", "$R_4$ 3k", "pnp", "$Q_5$"), c.nudo(7, 2.5)
    c.cable((7, 7.5), (8.2, 7.5)), c.q(8.9, 7.5, "npn", "$Q_3$"), c.cable((8.9, 8.2), (8.9, 10)), c.nudo(8.9, 10), c.cable((8.9, 6.8), (9.6, 6.8)), c.q(10.3, 6.8, "npn", "$Q_1$"), c.cable((10.3, 7.5), (10.3, 10)), c.nudo(10.3, 10)
    c.rv(10.3, 6.1, 5.0, "2,5"), c.rv(10.3, 5.0, 3.9, "2,5"), c.nudo(10.3, 5.0), _carga(c, 10.3, 11.9, 5.0, "10")
    c.cable((7, 2.5), (8.2, 2.5)), c.q(8.9, 2.5, "pnp", "$Q_4$"), c.cable((8.9, 3.2), (9.6, 3.2)), c.q(10.3, 3.2, "pnp", "$Q_2$"), c.cable((10.3, 2.5), (10.3, -1.2)), c.cable((8.9, 1.8), (8.9, -1.2)), c.nudo(8.9, -1.2), c.nudo(10.3, -1.2)
    c.cable((7, 2.5), (7, 2.1)), c.q(7, 1.4, "npn", "$Q_6$"), c.rv(7, .7, -1.2, "1785"), c.nudo(7, -1.2), c.cable((6.3, 1.4), (5.2, 1.4)), c.nudo(5.2, 1.4), c.rh(3.6, 5.2, 1.4, "10k"), c.gnd(3.6, 1.4)
    for k in range(3):
        c.diodo(5.2, 1.4 - .867 * k, 1.4 - .867 * (k + 1), "")
    c.nudo(5.2, -1.2)
    return _fin()


def ab_operacional():
    c = Placa((-1.8, 10.8), (-.3, 9.4), escala=.6)
    c.riel(4.4, 9.6, 9, "15 V"), c.riel(4.4, 9.6, 0, "−15 V")
    a, b, o = c.ao(1.4, 7.0, "−", "$U_1$")
    c.cable(o, (4.3, 7.0)), c.cable(a, (.6, 7.4)), c.borne(.53, 7.4), c.texto(.4, 7.75, "$V_i$"), c.cable(b, (.6, 6.6), (.6, 5.2)), c.nudo(.6, 5.2), c.rv(.6, 5.2, 3.6, "500", lado="izq"), c.gnd(.6, 3.6)
    c.rh(.6, 2.6, 5.2, "10k ∥ 100 pF"), c.borne(2.67, 5.2), c.texto(2.95, 5.2, "$V_o$", color=AZUL, ha="left")
    c.rv(5, 9, 7.7, "28,8", lado="izq"), c.nudo(5, 9), c.q(5, 7.0, "pnp", "$Q_4$"), c.cable((5, 6.3), (5, 6.0)), c.nudo(5, 6), c.cable((5, 6), (6.5, 6)), c.diodo(5, 6, 4.5, "$D_1$", "izq"), c.diodo(5, 4.5, 3, "$D_2$", "izq"), c.nudo(5, 3), c.cable((5, 3), (6.5, 3)), c.rv(5, 3, 0, "$R_2$ 177,5", lado="izq"), c.nudo(5, 0)
    c.q(7.2, 6, "npn", "$Q_2$"), c.cable((7.2, 6.7), (7.2, 7.2)), c.nudo(7.2, 7.2), c.rv(7.2, 9, 7.2, "14", lado="izq"), c.nudo(7.2, 9), c.cable((7.2, 7.2), (8.3, 7.2)), c.q(9, 7.2, "pnp", "$Q_3$"), c.cable((9, 7.9), (9, 9)), c.nudo(9, 9), c.cable((9, 6.5), (9, 4.9)), c.nudo(9, 4.9)
    c.cable((7.2, 5.3), (7.2, 4.9)), c.nudo(7.2, 4.9), c.cable((7.2, 4.9), (9, 4.9)), _carga(c, 9, 9.7, 4.9, "10"), c.rv(7.2, 4.9, 3.7, "$R_e$ 1"), c.q(7.2, 3, "pnp", "$Q_1$"), c.cable((7.2, 2.3), (7.2, 0)), c.nudo(7.2, 0)
    return _fin()


def limites4():
    c = Placa((-.9, 12.6), (-.4, 10.4), escala=.58)
    c.riel(1.0, 10.8, 10, "15 V"), c.riel(1.0, 10.8, 0, "−15 V")
    c.q(1.4, 9.0, "pnp", "$Q_4$", True), c.q(2.8, 9.0, "pnp", "$Q_5$"), c.nudo(2.1, 9), c.cable((2.1, 9), (2.1, 8.1), (1.4, 8.1)), c.nudo(1.4, 8.1)
    for x in (1.4, 2.8):
        c.cable((x, 9.7), (x, 10)), c.nudo(x, 10), c.cable((x, 8.3), (x, 6.3))
    _par_bajo(c, 1.4, 2.8, 5.6, "$Q_6$", "$Q_7$"), c.fi(2.1, 4.9, 0, "$2I$"), c.nudo(2.1, 0), c.cable((.7, 5.6), (.4, 5.6)), c.borne(.33, 5.6), c.texto(.3, 5.95, "$V_i$"), c.borne(3.57, 5.6), c.texto(3.6, 5.15, "$V_o/10$", color=AZUL, fontsize=9)
    c.nudo(2.8, 7.6), c.cable((2.8, 7.6), (4.24, 7.6)), c.salto(4.4, 7.6), c.cable((4.56, 7.6), (4.9, 7.6)), c.paso(5.6, 7.6, "pnp", "$Q_{12}$"), c.cable((6.3, 7.6), (8.4, 7.6)), c.nudo(7.4, 7.6)
    c.rv(4.4, 10, 8.0, "$R_3$ 300", NARANJA), c.nudo(4.4, 10), c.cable((4.4, 8.0), (4.4, 6.2)), c.nudo(4.4, 6.2), c.cable((5.6, 6.8), (5.6, 6.2), (4.4, 6.2)), c.rv(4.4, 6.2, 3.6, "$R_4$ 1600", NARANJA), c.fi(4.4, 3.6, 0, "$I$"), c.nudo(4.4, 0)
    _mult(c, 7.4, 7.6, 2.9, "1k", "1k", "pnp", ""), c.nudo(7.4, 2.9), c.fi(7.4, 2.9, 0, "$I$"), c.nudo(7.4, 0), c.cable((7.4, 2.9), (9.6, 2.9))
    c.q(9.1, 7.6, "npn", "$Q_3$"), c.cable((9.1, 8.3), (9.1, 8.9), (9.6, 8.9)), c.q(10.3, 8.9, "pnp", "$Q_1$"), c.cable((10.3, 9.6), (10.3, 10)), c.nudo(10.3, 10), c.cable((10.3, 8.2), (10.3, 6.9)), c.cable((9.1, 6.9), (10.3, 6.9)), c.nudo(10.3, 6.9)
    c.rv(10.3, 6.9, 5.4, "1"), c.rv(10.3, 5.4, 3.6, "1"), c.nudo(10.3, 5.4), _carga(c, 10.3, 11.5, 5.4, "10"), c.q(10.3, 2.9, "pnp", "$Q_2$"), c.cable((10.3, 2.2), (10.3, 0)), c.nudo(10.3, 0)
    return _fin()


def final24():
    """Con las entradas del par ya corregidas."""
    c = Placa((-.9, 12.2), (-.4, 10.4), escala=.58)
    c.riel(1.0, 10.2, 10, "15 V"), c.riel(1.0, 10.2, 0, "−15 V")
    _par_bajo(c, 1.4, 2.8, 5.3, "$Q_1$", "$Q_2$"), c.cable((1.4, 6.0), (1.4, 10)), c.nudo(1.4, 10), c.rv(2.8, 10, 8.2, "300k"), c.nudo(2.8, 10), c.cable((2.8, 8.2), (2.8, 6.0)), c.nudo(2.8, 8.2), c.cable((2.8, 8.2), (4.7, 8.2)), c.fi(2.1, 4.6, 0, "15,5 µA", "der"), c.nudo(2.1, 0)
    c.cable((.7, 5.3), (.4, 5.3)), c.borne(.33, 5.3), c.texto(.15, 5.65, "$V_o$ por\n22k y 1k", color=NARANJA, fontsize=8.5), c.cable((3.5, 5.3), (3.8, 5.3)), c.borne(3.87, 5.3), c.texto(4.1, 5.3, "$V_i$", color=NARANJA, ha="left")
    c.q(5.4, 8.2, "pnp", "$Q_4$"), c.cable((5.4, 8.9), (5.4, 10)), c.nudo(5.4, 10), c.cable((5.4, 7.5), (5.4, 7.2)), c.nudo(5.4, 7.2), c.cable((5.4, 7.2), (7.2, 7.2)), c.diodo(5.4, 7.2, 5.3, "$D_1$"), c.diodo(5.4, 5.3, 3.4, "$D_2$"), c.nudo(5.4, 3.4), c.cable((5.4, 3.4), (7.2, 3.4)), c.rv(5.4, 3.4, 0, "$R_3$ 8,25k"), c.nudo(5.4, 0)
    c.q(7.9, 7.2, "npn", "$Q_5$"), c.cable((7.9, 7.9), (7.9, 10)), c.nudo(7.9, 10), c.rv(7.9, 6.5, 5.3, "2"), c.nudo(7.9, 5.3), c.cable((7.9, 5.3), (7.9, 4.1)), c.q(7.9, 3.4, "pnp", "$Q_6$"), c.cable((7.9, 2.7), (7.9, 2.0)), c.nudo(7.9, 2), c.rv(7.9, 2, 0, "14", lado="izq"), c.nudo(7.9, 0)
    c.cable((7.9, 2), (8.9, 2)), c.q(9.6, 2, "npn", "$Q_7$"), c.cable((9.6, 1.3), (9.6, 0)), c.nudo(9.6, 0), c.cable((9.6, 2.7), (9.6, 5.3)), c.nudo(9.6, 5.3), c.cable((7.9, 5.3), (9.6, 5.3)), _carga(c, 9.6, 11.0, 5.3, "10")
    return _fin()


def clase_b20():
    c = Placa((-2.2, 10.6), (-.4, 8.4), escala=.6)
    c.riel(5.0, 8.0, 8, "20 V"), c.riel(4.6, 8.0, 0, "−20 V")
    a, b, o = c.ao(.6, 6.0, "−", "$U_1$")
    c.cable(o, (2.9, 6)), c.cable(a, (-.4, 6.4)), c.borne(-.47, 6.4), c.texto(-.6, 6.4, "$V_o$ por\n7k y 2k", color=AZUL, ha="right", fontsize=9), c.cable(b, (-.4, 5.6)), c.borne(-.47, 5.6), c.texto(-.6, 5.6, "$V_g$", ha="right")
    c.paso(3.6, 6, "pnp", "$Q_6$"), c.nudo(3.6, 5.2), c.rv(3.6, 5.2, 3.6, "3826"), c.gnd(3.6, 3.6), c.rh(1.8, 3.6, 5.0 + .2, "", ), c.texto(2.7, 4.85, "1k", fontsize=9.5), c.borne(1.73, 5.2), c.texto(1.5, 4.9, "20 V", fontsize=9)
    c.cable((4.3, 6), (6.9, 6)), c.nudo(5.4, 6), c.rv(5.4, 6, 1.9, "$R_4$ 151", NARANJA), c.nudo(5.4, 1.9), c.fi(5.4, 1.9, 0, "13,9 mA", "izq"), c.nudo(5.4, 0), c.cable((5.4, 1.9), (5.8, 1.9)), c.q(6.5, 1.9, "pnp", "$Q_2$"), c.cable((6.5, 1.2), (6.5, 0)), c.nudo(6.5, 0), c.cable((6.5, 2.6), (6.9, 2.6)), c.q(7.6, 2.6, "pnp", "$Q_3$"), c.cable((7.6, 1.9), (7.6, 0)), c.nudo(7.6, 0)
    c.q(7.6, 6, "npn", "$Q_1$"), c.cable((7.6, 6.7), (7.6, 8)), c.nudo(7.6, 8), c.rv(7.6, 5.3, 4.3, "1"), c.rv(7.6, 4.3, 3.3, "1"), c.nudo(7.6, 4.3), _carga(c, 7.6, 9.2, 4.3, "9")
    return _fin()


def bootstrap():
    c = Placa((-1.0, 7.8), (-.2, 6.4), escala=.62)
    c.riel(1.0, 5.0, 6, "35 V"), c.rv(1.6, 6, 4.8, "1,4k", lado="izq"), c.nudo(1.6, 6), c.nudo(1.6, 4.8), c.rv(1.6, 4.8, 3.5, "1,3k", lado="izq"), c.nudo(1.6, 3.5), c.cable((1.6, 3.5), (2.5, 3.5)), c.cable((1.6, 3.5), (1.6, 1.9)), c.texto(1.6, 1.7, "···", color=GRIS)
    c.q(3.2, 3.5, "npn", ""), c.cable((3.2, 4.2), (3.2, 6)), c.nudo(3.2, 6), c.cable((3.2, 2.8), (3.9, 2.8)), c.q(4.6, 2.8, "npn", ""), c.cable((4.6, 3.5), (4.6, 6)), c.nudo(4.6, 6), c.cable((4.6, 2.1), (4.6, 1.5)), c.nudo(4.6, 1.5), _carga(c, 4.6, 6.4, 1.5, "8", 1.2)
    c.cable((1.6, 4.8), (.2, 4.8), (.2, 1.0), color=NARANJA), c.cable((.2, 1.0), (2.0, 1.0), color=NARANJA), c.cap_h(2.0, 3.0, 1.0, "100 µF"), c.cable((3.0, 1.0), (4.6, 1.0), (4.6, 1.5), color=NARANJA)
    return _fin()


# ---------------------------------------------------------------- gráficos de los ejemplos
def transferencia(nombre, tope, marcas, xl="", kw=None):
    """V_o simulada contra la pedida, con los límites a mano."""
    fig, ax = plt.subplots(figsize=(6.8, 3.5), layout="constrained")
    A = S.GANANCIA[nombre]
    v = np.linspace(0, tope, 50)
    for s in (-1, 1):
        ax.plot(s * v, [r["o"] for r in S.barrer(nombre, s * v / A, **(kw or {}))], color=AZUL)
    ax.plot([-tope, tope], [-tope, tope], color=GRIS, lw=1, ls=":")
    for y, t in marcas:
        ax.axhline(y, color=NARANJA, lw=1.2, ls="--"), ax.text(-tope * .98 if y > 0 else tope * .98, y + (.03 if y > 0 else -.03) * tope, t, color=NARANJA, fontsize=9, ha="left" if y > 0 else "right", va="bottom" if y > 0 else "top")
    ax.set(xlabel="salida que pide la entrada [V]", ylabel="$V_o$ [V]", xlim=(-tope, tope), ylim=(-tope * 1.05, tope * 1.05)), _ejes_t(ax)
    return _listo(fig)


def carga_optima():
    R = np.linspace(.5, 60, 400)
    vi, vv, vp = 1.0 * R, 20 * R / (R + 2.5), 21.4 * R / (R + 2.5)
    v = np.minimum(vi, vv)
    fig, (a, b) = _lado(3.5, 9.8)
    a.plot(R, vp, color=GRIS, label="positivo: tensión"), a.plot(R, vv, color=AZUL, ls="--", label="negativo: tensión"), a.plot(R, vi, color=NARANJA, ls="--", label="negativo: corriente"), a.plot(R, v, color=TINTA, lw=2.6, label="el que manda")
    a.plot(17.5, 17.5, "o", color=TINTA), a.set(xlabel="$R_L$ [Ω]", ylabel="$\\hat V_o$ [V]", ylim=(0, 25), xlim=(0, 60)), a.legend(fontsize=8.5, loc="lower right")
    b.plot(R, v**2 / 2 / R, color=TINTA), b.plot(17.5, 8.75, "o", color=NARANJA), b.annotate("17,5 Ω y 8,75 W", (17.5, 8.75), xytext=(22, 8.9), color=NARANJA, fontsize=9.5)
    b.plot(R, vv**2 / 2 / R, color=AZUL, lw=1, ls=":"), b.text(3.4, 19.0, "si no faltara corriente", color=AZUL, fontsize=9)
    b.set(xlabel="$R_L$ [Ω]", ylabel="$P_o$ [W]", ylim=(0, 21), xlim=(0, 60)), _ejes_t(a, b)
    return _listo(fig)


def rango_r2():
    R = np.linspace(90, 420, 300)
    p, n = S.ab_a_mano(R)
    fig, ax = plt.subplots(figsize=(7, 3.5), layout="constrained")
    ax.plot(R, p, color=ROJO, label="positivo"), ax.plot(R, n, color=AZUL, label="negativo"), ax.fill_between(R, np.minimum(p, n), color=AZUL_SUAVE)
    ax.axvspan(177.5, 234, color=NARANJA_SUAVE, zorder=0), ax.plot(198.5, 10.37, "o", color=NARANJA), ax.annotate("óptimo: 198 Ω y 10,4 V", (198.5, 10.37), xytext=(225, 11.7), color=NARANJA, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=.8))
    ax.text(206, 3.0, "≥ 10 V", color=NARANJA, ha="center")
    ax.set(xlabel="$R_2$ [Ω]", ylabel="límite de $\\hat V_o$ [V]", ylim=(0, 14), xlim=(90, 420)), ax.legend(fontsize=9, loc="lower right"), _ejes_t(ax)
    return _listo(fig)
