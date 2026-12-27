"""Unidad 2: impedancias, recorrida de lazo, modelo asintótico e inyección (Middlebrook)."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon

from analogico import Analogico, _fin
from diagramas import bloque
from estilo import AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA

ROSA = "#fdeadf"


def _corte(c, x, y, vertical=False):
    """Dos rayitas naranjas: acá se cortó el lazo."""
    for d in (-0.09, 0.09):
        if vertical:
            c.cable((x - 0.22, y + d - 0.08), (x + 0.22, y + d + 0.08), color=NARANJA, lw=2.4)
        else:
            c.cable((x + d - 0.08, y - 0.22), (x + d + 0.08, y + 0.22), color=NARANJA, lw=2.4)


def _suma(c, x, y, arriba="", izq="+", abajo="−"):
    c.ax.add_patch(Circle((x, y), 0.3, fc=FONDO, ec=TINTA, lw=1.6, zorder=3))
    c.texto(x - 0.45, y + 0.25, izq), c.texto(x + 0.25, y - 0.48, abajo), c.texto(x + 0.25, y + 0.5, arriba)


# ---------------------------------------------------------------- impedancias
def prueba_entrada():
    c = Analogico((-1.2, 13.2), (-1.4, 3.3))
    # malla
    c.texto(2.0, 2.95, "Entrada en MALLA: se opone", weight="bold")
    c.vg(0, 1.2, "$V_p$"), c.cable((0, 1.2), (0, 2.0), (3.0, 2.0))
    c.corriente(0.7, 2.18, "$I_p$", 0.7)
    c.rv(3.0, 2.0, 0.8, "$Z_{ia}$")
    c.rombo(3.0, 0.8, r"$\beta S_o = A\beta\,V_e$", "v", NARANJA, relleno=ROSA)
    c.tension(2.7, 0.9, 1.9, "$V_e$", AZUL, "izq")
    # nodo
    x = 7.6
    c.texto(x + 2.0, 2.95, "Entrada en NODO: se lleva corriente", weight="bold")
    c.ig(x, 1.6, "$I_p$"), c.cable((x, 1.6), (x, 2.0), (x + 4.0, 2.0))
    c.nudo(x + 1.8, 2.0), c.cable((x + 1.8, 2.0), (x + 1.8, 1.6))
    c.rombo(x + 1.8, 1.6, r"$\beta S_o = A\beta\,I_e$", "i", NARANJA, relleno=ROSA)
    c.rv(x + 4.0, 2.0, 0.4, "$Z_{ia}$"), c.gnd(x + 4.0, 0.4)
    c.corriente(x + 2.7, 2.18, "$I_e$", 0.7, color=AZUL)
    return _fin()


def prueba_salida():
    c = Analogico((-1.0, 13.6), (-1.2, 3.3))
    c.texto(2.0, 2.95, "Salida en NODO", weight="bold")
    c.rombo(0, 1.6, r"$A\,S_e = -A\beta\,V_p$", "v", NARANJA, relleno=ROSA, lado="der")
    c.cable((0, 1.6), (0, 2.0)), c.rh(0, 2.4, 2.0, "$Z_{oa}$"), c.cable((2.4, 2.0), (4.4, 2.0), (4.4, 1.6))
    c.vg(4.4, 1.6, "$V_p$", lado="der"), c.corriente(4.0, 2.18, "$I_p$", -0.7)
    x = 8.2
    c.texto(x + 2.0, 2.95, "Salida en MALLA", weight="bold")
    c.rombo(x, 1.6, r"$A\,S_e = A\beta\,I_p$", "i", NARANJA, relleno=ROSA, lado="izq", arriba=True)
    c.cable((x, 1.6), (x, 2.0), (x + 4.4, 2.0), (x + 4.4, 1.6)), c.nudo(x + 2.0, 2.0)
    c.rv(x + 2.0, 2.0, 0.4, "$Z_{oa}$"), c.gnd(x + 2.0, 0.4)
    c.ig(x + 4.4, 1.6, "$I_p$", lado="der"), c.corriente(x + 3.9, 2.18, "$I_p$", -0.7)
    c.corriente(x + 0.4, 2.18, r"$A\beta I_p$", 0.7)
    c.corriente(x + 1.75, 1.7, r"$(1+A\beta)I_p$", 0, -0.8, sep=-0.12)
    return _fin()


def que_incluye():
    """Zi contra Zinput, en malla y en nodo."""
    c = Analogico((-1.2, 13.4), (-1.4, 3.2))
    for x, malla in ((0, True), (7.4, False)):
        c.texto(x + 2.2, 2.9, "Malla: $R_g$ está en SERIE" if malla else "Nodo: $R_g$ está en PARALELO", weight="bold")
        if malla:
            c.vg(x, 1.4, "$V_i$"), c.cable((x, 1.4), (x, 1.8)), c.rh(x, x + 2.2, 1.8, "$R_g$", NARANJA)
        else:
            c.ig(x, 1.4, "$V_i/R_g$"), c.cable((x, 1.4), (x, 1.8), (x + 2.2, 1.8))
            c.nudo(x + 1.2, 1.8), c.rv(x + 1.2, 1.8, 0.2, "$R_g$", NARANJA), c.gnd(x + 1.2, 0.2)
        c.cable((x + 2.2, 1.8), (x + 3.4, 1.8)), bloque(c, x + 4.3, 1.4, 1.8, 1.6, "resto del", "")
        c.texto(x + 4.3, 1.1, "circuito", weight="bold")
        for xx, y0, t, col in ((x + 0.35, -0.75, "$Z_i$", AZUL), (x + 2.65, -0.15, "$Z_{input}$", NARANJA)):
            c.cable((xx, y0), (xx, 1.5 if xx > x + 2 else (1.5 if malla else 1.6)), color=col, ls=":")
            c.flecha((xx, y0), (xx + 0.8, y0), color=col), c.texto(xx + 0.9, y0, t, color=col, ha="left")
    return _fin()


def vistas_ideal():
    """No inversor con lo que ve cada resistencia si el operacional es ideal."""
    from diagramas_u1 import _no_inversor
    c = Analogico((-1.2, 7.4), (-2.0, 3.0))
    _no_inversor(c)
    for x, y, t in ((0.7, 2.75, r"$\infty$"), (0.65, -0.9, "0"), (3.25, -0.45, r"$\infty$"), (6.75, 1.0, "0")):
        c.texto(x, y, "ve " + t, color=NARANJA, weight="bold")
    return _fin()


# ---------------------------------------------------------------- recorrida de lazo
def lazo_cortado():
    c = Analogico((-1.4, 9.4), (-2.7, 1.3))
    c.gnd(-0.4, -0.4), c.cable((-0.4, -0.4), (-0.4, 0)), c.flecha((-0.4, 0), (0.9, 0)), c.texto(-0.5, 0.35, "$S_i = 0$")
    _suma(c, 1.2, 0), c.cable((1.5, 0), (2.3, 0))
    c.nudo(2.3, 0, NARANJA), c.nudo(3.3, 0, NARANJA), _corte(c, 2.8, 0)
    c.texto(2.25, 0.4, "$S_R$", color=NARANJA), c.texto(3.35, 0.4, "$S_P$", color=NARANJA)
    c.flecha((3.3, 0), (4.5, 0)), bloque(c, 5.3, 0, 1.6, 1.0, "$A$")
    c.cable((6.1, 0), (7.6, 0)), c.flecha((7.6, 0), (8.6, 0)), c.nudo(7.4, 0), c.texto(6.8, 0.35, "$A\\,S_P$", color=GRIS)
    c.cable((7.4, 0), (7.4, -1.9)), c.flecha((7.4, -1.9), (6.1, -1.9))
    bloque(c, 5.3, -1.9, 1.6, 1.0, r"$\beta$", relleno=NARANJA_SUAVE, borde=NARANJA)
    c.cable((4.5, -1.9), (1.2, -1.9)), c.flecha((1.2, -1.9), (1.2, -0.3)), c.texto(2.8, -1.6, r"$A\beta\,S_P$", color=GRIS)
    return _fin()


def _clase(c, x, cortado):
    """Lazo del ejemplo de clase: divisor de 1k y 1k, más un inversor de ganancia 10."""
    y = 1.4
    c.rh(x, x + 1.7, y, "1k"), c.nudo(x + 1.7, y), c.ra_masa(x + 1.7, y, "1k", lado="izq")
    c.texto(x + 1.5, y + 0.32, "$V_b$", color=GRIS)
    d = 0
    if cortado:
        d = 2.9
        c.cable((x + 1.7, y), (x + 2.6, y)), c.ra_masa(x + 2.6, y, "1k", NARANJA)
        c.texto(x + 2.65, y + 0.32, "$V_R$", color=NARANJA)
        _corte(c, x + 3.5, y), c.cable((x + 4.2, y), (x + 4.6, y))
        c.vg(x + 4.2, y, "$V_P$"), c.texto(x + 4.5, y - 1.55, "", color=NARANJA)
    c.rh(x + 1.7 + d, x + 3.4 + d, y, "1k"), c.nudo(x + 3.2 + d, y)
    men, mas, sal = c.ao(x + 3.6 + d, y - 0.4, "−")
    c.cable((x + 3.2 + d, y), men), c.cable((x + 3.2 + d, y), (x + 3.2 + d, y + 1.1)), c.rh(x + 3.2 + d, x + 5.4 + d, y + 1.1, "10k")
    c.cable((x + 5.4 + d, y + 1.1), (x + 5.4 + d, y - 0.4)), c.cable(sal, (x + 5.8 + d, y - 0.4)), c.nudo(x + 5.4 + d, y - 0.4)
    c.cable(mas, (x + 3.3 + d, y - 0.8)), c.gnd(x + 3.3 + d, y - 0.8)
    c.cable((x + 5.8 + d, y - 0.4), (x + 5.8 + d, -0.75), (x, -0.75), (x, y))
    c.texto(x - 0.3, y, "$V_a$", color=GRIS), c.texto(x + 6.15 + d, y - 0.4, "$V_a$", color=GRIS)


def lazo_clase():
    c = Analogico((-0.7, 6.6), (-1.0, 3.0))
    _clase(c, 0, False)
    return _fin()


def lazo_clase_cortado():
    c = Analogico((-0.7, 9.5), (-1.0, 3.0))
    _clase(c, 0, True)
    return _fin()


def corte_no_inversor():
    """El no inversor con el modelo del operacional a la vista y el lazo cortado en la entrada −."""
    c = Analogico((-1.0, 12.2), (-2.0, 3.0))
    # lado de prueba
    c.gnd(0, 1.5), c.cable((0, 1.5), (0, 2.2)), c.texto(-0.1, 2.5, "$V_i = 0$", fontsize=9.5)
    c.rh(0, 1.7, 2.2, "$R_g$ 1k"), c.cable((1.7, 2.2), (2.6, 2.2)), c.rv(2.6, 2.2, 0.8, "$r_i$ 100k")
    c.tension(2.3, 0.95, 2.05, r"$\varepsilon$", AZUL, "izq")
    c.cable((2.6, 0.8), (2.6, 0.5), (1.6, 0.5)), c.vg(1.6, 0.5, "$V_P$"), c.nudo(2.6, 0.5, NARANJA)
    # salida
    c.rombo(5.4, 1.6, r"$A_{vol}\,\varepsilon$", "v", lado="izq"), c.cable((5.4, 1.6), (5.4, 2.2)), c.rh(5.4, 7.2, 2.2, "$r_o$ 1k")
    c.cable((7.2, 2.2), (9.6, 2.2)), c.nudo(8.0, 2.2), c.ra_masa(9.6, 2.2, "$R_L$ 1k"), c.texto(8.1, 2.5, "$V'$", color=AZUL)
    c.cable((8.0, 2.2), (8.0, 1.6)), c.rv(8.0, 1.6, 0.2, "$R_2$ 9k"), c.cable((8.0, 0.2), (8.0, 0)), c.nudo(8.0, 0)
    c.cable((6.8, 0), (10.0, 0)), c.ra_masa(8.0, 0, "$R_1$ 1k", lado="izq")
    c.ra_masa(10.0, 0, "$r_i + R_g$ 101k", NARANJA), c.texto(10.35, 0.2, "$V_R$", color=NARANJA, ha="left")
    _corte(c, 6.8, 0), c.cable((2.6, 0.5), (3.4, 0.5), (3.4, 0), (6.5, 0), color=GRIS, ls=":")
    c.texto(4.9, -0.3, "acá estaba el cable", color=GRIS, fontsize=9)
    return _fin()


# ---------------------------------------------------------------- modelo asintótico
def _inv_modelo(c, x, titulo, fuente, rf="$R_f$ 1k"):
    c.texto(x + 3.0, 3.75, titulo, weight="bold")


def inversor_apagado():
    c = Analogico((-1.0, 8.2), (-1.0, 3.2))
    c.vg(0, 1.4, "$V_i$"), c.cable((0, 1.4), (0, 1.8)), c.rh(0, 1.9, 1.8, "$R_1$ 1k"), c.nudo(1.9, 1.8)
    c.ra_masa(1.9, 1.8, "$r_i$ 1M"), c.rh(1.9, 4.8, 1.8, "$R_L$ 1k"), c.nudo(4.8, 1.8)
    c.rv(4.8, 1.8, 0.2, "$r_o$ 1k"), c.gnd(4.8, 0.2), c.cable((4.8, 1.8), (6.4, 1.8)), c.borne(6.47, 1.8)
    c.texto(6.8, 1.8, "$V_o$", ha="left", color=AZUL)
    c.texto(5.9, 0.35, r"$A_0\,\varepsilon = 0$" + "\n(fuente en corto)", fontsize=9, color=GRIS, ha="left")
    c.flecha((0.6, 2.75), (4.6, 2.75), color=NARANJA, lw=2.2), c.texto(2.6, 3.0, "la señal cruza por el realimentador", color=NARANJA, fontsize=9.5)
    return _fin()


def bloques_asintotico(g0="$G_0$", a=r"$\mathcal{R}\,G_\infty$", b=r"$1/G_\infty$", si="$S_i$", so="$S_o$"):
    c = Analogico((-1.2, 10.2), (-2.7, 2.4))
    c.cable((-0.6, 0), (0.4, 0)), c.texto(-0.8, 0.32, si), c.nudo(0.4, 0), c.flecha((0.4, 0), (1.5, 0))
    _suma(c, 1.8, 0), c.flecha((2.1, 0), (3.5, 0)), bloque(c, 4.4, 0, 1.8, 1.0, a), c.flecha((5.3, 0), (6.6, 0))
    _suma(c, 6.9, 0, arriba="+", abajo=""), c.cable((7.2, 0), (8.6, 0)), c.flecha((8.6, 0), (9.4, 0)), c.texto(9.1, 0.35, so)
    c.cable((0.4, 0), (0.4, 1.6), (3.9, 1.6), color=AGUA)
    c.ax.add_patch(Polygon([(3.9, 2.1), (4.9, 1.6), (3.9, 1.1)], closed=True, fc="#d9f5ee", ec=AGUA, lw=1.6, zorder=3))
    c.texto(4.2, 1.6, g0, fontsize=9.5), c.cable((4.9, 1.6), (6.9, 1.6), color=AGUA), c.flecha((6.9, 1.6), (6.9, 0.3), color=AGUA)
    c.nudo(8.1, 0), c.cable((8.1, 0), (8.1, -1.9)), c.flecha((8.1, -1.9), (5.3, -1.9))
    bloque(c, 4.4, -1.9, 1.8, 1.0, b, relleno=NARANJA_SUAVE, borde=NARANJA)
    c.cable((3.5, -1.9), (1.8, -1.9)), c.flecha((1.8, -1.9), (1.8, -0.3))
    return _fin()


def _señal(c, x, y, modo):
    """Emisor común con Rf en señal. modo: 'normal', 'cero', 'infinito', 'lazo'."""
    if modo == "lazo":
        c.gnd(x, y - 0.6), c.cable((x, y - 0.6), (x, y))
    else:
        c.vg(x, y - 0.4, "$V_g$"), c.cable((x, y - 0.4), (x, y))
    c.rh(x, x + 1.8, y, "$R_g$ 10k"), c.nudo(x + 1.8, y), c.rh(x + 1.8, x + 4.6, y, "$R_f$ 10k")
    if modo == "infinito":
        c.cable((x + 1.8, y), (x + 1.8, y - 1.2), color=NARANJA, ls=":")
        c.gnd(x + 1.8, y - 1.2), c.texto(x + 1.95, y - 0.6, r"$v_{be}\to 0$:" + "\nmasa\nvirtual", color=NARANJA, ha="left", fontsize=9)
    else:
        c.ra_masa(x + 1.8, y, r"$r_\pi$ 10k", NARANJA if modo == "lazo" else TINTA)
        c.tension(x + 1.5, y - 1.05, y - 0.15, "$V_R$" if modo == "lazo" else "$v_{be}$", NARANJA if modo == "lazo" else GRIS, "izq")
    c.cable((x + 4.6, y), (x + 6.4, y)), c.nudo(x + 4.6, y)
    if modo == "cero":
        c.cable((x + 4.6, y), (x + 4.6, y - 0.35)), c.cable((x + 4.6, y - 0.85), (x + 4.6, y - 1.2)), c.gnd(x + 4.6, y - 1.2)
        c.texto(x + 4.45, y - 0.6, "$g_m = 0$:\nabierto", color=NARANJA, ha="right", fontsize=9)
    else:
        t = {"lazo": "$g_mV_P$", "infinito": "la que\nfalte"}.get(modo, "$g_mv_{be}$")
        c.rombo(x + 4.6, y, t, "i", NARANJA if modo != "normal" else TINTA, lado="izq")
    c.nudo(x + 6.0, y), c.ra_masa(x + 6.0, y, "$R_d$ 10k"), c.texto(x + 6.55, y + 0.28, "$V_o$", color=AZUL)


def emisor_señal():
    c = Analogico((-1.0, 7.6), (-1.6, 0.9))
    _señal(c, 0, 0.3, "normal")
    return _fin()


def tres_cuentas():
    c = Analogico((-1.0, 7.8), (-7.9, 1.6))
    for y, m, t in ((0.3, "cero", r"$G_0$: apagá el transistor ($g_m = 0$)"),
                    (-3.0, "infinito", r"$G_\infty$: ganancia infinita ($g_m \to \infty$)"),
                    (-6.3, "lazo", r"$\mathcal{R}$: $V_g = 0$ y la fuente obedece a $V_P$")):
        c.texto(-0.6, y + 1.0, t, weight="bold", ha="left"), _señal(c, 0, y, m)
    return _fin()


def rec3_señal(modo):
    """Recopilación, ejercicio 3, en señal. modo: 'lazo' o 'cero'."""
    c = Analogico((-1.2, 12.6), (-3.1, 2.3), escala=0.56)
    if modo == "lazo":
        c.gnd(0, -0.4), c.cable((0, -0.4), (0, 0))
    else:
        c.vg(0, -0.2, "$V_g$"), c.cable((0, -0.2), (0, 0))
    c.rh(0, 1.7, 0, "$R_g$ 100"), c.cable((1.7, 0), (2.6, 0)), c.nudo(1.9, 0), c.ra_masa(2.6, 0, r"$r_{\pi1}$ 2,54k")
    c.texto(2.6, 0.32, "$V_R$" if modo == "lazo" else "$v_{b1}$", color=NARANJA)
    if modo == "lazo":
        c.rombo(5.2, 1.2, "$g_{m1}V_P$", "i", NARANJA, lado="izq")
        c.cable((5.2, 1.2), (5.2, 1.4), (9.3, 1.4))
    else:
        c.cable((6.4, 1.4), (9.3, 1.4)), c.texto(5.9, 0.9, "$g_{m1} = 0$:\nabierto", color=NARANJA, ha="right", fontsize=9)
    c.nudo(6.4, 1.4), c.ra_masa(6.4, 1.4, r"$R_c \parallel R_b$ 138")
    c.npn(10.0, 1.4, "$Q_2$"), c.cable((10.0, 2.1), (11.2, 2.1)), c.rv(11.2, 2.1, 0.7, "$R_L$ 1k"), c.gnd(11.2, 0.7)
    c.cable((10.0, 0.7), (10.0, -1.5)), c.nudo(10.0, -1.5), c.ra_masa(10.0, -1.5, "$R_e$ 700")
    c.texto(10.35, -1.35, "$v_{e2}$", color=AZUL, ha="left")
    c.rh(1.9, 10.0, -1.5, "$R_f$ 100"), c.cable((1.9, -1.5), (1.9, 0))
    c.flecha(*(((7.6, -1.95), (4.2, -1.95)) if modo == "lazo" else ((4.2, -1.95), (7.6, -1.95))), color=NARANJA, lw=2.2)
    return _fin()


def curva_asintotico():
    """Ganancia real en función de R, entre G0 y Ginf."""
    fig, ax = plt.subplots(figsize=(6.8, 3.0))
    R = np.logspace(-2, 3, 300)
    ax.semilogx(R, (-R + 0.2) / (1 + R), color=AZUL)
    ax.semilogx(R, -R / (1 + R), color=GRIS, lw=1.3, ls="--")
    ax.axhline(0.2, color=AGUA, lw=1, ls=":"), ax.axhline(-1, color=NARANJA, lw=1, ls=":")
    ax.text(300, 0.23, "$G_0 = 0{,}2$".replace("{,}", ","), color=AGUA), ax.text(0.012, -0.97, r"$G_\infty = -1$", color=NARANJA)
    ax.plot(4, -0.76, "o", color=AZUL), ax.annotate("R = 4: −0,76", (4, -0.76), xytext=(6, -0.68), color=AZUL)
    ax.annotate("sin el término de $G_0$", (0.3, -0.23), xytext=(0.013, -0.45), color=GRIS)
    ax.set(xlabel="ganancia de retorno", ylabel="$V_o/V_g$", ylim=(-1.08, 0.36))
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
    plt.close(fig)
    return fig


# ---------------------------------------------------------------- inyección
def _punto(c, x, y, tipo):
    """Punto del lazo: a la izquierda la salida H1 con r1, a la derecha la entrada con r2."""
    c.rombo(x, y - 0.4, r"$-H\,V_1$", "v", lado="izq"), c.cable((x, y - 0.4), (x, y)), c.rh(x, x + 1.9, y, "$r_1$")
    c.ra_masa(x + 5.0, y, "$r_2$")
    if tipo == "v":
        c.cable((x + 1.9, y), (x + 2.9, y)), c.cable((x + 3.5, y), (x + 5.0, y))
        c.ax.add_patch(Circle((x + 3.2, y), 0.3, fc=FONDO, ec=NARANJA, lw=1.8, zorder=3))
        c.texto(x + 3.05, y, "−", fontsize=9), c.texto(x + 3.35, y, "+", fontsize=9), c.texto(x + 3.2, y + 0.55, "$V_{iny}$", color=NARANJA)
        c.texto(x + 2.35, y - 0.35, "$V_2$", color=AZUL), c.texto(x + 4.1, y - 0.35, "$V_1$", color=AZUL)
        c.nudo(x + 2.35, y, AZUL), c.nudo(x + 4.1, y, AZUL)
    else:
        c.cable((x + 1.9, y), (x + 5.0, y)), c.nudo(x + 3.2, y, NARANJA), c.ig(x + 3.2, y, "$I_{iny}$", lado="der")
        c.corriente(x + 2.9, y + 0.2, "$I_2$", -0.7, color=AZUL), c.corriente(x + 3.6, y + 0.2, "$I_1$", 0.7, color=AZUL)


def inyeccion():
    c = Analogico((-1.6, 13.4), (-1.5, 2.0))
    c.texto(2.4, 1.6, "De tensión: en serie con el cable", weight="bold"), _punto(c, 0, 0.5, "v")
    c.texto(10.0, 1.6, "De corriente: del cable a masa", weight="bold"), _punto(c, 7.6, 0.5, "i")
    return _fin()


def donde_inyectar():
    """El no inversor con los dos puntos de inyección comparados."""
    from diagramas_u1 import _no_inversor
    c = Analogico((-1.2, 7.6), (-1.6, 3.1))
    _no_inversor(c, rg="$R_g$ 1k", r1="$R_1$ 1k", r2="$R_2$ 9k", rl="$R_L$ 1k")
    for x, y, t, tx, ty, col in ((1.6, 0.7, "1", 1.15, 0.85, AGUA), (3.75, 1.6, "2", 3.75, 2.1, NARANJA)):
        c.ax.add_patch(Circle((x, y), 0.2, fc=FONDO, ec=col, lw=2.4, zorder=7)), c.texto(tx, ty, t, color=col, weight="bold", fontsize=12)
    return _fin()


def bode_estimadores(T0=46.729, f1=10.0):
    f = np.logspace(0, 5, 500)
    T = T0 / (1 + 1j * f / f1)
    casos = ((904.76 / 101000, AGUA, "punto 1 ($r_1 \\ll r_2$)"), (1000 / 909.01, NARANJA, "punto 2 ($r_1 \\approx r_2$)"))
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    ax.semilogx(f, 20 * np.log10(abs(T)), color=AZUL, lw=4, alpha=0.35, label="ganancia de retorno verdadera")
    for rho, col, t in casos:
        ax.semilogx(f, 20 * np.log10(abs(T * (1 + rho) + rho)), color=col, lw=1.8, ls="--", label="estimador en el " + t)
    ax.axhline(0, color=GRIS, lw=1), ax.set(xlabel="frecuencia [Hz]", ylabel="módulo [dB]", ylim=(-50, 48))
    ax.legend(loc="lower left", fontsize=9)
    plt.close(fig)
    return fig
