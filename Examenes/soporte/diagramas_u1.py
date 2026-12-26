"""Unidad 1: realimentación negativa y cuadripolos. Es el mismo archivo en los dos libros."""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

from analogico import Analogico, _fin, abierto, cuadripolo  # noqa: F401
from diagramas import bloque
from estilo import AGUA, AZUL, FONDO, GRIS, NARANJA, NARANJA_SUAVE, TINTA, VIOLETA


# ---------------------------------------------------------------- ideas
def lazo(si="$S_i$", se="$S_e$", so="$S_o$", sf="$S_f$", a="$A$", b=r"$\beta$"):
    c = Analogico((-0.8, 8.6), (-2.6, 1.0))
    c.flecha((0, 0), (1.5, 0))
    c.ax.add_patch(Circle((1.8, 0), 0.3, fc=FONDO, ec=TINTA, lw=1.6, zorder=3))
    c.texto(1.35, 0.25, "+"), c.texto(2.05, -0.48, "−")
    c.flecha((2.1, 0), (3.5, 0))
    bloque(c, 4.3, 0, 1.6, 1.0, a)
    c.cable((5.1, 0), (6.9, 0))
    c.flecha((6.9, 0), (7.8, 0))
    c.nudo(6.4, 0)
    c.cable((6.4, 0), (6.4, -1.8))
    c.flecha((6.4, -1.8), (5.1, -1.8))
    bloque(c, 4.3, -1.8, 1.6, 1.0, b, relleno=NARANJA_SUAVE, borde=NARANJA)
    c.cable((3.5, -1.8), (1.8, -1.8))
    c.flecha((1.8, -1.8), (1.8, -0.3))
    c.texto(0.4, 0.32, si), c.texto(2.8, 0.32, se, color=AZUL)
    c.texto(7.4, 0.32, so), c.texto(1.4, -1.2, sf, color=NARANJA)
    return _fin()


def salida_nodo_malla():
    """Cómo se ve a la salida muestrear tensión y muestrear corriente."""
    c = Analogico((-0.6, 13.0), (-1.7, 2.9))
    for x, nodo in ((0, True), (7, False)):
        bloque(c, x + 0.7, 1.4, 1.6, 1.4, "A")
        c.cable((x + 1.5, 1.4), (x + 2.6, 1.4))
        if nodo:
            c.cable((x + 2.6, 1.4), (x + 4.4, 1.4))
            c.ra_masa(x + 4.4, 1.4, "$R_L$")
            c.ax.add_patch(Circle((x + 3.0, 1.4), 0.2, fc="none", ec=NARANJA, lw=2.4, zorder=7))
            c.nudo(x + 3.0, 1.4)
            c.cable((x + 3.0, 1.4), (x + 3.0, -0.9), (x + 1.5, -0.9))
            c.texto(x + 2.6, 2.45, "NODO común: A, carga y R se tocan\nen un punto → muestrea tensión", fontsize=9.5)
            c.texto(x + 3.0, 1.82, "$V_o$", color=NARANJA)
        else:
            c.rh(x + 2.6, x + 4.0, 1.4, "$R_L$")
            c.cable((x + 4.0, 1.4), (x + 4.6, 1.4), (x + 4.6, -0.9), (x + 1.5, -0.9))
            c.corriente(x + 1.75, 1.62, "$I_o$", 0.7)
            c.corriente(x + 4.82, 0.9, "$I_o$", 0, -0.8)
            c.texto(x + 2.6, 2.45, "MALLA común: la misma corriente pasa\npor A, carga y R → muestrea corriente", fontsize=9.5)
        bloque(c, x + 0.7, -0.9, 1.6, 1.0, "R", relleno=NARANJA_SUAVE, borde=NARANJA)
    return _fin()


def entrada_nodo_malla():
    c = Analogico((-0.9, 13.2), (-1.8, 2.9))
    # nodo: resta corriente
    x = 0
    c.ig(x, 1.4, "$I_i$")
    c.cable((x, 1.4), (x + 3.0, 1.4))
    c.corriente(x + 0.3, 1.58, "$I_i$", 0.7)
    c.corriente(x + 2.1, 1.58, "$I_e$", 0.7, color=AZUL)
    bloque(c, x + 3.8, 1.2, 1.6, 1.1, "A")
    c.nudo(x + 1.6, 1.4)
    c.ax.add_patch(Circle((x + 1.6, 1.4), 0.2, fc="none", ec=NARANJA, lw=2.4, zorder=7))
    c.cable((x + 1.6, 1.4), (x + 1.6, -0.9), (x + 3.0, -0.9))
    c.corriente(x + 1.8, 0.9, "$I_f$", 0, -0.8)
    bloque(c, x + 3.8, -0.9, 1.6, 1.0, "R", relleno=NARANJA_SUAVE, borde=NARANJA)
    c.texto(x + 2.3, 2.45, "NODO común a la entrada\n$I_e = I_i - I_f$: resta corriente", fontsize=9.5)
    # malla: resta tensión
    x = 7.6
    c.vg(x, 0.2, "$V_i$")
    c.cable((x, 0.2), (x, 1.6), (x + 3.0, 1.6))
    bloque(c, x + 3.8, 1.2, 1.6, 1.4, "A")
    c.cable((x + 3.0, 0.8), (x + 2.0, 0.8), (x + 2.0, -0.5))
    c.rombo(x + 2.0, 0.2, "", "v", NARANJA, masa=True)
    c.texto(x + 2.5, -0.4, "$V_f$ (la pone R)", color=NARANJA, ha="left", fontsize=9.5)
    c.tension(x + 2.0, 0.9, 1.5, "$V_e$", AZUL, "izq")
    c.texto(x + 2.3, 2.45, "MALLA común a la entrada\n$V_e = V_i - V_f$: resta tensión", fontsize=9.5)
    return _fin()


# ---------------------------------------------------------------- las cuatro topologías con operacional
def _no_inversor(c, x=0, y=0, rg="$R_g$", r1="$R_1$", r2="$R_2$", rl="$R_L$", marcas=False):
    mas, men, sal = c.ao(x + 2.0, y + 1.6, "+")
    c.vg(x, y + 1.6, "$V_i$")
    c.cable((x, y + 1.6), (x, y + 2.0))
    if rg:
        c.rh(x, x + 1.4, y + 2.0, rg)
        c.cable((x + 1.4, y + 2.0), mas)
    else:
        c.cable((x, y + 2.0), mas)
    c.cable(men, (x + 1.6, y + 1.2), (x + 1.6, y + 0.2))
    c.ra_masa(x + 1.6, y + 0.2, r1, lado="izq")
    c.nudo(x + 1.6, y + 0.2)
    c.rh(x + 1.6, x + 4.2, y + 0.2, r2)
    c.cable(sal, (x + 5.4, y + 1.6))
    c.cable((x + 4.2, y + 0.2), (x + 4.2, y + 1.6))
    c.nudo(x + 4.2, y + 1.6)
    c.ra_masa(x + 5.4, y + 1.6, rl)
    c.texto(x + 5.4, y + 1.9, "$V_o$", color=AZUL)
    if marcas:
        c.corte(x + 1.65, y + 2.0, "G", "A")
        c.corte(x + 1.6, y + 0.75, "A", "R", vertical=True)
        c.corte(x + 3.75, y + 1.6, "A", "R")
        c.corte(x + 4.75, y + 1.6, "R", "C")


def _inversor(c, x=0, y=0, rg="$R_g$", rf="$R_f$", rl="$R_L$", marcas=False):
    men, mas, sal = c.ao(x + 2.4, y + 1.0, "−")
    c.vg(x, y + 1.4, "$V_i$")
    c.rh(x, x + 1.4, y + 1.4, rg)
    c.cable((x + 1.4, y + 1.4), men)
    c.nudo(x + 1.8, y + 1.4)
    c.cable((x + 1.8, y + 1.4), (x + 1.8, y + 2.6))
    c.rh(x + 1.8, x + 4.4, y + 2.6, rf)
    c.cable((x + 4.4, y + 2.6), (x + 4.4, y + 1.0))
    c.cable(mas, (x + 2.1, y + 0.6), (x + 2.1, y + 0.2))
    c.gnd(x + 2.1, y + 0.2)
    c.cable(sal, (x + (5.4 if rl else 4.9), y + 1.0))
    c.nudo(x + 4.4, y + 1.0)
    if rl:
        c.ra_masa(x + 5.4, y + 1.0, rl)
        c.texto(x + 5.4, y + 1.3, "$V_o$", color=AZUL)
    if marcas:
        c.corte(x + 1.5, y + 1.4, "G", "A")
        c.corte(x + 1.8, y + 2.05, "R", "A", vertical=True)
        c.corte(x + 4.05, y + 1.0, "A", "R")
        c.corte(x + 4.85, y + 1.0, "R", "C")


def _transconductor(c, x=0, y=0, rs="$R_s$", rl="$R_L$", marcas=False):
    mas, men, sal = c.ao(x + 1.6, y + 1.6, "+")
    c.vg(x, y + 1.6, "$V_i$")
    c.cable((x, y + 1.6), (x, y + 2.0), mas)
    c.cable(sal, (x + 3.4, y + 1.6))
    c.rh(x + 3.4, x + 4.8, y + 1.6, rl)
    c.cable((x + 4.8, y + 1.6), (x + 5.4, y + 1.6), (x + 5.4, y + 0.4))
    c.cable(men, (x + 1.2, y + 1.2), (x + 1.2, y + 0.4), (x + 5.4, y + 0.4))
    c.nudo(x + 5.4, y + 0.4)
    c.ra_masa(x + 5.4, y + 0.4, rs)
    c.corriente(x + 4.55, y + 1.78, "$I_o$", 0.6, color=AZUL)
    if marcas:
        c.corte(x + 0.9, y + 2.0, "G", "A")
        c.corte(x + 2.4, y + 0.4, "A", "R")
        c.corte(x + 3.35, y + 1.6, "A", "C")
        c.corte(x + 5.4, y + 1.0, "C", "R", vertical=True)


def _amp_corriente(c, x=0, y=0, rg="$R_g$", rf="$R_f$", r="$r$", rl="$R_L$", ii="$I_i$", marcas=False):
    men, mas, sal = c.ao(x + 2.6, y + 1.6, "−")
    c.ig(x - 0.6, y + 2.0, ii)
    c.cable((x - 0.6, y + 2.0), men)
    c.ra_masa(x + 0.5, y + 2.0, rg)
    c.nudo(x + 0.5, y + 2.0), c.nudo(x + 2.0, y + 2.0)
    c.cable(mas, (x + 2.4, y + 1.2), (x + 2.4, y + 1.0))
    c.gnd(x + 2.4, y + 1.0)
    c.cable((x + 2.0, y + 2.0), (x + 2.0, y + 0.2))
    c.rh(x + 2.0, x + 5.4, y + 0.2, rf)
    c.cable(sal, (x + 5.4, y + 1.6))
    c.rv(x + 5.4, y + 1.6, y + 0.4, rl)
    c.cable((x + 5.4, y + 0.4), (x + 5.4, y + 0.2))
    c.nudo(x + 5.4, y + 0.2)
    c.ra_masa(x + 5.4, y + 0.2, r)
    c.corriente(x + 5.1, y + 1.4, "$I_o$", 0, -0.6, color=AZUL, sep=-0.2)
    if marcas:
        c.corte(x + 1.5, y + 2.0, "G", "R")
        c.corte(x + 4.6, y + 1.6, "A", "C")


def no_inversor(marcas=False, **k):
    c = Analogico((-1, 6.4), (-1.4, 2.7))
    _no_inversor(c, marcas=marcas, **k)
    return _fin()


def inversor(marcas=False, **k):
    c = Analogico((-1, 6.4), (-0.6, 3.1))
    _inversor(c, marcas=marcas, **k)
    return _fin()


def transconductor(marcas=False, **k):
    c = Analogico((-1, 6.4), (-1.2, 2.7))
    _transconductor(c, marcas=marcas, **k)
    return _fin()


def amp_corriente(marcas=False, **k):
    c = Analogico((-1.6, 6.6), (-1.4, 2.8))
    _amp_corriente(c, marcas=marcas, **k)
    return _fin()


def topologias():
    c = Analogico((-1.2, 14.8), (-8.2, 3.7), escala=0.56)
    for x, y, f, t, k in (
            (0, 0, _no_inversor, "Muestrea V · resta V   (H)", dict(rg="")),
            (8.2, 0, _inversor, "Muestrea V · resta I   (Y)", {}),
            (0, -6.2, _transconductor, "Muestrea I · resta V   (Z)", {}),
            (8.2, -6.2, _amp_corriente, "Muestrea I · resta I   (G)", {})):
        c.texto(x + 2.7, y + 3.2, t, weight="bold")
        f(c, x, y, **k)
    return _fin()


# ---------------------------------------------------------------- cuadripolos
def caja_cuadripolo():
    c = Analogico((-1.6, 5.6), (-1.5, 1.2))
    bloque(c, 2, -0.1, 2.0, 2.0, "cuadripolo", relleno=NARANJA_SUAVE, borde=NARANJA)
    for x, s in ((0, 1), (4, -1)):
        c.borne(x, 0.5), c.borne(x, -0.7)
        c.cable((x + 0.07 * s, 0.5), (x + s, 0.5)), c.cable((x + 0.07 * s, -0.7), (x + s, -0.7))
    c.corriente(0.15, 0.68, "$I_1$", 0.6), c.corriente(3.85, 0.68, "$I_2$", -0.6)
    c.tension(-0.35, -0.6, 0.4, "$V_1$", AZUL, "izq")
    c.tension(4.35, -0.6, 0.4, "$V_2$", AZUL, "der")
    return _fin()


def modelos():
    c = Analogico((-0.8, 19.2), (-6.0, 1.1), escala=0.48)
    for x, y, t, n in ((0, 0, "Z", ("$z_{11}$", "$z_{12}I_2$", "$z_{21}I_1$", "$z_{22}$")),
                       (10.1, 0, "Y", ("$1/y_{11}$", "$y_{12}V_2$", "$y_{21}V_1$", "$1/y_{22}$")),
                       (0, -3.7, "H", ("$h_{11}$", "$h_{12}V_2$", "$h_{21}I_1$", "$1/h_{22}$")),
                       (10.1, -3.7, "G", ("$1/g_{11}$", "$g_{12}I_2$", "$g_{21}V_1$", "$g_{22}$"))):
        cuadripolo(c, x, y, t, *n)
        c.texto(x + 4.1, y + 0.75, f"Parámetros {t}", weight="bold")
    return _fin()


def pruebas_divisor():
    """Las tres pruebas sobre el divisor R1-R2 del no inversor."""
    c = Analogico((-1.0, 15.2), (-2.4, 1.6), escala=0.58)
    for x, t in ((0, r"$\beta$: entrada abierta, $V_2$ aplicada"), (5.6, "$R_A$: salida en corto"),
                 (11.2, "$R_B$: entrada abierta")):
        c.texto(x + 1.6, 1.25, t, weight="bold", fontsize=9.5)
        c.borne(x, 0)
        c.cable((x + 0.07, 0), (x + 0.8, 0))
        c.nudo(x + 0.8, 0)
        c.ra_masa(x + 0.8, 0, "$R_1$")
        c.rh(x + 0.8, x + 2.6, 0, "$R_2$")
        if x == 0:
            c.vg(x + 2.6, 0, "$V_2$", lado="der")
            c.tension(x - 0.1, -1.2, -0.15, "$V_1$", NARANJA, "izq")
        elif x < 6:
            c.cable((x + 2.6, 0), (x + 2.6, -1.2), color=NARANJA, lw=2.4)
            c.gnd(x + 2.6, -1.2)
            c.flecha((x - 0.5, -0.6), (x + 0.3, -0.6), color=NARANJA)
        else:
            c.cable((x + 2.6, 0), (x + 3.0, 0))
            c.borne(x + 3.07, 0)
            c.flecha((x + 3.5, -0.6), (x + 2.7, -0.6), color=NARANJA)
    c.texto(1.6, -2.0, r"$\beta = R_1/(R_1+R_2)$", color=NARANJA)
    c.texto(7.2, -2.0, r"$R_A = R_1 \parallel R_2$", color=NARANJA)
    c.texto(12.8, -2.0, r"$R_B = R_1 + R_2$", color=NARANJA)
    return _fin()


def dos_puertos(serie, paralelo_izq=None, paralelo_der=None, i2=True):
    """Realimentador con una resistencia entre puertos y hasta dos a masa."""
    c = Analogico((-1.0, 5.4), (-1.8, 1.0))
    c.borne(0, 0), c.borne(4.4, 0)
    c.texto(-0.4, 0, "1", color=GRIS), c.texto(4.8, 0, "2", color=GRIS)
    c.cable((0.07, 0), (0.9, 0)), c.cable((3.5, 0), (4.33, 0))
    if serie:
        c.rh(0.9, 3.5, 0, serie)
    else:
        c.cable((0.9, 0), (3.5, 0))
    if paralelo_izq:
        c.ra_masa(0.9, 0, paralelo_izq), c.nudo(0.9, 0)
    if paralelo_der:
        c.ra_masa(3.5, 0, paralelo_der), c.nudo(3.5, 0)
    c.corriente(0.1, 0.18, "$I_1$", 0.55, color=GRIS)
    if i2:
        c.corriente(4.3, 0.18, i2 if isinstance(i2, str) else "$I_2$", -0.55, color=GRIS)
    return _fin()


# ---------------------------------------------------------------- transistores
def emisor_comun(rg, rb, rc, vcc, rl=None, marcas=False):
    """Emisor común con R de colector a base."""
    c = Analogico((-1.2, 7.8 if rl else 6.4), (-1.6, 4.2))
    c.npn(4.4, 0.6, "$Q_1$")
    c.vg(0, 0.6, "$V_i$")
    c.rh(0, 1.3, 0.6, rg)
    c.cap_h(1.3, 2.1, 0.6)
    c.cable((2.1, 0.6), (3.7, 0.6))
    c.nudo(2.4, 0.6)
    c.cable((2.4, 0.6), (2.4, 1.8))
    c.rh(2.4, 4.4, 1.8, rb)
    c.cable((4.4, 1.3), (4.4, 1.8)), c.nudo(4.4, 1.8)
    c.rv(4.4, 3.2, 1.8, rc)
    c.vdd(4.4, 3.2, vcc)
    c.cable((4.4, -0.1), (4.4, -0.5)), c.gnd(4.4, -0.5)
    if rl:
        c.cap_h(4.4, 6.4, 1.8)
        c.ra_masa(6.4, 1.8, rl)
        c.texto(6.7, 2.1, "$V_o$", color=AZUL)
    else:
        c.texto(4.9, 1.75, "$V_o$", color=AZUL)
    if marcas:
        c.texto(2.55, 2.45, "R", color=NARANJA, weight="bold")
        c.ax.add_patch(FancyBboxPatch((2.75, 1.5), 1.3, 1.05, fc="none", ec=NARANJA, ls="--", lw=1.4,
                                      boxstyle="round,pad=0.02", zorder=7))
    return _fin()


def señal_emisor_comun(ii, rg, ra, rpi, gm, rc, rb, rl=None):
    """Nuevo amplificador básico del emisor común con R de colector a base."""
    c = Analogico((-1.4, 15.0), (-1.4, 1.2))
    c.ig(0, 0.4, ii)
    c.cable((0, 0.4), (0, 0.6), (5.0, 0.6))
    for x, t, col in ((1.4, rg, TINTA), (3.0, ra, NARANJA), (5.0, rpi, TINTA)):
        c.rv(x, 0.6, -0.8, t, col), c.gnd(x, -0.8)
        if x < 4.5:
            c.nudo(x, 0.6)
    c.tension(6.9, -0.6, 0.4, "$v_{be}$", GRIS)
    c.rombo(9.2, 0.4, gm, "i", lado="izq")
    der = [(10.2, rc, TINTA), (11.7, rb, NARANJA)] + ([(13.2, rl, TINTA)] if rl else [])
    c.cable((9.2, 0.4), (9.2, 0.6), (der[-1][0], 0.6))
    for x, t, col in der:
        c.rv(x, 0.6, -0.8, t, col), c.gnd(x, -0.8), c.nudo(x, 0.6)
    c.texto(der[-1][0], 0.9, "$V_o$", color=AZUL)
    return _fin()


# ---------------------------------------------------------------- Guía 1
def g1_2a():
    c = Analogico((-1, 7.8), (-1.8, 2.8))
    c.vg(0, 1.6, "$V_i$")
    c.cable((0, 1.6), (0, 2.0)), c.rh(0, 1.5, 2.0, "$R_1$ 5k")
    c.nudo(1.5, 2.0), c.ra_masa(1.5, 2.0, "$R_2$ 20k")
    mas, men, sal = c.ao(3.2, 1.6, "+")
    c.cable((1.5, 2.0), mas)
    c.rh(4.6, 6.2, 1.6, "$R_L$ 5k"), c.cable((6.2, 1.6), (6.8, 1.6), (6.8, -0.4))
    c.corriente(5.95, 1.78, "$I_o$", 0.6, color=AZUL)
    c.cable(men, (2.8, 1.2), (2.8, -0.4)), c.nudo(2.8, -0.4)
    c.ra_masa(2.8, -0.4, "$R_3$ 10k"), c.rh(2.8, 6.8, -0.4, "$R_4$ 5k")
    c.nudo(6.8, -0.4), c.ra_masa(6.8, -0.4, "$R_5$ 10k", lado="izq")
    c.texto(2.45, -0.3, "$V_x$", color=NARANJA)
    return _fin()


def g1_2b():
    c = Analogico((-1, 7.8), (-1.8, 2.8))
    mas, men, sal = c.ao(3.2, 1.6, "+")
    c.cable(mas, (2.6, 2.0), (2.6, 1.8)), c.gnd(2.6, 1.8)
    c.rh(4.6, 6.2, 1.6, "$R_L$ 1,8k"), c.cable((6.2, 1.6), (6.8, 1.6), (6.8, -0.2))
    c.corriente(5.95, 1.78, "$I_o$", 0.6, color=AZUL)
    c.cable(men, (2.9, 1.2), (2.9, -0.2))
    c.vg(0, -0.2, "$V_i$"), c.rh(0, 1.7, -0.2, "$R_g$ 20k"), c.cable((1.7, -0.2), (2.9, -0.2))
    c.nudo(1.9, -0.2), c.ra_masa(1.9, -0.2, "$R_1$ 20k"), c.nudo(2.9, -0.2)
    c.rh(2.9, 6.8, -0.2, "$R_2$ 4k"), c.nudo(6.8, -0.2)
    c.ra_masa(6.8, -0.2, "$R_3$ 1k", lado="izq")
    return _fin()


def g1_3():
    c = Analogico((-1, 7.2), (-1.6, 2.8))
    c.vg(0, 1.6, "$V_i$")
    mas, men, sal = c.ao(1.8, 1.6, "+")
    c.cable((0, 1.6), (0, 2.0), mas)
    c.rh(3.2, 4.8, 1.6, "$R_2$ 200"), c.cable((4.8, 1.6), (5.4, 1.6), (5.4, -0.1))
    c.cable(men, (1.4, 1.2), (1.4, -0.1)), c.nudo(1.4, -0.1), c.nudo(5.4, -0.1)
    c.ra_masa(1.4, -0.1, "$R_1$ 1k"), c.ra_masa(5.4, -0.1, "$R_3$ 1k")
    c.rh(1.4, 5.4, -0.1, "$R_L$ 500", abajo=True), c.corriente(1.9, 0.1, "$I_o$", 0.7, color=AZUL)
    c.texto(1.05, 0.0, "$V_x$", color=NARANJA)
    return _fin()


def g1_4(cual):
    c = Analogico((-1, 6.6), (-1.6, 2.8))
    c.vg(0, 1.6, "$V_i$")
    mas, men, sal = c.ao(1.8, 1.6, "+")
    c.cable((0, 1.6), (0, 2.0), mas)
    c.cable(sal, (4.6, 1.6), (4.6, -0.1))
    c.cable(men, (1.4, 1.2), (1.4, -0.1)), c.nudo(1.4, -0.1), c.nudo(4.6, -0.1)
    izq, med, der = ("$R_1$ 4,5k", "$R_2$ 4,5k", "$R_L$ 1k") if cual == "a" else ("$R_L$ 4,5k", "$R_1$ 4,5k", "$R_2$ 4,5k")
    c.ra_masa(1.4, -0.1, izq), c.ra_masa(4.6, -0.1, der), c.rh(1.4, 4.6, -0.1, med)
    c.texto(4.95 if cual == "a" else 1.05, 0.1, "$V_L$", color=AZUL)
    return _fin()


def howland():
    c = Analogico((-1, 6.8), (-1.7, 3.4))
    men, mas, sal = c.ao(3.2, 1.2, "−")
    c.gnd(0.2, 1.4), c.cable((0.2, 1.4), (0.2, 1.6))
    c.rh(0.2, 2.4, 1.6, "$R_a = R$"), c.cable((2.4, 1.6), men), c.nudo(2.4, 1.6)
    c.cable((2.4, 1.6), (2.4, 2.8)), c.rh(2.4, 5.4, 2.8, "$R_b = R$")
    c.cable(sal, (5.4, 1.2)), c.cable((5.4, 2.8), (5.4, -0.2)), c.nudo(5.4, 1.2)
    c.cable(mas, (2.8, 0.8), (2.8, -0.2)), c.nudo(2.8, -0.2)
    c.rh(2.8, 5.4, -0.2, "$R_2 = R$")
    c.vg(0, -0.2, "$V_i$"), c.rh(0, 2.8, -0.2, "$R_1 = R$")
    c.ra_masa(2.8, -0.2, "$R_L$"), c.texto(2.4, -0.55, "$V_L$", color=AZUL)
    c.texto(5.85, 1.2, "$V_o$", color=AZUL)
    return _fin()


def g1_7a():
    c = Analogico((-1.4, 7.4), (-1.6, 3.9))
    c.cable((0, 2.6), (0, 0.8)), c.rh(0, 2.8, 2.6, "$R_2$ 1k"), c.nudo(2.8, 2.6)
    c.ra_masa(2.8, 2.6, "$R_4$ 2k")
    c.rh(2.8, 6.0, 2.6, "$R_5$ 3k", abajo=True), c.cable((2.8, 2.6), (2.8, 3.4), (3.2, 3.4))
    c.rh(3.2, 5.6, 3.4, "$R_L$ 1,5k"), c.cable((5.6, 3.4), (6.0, 3.4), (6.0, 0.4)), c.nudo(6.0, 2.6)
    c.nudo(0, 0.8), c.ra_masa(0, 0.4, "$R_1$ 1k", lado="izq"), c.cable((0, 0.8), (0, 0.4))
    c.cable((0, 0.8), (0.5, 0.8)), c.cable((1.1, 0.8), (1.5, 0.8))
    c.ax.add_patch(Circle((0.8, 0.8), 0.3, fc=FONDO, ec=TINTA, lw=1.6, zorder=3))
    c.texto(0.65, 0.8, "+", fontsize=9), c.texto(0.95, 0.8, "−", fontsize=9), c.texto(0.8, 1.35, "$V_i$")
    c.rh(1.5, 3.2, 0.8, "$R_3$ 10k", abajo=True)
    men, mas, sal = c.ao(3.8, 0.4, "−")
    c.cable((3.2, 0.8), men), c.cable(mas, (3.6, 0.0), (3.6, -0.4)), c.gnd(3.6, -0.4)
    c.cable(sal, (6.0, 0.4)), c.nudo(6.0, 0.4), c.ra_masa(6.0, 0.4, "$R_6$ 1k")
    c.texto(-0.35, 1.2, "$V_x$", color=NARANJA)
    c.texto(6.35, 1.5, "$V_o$", color=AZUL), c.texto(2.45, 2.9, "$V_m$", color=AZUL)
    return _fin()


def g1_7b():
    c = Analogico((-1.4, 6.8), (-2.4, 2.6))
    c.cable((0, 2), (1.6, 2)), c.nudo(1.6, 2)
    c.rv(0, 2, 0.6, "$R_L$ 250", lado="izq"), c.ra_masa(0, 0.6, "$R_1$ 250", lado="izq")
    c.vg(1.6, 2, "$V_i$", masa=False)
    c.rh(1.6, 3.8, 2, "$R_3$ 500"), c.nudo(3.8, 2), c.ra_masa(3.8, 2, "$R_4$ 1k")
    men, mas, sal = c.ao(2.6, -0.4, "−")
    c.cable((1.6, 0.8), (1.6, 0.0), men)
    c.cable(mas, (1.6, -0.8)), c.ra_masa(1.6, -0.8, "$R_2$ 10k", lado="izq")
    c.cable((3.8, 2), (5.6, 2)), c.rv(5.6, 2, 0.2, "$R_5$ 1k"), c.cable((5.6, 0.2), (5.6, -0.4), sal)
    c.texto(1.6, 2.3, "$V_n$", color=AZUL)
    return _fin()


def g1_10b():
    c = Analogico((-1, 6.4), (-2.0, 3.9))
    c.vg(0, 0.6, "$V_i$"), c.rh(0, 1.4, 0.6, "$R_g$ 1k"), c.cap_h(1.4, 2.2, 0.6)
    c.cable((2.2, 0.6), (3.5, 0.6)), c.nudo(2.6, 0.6)
    c.rv(2.6, 3.0, 0.6, "$R_a$ 820k", lado="izq"), c.vdd(2.6, 3.0, "10 V")
    c.ra_masa(2.6, 0.6, "$R_b$ 680k", lado="izq")
    c.npn(4.2, 0.6, "$Q_2$")
    c.rv(4.2, 3.0, 1.3, "$R_L$ 5k"), c.vdd(4.2, 3.0, "10 V")
    c.ra_masa(4.2, -0.1, "$R_e$ 2k", NARANJA)
    c.corriente(5.4, 2.6, "$I_o$", 0, -0.8, color=AZUL)
    return _fin()


def g1_10c():
    c = Analogico((-1, 11.0), (-2.2, 4.3), escala=0.56)
    c.vg(0, 0.6, "$V_i$"), c.cap_h(0, 1.4, 0.6, "$C_i$"), c.cable((1.4, 0.6), (3.1, 0.6)), c.nudo(1.8, 0.6)
    c.rv(1.8, 3.4, 0.6, "$R_a$ 22k", lado="izq"), c.vdd(1.8, 3.4, "15 V")
    c.ra_masa(1.8, 0.6, "$R_b$ 2,5k", lado="izq")
    c.npn(3.8, 0.6, "$Q_1$"), c.rv(3.8, 3.4, 1.7, "$R_{c1}$ 10k"), c.vdd(3.8, 3.4, "15 V")
    c.cable((3.8, 1.3), (3.8, 1.7)), c.nudo(3.8, 1.5), c.cable((3.8, 1.5), (6.1, 1.5))
    c.npn(6.8, 1.5, "$Q_2$"), c.rv(6.8, 3.4, 2.2, "$R_{c2}$ 5k", lado="izq"), c.vdd(6.8, 3.4, "15 V")
    c.cable((3.8, -0.1), (3.8, -0.4)), c.nudo(3.8, -0.4), c.ra_masa(3.8, -0.4, "$R_{e1}$ 1k", NARANJA, "izq")
    c.cable((6.8, 0.8), (6.8, 0.5)), c.nudo(6.8, 0.5)
    c.ra_masa(6.8, 0.5, "$R_{e2}$ 4,7k", lado="izq")
    c.cable((6.8, 0.5), (7.8, 0.5), (7.8, 0.4)), c.capacitor(7.8, -0.2, "$C_e$"), c.gnd(7.8, -0.8)
    c.nudo(6.8, 2.2), c.cap_h(6.8, 8.8, 2.2, "$C_o$"), c.nudo(8.8, 2.2)
    c.cable((8.8, 2.2), (9.8, 2.2)), c.ra_masa(9.8, 2.2, "$R_L$ 10k"), c.texto(9.8, 2.5, "$V_o$", color=AZUL)
    c.cable((8.8, 2.2), (8.8, -1.35), (6.3, -1.35)), c.rh(4.3, 6.3, -1.35, "$R_f$ 10k", NARANJA, abajo=True)
    c.cable((4.3, -1.35), (4.3, -0.4), (3.8, -0.4))
    return _fin()


# ---------------------------------------------------------------- Recopilación de clase 2026
def rec_3():
    c = Analogico((-1, 8.6), (-2.6, 3.6))
    c.vg(0, 0, "$V_g$"), c.cap_h(0, 0.9, 0, "$C_1$"), c.rh(0.9, 2.3, 0, "$R_g$ 100")
    c.cable((2.3, 0), (3.1, 0)), c.nudo(2.6, 0)
    c.npn(3.8, 0, "$Q_1$"), c.gnd(3.8, -0.7)
    c.rv(3.8, 2.8, 1.0, "$R_c$ 450"), c.vdd(3.8, 2.8, "5 V")
    c.cable((3.8, 0.7), (3.8, 1.0)), c.nudo(3.8, 0.9), c.cable((3.8, 0.9), (6.2, 0.9))
    c.nudo(5.4, 0.9), c.ra_masa(5.4, 0.9, "$R_b$ 200", lado="izq")
    c.npn(6.9, 0.9, "$Q_2$"), c.rv(6.9, 2.8, 1.6, "$R_L$ 1k", lado="izq"), c.vdd(6.9, 2.8, "5 V")
    c.corriente(7.3, 2.6, "$I_o$", 0, -0.8, color=AZUL)
    c.cable((6.9, 0.2), (6.9, -1.2)), c.nudo(6.9, -1.2), c.ra_masa(6.9, -1.2, "$R_e$ 700", NARANJA)
    c.rh(2.6, 6.9, -1.2, "$R_f$ 100", NARANJA, abajo=True), c.cable((2.6, -1.2), (2.6, 0))
    return _fin()


def rec_4():
    c = Analogico((-1, 8.8), (-2.6, 3.6))
    c.vg(0, 0, "$V_g$"), c.rh(0, 1.7, 0, "$R_g$ 100"), c.npn(2.4, 0, "$Q_1$")
    c.rv(2.4, 2.8, 1.1, "$R_c$ 4,3k", lado="izq"), c.vdd(2.4, 2.8, "+5 V")
    c.cable((2.4, 0.7), (2.4, 1.1)), c.nudo(2.4, 1.0)
    c.rh(2.4, 5.2, 1.0, "$R_b$ 50k"), c.npn(5.9, 1.0, "$Q_2$"), c.gnd(5.9, 0.3)
    c.rv(5.9, 2.8, 1.7, "$R_L$ 3k", lado="izq"), c.vdd(5.9, 2.8, "+5 V")
    c.nudo(5.9, 1.7), c.cable((5.9, 1.7), (8.0, 1.7)), c.borne(8.07, 1.7), c.texto(8.4, 1.7, "$V_o$", color=AZUL)
    c.nudo(7.4, 1.7), c.cable((7.4, 1.7), (7.4, -0.9)), c.nudo(2.4, -0.9), c.cable((2.4, -0.7), (2.4, -0.9))
    c.rh(2.4, 7.4, -0.9, "$R_f$ 1k", NARANJA), c.rv(2.4, -0.9, -2.1, "$R_e$ 2k", NARANJA)
    c.cable((2.12, -2.1), (2.68, -2.1), lw=2.2), c.texto(2.4, -2.38, "−5 V")
    return _fin()


def rec_5():
    c = Analogico((-1.2, 11.6), (-1.6, 3.6), escala=0.6)
    c.vg(0, 0.6, "$V_g$"), c.cable((0, 0.6), (0, 1.0)), c.rh(0, 1.5, 1.0, "$R_g$"), c.cable((1.5, 1.0), (3.6, 1.0))
    c.nudo(1.9, 1.0), c.ra_masa(1.9, 1.0, "$R_P$"), c.nudo(3.6, 1.0)
    c.ra_masa(3.6, 1.0, r"$r_{\pi1}$"), c.tension(4.4, -0.1, 0.9, "$v_{be1}$", GRIS)
    c.nudo(2.7, 1.0), c.cable((2.7, 1.0), (2.7, 2.6))
    c.rh(2.7, 5.4, 2.6, "$R_1$", NARANJA), c.nudo(5.4, 2.6), c.ra_masa(5.4, 2.6, "$R_3$", NARANJA)
    c.rh(5.4, 10.4, 2.6, "$R_2$", NARANJA), c.cable((10.4, 2.6), (10.4, 1.0))
    c.rombo(6.4, 1.0, "", "i"), c.texto(6.5, 1.28, "$g_mv_{be1}$", fontsize=9.5)
    c.cable((6.4, 1.0), (8.6, 1.0)), c.nudo(7.4, 1.0)
    c.ra_masa(7.4, 1.0, r"$r_{\pi2}$"), c.tension(8.2, 0.9, -0.1, "$v_{be2}$", GRIS)
    c.ax.add_patch(plt.Polygon([(8.6, 1.0), (8.96, 1.32), (9.32, 1.0), (8.96, 0.68)], fc=FONDO, ec=TINTA, lw=1.6, zorder=3))
    c.flecha((9.2, 1.0), (8.7, 1.0)), c.texto(8.96, 1.6, "$g_mv_{be2}$", fontsize=9.5)
    c.cable((9.32, 1.0), (10.4, 1.0)), c.nudo(10.4, 1.0)
    c.ra_masa(10.4, 1.0, "$R_L$"), c.texto(10.8, 1.2, "$V_o$", color=AZUL)
    return _fin()


def rec_6():
    c = Analogico((-1.4, 11.6), (-4.4, 5.0), escala=0.56)
    c.cable((2.0, 4.4), (8.8, 4.4)), c.texto(9.1, 4.4, "6 V", ha="left")
    c.borne(0, 0), c.texto(-0.4, 0, "$V_g$"), c.cable((0.07, 0), (1.3, 0))
    c.npn(2.0, 0, "$Q_1$"), c.rv(2.0, 4.4, 0.9, "$R_a$ 9k", lado="izq"), c.cable((2.0, 0.7), (2.0, 0.9))
    c.nudo(2.0, 0.8), c.cable((2.0, 0.8), (3.3, 0.8))
    c.npn(4.0, 0.8, "$Q_2$"), c.gnd(4.0, 0.1), c.rv(4.0, 4.4, 1.7, "$R_b$ 5k", lado="izq")
    c.cable((4.0, 1.5), (4.0, 1.7)), c.nudo(4.0, 1.6), c.cable((4.0, 1.6), (5.5, 1.6))
    c.npn(6.2, 1.6, "$Q_3$"), c.rv(6.2, 4.4, 2.5, "$R_c$ 600", lado="izq"), c.cable((6.2, 2.3), (6.2, 2.5))
    c.nudo(6.2, 2.4), c.cable((6.2, 2.4), (7.7, 2.4)), c.npn(8.4, 2.4, "$Q_4$"), c.cable((8.4, 3.1), (8.4, 4.4))
    c.cable((2.0, -0.7), (2.0, -1.0)), c.nudo(2.0, -1.0), c.ra_masa(2.0, -1.0, "$R_{e1}$ 100", NARANJA)
    c.cable((6.2, 0.9), (6.2, -1.0)), c.nudo(6.2, -1.0), c.ra_masa(6.2, -1.0, "$R_{e2}$ 100", NARANJA)
    c.rh(2.0, 6.2, -1.0, "$R_f$ 640", NARANJA)
    c.cable((8.4, 1.7), (8.4, 1.2)), c.nudo(8.4, 1.2), c.cable((8.4, 1.2), (9.6, 1.2)), c.borne(9.67, 1.2)
    c.texto(10.0, 1.2, "$V_o$", color=AZUL)
    c.rv(8.4, 1.2, -0.6, "$R_g$ 3k"), c.cable((8.4, -0.6), (8.4, -2.8)), c.nudo(8.4, -1.2)
    c.cable((8.4, -1.2), (9.8, -1.2)), c.ig(9.8, -1.2, "$I_1$\n0,75 mA", arriba=False, lado="der")
    c.cable((8.4, -2.8), (7.6, -2.8)), c.rh(1.0, 7.6, -2.8, "$R_d$ 12k"), c.cable((1.0, -2.8), (1.0, 0)), c.nudo(1.0, 0)
    c.nudo(7.6, -2.8), c.capacitor(7.6, -3.4, "$C_b$"), c.gnd(7.6, -4.0)
    c.corriente(6.75, 0.6, "$I_o$", 0, -0.8, color=AZUL)
    return _fin()


def inversor_carga_flotante():
    """Guía 1.1c: inversor con la carga en el lugar de Rf."""
    c = Analogico((-1, 6.0), (-0.6, 3.3))
    _inversor(c, rg="$R_1$", rf="$R_L$", rl=None)
    c.corriente(4.2, 2.42, "$I_o$", -0.6, color=AZUL, sep=-0.26)
    return _fin()
