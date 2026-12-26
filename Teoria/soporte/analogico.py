"""Kit para circuitos analógicos: amplía el Lienzo de diagramas.py con operacionales,
transistores bipolares, fuentes controladas y las marcas G-A-C-R de los bloques."""
import numpy as np
from matplotlib.patches import Arc, Circle, Polygon

from diagramas import LW, Lienzo, _fin  # noqa: F401  (_fin se reexporta)
from estilo import AGUA, AZUL, AZUL_SUAVE, FONDO, GRIS, NARANJA, TINTA, VIOLETA

COLOR_BLOQUE = {"G": VIOLETA, "A": AZUL, "C": AGUA, "R": NARANJA}


class Analogico(Lienzo):
    # -- resistencias con sus cables hasta los extremos
    def rh(self, x1, x2, y, nombre="", color=TINTA, abajo=False):
        """Resistencia horizontal entre x1 y x2."""
        xm = (x1 + x2) / 2
        self.cable((x1, y), (xm - 0.36, y), color=color)
        self.cable((xm + 0.36, y), (x2, y), color=color)
        self.ax.add_patch(Polygon([(xm - .36, y - .13), (xm + .36, y - .13), (xm + .36, y + .13),
                                   (xm - .36, y + .13)], fc=FONDO, ec=color, lw=LW, zorder=3))
        self.texto(xm, y + (-0.36 if abajo else 0.34), nombre, fontsize=9.5, color=color)

    def rv(self, x, y1, y2, nombre="", color=TINTA, lado="der"):
        """Resistencia vertical entre y1 e y2."""
        ym, a, b = (y1 + y2) / 2, max(y1, y2), min(y1, y2)
        self.cable((x, a), (x, ym + 0.36), color=color)
        self.cable((x, b), (x, ym - 0.36), color=color)
        self.ax.add_patch(Polygon([(x - .13, ym - .36), (x + .13, ym - .36), (x + .13, ym + .36),
                                   (x - .13, ym + .36)], fc=FONDO, ec=color, lw=LW, zorder=3))
        d = 0.24 if lado == "der" else -0.24
        self.texto(x + d, ym, nombre, ha="left" if d > 0 else "right", fontsize=9.5, color=color)

    def ra_masa(self, x, y, nombre="", color=TINTA, lado="der"):
        """Resistencia de (x, y) a masa."""
        self.rv(x, y, y - 1.2, nombre, color, lado)
        self.gnd(x, y - 1.2)

    # -- fuentes: (x, y) es el terminal de arriba; el de abajo queda en y - 1.2
    def vg(self, x, y, nombre="", masa=True, lado="izq"):
        self.fuente(x, y - 0.6)
        d = -0.42 if lado == "izq" else 0.42
        self.texto(x + d, y - 0.6, nombre, ha="right" if d < 0 else "left", fontsize=9.5)
        if masa:
            self.gnd(x, y - 1.2)

    def ig(self, x, y, nombre="", masa=True, arriba=True, lado="izq"):
        self.cable((x, y), (x, y - 0.3))
        self.cable((x, y - 0.9), (x, y - 1.2))
        self.ax.add_patch(Circle((x, y - 0.6), 0.3, fc=FONDO, ec=TINTA, lw=LW, zorder=3))
        p, q = (x, y - 0.8), (x, y - 0.38)
        self.flecha(*((p, q) if arriba else (q, p)))
        d = -0.42 if lado == "izq" else 0.42
        self.texto(x + d, y - 0.6, nombre, ha="right" if d < 0 else "left", fontsize=9.5)
        if masa:
            self.gnd(x, y - 1.2)

    def rombo(self, x, y, nombre="", tipo="v", color=TINTA, masa=True, lado="der", arriba=False,
              relleno=FONDO):
        """Fuente controlada, de tensión ("v") o de corriente ("i"), entre y e y - 1.2."""
        ym = y - 0.6
        self.cable((x, y), (x, ym + 0.36), color=color)
        self.cable((x, y - 1.2), (x, ym - 0.36), color=color)
        self.ax.add_patch(Polygon([(x, ym + .36), (x + .32, ym), (x, ym - .36), (x - .32, ym)],
                                  fc=relleno, ec=color, lw=LW, zorder=3))
        if tipo == "v":
            self.texto(x, ym + 0.14, "+", fontsize=8, color=color)
            self.texto(x, ym - 0.14, "−", fontsize=8, color=color)
        else:
            p, q = (x, ym - 0.24), (x, ym + 0.26)
            self.flecha(*((p, q) if arriba else (q, p)), color=color)
        d = 0.4 if lado == "der" else -0.4
        self.texto(x + d, ym, nombre, ha="left" if d > 0 else "right", fontsize=9.5, color=color)
        if masa:
            self.gnd(x, y - 1.2)

    # -- activos
    def ao(self, x, y, arriba="+", nombre=""):
        """Operacional con el borde izquierdo en x. Devuelve (entrada de arriba, de abajo, salida)."""
        self.ax.add_patch(Polygon([(x, y + .8), (x + 1.4, y), (x, y - .8)], closed=True, fc=AZUL_SUAVE,
                                  ec=TINTA, lw=LW, joinstyle="round", zorder=3))
        abajo = "−" if arriba == "+" else "+"
        self.texto(x + 0.2, y + 0.4, "+" if arriba == "+" else "−", fontsize=11)
        self.texto(x + 0.2, y - 0.4, abajo, fontsize=11)
        self.texto(x + 0.62, y, nombre, fontsize=9)
        return (x, y + 0.4), (x, y - 0.4), (x + 1.4, y)

    def npn(self, x, y, nombre="", color=TINTA):
        """Colector (x, y + 0.7), emisor (x, y - 0.7), base (x - 0.7, y)."""
        self.cable((x - 0.7, y), (x - 0.25, y), color=color)
        self.cable((x - 0.25, y + 0.32), (x - 0.25, y - 0.32), color=color, lw=2.6)
        self.cable((x - 0.25, y + 0.13), (x, y + 0.36), (x, y + 0.7), color=color)
        self.cable((x, y - 0.36), (x, y - 0.7), color=color)
        self.flecha((x - 0.25, y - 0.13), (x + 0.01, y - 0.38), color=color)
        self.texto(x + 0.14, y, nombre, ha="left", fontsize=9, color=GRIS)

    def cap_h(self, x1, x2, y, nombre=""):
        xm = (x1 + x2) / 2
        self.cable((x1, y), (xm - 0.07, y))
        self.cable((xm + 0.07, y), (x2, y))
        for d in (-0.07, 0.07):
            self.cable((xm + d, y - 0.24), (xm + d, y + 0.24), lw=2.4)
        self.texto(xm, y + 0.42, nombre, fontsize=9.5)

    # -- anotaciones
    def corriente(self, x, y, nombre, dx=0.6, dy=0.0, color=NARANJA, sep=0.22):
        """Flecha de corriente que arranca en (x, y), dibujada al lado del cable."""
        self.flecha((x, y), (x + dx, y + dy), color=color)
        if dx:
            self.texto(x + dx / 2, y + sep, nombre, color=color, fontsize=9.5)
        else:
            self.texto(x + sep, y + dy / 2, nombre, color=color, fontsize=9.5,
                       ha="left" if sep > 0 else "right")

    def tension(self, x, y1, y2, nombre, color=NARANJA, lado="der"):
        """Tensión medida de y1 (−) a y2 (+)."""
        self.flecha((x, y1), (x, y2), color=color, curva=0.25 if lado == "der" else -0.25)
        d = 0.38 if lado == "der" else -0.38
        self.texto(x + d, (y1 + y2) / 2, nombre, ha="left" if d > 0 else "right", color=color, fontsize=9.5)

    def corte(self, x, y, a, b, vertical=False):
        """Marca ")(" que separa el bloque a (izquierda o arriba) del bloque b."""
        for s, letra in ((-1, a), (1, b)):
            col = COLOR_BLOQUE[letra]
            if vertical:
                cx, cy, ang = x, y - s * 0.24, (90 if s > 0 else 270)
                lx, ly = x + 0.36, y - s * 0.19
            else:
                cx, cy, ang = x + s * 0.24, y, (180 if s > 0 else 0)
                lx, ly = x + s * 0.2, y + 0.36
            self.ax.add_patch(Arc((cx, cy), 0.36, 0.44 if not vertical else 0.36, angle=0, theta1=ang - 55, theta2=ang + 55,
                                  color=col, lw=2.2, zorder=6))
            self.texto(lx, ly, letra, color=col, weight="bold", fontsize=9)


# ---------------------------------------------------------------- dibujos que se repiten
def abierto(suma, muestrea, si, rs, ri, ra, a0, ro, rl, rb, so=None, ax=None):
    """El nuevo amplificador básico: el operacional con las cargas RA y RB del realimentador.

    suma, muestrea: "V" o "I". Las demás son los textos de cada elemento; None lo omite.
    """
    d = 0 if suma == "V" else 2.7      # la entrada por nodo es más ancha
    c = Analogico((-1.6, 10.6 + d), (-0.6, 2.7), ax=ax)
    y = 2.0
    if suma == "V":
        c.vg(0, 1.4, si)
        c.cable((0, 1.4), (0, y))
        x = 0
        if rs:
            c.rh(0, 1.5, y, rs)
            x = 1.5
        else:
            c.cable((0, y), (0.9, y))
            x = 0.9
        c.cable((x, y), (3.1, y), (3.1, 1.95))
        if ra:
            c.rv(3.1, 1.95, 1.05, ri)
            c.rv(3.1, 1.05, 0.1, ra, NARANJA)
        else:
            c.rv(3.1, 1.95, 0.1, ri)
        c.gnd(3.1, 0.1)
        c.tension(2.6, 1.15, 1.9, r"$\varepsilon$", GRIS, "izq")
    else:
        c.ig(0, 1.6, si)
        c.cable((0, 1.6), (0, y))
        xs = [(t, col) for t, col in ((rs, TINTA), (ra, NARANJA), (ri, TINTA)) if t]
        x = 0
        for t, col in xs:
            x += 1.6
            c.rv(x, y, 0.4, t, col)
            c.gnd(x, 0.4)
            c.nudo(x, y) if (t, col) != xs[-1] else None
        c.cable((0, y), (x, y))
        c.tension(x + 1.35, 1.8, 0.6, r"$\varepsilon$", GRIS, "der")
    c.rombo(5.6 + d, 1.6, a0, lado="izq")
    c.cable((5.6 + d, 1.6), (5.6 + d, y))
    c.rh(5.6 + d, 7.0 + d, y, ro)
    if muestrea == "V":
        c.rv(7.6 + d, y, 0.4, rl)
        c.gnd(7.6 + d, 0.4)
        c.cable((7.0 + d, y), (9.6 + d, y))
        c.nudo(7.6 + d, y)
        if rb:
            c.rv(9.0 + d, y, 0.4, rb, NARANJA)
            c.gnd(9.0 + d, 0.4)
            c.nudo(9.0 + d, y)
        c.borne(9.7 + d, y)
        c.texto(9.9 + d, y, so or "$V_o$", ha="left", color=AZUL)
    else:
        c.rh(7.0 + d, 8.6 + d, y, rl)
        c.corriente(8.3 + d, y + 0.18, so or "$I_o$", color=AZUL)
        c.cable((8.6 + d, y), (9.2 + d, y), (9.2 + d, 1.6))
        c.rv(9.2 + d, 1.6, 0.4, rb, NARANJA)
        c.gnd(9.2 + d, 0.4)
    return _fin() if ax is None else c


def cuadripolo(c, x, y, tipo, n11, n12, n21, n22, tacha=True):
    """Dibuja un modelo Z, Y, H o G con el puerto 1 en (x, y). Ocupa 7,4 x 1,8."""
    entrada_v, salida_v = tipo in "ZH", tipo in "ZG"
    c.borne(x, y), c.borne(x, y - 1.6)
    c.texto(x - 0.35, y - 0.8, "$V_1$", fontsize=9)
    c.corriente(x + 0.1, y + 0.16, "$I_1$", 0.45, color=GRIS)
    if entrada_v:
        c.rh(x + 0.7, x + 1.9, y, n11, abajo=False)
        c.cable((x + 0.07, y), (x + 0.7, y))
        c.cable((x + 1.9, y), (x + 2.4, y), (x + 2.4, y - 0.2))
        c.rombo(x + 2.4, y - 0.2, n12, "v", NARANJA, masa=False, relleno="#fdeadf", lado="izq")
        c.cable((x + 2.4, y - 1.4), (x + 2.4, y - 1.6), (x + 0.07, y - 1.6))
    else:
        c.cable((x + 0.07, y), (x + 2.4, y), (x + 2.4, y - 0.2))
        c.rv(x + 1.3, y, y - 1.6, n11, lado="izq")
        c.nudo(x + 1.3, y), c.nudo(x + 1.3, y - 1.6)
        c.rombo(x + 2.4, y - 0.2, n12, "i", NARANJA, masa=False, relleno="#fdeadf", lado="der")
        c.cable((x + 2.4, y - 1.4), (x + 2.4, y - 1.6), (x + 0.07, y - 1.6))
    X = x + 8.2
    c.borne(X, y), c.borne(X, y - 1.6)
    c.texto(X + 0.35, y - 0.8, "$V_2$", fontsize=9)
    c.corriente(X - 0.1, y + 0.16, "$I_2$", -0.45, color=GRIS)
    xr = X - 2.4
    if salida_v:
        c.rh(X - 1.7, X - 0.5, y, n22)
        c.cable((X - 0.5, y), (X - 0.07, y))
        c.cable((X - 1.7, y), (xr, y), (xr, y - 0.2))
        c.rombo(xr, y - 0.2, n21, "v", GRIS, masa=False, lado="der")
    else:
        c.cable((X - 0.07, y), (xr, y), (xr, y - 0.2))
        c.rv(X - 1.3, y, y - 1.6, n22)
        c.nudo(X - 1.3, y), c.nudo(X - 1.3, y - 1.6)
        c.rombo(xr, y - 0.2, n21, "i", GRIS, masa=False, lado="izq")
    c.cable((xr, y - 1.4), (xr, y - 1.6), (X - 0.07, y - 1.6))
    if tacha:
        c.cable((xr - 0.4, y - 1.2), (xr + 0.4, y - 0.4), color="#c0392b", lw=1.8)
