from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("El producto de matrices es lineal", "The product of matrices is linear")

COLOR_LAMBDA = COLOR_ESCALAR
# colores de la tanda de las lecciones 3 a 5: A naranja, B morado, C verde vivo; el escalar, amarillo
COLOR_MA, COLOR_MB, COLOR_MC = COLOR_B, PURPLE_A, ManimColor("#57E05A")

A_COLS = [[1, 0], [2, 1]]   # el ejemplo de la escena 2 (no está en el libro): columnas de A,
B_COLS = [[0, 1], [1, 0]]   # de B
C_COLS = [[1, 2], [3, 1]]   # y de C; (A+B)C = AC + BC tiene las columnas (7, 3) y (6, 4)


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas (L03-V01)."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda (L03-V01)."""
    return [por(A_cols, b) for b in B_cols]


def suma(A_cols, B_cols):
    """Las columnas de la suma de dos matrices: la suma de las columnas."""
    return [[x + y for x, y in zip(a, b)] for a, b in zip(A_cols, B_cols)]


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def senala(escena, mobs, factor=1.2, run_time=0.25):
    """La indicación habitual de la serie (más grande y en amarillo, sin recuadro). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def cantinela(escena, pasos, factor=1.06, color=COLOR_ESCALAR, cola=0.6):
    """En cada marca se resalta la expresión entera que nombra el verbo y se sostiene hasta la marca siguiente; entonces
    vuelve a su color y tamaño (L02-V02). pasos = [(marca, [mobjects])]. Con color=None solo crece (lo que está junto a
    algo amarillo no se pone amarillo)."""
    previo = []
    for marca, mobs in pasos:
        escena.wait_until_bookmark(marca)
        if previo:
            escena.play(*[Transform(m, g) for m, g in previo], run_time=0.12)
        previo = [(m, m.copy()) for m in mobs]
        escena.play(*[(m.animate.scale(factor) if color is None else m.animate.set_color(color).scale(factor)) for m in mobs],
                    run_time=0.13)
    escena.wait(cola)
    escena.play(*[Transform(m, g) for m, g in previo], run_time=0.25)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada)."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m


def matriz(columnas, escala=0.75, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (L02-V05)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def con_nombre(tex, mob, colores, n, font_size=48):
    """«A = » delante de una matriz, con la letra en su color (L03-V01)."""
    return VGroup(colorea(tx(tex, font_size=font_size), colores, n), mob).arrange(RIGHT, buff=0.2)


def rotulada(mob, tex, colores, n, font_size=36):
    """El nombre de una matriz del ejemplo, debajo de ella, con las letras en su color."""
    return colorea(tx(tex, font_size=font_size), colores, n).next_to(mob, DOWN, buff=0.18)


def cabecera_de(texto, font_size=44):
    """La cabecera de una escena; si es larga, se reduce para que quepa."""
    c = Tex(texto, font_size=font_size).set_color(COLOR_TITULO)
    c.scale_to_fit_width(min(c.width, 12.4))
    return c.to_edge(UP)


CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador

# trozos de las fórmulas (glifos contados con tmp/glifos_L03-V03/glifos.py, 2026-12-24)
MA, MB, MC, LAM = r"\Mat{A}", r"\Mat{B}", r"\Mat{C}", r"\lambda"
BL, BR = r"\big(", r"\big)"                                       # paréntesis de fuera
def CJ(m): return rf"\VectCpE{{{m}}}{{j}}"                        # ( M | j ): 5 glifos
def CJs(m): return rf"\VectCpE*{{{m}}}{{j}}"                      # el mismo, con paréntesis pequeños (dentro de otros)
def CS(m): return rf"\VectC{{{m}}}{{j}}"                          # M | j: 3 glifos
def PJ(a, b): return rf"\elemRp{{\MN{{{a}}}{{{b}}}}}{{j}}"        # ( M N ) | j: 6 glifos
PJs = r"\elemRp*{\MN{A}{B}}{j}"                                   # ( A B ) | j, con paréntesis pequeños: 6 glifos
P0 = r"\elemR{\big((\Mat{A}+\Mat{B})\Mat{C}\big)}{j}"             # ( ( A + B ) C ) | j: 10 glifos
P4 = r"\elemRp{\MN{A}{C}+\MN{B}{C}}{j}"                           # ( A C + B C ) | j: 9 glifos
Q0 = r"\elemR{\big(\Mat{A}(\Mat{B}+\Mat{C})\big)}{j}"             # ( A ( B + C ) ) | j: 10 glifos
SBC = r"\elemRp*{\Mat{B}+\Mat{C}}{j}"                             # ( B + C ) | j: 7 glifos
Q5 = r"\elemRp{\MN{A}{B}+\MN{A}{C}}{j}"                           # ( A B + A C ) | j: 9 glifos
R0 = r"\elemR{\big(\Mat{A}(\lambda\Mat{B})\big)}{j}"              # ( A ( λ B ) ) | j: 9 glifos
SLB = r"\elemRp*{\lambda\Mat{B}}{j}"                              # ( λ B ) | j: 6 glifos
R5 = r"\elemR{\big(\lambda(\MN{A}{B})\big)}{j}"                   # ( λ ( A B ) ) | j: 9 glifos
W0 = r"\elemR{\big((\lambda\Mat{A})\Mat{B}\big)}{j}"              # ( ( λ A ) B ) | j: 9 glifos

# color de cada glifo de cada trozo: A naranja, B morado, C verde; el escalar, amarillo
COLORES = {MA: {0: COLOR_MA}, MB: {0: COLOR_MB}, MC: {0: COLOR_MC}, LAM: {0: COLOR_LAMBDA},
           CJ("B"): {1: COLOR_MB}, CJ("C"): {1: COLOR_MC}, CJs("B"): {1: COLOR_MB}, CS("B"): {0: COLOR_MB}, CS("C"): {0: COLOR_MC},
           PJ("A", "B"): {1: COLOR_MA, 2: COLOR_MB}, PJ("A", "C"): {1: COLOR_MA, 2: COLOR_MC}, PJ("B", "C"): {1: COLOR_MB, 2: COLOR_MC},
           PJs: {1: COLOR_MA, 2: COLOR_MB},
           P0: {2: COLOR_MA, 4: COLOR_MB, 6: COLOR_MC}, P4: {1: COLOR_MA, 2: COLOR_MC, 4: COLOR_MB, 5: COLOR_MC},
           Q0: {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_MC}, SBC: {1: COLOR_MB, 3: COLOR_MC},
           Q5: {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_MA, 5: COLOR_MC},
           R0: {1: COLOR_MA, 3: COLOR_LAMBDA, 4: COLOR_MB}, SLB: {1: COLOR_LAMBDA, 2: COLOR_MB},
           R5: {1: COLOR_LAMBDA, 3: COLOR_MA, 4: COLOR_MB}, W0: {2: COLOR_LAMBDA, 3: COLOR_MA, 5: COLOR_MB}}


class Linea:
    """Una línea de cadena: una sola MathTex partida en trozos por su número de glifos (L02-V02)."""
    _n = {}

    def __init__(self, trozos, font_size=40):
        self.trozos = list(trozos)
        self.tex = MathTex("".join(self.trozos), tex_template=myTemplate, font_size=font_size)
        self.g = self.tex[0]
        self.ini, k = [], 0
        for t in self.trozos:
            if t not in Linea._n:
                Linea._n[t] = len(MathTex(t, tex_template=myTemplate)[0])
            self.ini.append(k); k += Linea._n[t]
        assert k == len(self.g), (self.trozos, k, len(self.g))
        for t, trozo in enumerate(self.trozos):
            for j, c in COLORES.get(trozo, {}).items():
                self.g[self(t, j)].set_color(c)

    def __call__(self, t, k=None):
        if k is None:
            return list(range(self.ini[t], self.ini[t] + Linea._n[self.trozos[t]]))
        assert 0 <= k < Linea._n[self.trozos[t]], (t, k)
        return self.ini[t] + k

    def trozo(self, t):
        return VGroup(*[self.g[i] for i in self(t)])


def igual_trozo(lo, to, ld, td):
    """Un trozo que pasa entero, glifo a glifo (los dos trozos tienen los mismos glifos)."""
    return list(zip(lo(to), ld(td)))


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9, tenue=False,
           con_moviles=()):
    """Una línea nace de la anterior (L02-V02). Índices de glifos de lo y ld. Primero lo que no cambia (fijos), que
    baja atenuado si tenue=True; en la marca viaja lo que el paso mueve (moviles) y surge lo nuevo (aparecen). El igual
    llega con lo que el paso mueve, salvo que haya fijos sin atenuar. con_moviles: animaciones que van a la vez que lo
    que el paso mueve. Comprueba que cada glifo del destino tiene origen o aparece."""
    destino = list(range(len(ld.g)))
    igual = ld(0)   # la línea empieza por su igual
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen) | set(igual))
    assert cubiertos == destino, (sorted(set(destino) - set(cubiertos)), sorted(set(cubiertos) - set(destino)))
    if tenue:
        for _, j in fijos:
            ld.g[j].set_opacity(0.3)
    igual_ya = bool(fijos) and not tenue
    antes_ = [*extra, *[FadeIn(ld.g[j]) for j in (igual if igual_ya else [])],
              *[TransformFromCopy(lo.g[i], ld.g[j]) for i, j in fijos]]
    if antes_:
        escena.play(*antes_, run_time=t_fijos)
    enciende = ([] if igual_ya else [FadeIn(ld.g[j]) for j in igual]) + ([ld.g[j].animate.set_opacity(1) for _, j in fijos] if tenue else [])
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:   # dos glifos de origen se reúnen en uno: el segundo viaja como copia y se retira
            viajero = lo.g[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, ld.g[j].copy()))
        else:
            vistos.add(j); anims.append(TransformFromCopy(lo.g[i], ld.g[j]))
    escena.play(*anims, *enciende, *con_moviles, *[FadeIn(ld.g[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)


def entera(escena, linea):
    """Tras nacer glifo a glifo, la línea vuelve a estar en la escena como un solo objeto."""
    escena.remove(*linea.g); escena.add(linea.tex)


def coloca_cadena(lineas, y_sup=0.15, salto=0.7, sangria=0.6, ancho_max=12.6, x_izq=None):
    """La primera línea arriba y las siguientes (que empiezan por '=') sangradas; todas a la misma escala. Centrada, o
    con el borde izquierdo en x_izq. Si la línea más ancha no cabe, todas se reducen igual."""
    ancho = max(max(l.tex.width for l in lineas[1:]) + sangria, lineas[0].tex.width)
    if ancho > ancho_max:
        for l in lineas:
            l.tex.scale(ancho_max/ancho)
        sangria *= ancho_max/ancho; ancho = ancho_max
    x0 = -ancho/2 if x_izq is None else x_izq
    for k, l in enumerate(lineas):
        l.tex.move_to([0, y_sup - k*salto, 0]).align_to([x0 + (sangria if k else 0), 0, 0], LEFT)


# las piezas del panel: la linealidad del producto de una matriz por un vector (L02-V07 y L02-V08) y las definiciones
# por columnas (L03-V01 y L01-V13)
PIEZAS = {"mv_suma_m": r"(\Mat{A}+\Mat{B})\Vect{c}=\MV{A}{c}+\MV{B}{c}",
          "mv_suma_v": r"\Mat{A}(\Vect{b}+\Vect{c})=\MV{A}{b}+\MV{A}{c}",
          "mv_esc_v":  r"\Mat{A}(\lambda\Vect{b})=\lambda(\MV{A}{b})",
          "mv_esc_m":  r"(\lambda\Mat{A})\Vect{b}=\lambda(\MV{A}{b})",
          "prod":      r"\elemRp{\MN{A}{B}}{j}=\Mat{A}\VectCpE{B}{j}",
          "suma_m":    r"\elemRp{\Mat{A}+\Mat{B}}{j}=\VectC{A}{j}+\VectC{B}{j}",
          "esc_m":     r"\elemRp{\lambda\Mat{A}}{j}=\lambda\VectCpE{A}{j}"}


class Panel:
    """Panel de herramientas (V06, L02-V02, L02-V06 a V08) con dos columnas: las reglas ya demostradas y las
    definiciones que pide la demostración. Cada uso se cuenta con una insignia y la campanita."""
    def __init__(self, escena, izquierda, derecha, y_sup=2.95, font_size=28):
        self.escena, self.piezas, self.usos, self.contadores, self.cajas = escena, {}, {}, {}, {}
        titulos = ((tr("Regla ya demostrada", "Rule already proved"), tr("Reglas ya demostradas", "Rules already proved")),
                   (tr("Definición", "Definition"), tr("Definiciones", "Definitions")))
        cols = []
        for claves, (uno, varios) in zip((izquierda, derecha), titulos):
            g = VGroup(*[MathTex(PIEZAS[c], tex_template=myTemplate, font_size=font_size) for c in claves])
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            for c, m in zip(claves, g):
                self.piezas[c] = m
            cols.append(VGroup(Tex(uno if len(claves) == 1 else varios, font_size=28).set_color(GRAY_B), g).arrange(DOWN, aligned_edge=LEFT, buff=0.2))
        self.izq = cols[0].to_edge(LEFT, buff=0.35)
        self.der = cols[1].to_edge(RIGHT, buff=1.0)
        for g in cols:
            g.align_to([0, y_sup, 0], UP)
        self.todo = VGroup(*cols)

    def anim_sostiene(self, claves, factor=1.1):
        """Animaciones que señalan las piezas de forma sostenida (amarillas y algo mayores, creciendo desde su borde
        izquierdo para no salirse de la pantalla) y copias del estado anterior, para `suelta` (L02-V06)."""
        antes = [self.piezas[c].copy() for c in claves]
        return antes, [self.piezas[c].animate.set_color(COLOR_ESCALAR).scale(factor, about_edge=LEFT) for c in claves]

    def sostiene(self, claves, factor=1.1, run_time=0.25):
        antes, anims = self.anim_sostiene(claves, factor)
        self.escena.play(*anims, run_time=run_time)
        return antes

    def suelta(self, claves, antes, run_time=0.25):
        self.escena.play(*[Transform(self.piezas[c], a) for c, a in zip(claves, antes)], run_time=run_time)

    def presenta(self, pasos, factor=1.18):
        """Al presentar el panel (Marcos, 2026-12-18): cada pieza queda señalada, amarilla y algo mayor, todo el tiempo
        que la voz habla de ella: desde su marca hasta la marca de la siguiente, y la última hasta que acaba la
        locución. pasos = [(marca, clave, animaciones que van antes de señalarla)]."""
        previo = None
        for marca, clave, antes_ in pasos:
            self.escena.wait_until_bookmark(marca)
            if previo:
                self.suelta(*previo, run_time=0.15)
            if antes_:
                self.escena.play(*antes_, run_time=0.5)
            previo = ([clave], self.sostiene([clave], factor))
        self.escena.wait(max(0.1, self.escena.current_tracker.get_remaining_duration()))
        self.suelta(*previo)

    def pista(self, *claves):
        """Las piezas que hacen falta pasan a amarillo y se recuadran."""
        for c in claves:
            self.cajas[c] = marco(self.piezas[c])
        self.escena.play(*[self.piezas[c].animate.set_color(COLOR_ESCALAR) for c in claves],
                         *[Create(self.cajas[c]) for c in claves], run_time=0.8)

    def quita_pista(self):
        self.escena.play(*[self.piezas[c].animate.set_color(WHITE) for c in self.cajas],
                         *[FadeOut(b) for b in self.cajas.values()], run_time=0.5)
        self.cajas = {}

    def cuenta(self, clave, run_time=0.5):
        """Después del paso: sube el contador de usos de la pieza, con la campanita (insignia de V06)."""
        pieza = self.piezas[clave]
        self.usos[clave] = self.usos.get(clave, 0) + 1
        disco = Circle(radius=0.17, fill_color=COLOR_TITULO, fill_opacity=1, stroke_width=0)
        numero = Tex(f"\\textbf{{{self.usos[clave]}}}", font_size=24).set_color(WHITE).move_to(disco)
        nuevo = VGroup(disco, numero).move_to([pieza.get_right()[0] + 0.3 + 0.17, pieza.get_y() + 0.1, 0])
        self.escena.add_sound(CAMPANITA)
        if clave in self.contadores:
            self.escena.play(ReplacementTransform(self.contadores[clave], nuevo), run_time=run_time)
        else:
            self.escena.play(FadeIn(nuevo, scale=0.5), run_time=run_time)
        self.contadores[clave] = nuevo


def paso(escena, panel, claves, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.1, tenue=False,
         en_marca=False, hasta=None):
    """Un paso con panel (L02-V06; Marcos, 2026-12-14). La pieza del panel queda señalada (amarilla y algo mayor) todo
    el tiempo que la voz habla de ella: desde ya (o, con en_marca=True, desde la marca, a la vez que viaja lo que el
    paso mueve) hasta que la voz acaba la frase (o hasta la marca `hasta`, si la locución sigue con otro paso).
    Entonces la pieza vuelve y suben los contadores con la campanita."""
    if en_marca:
        antes, con = panel.anim_sostiene(claves)
    else:
        antes, con = panel.sostiene(claves), []
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, t_moviles=t_moviles, tenue=tenue, con_moviles=con)
    entera(escena, ld)
    if hasta is not None:
        escena.wait_until_bookmark(hasta)
    else:
        escena.wait(max(0.1, escena.current_tracker.get_remaining_duration()))
    panel.suelta(claves, antes)
    for c in claves:
        panel.cuenta(c)


def rehace(escena, L, pares, run_time=1.3):
    """Escenifica una regla en su enunciado (L02-V02): el lado derecho se atenúa y se vuelve a formar con copias de los
    glifos del izquierdo, que viajan a su sitio (pares = [(trozo origen, trozo destino)], trozos de un glifo)."""
    destinos = sorted({d for _, d in pares})
    escena.play(*[L.g[L.ini[d]].animate.set_opacity(0.15) for d in destinos], run_time=0.3)
    viajeros = [L.g[L.ini[o]].copy() for o, _ in pares]
    escena.play(*[v.animate.move_to(L.g[L.ini[d]]) for v, (_, d) in zip(viajeros, pares)], run_time=run_time)
    escena.remove(*viajeros)
    for d in destinos:
        L.g[L.ini[d]].set_opacity(1)


# los cuatro enunciados, por trozos de un glifo
def ley_suma_1(font_size=44):      # ( A + B ) C = A C + B C
    return Linea(["(", MA, "+", MB, ")", MC, "=", MA, MC, "+", MB, MC], font_size)


def ley_suma_2(font_size=44):      # A ( B + C ) = A B + A C
    return Linea([MA, "(", MB, "+", MC, ")", "=", MA, MB, "+", MA, MC], font_size)


def ley_escalar_1(font_size=44):   # ( λ A ) B = λ ( A B )
    return Linea(["(", LAM, MA, ")", MB, "=", LAM, "(", MA, MB, ")"], font_size)


def ley_escalar_2(font_size=44):   # A ( λ B ) = λ ( A B )
    return Linea([MA, "(", LAM, MB, ")", "=", LAM, "(", MA, MB, ")"], font_size)


def tres_iguales(font_size=52):    # ( λ A ) B = A ( λ B ) = λ ( A B ): 17 trozos de un glifo
    return Linea(["(", LAM, MA, ")", MB, "=", MA, "(", LAM, MB, ")", "=", LAM, "(", MA, MB, ")"], font_size)


REPARTE_1 = [(1, 7), (5, 8), (2, 9), (3, 10), (5, 11)]   # (A+B)C = AC + BC: la tercera matriz viaja a los dos sumandos
REPARTE_2 = [(0, 7), (2, 8), (3, 9), (0, 10), (4, 11)]   # A(B+C) = AB + AC: la primera matriz viaja a los dos sumandos
PASA      = [(2, 6), (1, 7), (0, 8), (3, 9), (4, 10)]    # A(λB) = λ(AB): el escalar pasa delante del producto
DESPLAZA  = [(1, 6), (0, 7), (2, 8), (4, 9), (3, 10)]    # (λA)B = λ(AB): solo se desplazan los paréntesis


def ordenes(cual, font_size=28, color=GRAY_A):
    """La condición de órdenes de cada regla, con las letras del libro; va escrita, la voz no la dice."""
    tex, letras, n = {1: (r"\Mat{A},\,\Mat{B}\in\R[m\times p],\quad\Mat{C}\in\R[p\times n]", {0: COLOR_MA, 2: COLOR_MB, 9: COLOR_MC}, 15),
                      2: (r"\Mat{A}\in\R[m\times p],\quad\Mat{B},\,\Mat{C}\in\R[p\times n]", {0: COLOR_MA, 7: COLOR_MB, 9: COLOR_MC}, 15),
                      3: (r"\Mat{A}\in\R[m\times p],\quad\Mat{B}\in\R[p\times n]", {0: COLOR_MA, 7: COLOR_MB}, 13)}[cual]
    return colorea(tx(tex, color, font_size), letras, n)


# listas de glifos que comparten varias cadenas
def a_columna(lo, tm, tc, ld, tp):
    """M ( N | j )  ->  ( M N ) | j: los paréntesis pasan a rodear el producto (definición del producto, de derecha a
    izquierda). tm y tc: los trozos de la matriz y de la columna en lo; tp: el trozo del producto en ld."""
    return [(lo(tm, 0), ld(tp, 1)), (lo(tc, 0), ld(tp, 0)), (lo(tc, 1), ld(tp, 2)), (lo(tc, 4), ld(tp, 3)),
            (lo(tc, 2), ld(tp, 4)), (lo(tc, 3), ld(tp, 5))]


def reune(lo, ld):
    """( M N ) | j + ( P Q ) | j  ->  ( M N + P Q ) | j: los dos selectores se reúnen en uno (definición de la suma de
    matrices, de derecha a izquierda). lo = ["=", PJ, "+", PJ]; ld = ["=", suma]."""
    return [(lo(1, 0), ld(1, 0)), (lo(1, 1), ld(1, 1)), (lo(1, 2), ld(1, 2)), (lo(2, 0), ld(1, 3)), (lo(3, 1), ld(1, 4)),
            (lo(3, 2), ld(1, 5)), (lo(3, 3), ld(1, 6)), (lo(1, 4), ld(1, 7)), (lo(3, 4), ld(1, 7)), (lo(1, 5), ld(1, 8)),
            (lo(3, 5), ld(1, 8))]


def m_columna(lo, ld):
    """λ ( A ( B | j ) )  ->  λ ( ( A B ) | j ): el escalar y los paréntesis de fuera se quedan (fijos) y los de dentro
    pasan a rodear el producto (móviles). lo = ["=", LAM, BL, MA, CJs("B"), BR]; ld = ["=", LAM, BL, PJs, BR]."""
    fijos = [(lo(1, 0), ld(1, 0)), (lo(2, 0), ld(2, 0)), (lo(5, 0), ld(4, 0))]
    moviles = [(lo(3, 0), ld(3, 1)), (lo(4, 0), ld(3, 0)), (lo(4, 1), ld(3, 2)), (lo(4, 4), ld(3, 3)), (lo(4, 2), ld(3, 4)),
               (lo(4, 3), ld(3, 5))]
    return fijos, moviles


def m_fuera(lo, ld):
    """λ ( ( A B ) | j )  ->  ( λ ( A B ) ) | j: los paréntesis de fuera se desplazan (definición del producto de una
    matriz por un escalar, de derecha a izquierda). lo = ["=", LAM, BL, PJs, BR]; ld = ["=", R5]."""
    return [(lo(1, 0), ld(1, 1)), (lo(2, 0), ld(1, 0)), (lo(3, 0), ld(1, 2)), (lo(3, 1), ld(1, 3)), (lo(3, 2), ld(1, 4)),
            (lo(3, 3), ld(1, 5)), (lo(4, 0), ld(1, 6)), (lo(3, 4), ld(1, 7)), (lo(3, 5), ld(1, 8))]


def dos_grupos(y_rot, y_suma, y_esc, font_size=44, x=3.4):
    """Las cuatro reglas en dos grupos: a la izquierda, lineal en el primer factor; a la derecha, en el segundo."""
    S1, E1, S2, E2 = ley_suma_1(font_size), ley_escalar_1(font_size), ley_suma_2(font_size), ley_escalar_2(font_size)
    for L, x_, y_ in ((S1, -x, y_suma), (E1, -x, y_esc), (S2, x, y_suma), (E2, x, y_esc)):
        L.tex.move_to([x_, y_, 0])
    r1 = Tex(tr("Lineal en el primer factor", "Linear in the first factor"), font_size=38).set_color(COLOR_ESCALAR).move_to([-x, y_rot, 0])
    r2 = Tex(tr("Lineal en el segundo factor", "Linear in the second factor"), font_size=38).set_color(COLOR_ESCALAR).move_to([x, y_rot, 0])
    return S1, E1, S2, E2, r1, r2

class L03_V03_LinealidadDelProducto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        S1, E1, S2, E2, rot_1, rot_2 = dos_grupos(1.9, 0.8, -0.4)
        ORD1, ORD2 = ordenes(1, 30).move_to([-3.4, -1.7, 0]), ordenes(2, 30).move_to([3.4, -1.7, 0])
        c1 = [marco(S1.tex[0][0:5], color=WHITE), marco(E1.tex[0][0:4], color=WHITE)]
        c2 = [marco(S2.tex[0][1:6], color=WHITE), marco(E2.tex[0][1:5], color=WHITE)]
        
        with self.voiceover(text=tr("""En este vídeo veremos que el producto de matrices es lineal <bookmark mark='f'/> en sus dos factores.""",
                                    """In this video we will see that the product of matrices is linear <bookmark mark='f'/> in both of its factors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(FadeIn(rot_1), FadeIn(rot_2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lineal en el primer factor quiere decir que <bookmark mark='s'/> se distribuye en las sumas de matrices, <bookmark mark='p'/> y que es asociativo respecto al producto de una matriz por un escalar.""",
                                    """Linear in the first factor means that <bookmark mark='s'/> it distributes over sums of matrices, <bookmark mark='p'/> and that it is associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(rot_2.animate.set_opacity(0.35), run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S1.tex), Create(c1[0]), FadeIn(ORD1), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(c1[0]), FadeIn(E1.tex), Create(c1[1]), run_time=0.5)
        self.play(FadeOut(c1[1]), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""En el segundo factor las propiedades son las mismas, <bookmark mark='s'/> con la suma en la segunda matriz, <bookmark mark='p'/> o con el escalar multiplicando a la segunda matriz.""",
                                    """In the second factor the properties are the same, <bookmark mark='s'/> with the sum in the second matrix, <bookmark mark='p'/> or with the scalar multiplying the second matrix.""")) as tracker:
            self.play(rot_2.animate.set_opacity(1), run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S2.tex), Create(c2[0]), FadeIn(ORD2), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(c2[0]), FadeIn(E2.tex), Create(c2[1]), run_time=0.5)
        self.play(FadeOut(c2[1]), run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = cabecera_de(tr("Un ejemplo", "An example"))
        A, B, C = matriz(A_COLS), matriz(B_COLS), matriz(C_COLS)
        nA = con_nombre(r"\Mat{A}=", A, {0: COLOR_MA}, 2)
        nB = con_nombre(r"\Mat{B}=", B, {0: COLOR_MB}, 2)
        nC = con_nombre(r"\Mat{C}=", C, {0: COLOR_MC}, 2)
        VGroup(nA, nB, nC).arrange(RIGHT, buff=1.1).move_to([0, 2.15, 0])
        AB_COLS = suma(A_COLS, B_COLS)
        # fila del medio: [A+B][C] = [(A+B)C]
        S, C1, R1, ig1 = matriz(AB_COLS), matriz(C_COLS), matriz(producto(AB_COLS, C_COLS)), tx("=")
        fila([S, C1, ig1, R1], pegados=(0,)).move_to([0, 0.45, 0])
        rS = rotulada(S, r"\Mat{A}+\Mat{B}", {0: COLOR_MA, 2: COLOR_MB}, 3)
        rC1 = rotulada(C1, r"\Mat{C}", {0: COLOR_MC}, 1)
        rR1 = rotulada(R1, r"(\Mat{A}+\Mat{B})\Mat{C}", {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_MC}, 6)
        # fila de abajo: [AC] + [BC] = [AC + BC]
        AC, BC, mas, ig2 = matriz(producto(A_COLS, C_COLS)), matriz(producto(B_COLS, C_COLS)), tx("+"), tx("=")
        R2 = matriz(suma(producto(A_COLS, C_COLS), producto(B_COLS, C_COLS)))
        F2 = fila([AC, mas, BC, ig2, R2]).move_to([0, -1.75, 0])
        F2.shift((ig1.get_x() - ig2.get_x())*RIGHT)   # los dos iguales, uno bajo el otro: los resultados quedan en columna
        rAC = rotulada(AC, r"\MN{A}{C}", {0: COLOR_MA, 1: COLOR_MC}, 2)
        rBC = rotulada(BC, r"\MN{B}{C}", {0: COLOR_MB, 1: COLOR_MC}, 2)
        rR2 = rotulada(R2, r"\MN{A}{C}+\MN{B}{C}", {0: COLOR_MA, 1: COLOR_MC, 3: COLOR_MB, 4: COLOR_MC}, 5)
        lA, lB, lC = nA[0][0][0], nB[0][0][0], nC[0][0][0]   # las letras de los nombres
        
        with self.voiceover(text=tr("""Veámoslo primero en un ejemplo, con estas tres matrices.""",
                                    """Let us first see it in an example, with these three matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nB), FadeIn(nC), run_time=1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sumamos <bookmark mark='s'/> las dos primeras, <bookmark mark='m'/> multiplicamos la suma por la tercera, <bookmark mark='r'/> y obtenemos esta matriz.""",
                                    """We add <bookmark mark='s'/> the first two, <bookmark mark='m'/> we multiply the sum by the third one, <bookmark mark='r'/> and we get this matrix.""")) as tracker:
            self.wait_until_bookmark("s")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            self.play(FadeIn(S.get_brackets()), FadeIn(rS),
                      *[TransformFromCopy(VGroup(a, b), s) for a, b, s in zip(A.get_entries(), B.get_entries(), S.get_entries())], run_time=1.0)
            self.wait_until_bookmark("m")
            suelta(self, letras, antes)
            letras = [lC]; antes = destaca(self, letras, factor=1.4)
            self.play(TransformFromCopy(C, C1), FadeIn(rC1), run_time=0.9)
            self.wait_until_bookmark("r")
            suelta(self, letras, antes)
            self.play(FadeIn(ig1), FadeIn(R1), FadeIn(rR1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora multiplicamos <bookmark mark='a'/> la primera por la tercera, <bookmark mark='b'/> y la segunda por la tercera. <bookmark mark='s'/> Al sumar los dos productos <bookmark mark='r'/> obtenemos la misma matriz.""",
                                    """Now we multiply <bookmark mark='a'/> the first one by the third, <bookmark mark='b'/> and the second one by the third. <bookmark mark='s'/> When we add the two products, <bookmark mark='r'/> we get the same matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            letras = [lA, lC]; antes = destaca(self, letras, factor=1.4)
            self.play(FadeIn(AC), FadeIn(rAC), run_time=0.7)
            self.wait_until_bookmark("b")
            suelta(self, letras, antes)
            letras = [lB, lC]; antes = destaca(self, letras, factor=1.4)
            self.play(FadeIn(BC), FadeIn(rBC), run_time=0.7)
            self.wait_until_bookmark("s")
            suelta(self, letras, antes)
            self.play(FadeIn(mas), run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), FadeIn(R2.get_brackets()), FadeIn(rR2),
                      *[TransformFromCopy(VGroup(a, b), s) for a, b, s in zip(AC.get_entries(), BC.get_entries(), R2.get_entries())], run_time=1.0)
            iguales = [R1.get_entries(), R2.get_entries()]; antes = senala(self, iguales, factor=1.15)
        self.wait(0.8)
        suelta(self, iguales, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Este ejemplo ilustra la propiedad con tres matrices concretas. Veamos ahora su demostración.""",
                                    """This example illustrates the property with three specific matrices. Let us now see its proof.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = cabecera_de(tr("Distributivo respecto a la suma: primer factor", "Distributive over addition: first factor"))
        panel = Panel(self, ["mv_suma_m"], ["prod", "suma_m"])
        E = ley_suma_1(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena
        ORD = ordenes(1).move_to([0, 1.5, 0])
        S0 = Linea([P0])
        S1 = Linea(["=", "(", MA, "+", MB, ")", CJ("C")])
        S2 = Linea(["=", MA, CJ("C"), "+", MB, CJ("C")])
        S3 = Linea(["=", PJ("A", "C"), "+", PJ("B", "C")])
        S4 = Linea(["=", P4])
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.25, salto=0.72)
        
        # S0 -> S1 (definición del producto): (A+B) y C se quedan; los paréntesis de fuera pasan a rodear la columna de C, con el selector
        f01 = [(1 + k, S1(1 + k, 0)) for k in range(5)] + [(6, S1(6, 1))]
        m01 = [(0, S1(6, 0)), (7, S1(6, 4)), (8, S1(6, 2)), (9, S1(6, 3))]
        # S1 -> S2 (matriz por vector se distribuye en la suma de matrices): la columna viaja a los dos sumandos; los paréntesis de la suma no bajan
        m12 = ([(S1(2, 0), S2(1, 0)), (S1(3, 0), S2(3, 0)), (S1(4, 0), S2(4, 0))] +
               [(S1(6, k), S2(t, k)) for t in (2, 5) for k in range(5)])
        # S2 -> S3 (definición del producto, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m23 = [(S2(3, 0), S3(2, 0))] + a_columna(S2, 1, 2, S3, 1) + a_columna(S2, 4, 5, S3, 3)
        # S3 -> S4 (definición de la suma de matrices, de derecha a izquierda): los dos selectores se reúnen en uno
        m34 = reune(S3, S4)
        
        with self.voiceover(text=tr("""Empecemos por la suma en el primer factor. <bookmark mark='e'/> Queremos demostrar que el producto de matrices <bookmark mark='r'/> se distribuye en esa suma.""",
                                    """Let us start with the sum in the first factor. <bookmark mark='e'/> We want to prove that the product of matrices <bookmark mark='r'/> distributes over that sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE_1)
        self.wait(0.8)
        
        # la estrategia: los dos lados son matrices, y se comparan columna a columna
        with self.voiceover(text=tr("""A cada lado del igual hay una matriz. <bookmark mark='c'/> Para demostrar que las dos matrices son iguales, veremos que lo son columna a columna.""",
                                    """There is a matrix on each side of the equals sign. <bookmark mark='c'/> To prove that the two matrices are equal, we will show that they are equal column by column.""")) as tracker:
            lados = [E.tex[0][0:6], E.tex[0][7:12]]
            antes = destaca(self, lados, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con una regla ya demostrada: <bookmark mark='r1'/> el producto de una matriz por un vector se distribuye en las sumas de matrices. <bookmark mark='d'/> Y contamos con dos definiciones: cada columna de un producto de matrices es la primera matriz por la columna correspondiente de la segunda. <bookmark mark='d2'/> Y cada columna de una suma de matrices es la suma de las columnas.""",
                                    """We can use a rule that we have already proved: <bookmark mark='r1'/> the product of a matrix by a vector distributes over sums of matrices. <bookmark mark='d'/> And we can use two definitions: each column of a product of matrices is the first matrix times the corresponding column of the second. <bookmark mark='d2'/> And each column of a sum of matrices is the sum of the columns.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            panel.presenta((("r1", "mv_suma_m", ()), ("d", "prod", [FadeIn(panel.der)]), ("d2", "suma_m", ())))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\Mat{A}+\Mat{B})\Mat{C}=\MN{A}{C}+\MN{B}{C}$.",
                                             r"Prove that $(\Mat{A}+\Mat{B})\Mat{C}=\MN{A}{C}+\MN{B}{C}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de matrices se distribuye en la suma del primer factor.",
                                                 "Pause the video and try to prove that the product of matrices distributes over the sum in the first factor."),
                               al_invitar=lambda: panel.pista("mv_suma_m", "prod", "suma_m"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='k'/> Es una columna de un producto de matrices, <bookmark mark='l1'/> así que es el producto de la primera matriz por una columna de la segunda.""",
                                    """We select any column of the left-hand side. <bookmark mark='k'/> It is a column of a product of matrices, <bookmark mark='l1'/> so it is the product of the first matrix by a column of the second.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], S0.g[1 + k]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 7, 8, 9)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["prod"], S0, S1, f01, m01, [], marca="l1", tenue=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ese producto es el de una matriz por un vector, y como se distribuye en las sumas de matrices, <bookmark mark='l2'/> obtenemos la suma de dos productos.""",
                                    """That product is the product of a matrix by a vector, and since it distributes over sums of matrices, <bookmark mark='l2'/> we get the sum of two products.""")) as tracker:
            paso(self, panel, ["mv_suma_m"], S1, S2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de ellos es, otra vez, <bookmark mark='l3'/> una columna de un producto de matrices.""",
                                    """Each of them is, again, <bookmark mark='l3'/> a column of a product of matrices.""")) as tracker:
            paso(self, panel, ["prod"], S2, S3, [], m23, [], marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición de la suma de matrices <bookmark mark='l4'/> podemos sacar el selector como factor común.""",
                                    """And by the definition of matrix addition <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma_m"], S3, S4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa, la voz concluye; entonces se
        # destaca el enunciado entero (Marcos, 2026-12-09)
        ext = [S0.tex, S4.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> es distributivo respecto a la suma en el primer factor.""",
                                    """So the product of matrices <bookmark mark='e'/> is distributive over addition in the first factor.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = cabecera_de(tr("Distributivo respecto a la suma: segundo factor", "Distributive over addition: second factor"))
        panel = Panel(self, ["mv_suma_v"], ["prod", "suma_m"])
        E = ley_suma_2(font_size=42)
        E.tex.move_to([0, 2.1, 0])
        ORD = ordenes(2).move_to([0, 1.5, 0])
        T0 = Linea([Q0])
        T1 = Linea(["=", MA, BL, SBC, BR])
        T2 = Linea(["=", MA, BL, CS("B"), "+", CS("C"), BR])
        T3 = Linea(["=", MA, CJ("B"), "+", MA, CJ("C")])
        T4 = Linea(["=", PJ("A", "B"), "+", PJ("A", "C")])
        T5 = Linea(["=", Q5])
        coloca_cadena([T0, T1, T2, T3, T4, T5], y_sup=0.25, salto=0.68)
        
        # T0 -> T1 (definición del producto): A y (B+C) se quedan; los paréntesis de fuera pasan a rodear la columna, con el selector
        f01 = [(1, T1(1, 0))] + [(2 + k, T1(3, k)) for k in range(5)]
        m01 = [(0, T1(2, 0)), (7, T1(4, 0)), (8, T1(3, 5)), (9, T1(3, 6))]
        # T1 -> T2 (definición de la suma de matrices): el selector viaja a los dos sumandos; los paréntesis de dentro no bajan
        m12 = [(T1(1, 0), T2(1, 0)), (T1(2, 0), T2(2, 0)), (T1(4, 0), T2(6, 0)), (T1(3, 1), T2(3, 0)), (T1(3, 2), T2(4, 0)),
               (T1(3, 3), T2(5, 0)), (T1(3, 5), T2(3, 1)), (T1(3, 5), T2(5, 1)), (T1(3, 6), T2(3, 2)), (T1(3, 6), T2(5, 2))]
        # T2 -> T3 (matriz por vector se distribuye en la suma de vectores): la matriz y los paréntesis viajan a los dos sumandos
        m23 = ([(T2(1, 0), T3(1, 0)), (T2(1, 0), T3(4, 0)), (T2(2, 0), T3(2, 0)), (T2(2, 0), T3(5, 0)), (T2(6, 0), T3(2, 4)),
                (T2(6, 0), T3(5, 4)), (T2(4, 0), T3(3, 0))] +
               [(T2(3, k), T3(2, k + 1)) for k in range(3)] + [(T2(5, k), T3(5, k + 1)) for k in range(3)])
        # T3 -> T4 (definición del producto, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m34 = [(T3(3, 0), T4(2, 0))] + a_columna(T3, 1, 2, T4, 1) + a_columna(T3, 4, 5, T4, 3)
        # T4 -> T5 (definición de la suma de matrices, de derecha a izquierda): los dos selectores se reúnen en uno
        m45 = reune(T4, T5)
        
        with self.voiceover(text=tr("""Veamos ahora la suma en el segundo factor. <bookmark mark='e'/> Queremos demostrar que el producto de matrices <bookmark mark='r'/> también se distribuye en ella.""",
                                    """Now let us look at the sum in the second factor. <bookmark mark='e'/> We want to prove that the product of matrices <bookmark mark='r'/> distributes over that sum too.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE_2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='p'/> Esta vez contamos con que el producto de una matriz por un vector <bookmark mark='r1'/> se distribuye en las sumas de vectores.""",
                                    """The steps are similar. <bookmark mark='p'/> This time we can use the rule that the product of a matrix by a vector <bookmark mark='r1'/> distributes over sums of vectors.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r1", "mv_suma_v", ()),))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='l1'/> Es la primera matriz por una columna de la segunda. <bookmark mark='k'/> Esa columna es la de una suma de matrices, así que <bookmark mark='l2'/> podemos distribuir el selector.""",
                                    """We select any column of the left-hand side. <bookmark mark='l1'/> It is the first matrix times a column of the second. <bookmark mark='k'/> That column belongs to a sum of matrices, so <bookmark mark='l2'/> we can distribute the selector.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[1 + k]) for k in range(6)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 7, 8, 9)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["prod"], T0, T1, f01, m01, [], marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["suma_m"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto de una matriz por un vector se distribuye en las sumas de vectores, <bookmark mark='l3'/> obtenemos la suma de dos productos. <bookmark mark='k'/> Cada uno de ellos es <bookmark mark='l4'/> una columna de un producto de matrices.""",
                                    """Since the product of a matrix by a vector distributes over sums of vectors, <bookmark mark='l3'/> we get the sum of two products. <bookmark mark='k'/> Each of them is <bookmark mark='l4'/> a column of a product of matrices.""")) as tracker:
            paso(self, panel, ["mv_suma_v"], T2, T3, [], m23, [], marca="l3", hasta="k")
            paso(self, panel, ["prod"], T3, T4, [], m34, [], marca="l4", en_marca=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición de la suma de matrices <bookmark mark='l5'/> podemos sacar el selector como factor común.""",
                                    """And by the definition of matrix addition <bookmark mark='l5'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma_m"], T4, T5, [], m45, [], marca="l5")
        self.wait(1.0)
        
        ext = [T0.tex, T5.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> también es distributivo respecto a la suma en el segundo factor.""",
                                    """So the product of matrices <bookmark mark='e'/> is also distributive over addition in the second factor.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = cabecera_de(tr("Asociativo respecto al producto por un escalar: segundo factor", "Associative with respect to scalar multiplication: second factor"))
        panel = Panel(self, ["mv_esc_v"], ["prod", "esc_m"])
        E = ley_escalar_2(font_size=42)
        E.tex.move_to([0, 2.1, 0])
        ORD = ordenes(3).move_to([0, 1.5, 0])
        U0 = Linea([R0])
        U1 = Linea(["=", MA, BL, SLB, BR])
        U2 = Linea(["=", MA, BL, LAM, CJs("B"), BR])
        U3 = Linea(["=", LAM, BL, MA, CJs("B"), BR])
        U4 = Linea(["=", LAM, BL, PJs, BR])
        U5 = Linea(["=", R5])
        coloca_cadena([U0, U1, U2, U3, U4, U5], y_sup=0.25, salto=0.68)
        
        # U0 -> U1 (definición del producto): A y (λB) se quedan; los paréntesis de fuera pasan a rodear la columna, con el selector
        f01 = [(1, U1(1, 0))] + [(2 + k, U1(3, k)) for k in range(4)]
        m01 = [(0, U1(2, 0)), (6, U1(4, 0)), (7, U1(3, 4)), (8, U1(3, 5))]
        # U1 -> U2 (definición del producto de una matriz por un escalar): los paréntesis de dentro se desplazan
        m12 = [(U1(1, 0), U2(1, 0)), (U1(2, 0), U2(2, 0)), (U1(4, 0), U2(5, 0)), (U1(3, 1), U2(3, 0)), (U1(3, 0), U2(4, 0)),
               (U1(3, 2), U2(4, 1)), (U1(3, 3), U2(4, 4)), (U1(3, 4), U2(4, 2)), (U1(3, 5), U2(4, 3))]
        # U2 -> U3 (asociativa de matriz por vector): el escalar pasa delante del producto
        m23 = [(U2(3, 0), U3(1, 0)), (U2(1, 0), U3(3, 0)), (U2(2, 0), U3(2, 0)), (U2(5, 0), U3(5, 0))] + igual_trozo(U2, 4, U3, 4)
        # U3 -> U4 (definición del producto, de derecha a izquierda): los paréntesis de dentro pasan a rodear el producto
        f34, m34 = m_columna(U3, U4)
        # U4 -> U5 (definición del producto de una matriz por un escalar, de derecha a izquierda): los paréntesis de fuera se desplazan
        m45 = m_fuera(U4, U5)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de una matriz por un escalar, empezando por el segundo factor. <bookmark mark='e'/> Queremos demostrar que el escalar <bookmark mark='r'/> puede pasar delante del producto.""",
                                    """Now let us look at the product of a matrix by a scalar, starting with the second factor. <bookmark mark='e'/> We want to prove that the scalar <bookmark mark='r'/> can move in front of the product.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, PASA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta vez contamos con que el producto de una matriz por un vector <bookmark mark='r1'/> es asociativo respecto al producto del vector por un escalar. <bookmark mark='d2'/> Y contamos con la definición del producto de una matriz por un escalar.""",
                                    """This time we can use the rule that the product of a matrix by a vector <bookmark mark='r1'/> is associative with respect to the product of the vector by a scalar. <bookmark mark='d2'/> And we can use the definition of the product of a matrix by a scalar.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r1", "mv_esc_v", ()), ("d2", "esc_m", ())))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='l1'/> Es la primera matriz por una columna de la segunda. <bookmark mark='k'/> Esa columna es la de una matriz multiplicada por un escalar, así que <bookmark mark='l2'/> podemos desplazar los paréntesis.""",
                                    """We select any column of the left-hand side. <bookmark mark='l1'/> It is the first matrix times a column of the second. <bookmark mark='k'/> That column belongs to a matrix multiplied by a scalar, so <bookmark mark='l2'/> we can move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], U0.g[1 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(U0.g[k]) for k in (0, 6, 7, 8)], run_time=0.5)
            entera(self, U0)
            paso(self, panel, ["prod"], U0, U1, f01, m01, [], marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["esc_m"], U1, U2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa del producto de una matriz por un vector, <bookmark mark='l3'/> el escalar pasa delante del producto. <bookmark mark='k'/> Lo que queda entre paréntesis es <bookmark mark='l4'/> una columna del producto de las dos matrices.""",
                                    """By the associative property of the product of a matrix by a vector, <bookmark mark='l3'/> the scalar moves in front of the product. <bookmark mark='k'/> What is left inside the parentheses is <bookmark mark='l4'/> a column of the product of the two matrices.""")) as tracker:
            paso(self, panel, ["mv_esc_v"], U2, U3, [], m23, [], marca="l3", hasta="k")
            paso(self, panel, ["prod"], U3, U4, f34, m34, [], marca="l4", tenue=True, en_marca=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto de una matriz por un escalar <bookmark mark='l5'/> podemos desplazar otra vez los paréntesis.""",
                                    """And by the definition of the product of a matrix by a scalar <bookmark mark='l5'/> we can move the parentheses again.""")) as tracker:
            paso(self, panel, ["esc_m"], U4, U5, [], m45, [], marca="l5")
        self.wait(1.0)
        
        ext = [U0.tex, U5.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> es asociativo respecto al producto del segundo factor por un escalar.""",
                                    """So the product of matrices <bookmark mark='e'/> is associative with respect to the product of the second factor by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = cabecera_de(tr("Asociativo respecto al producto por un escalar: primer factor", "Associative with respect to scalar multiplication: first factor"))
        cabecera2 = cabecera_de(tr("Asociativo respecto al producto por un escalar", "Associative with respect to scalar multiplication"))
        panel = Panel(self, ["mv_esc_m"], ["prod", "esc_m"])
        E = ley_escalar_1(font_size=42)
        E.tex.move_to([0, 2.1, 0])
        ORD = ordenes(3).move_to([0, 1.5, 0])
        V0 = Linea([W0])
        V1 = Linea(["=", "(", LAM, MA, ")", CJ("B")])
        V2 = Linea(["=", LAM, BL, MA, CJs("B"), BR])
        V3 = Linea(["=", LAM, BL, PJs, BR])
        V4 = Linea(["=", R5])
        coloca_cadena([V0, V1, V2, V3, V4], y_sup=0.25, salto=0.72)
        
        # V0 -> V1 (definición del producto): (λA) y B se quedan; los paréntesis de fuera pasan a rodear la columna, con el selector
        f01 = [(1 + k, V1(1 + k, 0)) for k in range(4)] + [(5, V1(5, 1))]
        m01 = [(0, V1(5, 0)), (6, V1(5, 4)), (7, V1(5, 2)), (8, V1(5, 3))]
        # V1 -> V2 (asociativa de matriz por vector, en la matriz): los paréntesis se desplazan y rodean el producto
        m12 = [(V1(2, 0), V2(1, 0)), (V1(1, 0), V2(2, 0)), (V1(3, 0), V2(3, 0)), (V1(4, 0), V2(5, 0))] + igual_trozo(V1, 5, V2, 4)
        # V2 -> V3 (definición del producto, de derecha a izquierda) y V3 -> V4 (definición del producto por un escalar)
        f23, m23 = m_columna(V2, V3)
        m34 = m_fuera(V3, V4)
        # el cierre: las tres expresiones iguales
        TRES = tres_iguales()
        TRES.tex.move_to([0, 0.3, 0])
        ORD_T = ordenes(3, 32).move_to([0, -1.0, 0])
        
        with self.voiceover(text=tr("""Queda el caso en que el escalar multiplica al primer factor. <bookmark mark='e'/> Queremos demostrar que <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """We are left with the case where the scalar multiplies the first factor. <bookmark mark='e'/> We want to prove that <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, DESPLAZA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora contamos con que el producto de una matriz por un vector <bookmark mark='r1'/> es asociativo respecto al producto de la matriz por un escalar.""",
                                    """Now we can use the rule that the product of a matrix by a vector <bookmark mark='r1'/> is associative with respect to the product of the matrix by a scalar.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r1", "mv_esc_m", ()),))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\lambda\Mat{A})\Mat{B}=\lambda(\MN{A}{B})$.",
                                             r"Prove that $(\lambda\Mat{A})\Mat{B}=\lambda(\MN{A}{B})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que podemos desplazar los paréntesis.",
                                                 "Pause the video and try to prove that we can move the parentheses."),
                               al_invitar=lambda: panel.pista("mv_esc_m", "prod", "esc_m"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Una columna cualquiera del lado izquierdo es <bookmark mark='l1'/> la primera matriz por una columna de la segunda. <bookmark mark='k'/> Por la propiedad asociativa del producto de una matriz por un vector, <bookmark mark='l2'/> podemos desplazar los paréntesis.""",
                                    """Any column of the left-hand side is <bookmark mark='l1'/> the first matrix times a column of the second. <bookmark mark='k'/> By the associative property of the product of a matrix by a vector, <bookmark mark='l2'/> we can move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], V0.g[1 + k]) for k in range(5)], run_time=0.7)
            self.play(*[FadeIn(V0.g[k]) for k in (0, 6, 7, 8)], run_time=0.4)
            entera(self, V0)
            paso(self, panel, ["prod"], V0, V1, f01, m01, [], marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["mv_esc_m"], V1, V2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo que queda entre paréntesis es <bookmark mark='l3'/> una columna del producto de las dos matrices. <bookmark mark='k'/> Y por la definición del producto de una matriz por un escalar <bookmark mark='l4'/> podemos desplazar otra vez los paréntesis.""",
                                    """What is left inside the parentheses is <bookmark mark='l3'/> a column of the product of the two matrices. <bookmark mark='k'/> And by the definition of the product of a matrix by a scalar <bookmark mark='l4'/> we can move the parentheses again.""")) as tracker:
            paso(self, panel, ["prod"], V2, V3, f23, m23, [], marca="l3", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["esc_m"], V3, V4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        ext = [V0.tex, V4.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> también es asociativo respecto al producto del primer factor por un escalar.""",
                                    """So the product of matrices <bookmark mark='e'/> is also associative with respect to the product of the first factor by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.0)
        # en el silencio se retira la demostración
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        
        with self.voiceover(text=tr("""Por tanto, estas tres expresiones son iguales: <bookmark mark='m'/> el escalar puede multiplicar al primer factor, <bookmark mark='v'/> al segundo, <bookmark mark='p'/> o al producto de los dos.""",
                                    """Therefore, these three expressions are equal: <bookmark mark='m'/> the scalar can multiply the first factor, <bookmark mark='v'/> the second factor, <bookmark mark='p'/> or the product of the two.""")) as tracker:
            self.play(FadeTransform(cabecera, cabecera2), FadeIn(TRES.tex), FadeIn(ORD_T), run_time=0.8)
            # junto a las λ, amarillas, lo nombrado crece con su color (Marcos, 2026-12-19)
            cantinela(self, (("m", [TRES.tex[0][0:4]]), ("v", [TRES.tex[0][7:11]]), ("p", [TRES.tex[0][12:17]])), factor=1.2, color=None)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = cabecera_de(tr("Resumen", "Key Takeaways"))
        S1, E1, S2, E2, rot_1, rot_2 = dos_grupos(2.2, 1.2, 0.1, font_size=42)
        TRES = tres_iguales(font_size=44)
        TRES.tex.move_to([0, -1.9, 0])
        r_tres = Tex(tr("el escalar puede multiplicar a cualquiera de los dos factores, o a su producto",
                        "the scalar can multiply either factor, or their product"), font_size=34).set_color(GRAY_A).next_to(TRES.tex, DOWN, buff=0.3)
        
        with self.voiceover(text=tr("""Resumamos. El producto de matrices es lineal en el primer factor: <bookmark mark='s'/> es distributivo respecto a la suma, <bookmark mark='p'/> y asociativo respecto al producto de una matriz por un escalar.""",
                                    """Let us sum up. The product of matrices is linear in the first factor: <bookmark mark='s'/> it is distributive over addition, <bookmark mark='p'/> and associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(rot_1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S1.tex), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(E1.tex), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También es lineal en el segundo factor, <bookmark mark='s'/> con las mismas dos propiedades.""",
                                    """It is also linear in the second factor, <bookmark mark='s'/> with the same two properties.""")) as tracker:
            self.play(FadeIn(rot_2), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S2.tex), FadeIn(E2.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, un escalar <bookmark mark='t'/> puede multiplicar a cualquiera de los dos factores, o a su producto.""",
                                    """So a scalar <bookmark mark='t'/> can multiply either of the two factors, or their product.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(TRES.tex), FadeIn(r_tres), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo multiplicaremos por la matriz identidad, y veremos que el producto de matrices no es conmutativo.""",
                                    """In the next video we will multiply by the identity matrix, and we will see that the product of matrices is not commutative.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V03_E01_Lineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        S1, E1, S2, E2, rot_1, rot_2 = dos_grupos(1.9, 0.8, -0.4)
        ORD1, ORD2 = ordenes(1, 30).move_to([-3.4, -1.7, 0]), ordenes(2, 30).move_to([3.4, -1.7, 0])
        c1 = [marco(S1.tex[0][0:5], color=WHITE), marco(E1.tex[0][0:4], color=WHITE)]
        c2 = [marco(S2.tex[0][1:6], color=WHITE), marco(E2.tex[0][1:5], color=WHITE)]
        
        with self.voiceover(text=tr("""En este vídeo veremos que el producto de matrices es lineal <bookmark mark='f'/> en sus dos factores.""",
                                    """In this video we will see that the product of matrices is linear <bookmark mark='f'/> in both of its factors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("f")
            self.play(FadeIn(rot_1), FadeIn(rot_2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lineal en el primer factor quiere decir que <bookmark mark='s'/> se distribuye en las sumas de matrices, <bookmark mark='p'/> y que es asociativo respecto al producto de una matriz por un escalar.""",
                                    """Linear in the first factor means that <bookmark mark='s'/> it distributes over sums of matrices, <bookmark mark='p'/> and that it is associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(rot_2.animate.set_opacity(0.35), run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S1.tex), Create(c1[0]), FadeIn(ORD1), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(c1[0]), FadeIn(E1.tex), Create(c1[1]), run_time=0.5)
        self.play(FadeOut(c1[1]), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""En el segundo factor las propiedades son las mismas, <bookmark mark='s'/> con la suma en la segunda matriz, <bookmark mark='p'/> o con el escalar multiplicando a la segunda matriz.""",
                                    """In the second factor the properties are the same, <bookmark mark='s'/> with the sum in the second matrix, <bookmark mark='p'/> or with the scalar multiplying the second matrix.""")) as tracker:
            self.play(rot_2.animate.set_opacity(1), run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S2.tex), Create(c2[0]), FadeIn(ORD2), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(c2[0]), FadeIn(E2.tex), Create(c2[1]), run_time=0.5)
        self.play(FadeOut(c2[1]), run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V03_E02_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = cabecera_de(tr("Un ejemplo", "An example"))
        A, B, C = matriz(A_COLS), matriz(B_COLS), matriz(C_COLS)
        nA = con_nombre(r"\Mat{A}=", A, {0: COLOR_MA}, 2)
        nB = con_nombre(r"\Mat{B}=", B, {0: COLOR_MB}, 2)
        nC = con_nombre(r"\Mat{C}=", C, {0: COLOR_MC}, 2)
        VGroup(nA, nB, nC).arrange(RIGHT, buff=1.1).move_to([0, 2.15, 0])
        AB_COLS = suma(A_COLS, B_COLS)
        # fila del medio: [A+B][C] = [(A+B)C]
        S, C1, R1, ig1 = matriz(AB_COLS), matriz(C_COLS), matriz(producto(AB_COLS, C_COLS)), tx("=")
        fila([S, C1, ig1, R1], pegados=(0,)).move_to([0, 0.45, 0])
        rS = rotulada(S, r"\Mat{A}+\Mat{B}", {0: COLOR_MA, 2: COLOR_MB}, 3)
        rC1 = rotulada(C1, r"\Mat{C}", {0: COLOR_MC}, 1)
        rR1 = rotulada(R1, r"(\Mat{A}+\Mat{B})\Mat{C}", {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_MC}, 6)
        # fila de abajo: [AC] + [BC] = [AC + BC]
        AC, BC, mas, ig2 = matriz(producto(A_COLS, C_COLS)), matriz(producto(B_COLS, C_COLS)), tx("+"), tx("=")
        R2 = matriz(suma(producto(A_COLS, C_COLS), producto(B_COLS, C_COLS)))
        F2 = fila([AC, mas, BC, ig2, R2]).move_to([0, -1.75, 0])
        F2.shift((ig1.get_x() - ig2.get_x())*RIGHT)   # los dos iguales, uno bajo el otro: los resultados quedan en columna
        rAC = rotulada(AC, r"\MN{A}{C}", {0: COLOR_MA, 1: COLOR_MC}, 2)
        rBC = rotulada(BC, r"\MN{B}{C}", {0: COLOR_MB, 1: COLOR_MC}, 2)
        rR2 = rotulada(R2, r"\MN{A}{C}+\MN{B}{C}", {0: COLOR_MA, 1: COLOR_MC, 3: COLOR_MB, 4: COLOR_MC}, 5)
        lA, lB, lC = nA[0][0][0], nB[0][0][0], nC[0][0][0]   # las letras de los nombres
        
        with self.voiceover(text=tr("""Veámoslo primero en un ejemplo, con estas tres matrices.""",
                                    """Let us first see it in an example, with these three matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nB), FadeIn(nC), run_time=1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sumamos <bookmark mark='s'/> las dos primeras, <bookmark mark='m'/> multiplicamos la suma por la tercera, <bookmark mark='r'/> y obtenemos esta matriz.""",
                                    """We add <bookmark mark='s'/> the first two, <bookmark mark='m'/> we multiply the sum by the third one, <bookmark mark='r'/> and we get this matrix.""")) as tracker:
            self.wait_until_bookmark("s")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            self.play(FadeIn(S.get_brackets()), FadeIn(rS),
                      *[TransformFromCopy(VGroup(a, b), s) for a, b, s in zip(A.get_entries(), B.get_entries(), S.get_entries())], run_time=1.0)
            self.wait_until_bookmark("m")
            suelta(self, letras, antes)
            letras = [lC]; antes = destaca(self, letras, factor=1.4)
            self.play(TransformFromCopy(C, C1), FadeIn(rC1), run_time=0.9)
            self.wait_until_bookmark("r")
            suelta(self, letras, antes)
            self.play(FadeIn(ig1), FadeIn(R1), FadeIn(rR1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora multiplicamos <bookmark mark='a'/> la primera por la tercera, <bookmark mark='b'/> y la segunda por la tercera. <bookmark mark='s'/> Al sumar los dos productos <bookmark mark='r'/> obtenemos la misma matriz.""",
                                    """Now we multiply <bookmark mark='a'/> the first one by the third, <bookmark mark='b'/> and the second one by the third. <bookmark mark='s'/> When we add the two products, <bookmark mark='r'/> we get the same matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            letras = [lA, lC]; antes = destaca(self, letras, factor=1.4)
            self.play(FadeIn(AC), FadeIn(rAC), run_time=0.7)
            self.wait_until_bookmark("b")
            suelta(self, letras, antes)
            letras = [lB, lC]; antes = destaca(self, letras, factor=1.4)
            self.play(FadeIn(BC), FadeIn(rBC), run_time=0.7)
            self.wait_until_bookmark("s")
            suelta(self, letras, antes)
            self.play(FadeIn(mas), run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), FadeIn(R2.get_brackets()), FadeIn(rR2),
                      *[TransformFromCopy(VGroup(a, b), s) for a, b, s in zip(AC.get_entries(), BC.get_entries(), R2.get_entries())], run_time=1.0)
            iguales = [R1.get_entries(), R2.get_entries()]; antes = senala(self, iguales, factor=1.15)
        self.wait(0.8)
        suelta(self, iguales, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Este ejemplo ilustra la propiedad con tres matrices concretas. Veamos ahora su demostración.""",
                                    """This example illustrates the property with three specific matrices. Let us now see its proof.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V03_E03_SumaPrimerFactor(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = cabecera_de(tr("Distributivo respecto a la suma: primer factor", "Distributive over addition: first factor"))
        panel = Panel(self, ["mv_suma_m"], ["prod", "suma_m"])
        E = ley_suma_1(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena
        ORD = ordenes(1).move_to([0, 1.5, 0])
        S0 = Linea([P0])
        S1 = Linea(["=", "(", MA, "+", MB, ")", CJ("C")])
        S2 = Linea(["=", MA, CJ("C"), "+", MB, CJ("C")])
        S3 = Linea(["=", PJ("A", "C"), "+", PJ("B", "C")])
        S4 = Linea(["=", P4])
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.25, salto=0.72)
        
        # S0 -> S1 (definición del producto): (A+B) y C se quedan; los paréntesis de fuera pasan a rodear la columna de C, con el selector
        f01 = [(1 + k, S1(1 + k, 0)) for k in range(5)] + [(6, S1(6, 1))]
        m01 = [(0, S1(6, 0)), (7, S1(6, 4)), (8, S1(6, 2)), (9, S1(6, 3))]
        # S1 -> S2 (matriz por vector se distribuye en la suma de matrices): la columna viaja a los dos sumandos; los paréntesis de la suma no bajan
        m12 = ([(S1(2, 0), S2(1, 0)), (S1(3, 0), S2(3, 0)), (S1(4, 0), S2(4, 0))] +
               [(S1(6, k), S2(t, k)) for t in (2, 5) for k in range(5)])
        # S2 -> S3 (definición del producto, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m23 = [(S2(3, 0), S3(2, 0))] + a_columna(S2, 1, 2, S3, 1) + a_columna(S2, 4, 5, S3, 3)
        # S3 -> S4 (definición de la suma de matrices, de derecha a izquierda): los dos selectores se reúnen en uno
        m34 = reune(S3, S4)
        
        with self.voiceover(text=tr("""Empecemos por la suma en el primer factor. <bookmark mark='e'/> Queremos demostrar que el producto de matrices <bookmark mark='r'/> se distribuye en esa suma.""",
                                    """Let us start with the sum in the first factor. <bookmark mark='e'/> We want to prove that the product of matrices <bookmark mark='r'/> distributes over that sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE_1)
        self.wait(0.8)
        
        # la estrategia: los dos lados son matrices, y se comparan columna a columna
        with self.voiceover(text=tr("""A cada lado del igual hay una matriz. <bookmark mark='c'/> Para demostrar que las dos matrices son iguales, veremos que lo son columna a columna.""",
                                    """There is a matrix on each side of the equals sign. <bookmark mark='c'/> To prove that the two matrices are equal, we will show that they are equal column by column.""")) as tracker:
            lados = [E.tex[0][0:6], E.tex[0][7:12]]
            antes = destaca(self, lados, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con una regla ya demostrada: <bookmark mark='r1'/> el producto de una matriz por un vector se distribuye en las sumas de matrices. <bookmark mark='d'/> Y contamos con dos definiciones: cada columna de un producto de matrices es la primera matriz por la columna correspondiente de la segunda. <bookmark mark='d2'/> Y cada columna de una suma de matrices es la suma de las columnas.""",
                                    """We can use a rule that we have already proved: <bookmark mark='r1'/> the product of a matrix by a vector distributes over sums of matrices. <bookmark mark='d'/> And we can use two definitions: each column of a product of matrices is the first matrix times the corresponding column of the second. <bookmark mark='d2'/> And each column of a sum of matrices is the sum of the columns.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            panel.presenta((("r1", "mv_suma_m", ()), ("d", "prod", [FadeIn(panel.der)]), ("d2", "suma_m", ())))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\Mat{A}+\Mat{B})\Mat{C}=\MN{A}{C}+\MN{B}{C}$.",
                                             r"Prove that $(\Mat{A}+\Mat{B})\Mat{C}=\MN{A}{C}+\MN{B}{C}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de matrices se distribuye en la suma del primer factor.",
                                                 "Pause the video and try to prove that the product of matrices distributes over the sum in the first factor."),
                               al_invitar=lambda: panel.pista("mv_suma_m", "prod", "suma_m"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='k'/> Es una columna de un producto de matrices, <bookmark mark='l1'/> así que es el producto de la primera matriz por una columna de la segunda.""",
                                    """We select any column of the left-hand side. <bookmark mark='k'/> It is a column of a product of matrices, <bookmark mark='l1'/> so it is the product of the first matrix by a column of the second.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], S0.g[1 + k]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 7, 8, 9)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["prod"], S0, S1, f01, m01, [], marca="l1", tenue=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ese producto es el de una matriz por un vector, y como se distribuye en las sumas de matrices, <bookmark mark='l2'/> obtenemos la suma de dos productos.""",
                                    """That product is the product of a matrix by a vector, and since it distributes over sums of matrices, <bookmark mark='l2'/> we get the sum of two products.""")) as tracker:
            paso(self, panel, ["mv_suma_m"], S1, S2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de ellos es, otra vez, <bookmark mark='l3'/> una columna de un producto de matrices.""",
                                    """Each of them is, again, <bookmark mark='l3'/> a column of a product of matrices.""")) as tracker:
            paso(self, panel, ["prod"], S2, S3, [], m23, [], marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición de la suma de matrices <bookmark mark='l4'/> podemos sacar el selector como factor común.""",
                                    """And by the definition of matrix addition <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma_m"], S3, S4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa, la voz concluye; entonces se
        # destaca el enunciado entero (Marcos, 2026-12-09)
        ext = [S0.tex, S4.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> es distributivo respecto a la suma en el primer factor.""",
                                    """So the product of matrices <bookmark mark='e'/> is distributive over addition in the first factor.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V03_E04_SumaSegundoFactor(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = cabecera_de(tr("Distributivo respecto a la suma: segundo factor", "Distributive over addition: second factor"))
        panel = Panel(self, ["mv_suma_v"], ["prod", "suma_m"])
        E = ley_suma_2(font_size=42)
        E.tex.move_to([0, 2.1, 0])
        ORD = ordenes(2).move_to([0, 1.5, 0])
        T0 = Linea([Q0])
        T1 = Linea(["=", MA, BL, SBC, BR])
        T2 = Linea(["=", MA, BL, CS("B"), "+", CS("C"), BR])
        T3 = Linea(["=", MA, CJ("B"), "+", MA, CJ("C")])
        T4 = Linea(["=", PJ("A", "B"), "+", PJ("A", "C")])
        T5 = Linea(["=", Q5])
        coloca_cadena([T0, T1, T2, T3, T4, T5], y_sup=0.25, salto=0.68)
        
        # T0 -> T1 (definición del producto): A y (B+C) se quedan; los paréntesis de fuera pasan a rodear la columna, con el selector
        f01 = [(1, T1(1, 0))] + [(2 + k, T1(3, k)) for k in range(5)]
        m01 = [(0, T1(2, 0)), (7, T1(4, 0)), (8, T1(3, 5)), (9, T1(3, 6))]
        # T1 -> T2 (definición de la suma de matrices): el selector viaja a los dos sumandos; los paréntesis de dentro no bajan
        m12 = [(T1(1, 0), T2(1, 0)), (T1(2, 0), T2(2, 0)), (T1(4, 0), T2(6, 0)), (T1(3, 1), T2(3, 0)), (T1(3, 2), T2(4, 0)),
               (T1(3, 3), T2(5, 0)), (T1(3, 5), T2(3, 1)), (T1(3, 5), T2(5, 1)), (T1(3, 6), T2(3, 2)), (T1(3, 6), T2(5, 2))]
        # T2 -> T3 (matriz por vector se distribuye en la suma de vectores): la matriz y los paréntesis viajan a los dos sumandos
        m23 = ([(T2(1, 0), T3(1, 0)), (T2(1, 0), T3(4, 0)), (T2(2, 0), T3(2, 0)), (T2(2, 0), T3(5, 0)), (T2(6, 0), T3(2, 4)),
                (T2(6, 0), T3(5, 4)), (T2(4, 0), T3(3, 0))] +
               [(T2(3, k), T3(2, k + 1)) for k in range(3)] + [(T2(5, k), T3(5, k + 1)) for k in range(3)])
        # T3 -> T4 (definición del producto, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m34 = [(T3(3, 0), T4(2, 0))] + a_columna(T3, 1, 2, T4, 1) + a_columna(T3, 4, 5, T4, 3)
        # T4 -> T5 (definición de la suma de matrices, de derecha a izquierda): los dos selectores se reúnen en uno
        m45 = reune(T4, T5)
        
        with self.voiceover(text=tr("""Veamos ahora la suma en el segundo factor. <bookmark mark='e'/> Queremos demostrar que el producto de matrices <bookmark mark='r'/> también se distribuye en ella.""",
                                    """Now let us look at the sum in the second factor. <bookmark mark='e'/> We want to prove that the product of matrices <bookmark mark='r'/> distributes over that sum too.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE_2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='p'/> Esta vez contamos con que el producto de una matriz por un vector <bookmark mark='r1'/> se distribuye en las sumas de vectores.""",
                                    """The steps are similar. <bookmark mark='p'/> This time we can use the rule that the product of a matrix by a vector <bookmark mark='r1'/> distributes over sums of vectors.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r1", "mv_suma_v", ()),))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='l1'/> Es la primera matriz por una columna de la segunda. <bookmark mark='k'/> Esa columna es la de una suma de matrices, así que <bookmark mark='l2'/> podemos distribuir el selector.""",
                                    """We select any column of the left-hand side. <bookmark mark='l1'/> It is the first matrix times a column of the second. <bookmark mark='k'/> That column belongs to a sum of matrices, so <bookmark mark='l2'/> we can distribute the selector.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[1 + k]) for k in range(6)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 7, 8, 9)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["prod"], T0, T1, f01, m01, [], marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["suma_m"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto de una matriz por un vector se distribuye en las sumas de vectores, <bookmark mark='l3'/> obtenemos la suma de dos productos. <bookmark mark='k'/> Cada uno de ellos es <bookmark mark='l4'/> una columna de un producto de matrices.""",
                                    """Since the product of a matrix by a vector distributes over sums of vectors, <bookmark mark='l3'/> we get the sum of two products. <bookmark mark='k'/> Each of them is <bookmark mark='l4'/> a column of a product of matrices.""")) as tracker:
            paso(self, panel, ["mv_suma_v"], T2, T3, [], m23, [], marca="l3", hasta="k")
            paso(self, panel, ["prod"], T3, T4, [], m34, [], marca="l4", en_marca=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición de la suma de matrices <bookmark mark='l5'/> podemos sacar el selector como factor común.""",
                                    """And by the definition of matrix addition <bookmark mark='l5'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma_m"], T4, T5, [], m45, [], marca="l5")
        self.wait(1.0)
        
        ext = [T0.tex, T5.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> también es distributivo respecto a la suma en el segundo factor.""",
                                    """So the product of matrices <bookmark mark='e'/> is also distributive over addition in the second factor.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V03_E05_EscalarSegundoFactor(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = cabecera_de(tr("Asociativo respecto al producto por un escalar: segundo factor", "Associative with respect to scalar multiplication: second factor"))
        panel = Panel(self, ["mv_esc_v"], ["prod", "esc_m"])
        E = ley_escalar_2(font_size=42)
        E.tex.move_to([0, 2.1, 0])
        ORD = ordenes(3).move_to([0, 1.5, 0])
        U0 = Linea([R0])
        U1 = Linea(["=", MA, BL, SLB, BR])
        U2 = Linea(["=", MA, BL, LAM, CJs("B"), BR])
        U3 = Linea(["=", LAM, BL, MA, CJs("B"), BR])
        U4 = Linea(["=", LAM, BL, PJs, BR])
        U5 = Linea(["=", R5])
        coloca_cadena([U0, U1, U2, U3, U4, U5], y_sup=0.25, salto=0.68)
        
        # U0 -> U1 (definición del producto): A y (λB) se quedan; los paréntesis de fuera pasan a rodear la columna, con el selector
        f01 = [(1, U1(1, 0))] + [(2 + k, U1(3, k)) for k in range(4)]
        m01 = [(0, U1(2, 0)), (6, U1(4, 0)), (7, U1(3, 4)), (8, U1(3, 5))]
        # U1 -> U2 (definición del producto de una matriz por un escalar): los paréntesis de dentro se desplazan
        m12 = [(U1(1, 0), U2(1, 0)), (U1(2, 0), U2(2, 0)), (U1(4, 0), U2(5, 0)), (U1(3, 1), U2(3, 0)), (U1(3, 0), U2(4, 0)),
               (U1(3, 2), U2(4, 1)), (U1(3, 3), U2(4, 4)), (U1(3, 4), U2(4, 2)), (U1(3, 5), U2(4, 3))]
        # U2 -> U3 (asociativa de matriz por vector): el escalar pasa delante del producto
        m23 = [(U2(3, 0), U3(1, 0)), (U2(1, 0), U3(3, 0)), (U2(2, 0), U3(2, 0)), (U2(5, 0), U3(5, 0))] + igual_trozo(U2, 4, U3, 4)
        # U3 -> U4 (definición del producto, de derecha a izquierda): los paréntesis de dentro pasan a rodear el producto
        f34, m34 = m_columna(U3, U4)
        # U4 -> U5 (definición del producto de una matriz por un escalar, de derecha a izquierda): los paréntesis de fuera se desplazan
        m45 = m_fuera(U4, U5)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de una matriz por un escalar, empezando por el segundo factor. <bookmark mark='e'/> Queremos demostrar que el escalar <bookmark mark='r'/> puede pasar delante del producto.""",
                                    """Now let us look at the product of a matrix by a scalar, starting with the second factor. <bookmark mark='e'/> We want to prove that the scalar <bookmark mark='r'/> can move in front of the product.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, PASA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta vez contamos con que el producto de una matriz por un vector <bookmark mark='r1'/> es asociativo respecto al producto del vector por un escalar. <bookmark mark='d2'/> Y contamos con la definición del producto de una matriz por un escalar.""",
                                    """This time we can use the rule that the product of a matrix by a vector <bookmark mark='r1'/> is associative with respect to the product of the vector by a scalar. <bookmark mark='d2'/> And we can use the definition of the product of a matrix by a scalar.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r1", "mv_esc_v", ()), ("d2", "esc_m", ())))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='l1'/> Es la primera matriz por una columna de la segunda. <bookmark mark='k'/> Esa columna es la de una matriz multiplicada por un escalar, así que <bookmark mark='l2'/> podemos desplazar los paréntesis.""",
                                    """We select any column of the left-hand side. <bookmark mark='l1'/> It is the first matrix times a column of the second. <bookmark mark='k'/> That column belongs to a matrix multiplied by a scalar, so <bookmark mark='l2'/> we can move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], U0.g[1 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(U0.g[k]) for k in (0, 6, 7, 8)], run_time=0.5)
            entera(self, U0)
            paso(self, panel, ["prod"], U0, U1, f01, m01, [], marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["esc_m"], U1, U2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa del producto de una matriz por un vector, <bookmark mark='l3'/> el escalar pasa delante del producto. <bookmark mark='k'/> Lo que queda entre paréntesis es <bookmark mark='l4'/> una columna del producto de las dos matrices.""",
                                    """By the associative property of the product of a matrix by a vector, <bookmark mark='l3'/> the scalar moves in front of the product. <bookmark mark='k'/> What is left inside the parentheses is <bookmark mark='l4'/> a column of the product of the two matrices.""")) as tracker:
            paso(self, panel, ["mv_esc_v"], U2, U3, [], m23, [], marca="l3", hasta="k")
            paso(self, panel, ["prod"], U3, U4, f34, m34, [], marca="l4", tenue=True, en_marca=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto de una matriz por un escalar <bookmark mark='l5'/> podemos desplazar otra vez los paréntesis.""",
                                    """And by the definition of the product of a matrix by a scalar <bookmark mark='l5'/> we can move the parentheses again.""")) as tracker:
            paso(self, panel, ["esc_m"], U4, U5, [], m45, [], marca="l5")
        self.wait(1.0)
        
        ext = [U0.tex, U5.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> es asociativo respecto al producto del segundo factor por un escalar.""",
                                    """So the product of matrices <bookmark mark='e'/> is associative with respect to the product of the second factor by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V03_E06_EscalarPrimerFactor(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = cabecera_de(tr("Asociativo respecto al producto por un escalar: primer factor", "Associative with respect to scalar multiplication: first factor"))
        cabecera2 = cabecera_de(tr("Asociativo respecto al producto por un escalar", "Associative with respect to scalar multiplication"))
        panel = Panel(self, ["mv_esc_m"], ["prod", "esc_m"])
        E = ley_escalar_1(font_size=42)
        E.tex.move_to([0, 2.1, 0])
        ORD = ordenes(3).move_to([0, 1.5, 0])
        V0 = Linea([W0])
        V1 = Linea(["=", "(", LAM, MA, ")", CJ("B")])
        V2 = Linea(["=", LAM, BL, MA, CJs("B"), BR])
        V3 = Linea(["=", LAM, BL, PJs, BR])
        V4 = Linea(["=", R5])
        coloca_cadena([V0, V1, V2, V3, V4], y_sup=0.25, salto=0.72)
        
        # V0 -> V1 (definición del producto): (λA) y B se quedan; los paréntesis de fuera pasan a rodear la columna, con el selector
        f01 = [(1 + k, V1(1 + k, 0)) for k in range(4)] + [(5, V1(5, 1))]
        m01 = [(0, V1(5, 0)), (6, V1(5, 4)), (7, V1(5, 2)), (8, V1(5, 3))]
        # V1 -> V2 (asociativa de matriz por vector, en la matriz): los paréntesis se desplazan y rodean el producto
        m12 = [(V1(2, 0), V2(1, 0)), (V1(1, 0), V2(2, 0)), (V1(3, 0), V2(3, 0)), (V1(4, 0), V2(5, 0))] + igual_trozo(V1, 5, V2, 4)
        # V2 -> V3 (definición del producto, de derecha a izquierda) y V3 -> V4 (definición del producto por un escalar)
        f23, m23 = m_columna(V2, V3)
        m34 = m_fuera(V3, V4)
        # el cierre: las tres expresiones iguales
        TRES = tres_iguales()
        TRES.tex.move_to([0, 0.3, 0])
        ORD_T = ordenes(3, 32).move_to([0, -1.0, 0])
        
        with self.voiceover(text=tr("""Queda el caso en que el escalar multiplica al primer factor. <bookmark mark='e'/> Queremos demostrar que <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """We are left with the case where the scalar multiplies the first factor. <bookmark mark='e'/> We want to prove that <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, DESPLAZA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora contamos con que el producto de una matriz por un vector <bookmark mark='r1'/> es asociativo respecto al producto de la matriz por un escalar.""",
                                    """Now we can use the rule that the product of a matrix by a vector <bookmark mark='r1'/> is associative with respect to the product of the matrix by a scalar.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r1", "mv_esc_m", ()),))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\lambda\Mat{A})\Mat{B}=\lambda(\MN{A}{B})$.",
                                             r"Prove that $(\lambda\Mat{A})\Mat{B}=\lambda(\MN{A}{B})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que podemos desplazar los paréntesis.",
                                                 "Pause the video and try to prove that we can move the parentheses."),
                               al_invitar=lambda: panel.pista("mv_esc_m", "prod", "esc_m"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Una columna cualquiera del lado izquierdo es <bookmark mark='l1'/> la primera matriz por una columna de la segunda. <bookmark mark='k'/> Por la propiedad asociativa del producto de una matriz por un vector, <bookmark mark='l2'/> podemos desplazar los paréntesis.""",
                                    """Any column of the left-hand side is <bookmark mark='l1'/> the first matrix times a column of the second. <bookmark mark='k'/> By the associative property of the product of a matrix by a vector, <bookmark mark='l2'/> we can move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], V0.g[1 + k]) for k in range(5)], run_time=0.7)
            self.play(*[FadeIn(V0.g[k]) for k in (0, 6, 7, 8)], run_time=0.4)
            entera(self, V0)
            paso(self, panel, ["prod"], V0, V1, f01, m01, [], marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["mv_esc_m"], V1, V2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo que queda entre paréntesis es <bookmark mark='l3'/> una columna del producto de las dos matrices. <bookmark mark='k'/> Y por la definición del producto de una matriz por un escalar <bookmark mark='l4'/> podemos desplazar otra vez los paréntesis.""",
                                    """What is left inside the parentheses is <bookmark mark='l3'/> a column of the product of the two matrices. <bookmark mark='k'/> And by the definition of the product of a matrix by a scalar <bookmark mark='l4'/> we can move the parentheses again.""")) as tracker:
            paso(self, panel, ["prod"], V2, V3, f23, m23, [], marca="l3", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["esc_m"], V3, V4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        ext = [V0.tex, V4.tex[0][1:]]
        antes = destaca(self, ext, factor=1.12)
        with self.voiceover(text=tr("""Así pues, el producto de matrices <bookmark mark='e'/> también es asociativo respecto al producto del primer factor por un escalar.""",
                                    """So the product of matrices <bookmark mark='e'/> is also associative with respect to the product of the first factor by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(E.tex.animate(rate_func=there_and_back).scale(1.12), Create(marco(E.tex)), run_time=1.0)   # crece y vuelve, con sus colores
        self.wait(1.0)
        # en el silencio se retira la demostración
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        
        with self.voiceover(text=tr("""Por tanto, estas tres expresiones son iguales: <bookmark mark='m'/> el escalar puede multiplicar al primer factor, <bookmark mark='v'/> al segundo, <bookmark mark='p'/> o al producto de los dos.""",
                                    """Therefore, these three expressions are equal: <bookmark mark='m'/> the scalar can multiply the first factor, <bookmark mark='v'/> the second factor, <bookmark mark='p'/> or the product of the two.""")) as tracker:
            self.play(FadeTransform(cabecera, cabecera2), FadeIn(TRES.tex), FadeIn(ORD_T), run_time=0.8)
            # junto a las λ, amarillas, lo nombrado crece con su color (Marcos, 2026-12-19)
            cantinela(self, (("m", [TRES.tex[0][0:4]]), ("v", [TRES.tex[0][7:11]]), ("p", [TRES.tex[0][12:17]])), factor=1.2, color=None)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V03_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = cabecera_de(tr("Resumen", "Key Takeaways"))
        S1, E1, S2, E2, rot_1, rot_2 = dos_grupos(2.2, 1.2, 0.1, font_size=42)
        TRES = tres_iguales(font_size=44)
        TRES.tex.move_to([0, -1.9, 0])
        r_tres = Tex(tr("el escalar puede multiplicar a cualquiera de los dos factores, o a su producto",
                        "the scalar can multiply either factor, or their product"), font_size=34).set_color(GRAY_A).next_to(TRES.tex, DOWN, buff=0.3)
        
        with self.voiceover(text=tr("""Resumamos. El producto de matrices es lineal en el primer factor: <bookmark mark='s'/> es distributivo respecto a la suma, <bookmark mark='p'/> y asociativo respecto al producto de una matriz por un escalar.""",
                                    """Let us sum up. The product of matrices is linear in the first factor: <bookmark mark='s'/> it is distributive over addition, <bookmark mark='p'/> and associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(rot_1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S1.tex), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(E1.tex), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También es lineal en el segundo factor, <bookmark mark='s'/> con las mismas dos propiedades.""",
                                    """It is also linear in the second factor, <bookmark mark='s'/> with the same two properties.""")) as tracker:
            self.play(FadeIn(rot_2), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S2.tex), FadeIn(E2.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, un escalar <bookmark mark='t'/> puede multiplicar a cualquiera de los dos factores, o a su producto.""",
                                    """So a scalar <bookmark mark='t'/> can multiply either of the two factors, or their product.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(TRES.tex), FadeIn(r_tres), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo multiplicaremos por la matriz identidad, y veremos que el producto de matrices no es conmutativo.""",
                                    """In the next video we will multiply by the identity matrix, and we will see that the product of matrices is not commutative.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
