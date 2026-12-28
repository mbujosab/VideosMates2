from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Propiedades de la matriz inversa", "Properties of the inverse matrix")

COLOR_MA, COLOR_MB, COLOR_MC = COLOR_B, PURPLE_A, ManimColor("#57E05A")   # tanda de las lecciones 3 a 5: A naranja, B morado, C verde vivo
COLOR_FILA, COLOR_COL = COLOR_ESCALAR, COLOR_C    # franjas: las filas en amarillo, las columnas en verde (L03-V05)

A_COLS, AI_COLS = [[1, 0], [1, 1]], [[1, 0], [-1, 1]]      # A y su inversa, por columnas
B_COLS, BI_COLS = [[2, 1], [1, 1]], [[1, -1], [-1, 2]]     # B (la matriz del ejemplo de L05-V01) y su inversa
I2 = [[1, 0], [0, 1]]
N_COL = [[1, 2, 0], [0, 0, 0], [3, 1, 1]]                  # escena 6: una matriz con la segunda columna nula
N_FIL = [[1, 0, 0], [2, 1, 0], [1, 3, 0]]                  # y otra con la tercera fila nula
ESC = 0.72                                                 # escala de las matrices numéricas

# las fórmulas del vídeo (glifos contados con tmp/glifos_L05-V02/glifos.py)
DEF = r"\Mat{A}\InvMat{A}=\InvMat{A}\Mat{A}=\Mat{I}"       # 11 glifos
EN = r"\Invp{\MN{A}{B}}=\InvMat{B}\InvMat{A}"              # 13 glifos
ET = r"\InvMatT{A}=\TInvMat{A}"                            # 13 glifos
GEN = r"\Inv{(\Mat[1]{A}\cdots\Mat[k]{A})}=\InvMat[k]{A}\cdots\InvMat[1]{A}"   # 23 glifos
TP = r"\MatT{B}\MatT{A}=\Transp{\MN{A}{B}}"                # 10 glifos (rótulo: la regla de L03-V07, de derecha a izquierda)


def kc(a=(), b=(), c=(), v=()):
    """Colores por glifo: índices de la matriz A (y de su inversa), de B, de C y de los vectores."""
    return {**{k: COLOR_MA for k in a}, **{k: COLOR_MB for k in b}, **{k: COLOR_MC for k in c}, **{k: COLOR_A for k in v}}


C_DEF = kc(a=(0, 1, 2, 3, 5, 6, 7, 8))
C_EN = kc(a=(1, 10, 11, 12), b=(2, 7, 8, 9))
C_ET = kc(a=(1, 2, 4, 5, 8, 9, 10, 12))


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


def transpuesta(cols):
    """Las columnas de la transpuesta: las filas de la matriz."""
    return [list(f) for f in zip(*cols)]


def matriz(columnas, escala=ESC, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def texto(t, font_size=36, color=GRAY_A):
    return Tex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada)."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m


def con_nombre(tex, mob, colores, n, pos, font_size=42):
    """«A = » delante de una matriz, con las letras en su color, centrado en pos. El rótulo es [0] y sus glifos
    [0][0]; el objeto, [1]."""
    return VGroup(colorea(tx(tex, font_size=font_size), colores, n), mob).arrange(RIGHT, buff=0.2).move_to(pos)


def nombra(escena, origenes, rotulo, aparecen, objeto=None, run_time=0.9):
    """El rótulo de un producto, de una inversa o de una transpuesta nace de las letras de las que sale: origenes =
    [(glifo de origen, índice en el rótulo)]; los glifos de `aparecen` (paréntesis, exponentes, el igual) surgen, y con
    ellos el objeto, si se da."""
    g = rotulo[0][0]
    cubiertos = sorted({j for _, j in origenes} | set(aparecen))
    assert cubiertos == list(range(len(g))), (cubiertos, len(g))
    escena.play(*[TransformFromCopy(o, g[j]) for o, j in origenes], *[FadeIn(g[j]) for j in aparecen],
                *([FadeIn(objeto)] if objeto is not None else []), run_time=run_time)


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25, borde=None):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color (desde su centro, o desde el borde dado, para
    no pisar lo que tiene al otro lado), y lo de `atenua` se apaga mientras tanto. Devuelve copias del estado anterior;
    se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    k = {} if borde is None else {"about_edge": borde}
    escena.play(*[x.animate.scale(factor, **k) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_fila(m, i, color=COLOR_FILA):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_columna(m, j, color=COLOR_COL):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def cruza(escena, formula, viajes, apagados, run_time=1.4):
    """Escenifica «en el orden contrario» en un enunciado (L03-V07): el segundo miembro se atenúa y las letras del
    primero viajan a su sitio en el segundo, cruzándose (una por arriba y otra por abajo).
    viajes = [(glifo de origen, glifo de destino, arco)]."""
    g = formula[0]
    escena.play(*[g[d].animate.set_opacity(0.15) for d in apagados], run_time=0.3)
    viajeros = [g[o].copy() for o, _, _ in viajes]
    escena.play(*[v.animate(path_arc=arco).move_to(g[d]) for v, (_, d, arco) in zip(viajeros, viajes)], run_time=run_time)
    escena.remove(*viajeros)
    for d in apagados:
        g[d].set_opacity(1)


class Linea:
    """Una línea de cadena: una sola MathTex con sus colores por glifo. Si empieza por «=», su igual es el glifo 0."""
    def __init__(self, tex, colores, n, font_size=44):
        self.tex = colorea(tx(tex, font_size=font_size), colores, n)
        self.g = self.tex[0]
        self.igual = [0] if tex.startswith("=") else []


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9, tenue=False,
           con_moviles=(), arco=0):
    """Una línea nace de la anterior (L02-V02 y L02-V07). Índices de glifos de lo y ld. Primero lo que no cambia
    (fijos), que baja atenuado si tenue=True; en la marca viaja lo que el paso mueve (moviles, en arco si se da) y surge
    lo nuevo (aparecen). El igual llega con lo que el paso mueve, salvo que haya fijos sin atenuar. con_moviles:
    animaciones que van a la vez que lo que el paso mueve. Comprueba que cada glifo del destino tiene origen o aparece."""
    destino = list(range(len(ld.g)))
    igual = ld.igual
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
            anims.append(Transform(viajero, ld.g[j].copy(), path_arc=arco))
        else:
            vistos.add(j); anims.append(TransformFromCopy(lo.g[i], ld.g[j], path_arc=arco))
    escena.play(*anims, *enciende, *con_moviles, *[FadeIn(ld.g[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)


def entera(escena, linea):
    """Tras nacer glifo a glifo, la línea vuelve a estar en la escena como un solo objeto."""
    escena.remove(*linea.g); escena.add(linea.tex)


def coloca_cadena(lineas, y_sup=0.15, salto=0.7, sangria=0.6, x_izq=None):
    """La primera línea arriba y las siguientes (que empiezan por «=») sangradas. Centrada, o con el borde izquierdo
    en x_izq."""
    ancho = max(max(l.tex.width for l in lineas[1:]) + sangria, lineas[0].tex.width)
    x0 = -ancho/2 if x_izq is None else x_izq
    for k, l in enumerate(lineas):
        l.tex.move_to([0, y_sup - k*salto, 0]).align_to([x0 + (sangria if k else 0), 0, 0], LEFT)


def rotulo(t, linea, x, font_size=30):
    """El nombre de la regla de un paso, en gris, a la altura de la línea que nace con él y centrado en x. Si t es un
    objeto (una fórmula), se coloca tal cual."""
    r = texto(t, font_size=font_size) if isinstance(t, str) else t
    return r.move_to([x, linea.tex.get_y(), 0])


def paso_r(escena, lo, ld, rot, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.0, arco=0, extra=()):
    """Un paso con rótulo: al nombrar la regla aparece su rótulo y baja atenuado lo que no cambia; en la marca viaja
    lo que el paso mueve y llega el igual."""
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, extra=[FadeIn(rot), *extra], t_moviles=t_moviles,
           tenue=True, arco=arco)
    entera(escena, ld)


def de_una_vez(escena, lineas, pasos, rotulos, arco=0, t=0.6):
    """Una cadena cuyos pasos ya se han explicado en otra: cada línea nace de la anterior sin esperar a la voz, y el
    rótulo de cada paso (ya en pantalla) crece cuando le toca. pasos = [(fijos, moviles)] entre líneas consecutivas."""
    for (lo, ld), (fijos, moviles), rot in zip(zip(lineas, lineas[1:]), pasos, rotulos):
        nace_l(escena, lo, ld, fijos, moviles, extra=[Indicate(rot, color=None, scale_factor=1.1)], t_fijos=0.4,
               t_moviles=t, tenue=True, arco=arco)
        entera(escena, ld)

class L05_V02_PropiedadesDeLaInversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        AB_COLS = producto(A_COLS, B_COLS)
        MAL_COLS = producto(AB_COLS, producto(AI_COLS, BI_COLS))
        BIEN_COLS = producto(AB_COLS, producto(BI_COLS, AI_COLS))
        assert producto(A_COLS, AI_COLS) == I2 == producto(AI_COLS, A_COLS) and producto(B_COLS, BI_COLS) == I2 == producto(BI_COLS, B_COLS)
        assert BIEN_COLS == I2 and MAL_COLS != I2 and producto(producto(BI_COLS, AI_COLS), AB_COLS) == I2
        D = colorea(tx(DEF, font_size=40), C_DEF, 11).move_to([0, 2.35, 0])
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), kc(a=[0]), 2, ORIGIN)
        nAi = con_nombre(r"\InvMat{A}=", matriz(AI_COLS), kc(a=[0, 1, 2]), 4, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), kc(b=[0]), 2, ORIGIN)
        nBi = con_nombre(r"\InvMat{B}=", matriz(BI_COLS), kc(b=[0, 1, 2]), 4, ORIGIN)
        VGroup(nA, nAi, nB, nBi).arrange(RIGHT, buff=0.6).move_to([0, 0.95, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), kc(a=[0], b=[1]), 3, [0, -0.7, 0])
        nMal = con_nombre(r"\MN{A}{B}\InvMat{A}\InvMat{B}=", matriz(MAL_COLS), kc(a=[0, 2, 3, 4], b=[1, 5, 6, 7]), 9, [-3.75, -2.45, 0])
        nBien = con_nombre(r"\MN{A}{B}\InvMat{B}\InvMat{A}=", matriz(BIEN_COLS), kc(a=[0, 5, 6, 7], b=[1, 2, 3, 4]), 9, [3.2, -2.45, 0])
        neI = tx(r"\ne\Mat{I}", font_size=42).next_to(nMal, RIGHT, buff=0.2); neI[0][0:2].set_color(RED)
        eqI = tx(r"=\Mat{I}", font_size=42).next_to(nBien, RIGHT, buff=0.2)
        gA, gAi, gB, gBi, gAB = nA[0][0], nAi[0][0], nB[0][0], nBi[0][0], nAB[0][0]   # los glifos de los rótulos
        
        with self.voiceover(text=tr("""En este vídeo veremos tres propiedades de la matriz inversa: la inversa de un producto, la inversa de una transpuesta, y que una matriz con una fila o una columna nula no tiene inversa.""",
                                    """In this video we will see three properties of the inverse matrix: the inverse of a product, the inverse of a transpose, and that a matrix with a zero row or a zero column has no inverse.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        # el recuerdo de la definición, pieza a pieza
        with self.voiceover(text=tr("""Recordemos que la inversa de una matriz es la única matriz que, multiplicada por ella <bookmark mark='a'/> por la derecha <bookmark mark='b'/> o por la izquierda, <bookmark mark='i'/> da la identidad.""",
                                    """Recall that the inverse of a matrix is the only matrix that, multiplied by it <bookmark mark='a'/> on the right <bookmark mark='b'/> or on the left, <bookmark mark='i'/> gives the identity.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*D[0][0:4])), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(VGroup(*D[0][4:9])), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*D[0][9:11])), run_time=0.5)
        self.remove(*D[0]); self.add(D)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices invertibles, <bookmark mark='i'/> con sus inversas, <bookmark mark='p'/> y su producto.""",
                                    """Take these two invertible matrices, <bookmark mark='i'/> with their inverses, <bookmark mark='p'/> and their product.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(TransformFromCopy(gA[0], gAi[0]), TransformFromCopy(gB[0], gBi[0]),
                      *[FadeIn(g[k]) for g in (gAi, gBi) for k in (1, 2, 3)], FadeIn(nAi[1]), FadeIn(nBi[1]), run_time=0.8)
            self.wait_until_bookmark("p")
            nombra(self, [(gA[0], 0), (gB[0], 1)], nAB, [2], objeto=nAB[1], run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Busquemos la inversa de ese producto. Si lo multiplicamos <bookmark mark='m'/> por las dos inversas en el mismo orden, <bookmark mark='r'/> no obtenemos la identidad.""",
                                    """Let us look for the inverse of that product. If we multiply it <bookmark mark='m'/> by the two inverses in the same order, <bookmark mark='r'/> we do not get the identity.""")) as tracker:
            self.wait_until_bookmark("m")
            nombra(self, [(gAB[0], 0), (gAB[1], 1), *[(gAi[k], 2 + k) for k in range(3)], *[(gBi[k], 5 + k) for k in range(3)]], nMal, [8], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nMal[1]), run_time=0.5)
            self.play(FadeIn(neI, scale=1.4), run_time=0.5)
        self.wait(0.8)
        self.play(*[x.animate.set_opacity(0.35) for x in (nMal, neI)], run_time=0.4)
        
        with self.voiceover(text=tr("""Con las dos inversas <bookmark mark='m'/> en el orden contrario, <bookmark mark='r'/> sí la obtenemos.""",
                                    """With the two inverses <bookmark mark='m'/> in reverse order, <bookmark mark='r'/> we do.""")) as tracker:
            self.wait_until_bookmark("m")
            nombra(self, [(gAB[0], 0), (gAB[1], 1), *[(gBi[k], 2 + k) for k in range(3)], *[(gAi[k], 5 + k) for k in range(3)]], nBien, [8], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nBien[1]), FadeIn(eqI), run_time=0.6)
            self.play(Create(marco(nBien[1])), run_time=0.5)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La inversa de un producto", "The inverse of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EN, font_size=48), C_EN, 13).move_to([0, 2.25, 0])
        ORD = texto(tr(r"$\Mat{A}$ y $\Mat{B}$ invertibles, de orden $n$", r"$\Mat{A}$ and $\Mat{B}$ invertible, of order $n$"), font_size=30).move_to([0, 1.5, 0])
        P0 = Linea(r"\MN{A}{B}\InvMat{B}\InvMat{A}", kc(a=[0, 5, 6, 7], b=[1, 2, 3, 4]), 8)
        P1 = Linea(r"=\MN{A}{I}\InvMat{A}", kc(a=[1, 3, 4, 5]), 6)
        P2 = Linea(r"=\Mat{A}\InvMat{A}", kc(a=[1, 2, 3, 4]), 5)
        P3 = Linea(r"=\Mat{I}", {}, 2)
        Q0 = Linea(r"\InvMat{B}\InvMat{A}\MN{A}{B}", kc(a=[3, 4, 5, 6], b=[0, 1, 2, 7]), 8)
        Q1 = Linea(r"=\InvMat{B}\MN{I}{B}", kc(b=[1, 2, 3, 5]), 6)
        Q2 = Linea(r"=\InvMat{B}\Mat{B}", kc(b=[1, 2, 3, 4]), 5)
        Q3 = Linea(r"=\Mat{I}", {}, 2)
        coloca_cadena([P0, P1, P2, P3], y_sup=0.55, salto=0.75, x_izq=-6.0)
        coloca_cadena([Q0, Q1, Q2, Q3], y_sup=0.55, salto=0.75, x_izq=3.3)
        XR = -0.15   # la columna de los rótulos, entre las dos cadenas
        r1 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), P1, XR)
        r2 = rotulo(tr("la identidad no cambia la matriz", "the identity does not change the matrix"), P2, XR)
        r3 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), P3, XR)
        # P0 -> P1: A y su inversa se quedan; B y su inversa se funden en la identidad
        f01, m01 = [(0, 1), (5, 3), (6, 4), (7, 5)], [(1, 2), (2, 2), (3, 2), (4, 2)]
        # P1 -> P2: A se queda; la identidad no baja y la inversa de A ocupa su sitio
        f12, m12 = [(1, 1)], [(3, 2), (4, 3), (5, 4)]
        # P2 -> P3: A y su inversa se funden en la identidad
        m23 = [(1, 1), (2, 1), (3, 1), (4, 1)]
        # la segunda cadena: lo mismo, con A y su inversa en el centro
        g01, n01 = [(0, 1), (1, 2), (2, 3), (7, 5)], [(3, 4), (4, 4), (5, 4), (6, 4)]
        g12, n12 = [(1, 1), (2, 2), (3, 3)], [(5, 4)]
        n23 = [(1, 1), (2, 1), (3, 1), (4, 1)]
        
        with self.voiceover(text=tr("""Vamos a demostrar que lo que ha ocurrido en el ejemplo <bookmark mark='e'/> ocurre siempre: el producto de dos matrices invertibles también es invertible, <bookmark mark='r'/> y su inversa es el producto de las inversas en el orden contrario.""",
                                    """We are going to prove that what happened in the example <bookmark mark='e'/> always happens: the product of two invertible matrices is also invertible, <bookmark mark='r'/> and its inverse is the product of the inverses in reverse order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            cruza(self, E, [(1, 10, -PI/2), (2, 7, PI/2)], [7, 8, 9, 10, 11, 12])
        self.wait(0.8)
        
        # lo que hay que ver, según la definición: los dos productos nacen del enunciado
        with self.voiceover(text=tr("""Según la definición, tenemos que ver que, al multiplicar el producto por esa matriz, <bookmark mark='a'/> por la derecha <bookmark mark='b'/> y por la izquierda, obtenemos la identidad.""",
                                    """By the definition, we have to show that, when we multiply the product by that matrix, <bookmark mark='a'/> on the right <bookmark mark='b'/> and on the left, we get the identity.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(E[0][1], P0.g[0]), TransformFromCopy(E[0][2], P0.g[1]),
                      *[TransformFromCopy(E[0][7 + k], P0.g[2 + k]) for k in range(6)], run_time=0.9)
            entera(self, P0)
            self.wait_until_bookmark("b")
            self.play(*[TransformFromCopy(E[0][7 + k], Q0.g[k]) for k in range(6)],
                      TransformFromCopy(E[0][1], Q0.g[6]), TransformFromCopy(E[0][2], Q0.g[7]), run_time=0.9)
            entera(self, Q0)
        self.wait(0.8)
        
        # la pista ya está en pantalla (los dos productos): una sola pausa
        cajas = [marco(P0.tex), marco(Q0.tex)]
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\MN{A}{B}\InvMat{B}\InvMat{A}=\Mat{I}$ y que $\InvMat{B}\InvMat{A}\MN{A}{B}=\Mat{I}$.",
                                             r"Prove that $\MN{A}{B}\InvMat{B}\InvMat{A}=\Mat{I}$ and that $\InvMat{B}\InvMat{A}\MN{A}{B}=\Mat{I}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que estos dos productos dan la identidad.",
                                                 "Pause the video and try to prove that these two products give the identity."),
                               al_invitar=lambda: self.play(*[Create(c) for c in cajas], run_time=0.8))
        self.play(*[FadeOut(c) for c in cajas], run_time=0.5)
        
        with self.voiceover(text=tr("""Empecemos por el primero. Como el producto de matrices es asociativo, podemos multiplicar primero <bookmark mark='c'/> los dos factores del centro: la segunda matriz y su inversa. <bookmark mark='l1'/> Su producto es la identidad, por la definición de matriz inversa.""",
                                    """Let us start with the first one. Since the product of matrices is associative, we can first multiply <bookmark mark='c'/> the two factors in the middle: the second matrix and its inverse. <bookmark mark='l1'/> Their product is the identity, by the definition of the inverse matrix.""")) as tracker:
            self.wait_until_bookmark("c")
            centro = [VGroup(*P0.g[1:5])]; resto = [P0.g[0], VGroup(*P0.g[5:8])]
            antes = destaca(self, centro, atenua=resto, factor=1.15)
            self.wait_until_bookmark("l1")
            suelta(self, [*centro, *resto], antes)
            paso_r(self, P0, P1, r1, f01, m01)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por la identidad no cambia la matriz, <bookmark mark='l2'/> así que podemos quitarla.""",
                                    """Multiplying by the identity does not change the matrix, <bookmark mark='l2'/> so we can remove it.""")) as tracker:
            paso_r(self, P1, P2, r2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Queda la primera matriz por su inversa, <bookmark mark='l3'/> que también es la identidad.""",
                                    """We are left with the first matrix times its inverse, <bookmark mark='l3'/> which is also the identity.""")) as tracker:
            paso_r(self, P2, P3, r3, [], m23, marca="l3")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el segundo producto, <bookmark mark='o'/> en el centro quedan la primera matriz y su inversa, <bookmark mark='s'/> y los pasos son los mismos.""",
                                    """In the second product, <bookmark mark='o'/> the first matrix and its inverse are in the middle, <bookmark mark='s'/> and the steps are the same.""")) as tracker:
            self.wait_until_bookmark("o")
            centro = [VGroup(*Q0.g[3:7])]; resto = [VGroup(*Q0.g[0:3]), Q0.g[7]]
            antes = destaca(self, centro, atenua=resto, factor=1.15)
            self.wait_until_bookmark("s")
            suelta(self, [*centro, *resto], antes)
            de_una_vez(self, [Q0, Q1, Q2, Q3], [(g01, n01), (g12, n12), ([], n23)], [r1, r2, r3])
        self.wait(1.0)
        
        # se señalan los extremos de las dos cadenas y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [P0.tex, P3.g[1], Q0.tex, Q3.g[1]]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, los dos productos dan la identidad: <bookmark mark='e'/> la inversa de un producto es el producto de las inversas, en el orden contrario.""",
                                    """So both products give the identity: <bookmark mark='e'/> the inverse of a product is the product of the inverses, in reverse order.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Más de dos matrices", "More than two matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R0 = Linea(r"\Invp{\Mat{A}\Mat{B}\Mat{C}}", kc(a=[1], b=[2], c=[3]), 7, 48)
        R1 = Linea(r"=\Invp{\MN{B}{C}}\InvMat{A}", kc(a=[7, 8, 9], b=[2], c=[3]), 10, 48)
        R2 = Linea(r"=\InvMat{C}\InvMat{B}\InvMat{A}", kc(a=[7, 8, 9], b=[4, 5, 6], c=[1, 2, 3]), 10, 48)
        VGroup(R0.tex, R1.tex, R2.tex).arrange(RIGHT, buff=0.25).move_to([0, 1.3, 0])
        base = R0.g[1].get_bottom()[1]
        for l, k in ((R1, 2), (R2, 4)):   # alineadas por la base de una letra
            l.tex.shift((base - l.g[k].get_bottom()[1])*UP)
        G = tx(GEN, font_size=48).set_color(COLOR_MA).move_to([0, -1.2, 0])
        assert len(G[0]) == 23
        G[0][11].set_color(WHITE)
        rG = texto(tr("matrices invertibles del mismo orden", "invertible matrices of the same order"), font_size=32).next_to(G, DOWN, buff=0.4)
        # R0 -> R1 (la inversa de un producto de dos): el producto de las dos últimas se queda con los paréntesis y el
        # exponente; la primera cruza a la derecha y recibe su exponente
        m01 = [(0, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (1, 7), (5, 8), (6, 9)]
        # R1 -> R2 (la regla otra vez): la inversa de A se queda; B y C se cruzan y cada una recibe el exponente
        f12, m12 = [(7, 7), (8, 8), (9, 9)], [(3, 1), (5, 2), (6, 3), (2, 4), (5, 5), (6, 6)]
        
        with self.voiceover(text=tr("""La regla vale también para más de dos matrices. Tomemos <bookmark mark='t'/> el producto de tres matrices invertibles del mismo orden.""",
                                    """The rule also holds for more than two matrices. Take <bookmark mark='t'/> the product of three invertible matrices of the same order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("t")
            self.play(FadeIn(R0.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='g'/> de las dos últimas es invertible, por lo que acabamos de demostrar. Tenemos así un producto de dos matrices invertibles, <bookmark mark='l1'/> y su inversa es el producto de las inversas en el orden contrario.""",
                                    """The product <bookmark mark='g'/> of the last two is invertible, by what we have just proved. So we have a product of two invertible matrices, <bookmark mark='l1'/> and its inverse is the product of the inverses in reverse order.""")) as tracker:
            self.wait_until_bookmark("g")
            dos = [VGroup(R0.g[2], R0.g[3])]; resto = [R0.g[1]]
            antes = destaca(self, dos, atenua=resto, factor=1.2)
            self.wait(1.6)
            suelta(self, [*dos, *resto], antes)
            nace_l(self, R0, R1, [], m01, [], marca="l1", t_moviles=1.3, arco=-PI/2)
            entera(self, R1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicamos la regla otra vez <bookmark mark='l2'/> al producto que queda.""",
                                    """We apply the rule again <bookmark mark='l2'/> to the product that is left.""")) as tracker:
            queda = [VGroup(*R1.g[1:7])]; resto = [VGroup(*R1.g[7:10])]
            antes = destaca(self, queda, atenua=resto, factor=1.12, borde=RIGHT)
            self.wait_until_bookmark("l2")
            suelta(self, [*queda, *resto], antes)
            nace_l(self, R1, R2, f12, m12, [], t_fijos=0.5, t_moviles=1.2, arco=-PI/2)
            entera(self, R2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con más matrices basta repetir este paso: <bookmark mark='g'/> la inversa de un producto de matrices invertibles es el producto de sus inversas, en el orden contrario.""",
                                    """With more matrices we just repeat this step: <bookmark mark='g'/> the inverse of a product of invertible matrices is the product of their inverses, in reverse order.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(G), FadeIn(rG), run_time=0.8)
            self.play(Create(marco(G)), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si el producto es invertible", "If the product is invertible"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XI, XD = -3.6, 3.6
        H1 = texto(tr(r"$\MN{A}{B}$ y $\Mat{B}$ invertibles", r"$\MN{A}{B}$ and $\Mat{B}$ invertible"), font_size=38, color=WHITE).move_to([XI, 2.1, 0])
        H2 = texto(tr(r"$\MN{A}{B}$ y $\Mat{A}$ invertibles", r"$\MN{A}{B}$ and $\Mat{A}$ invertible"), font_size=38, color=WHITE).move_to([XD, 2.1, 0])
        S0 = Linea(r"\Mat{A}", kc(a=[0]), 1, 48)
        S1 = Linea(r"=\MN{A}{I}", kc(a=[1]), 3, 48)
        S2 = Linea(r"=\MN{A}{B}\InvMat{B}", kc(a=[1], b=[2, 3, 4, 5]), 6, 48)
        U0 = Linea(r"\Mat{B}", kc(b=[0]), 1, 48)
        U1 = Linea(r"=\MN{I}{B}", kc(b=[2]), 3, 48)
        U2 = Linea(r"=\InvMat{A}\MN{A}{B}", kc(a=[1, 2, 3, 4], b=[5]), 6, 48)
        for (l0, l1, l2), x in (((S0, S1, S2), XI), ((U0, U1, U2), XD)):
            VGroup(l0.tex, l1.tex, l2.tex).arrange(RIGHT, buff=0.25).move_to([x, 0.8, 0])
            base = l0.g[0].get_bottom()[1]
            for l in (l1, l2):
                l.tex.shift((base - l.g[1].get_bottom()[1])*UP)
        C1 = texto(tr(r"$\Mat{A}$ es invertible", r"$\Mat{A}$ is invertible"), font_size=38, color=COLOR_ESCALAR).move_to([XI, -0.45, 0])
        C2 = texto(tr(r"$\Mat{B}$ es invertible", r"$\Mat{B}$ is invertible"), font_size=38, color=COLOR_ESCALAR).move_to([XD, -0.45, 0])
        F = texto(tr("Si una de las dos es invertible, el producto es invertible si y solo si lo es la otra.",
                     "If one of the two is invertible, the product is invertible if and only if the other one is."), font_size=34, color=WHITE)
        F.scale_to_fit_width(min(F.width, 12.4)).move_to([0, -2.2, 0])
        
        with self.voiceover(text=tr("""Hemos visto que el producto de dos matrices invertibles es invertible. Supongamos ahora que son invertibles <bookmark mark='h'/> el producto y la segunda matriz.""",
                                    """We have seen that the product of two invertible matrices is invertible. Now suppose that <bookmark mark='h'/> the product and the second matrix are invertible.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("h")
            self.play(FadeIn(H1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por la identidad <bookmark mark='i'/> no cambia la primera matriz, <bookmark mark='s'/> y la identidad es el producto de la segunda matriz por su inversa.""",
                                    """Multiplying by the identity <bookmark mark='i'/> does not change the first matrix, <bookmark mark='s'/> and the identity is the product of the second matrix by its inverse.""")) as tracker:
            self.play(FadeIn(S0.tex), run_time=0.5)
            self.wait_until_bookmark("i")
            nace_l(self, S0, S1, [(0, 1)], [], [2], t_fijos=0.6, t_moviles=0.6)
            entera(self, S1)
            self.wait_until_bookmark("s")
            nace_l(self, S1, S2, [(1, 1)], [(2, 2), (2, 3), (2, 4), (2, 5)], [], t_fijos=0.6, t_moviles=1.0)
            entera(self, S2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, la primera matriz es el producto de dos matrices invertibles: <bookmark mark='p'/> el producto, <bookmark mark='q'/> y la inversa de la segunda. <bookmark mark='c'/> Por tanto, también es invertible.""",
                                    """So the first matrix is the product of two invertible matrices: <bookmark mark='p'/> the product, <bookmark mark='q'/> and the inverse of the second. <bookmark mark='c'/> Therefore it is invertible too.""")) as tracker:
            ab, bi = VGroup(S2.g[1], S2.g[2]), VGroup(*S2.g[3:6])
            self.wait_until_bookmark("p")
            antes = destaca(self, [ab], atenua=[bi], factor=1.2, borde=RIGHT)
            self.wait_until_bookmark("q")
            suelta(self, [ab, bi], antes)
            antes = destaca(self, [bi], atenua=[ab], factor=1.2, borde=LEFT)
            self.wait_until_bookmark("c")
            suelta(self, [bi, ab], antes)
            self.play(FadeIn(C1, shift=0.2*DOWN), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si la matriz invertible es la primera, <bookmark mark='h'/> el razonamiento es el mismo, <bookmark mark='u'/> con la identidad a la izquierda: <bookmark mark='c'/> la segunda matriz también es invertible.""",
                                    """If the invertible matrix is the first one, <bookmark mark='h'/> the argument is the same, <bookmark mark='u'/> with the identity on the left: <bookmark mark='c'/> the second matrix is also invertible.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H2), run_time=0.6)
            self.play(FadeIn(U0.tex), run_time=0.4)
            self.wait_until_bookmark("u")
            nace_l(self, U0, U1, [(0, 2)], [], [1], t_fijos=0.5, t_moviles=0.5)
            entera(self, U1)
            nace_l(self, U1, U2, [(2, 5)], [(1, 1), (1, 2), (1, 3), (1, 4)], [], t_fijos=0.5, t_moviles=0.8)
            entera(self, U2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(C2, shift=0.2*DOWN), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, cuando una de las dos matrices es invertible, <bookmark mark='e'/> el producto es invertible si la otra lo es, y solo en ese caso.""",
                                    """So, when one of the two matrices is invertible, <bookmark mark='e'/> the product is invertible if the other one is, and only in that case.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(F), run_time=0.8)
            self.play(Create(marco(F)), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La inversa de la transpuesta", "The inverse of the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        At_COLS, AIt_COLS = transpuesta(A_COLS), transpuesta(AI_COLS)
        assert producto(At_COLS, AIt_COLS) == I2 == producto(AIt_COLS, At_COLS)
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), kc(a=[0]), 2, [-2.6, 1.75, 0])
        nAi = con_nombre(r"\InvMat{A}=", matriz(AI_COLS), kc(a=[0, 1, 2]), 4, [2.6, 1.75, 0])
        nAt = con_nombre(r"\MatT{A}=", matriz(At_COLS), kc(a=[0, 1]), 3, [-2.6, 0.0, 0])
        nAit = con_nombre(r"\TInvMat{A}=", matriz(AIt_COLS), kc(a=[1, 2, 3, 5]), 7, [2.6, 0.0, 0])
        nPr = con_nombre(r"\MatT{A}\TInvMat{A}=", matriz(I2), kc(a=[0, 1, 3, 4, 5, 7]), 9, [0, -1.9, 0])
        gA, gAi, gAt, gAit = nA[0][0], nAi[0][0], nAt[0][0], nAit[0][0]
        E = colorea(tx(ET, font_size=48), C_ET, 13).move_to([0, 2.25, 0])
        V0 = Linea(r"\MatT{A}\TInvMat{A}", kc(a=[0, 1, 3, 4, 5, 7]), 8)
        V1 = Linea(r"=\big(\InvMat{A}\Mat{A}\big)^\T", kc(a=[2, 3, 4, 5]), 8)
        V2 = Linea(r"=\MatT{I}", {}, 3)
        V3 = Linea(r"=\Mat{I}", {}, 2)
        W0 = Linea(r"\TInvMat{A}\MatT{A}", kc(a=[1, 2, 3, 5, 6, 7]), 8)
        W1 = Linea(r"=\big(\Mat{A}\InvMat{A}\big)^\T", kc(a=[2, 3, 4, 5]), 8)
        W2 = Linea(r"=\MatT{I}", {}, 3)
        W3 = Linea(r"=\Mat{I}", {}, 2)
        coloca_cadena([V0, V1, V2, V3], y_sup=0.75, salto=0.85, x_izq=-6.0)
        coloca_cadena([W0, W1, W2, W3], y_sup=0.75, salto=0.85, x_izq=3.3)
        XR = -0.15
        r1 = rotulo(colorea(tx(TP, font_size=34), kc(a=[2, 3, 6], b=[0, 1, 7]), 10), V1, XR)
        r2 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), V2, XR)
        r3 = rotulo(tr("la identidad es simétrica", "the identity is symmetric"), V3, XR)
        # V0 -> V1 (el producto de dos transpuestas): los dos factores se cruzan; los paréntesis y la T rodean el producto
        m01 = [(3, 2), (4, 3), (5, 4), (0, 5), (2, 1), (6, 6), (7, 7), (1, 7)]
        # V1 -> V2 (definición de inversa): la inversa y la matriz se funden en la identidad; la T se queda con ella
        m12 = [(2, 1), (3, 1), (4, 1), (5, 1), (7, 2)]
        # V2 -> V3 (la identidad es simétrica): la identidad baja sin la T
        f23 = [(1, 1)]
        # la segunda cadena
        n01 = [(6, 2), (1, 3), (2, 4), (3, 5), (0, 1), (4, 6), (5, 7), (7, 7)]
        
        with self.voiceover(text=tr("""Tomemos una matriz invertible <bookmark mark='i'/> y su inversa, <bookmark mark='t'/> y transpongamos las dos.""",
                                    """Take an invertible matrix <bookmark mark='i'/> and its inverse, <bookmark mark='t'/> and transpose both.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), run_time=1)
            self.wait_until_bookmark("i")
            nombra(self, [(gA[0], 0)], nAi, [1, 2, 3], objeto=nAi[1], run_time=0.7)
            self.wait_until_bookmark("t")
            nombra(self, [(gA[0], 0)], nAt, [1, 2], objeto=nAt[1], run_time=0.7)
            nombra(self, [(gAi[0], 1), (gAi[1], 2), (gAi[2], 3)], nAit, [0, 4, 5, 6], objeto=nAit[1], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de las dos transpuestas <bookmark mark='p'/> es la identidad: cada una es la inversa de la otra.""",
                                    """The product of the two transposes <bookmark mark='p'/> is the identity: each one is the inverse of the other.""")) as tracker:
            nombra(self, [(gAt[0], 0), (gAt[1], 1), *[(gAit[k], 2 + k) for k in range(6)]], nPr, [8], run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(nPr[1]), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (nA, nAi, nAt, nAit, nPr)], run_time=0.6)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre siempre: <bookmark mark='e'/> la transpuesta de una matriz invertible es invertible, y su inversa es la transpuesta de la inversa.""",
                                    """We are going to prove that this always happens: <bookmark mark='e'/> the transpose of an invertible matrix is invertible, and its inverse is the transpose of the inverse.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> la transpuesta de la matriz por la transpuesta de su inversa. <bookmark mark='r1'/> Ya demostramos que el producto de dos transpuestas <bookmark mark='l1'/> es la transpuesta del producto, con los factores en el orden contrario.""",
                                    """We multiply <bookmark mark='m'/> the transpose of the matrix by the transpose of its inverse. <bookmark mark='r1'/> We have already proved that the product of two transposes <bookmark mark='l1'/> is the transpose of the product, with the factors in reverse order.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(TransformFromCopy(E[0][1], V0.g[0]), TransformFromCopy(E[0][2], V0.g[1]),
                      *[TransformFromCopy(E[0][7 + k], V0.g[2 + k]) for k in range(6)], run_time=0.9)
            entera(self, V0)
            self.wait_until_bookmark("r1")
            paso_r(self, V0, V1, r1, [], m01, marca="l1", t_moviles=1.3, arco=PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Dentro de los paréntesis <bookmark mark='d'/> queda la inversa por la matriz, <bookmark mark='l2'/> que es la identidad.""",
                                    """Inside the parentheses <bookmark mark='d'/> we have the inverse times the matrix, <bookmark mark='l2'/> which is the identity.""")) as tracker:
            self.wait_until_bookmark("d")
            dentro = [VGroup(*V1.g[2:6])]; antes = destaca(self, dentro, factor=1.12)
            self.wait_until_bookmark("l2")
            suelta(self, dentro, antes)
            paso_r(self, V1, V2, r2, [], m12)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la matriz identidad es simétrica: <bookmark mark='l3'/> es igual a su transpuesta.""",
                                    """And the identity matrix is symmetric: <bookmark mark='l3'/> it is equal to its transpose.""")) as tracker:
            paso_r(self, V2, V3, r3, f23, [], marca="l3")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con las dos transpuestas en el otro orden, <bookmark mark='o'/> los pasos son los mismos.""",
                                    """With the two transposes in the other order, <bookmark mark='o'/> the steps are the same.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][7 + k], W0.g[k]) for k in range(6)],
                      TransformFromCopy(E[0][1], W0.g[6]), TransformFromCopy(E[0][2], W0.g[7]), run_time=0.8)
            entera(self, W0)
            self.wait_until_bookmark("o")
            de_una_vez(self, [W0, W1, W2, W3], [([], n01), ([], m12), (f23, [])], [r1, r2, r3], arco=PI/2)
        self.wait(1.0)
        
        # los extremos de las dos cadenas y, sin pausa, la conclusión
        ext = [V0.tex, V3.g[1], W0.tex, W3.g[1]]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> la inversa de la transpuesta es la transpuesta de la inversa.""",
                                    """So <bookmark mark='e'/> the inverse of the transpose is the transpose of the inverse.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una fila o una columna nula", "A zero row or a zero column"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        M1, M2 = matriz(N_COL).move_to([-3.0, 0.9, 0]), matriz(N_FIL).move_to([3.0, 0.9, 0])
        fc, ff = franja_columna(M1, 1), franja_fila(M2, 2)
        sing = texto(tr("no tienen inversa: son singulares", "they have no inverse: they are singular"), font_size=40, color=COLOR_ESCALAR).move_to([0, -1.3, 0])
        H = colorea(tx(r"\VectC{A}{j}=\Vect{0}", font_size=44), kc(a=[0], v=[4]), 5)
        X = texto(tr(r"y existe $\InvMat{A}$", r"and $\InvMat{A}$ exists"), font_size=40, color=WHITE)
        VGroup(H, X).arrange(RIGHT, buff=0.5).move_to([-1.6, 2.3, 0])
        X.shift((H[0][0].get_bottom()[1] - X[0][0].get_bottom()[1])*UP)
        SG = texto(tr(r"$\Mat{A}$ es singular", r"$\Mat{A}$ is singular"), font_size=40, color=COLOR_ESCALAR).move_to([4.6, 2.3, 0])
        K0 = Linea(r"\VectC{I}{j}", {}, 3)
        K1 = Linea(r"=\elemR{\big(\InvMat{A}\Mat{A}\big)}{j}", kc(a=[2, 3, 4, 5]), 9)
        K2 = Linea(r"=\InvMat{A}\VectCpE{A}{j}", kc(a=[1, 2, 3, 5]), 9)
        K3 = Linea(r"=\InvMat{A}\Vect{0}", kc(a=[1, 2, 3], v=[4]), 5)
        K4 = Linea(r"=\Vect{0}", kc(v=[1]), 2)
        coloca_cadena([K0, K1, K2, K3, K4], y_sup=1.3, salto=0.7, x_izq=-4.6)
        XR = 2.6
        r1 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), K1, XR)
        r2 = rotulo(tr("definición del producto de matrices", "definition of the matrix product"), K2, XR)
        r3 = rotulo(tr("la columna es nula", "the column is zero"), K3, XR)
        r4 = rotulo(tr("matriz por vector nulo", "matrix times zero vector"), K4, XR)
        NEK = colorea(tx(r"\VectC{I}{j}\ne\Vect{0}", font_size=44), kc(v=[5]), 6).move_to([XR, K0.tex.get_y(), 0])
        NEK[0][3:5].set_color(RED)
        # K0 -> K1 (definición de inversa): la identidad se abre en la inversa por la matriz; el selector se queda a la derecha
        m01, a01 = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 7), (2, 8)], [1, 6]
        # K1 -> K2 (definición del producto): las letras y el selector se quedan; los paréntesis pasan a rodear la columna
        f12, m12 = [(2, 1), (3, 2), (4, 3), (5, 5), (7, 6), (8, 7)], [(1, 4), (6, 8)]
        # K2 -> K3 (la columna es nula): la inversa se queda; la columna se convierte en el vector nulo
        f23, m23 = [(1, 1), (2, 2), (3, 3)], [(4, 4), (5, 4), (6, 4), (7, 4), (8, 4)]
        # K3 -> K4 (una matriz por un vector nulo): todo se funde en el vector nulo
        m34 = [(4, 1), (1, 1), (2, 1), (3, 1)]
        FIL = colorea(tx(r"\VectF{A}{i}=\VectTC{A}{i}=\Vect{0}", font_size=44), kc(a=[2, 5, 6], v=[11]), 12).move_to([-3.3, -2.75, 0])
        TS = texto(tr(r"$\MatT{A}$ singular $\;\Rightarrow\;$ $\Mat{A}$ singular", r"$\MatT{A}$ singular $\;\Rightarrow\;$ $\Mat{A}$ singular"), font_size=40, color=WHITE).move_to([2.9, -2.75, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrar que una matriz cuadrada <bookmark mark='c'/> con una columna nula, <bookmark mark='f'/> o con una fila nula, <bookmark mark='s'/> es singular: no tiene inversa.""",
                                    """We are going to prove that a square matrix <bookmark mark='c'/> with a zero column, <bookmark mark='f'/> or with a zero row, <bookmark mark='s'/> is singular: it has no inverse.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(M1), run_time=0.5)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("f")
            self.play(FadeIn(M2), run_time=0.5)
            self.play(FadeIn(ff), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sing), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (M1, M2, fc, ff, sing)], run_time=0.6)
        
        with self.voiceover(text=tr("""Empecemos por las columnas. Supongamos que una columna de la matriz <bookmark mark='h'/> es nula, <bookmark mark='x'/> y que la matriz tiene inversa.""",
                                    """Let us start with columns. Suppose that one column of the matrix <bookmark mark='h'/> is zero, <bookmark mark='x'/> and that the matrix has an inverse.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(X), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seleccionamos <bookmark mark='k'/> esa misma columna de la identidad. <bookmark mark='l1'/> La identidad es el producto de la inversa por la matriz.""",
                                    """We select <bookmark mark='k'/> that same column of the identity. <bookmark mark='l1'/> The identity is the product of the inverse by the matrix.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(K0.tex), run_time=0.7)
            self.wait_until_bookmark("l1")
            paso_r(self, K0, K1, r1, [], m01, a01, t_moviles=1.1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='l2'/> esa columna del producto es la inversa por la columna correspondiente de la matriz, <bookmark mark='l3'/> que es nula.""",
                                    """By the definition of the matrix product, <bookmark mark='l2'/> that column of the product is the inverse times the corresponding column of the matrix, <bookmark mark='l3'/> which is zero.""")) as tracker:
            paso_r(self, K1, K2, r2, f12, m12, marca="l2")
            self.wait_until_bookmark("l3")
            paso_r(self, K2, K3, r3, f23, m23, extra=[Indicate(H, color=None, scale_factor=1.15)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz por un vector nulo da un vector nulo: <bookmark mark='l4'/> todos los coeficientes de la combinación lineal son cero.""",
                                    """And a matrix times a zero vector gives a zero vector: <bookmark mark='l4'/> all the coefficients of the linear combination are zero.""")) as tracker:
            paso_r(self, K3, K4, r4, [], m34, marca="l4")
        self.wait(1.0)
        
        # los dos extremos de la cadena; la contradicción
        ext = [K0.tex, K4.g[1]]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Según esta cadena, esa columna de la identidad sería nula. <bookmark mark='n'/> Pero ninguna columna de la identidad es nula: todas tienen un uno. <bookmark mark='c'/> Hemos llegado a una contradicción, así que la matriz no tiene inversa.""",
                                    """According to this chain, that column of the identity would be zero. <bookmark mark='n'/> But no column of the identity is zero: each one has a one. <bookmark mark='c'/> We have reached a contradiction, so the matrix has no inverse.""")) as tracker:
            self.wait_until_bookmark("n")
            suelta(self, ext, antes)
            self.play(FadeIn(NEK, scale=1.2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(Create(Cross(X, stroke_color=RED, stroke_width=5)), run_time=0.6)
            self.play(FadeIn(SG), Create(marco(SG)), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Si la nula <bookmark mark='f'/> es una fila, <bookmark mark='t'/> es una columna nula de la transpuesta, que entonces es singular. <bookmark mark='s'/> Y la matriz también lo es: si tuviera inversa, su transpuesta también la tendría.""",
                                    """If it is <bookmark mark='f'/> a row that is zero, <bookmark mark='t'/> it is a zero column of the transpose, which is then singular. <bookmark mark='s'/> And so is the matrix: if it had an inverse, its transpose would have one too.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*FIL[0][0:3])), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(VGroup(*FIL[0][3:12])), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(TS), run_time=0.7)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(EN, font_size=48), C_EN, 13)
        f2 = colorea(tx(ET, font_size=48), C_ET, 13)
        f3 = texto(tr("una fila o una columna nula", "a zero row or a zero column"), font_size=44, color=WHITE)
        rotulos = [tr("la inversa de un producto: las inversas, en el orden contrario", "the inverse of a product: the inverses, in reverse order"),
                   tr("la inversa de la transpuesta es la transpuesta de la inversa", "the inverse of the transpose is the transpose of the inverse"),
                   tr("la matriz es singular: no tiene inversa", "the matrix is singular: it has no inverse")]
        filas = VGroup(*[VGroup(f, texto(r, font_size=34)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. La inversa de un producto de matrices invertibles <bookmark mark='a'/> es el producto de las inversas, en el orden contrario.""",
                                    """Let us sum up. The inverse of a product of invertible matrices <bookmark mark='a'/> is the product of the inverses, in reverse order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de la transpuesta <bookmark mark='b'/> es la transpuesta de la inversa.""",
                                    """The inverse of the transpose <bookmark mark='b'/> is the transpose of the inverse.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz cuadrada con una fila o una columna nula <bookmark mark='c'/> es singular: no tiene inversa.""",
                                    """And a square matrix with a zero row or a zero column <bookmark mark='c'/> is singular: it has no inverse.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que las matrices elementales son invertibles.""",
                                    """In the next video we will see that elementary matrices are invertible.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V02_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V02_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        AB_COLS = producto(A_COLS, B_COLS)
        MAL_COLS = producto(AB_COLS, producto(AI_COLS, BI_COLS))
        BIEN_COLS = producto(AB_COLS, producto(BI_COLS, AI_COLS))
        assert producto(A_COLS, AI_COLS) == I2 == producto(AI_COLS, A_COLS) and producto(B_COLS, BI_COLS) == I2 == producto(BI_COLS, B_COLS)
        assert BIEN_COLS == I2 and MAL_COLS != I2 and producto(producto(BI_COLS, AI_COLS), AB_COLS) == I2
        D = colorea(tx(DEF, font_size=40), C_DEF, 11).move_to([0, 2.35, 0])
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), kc(a=[0]), 2, ORIGIN)
        nAi = con_nombre(r"\InvMat{A}=", matriz(AI_COLS), kc(a=[0, 1, 2]), 4, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), kc(b=[0]), 2, ORIGIN)
        nBi = con_nombre(r"\InvMat{B}=", matriz(BI_COLS), kc(b=[0, 1, 2]), 4, ORIGIN)
        VGroup(nA, nAi, nB, nBi).arrange(RIGHT, buff=0.6).move_to([0, 0.95, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), kc(a=[0], b=[1]), 3, [0, -0.7, 0])
        nMal = con_nombre(r"\MN{A}{B}\InvMat{A}\InvMat{B}=", matriz(MAL_COLS), kc(a=[0, 2, 3, 4], b=[1, 5, 6, 7]), 9, [-3.75, -2.45, 0])
        nBien = con_nombre(r"\MN{A}{B}\InvMat{B}\InvMat{A}=", matriz(BIEN_COLS), kc(a=[0, 5, 6, 7], b=[1, 2, 3, 4]), 9, [3.2, -2.45, 0])
        neI = tx(r"\ne\Mat{I}", font_size=42).next_to(nMal, RIGHT, buff=0.2); neI[0][0:2].set_color(RED)
        eqI = tx(r"=\Mat{I}", font_size=42).next_to(nBien, RIGHT, buff=0.2)
        gA, gAi, gB, gBi, gAB = nA[0][0], nAi[0][0], nB[0][0], nBi[0][0], nAB[0][0]   # los glifos de los rótulos
        
        with self.voiceover(text=tr("""En este vídeo veremos tres propiedades de la matriz inversa: la inversa de un producto, la inversa de una transpuesta, y que una matriz con una fila o una columna nula no tiene inversa.""",
                                    """In this video we will see three properties of the inverse matrix: the inverse of a product, the inverse of a transpose, and that a matrix with a zero row or a zero column has no inverse.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        # el recuerdo de la definición, pieza a pieza
        with self.voiceover(text=tr("""Recordemos que la inversa de una matriz es la única matriz que, multiplicada por ella <bookmark mark='a'/> por la derecha <bookmark mark='b'/> o por la izquierda, <bookmark mark='i'/> da la identidad.""",
                                    """Recall that the inverse of a matrix is the only matrix that, multiplied by it <bookmark mark='a'/> on the right <bookmark mark='b'/> or on the left, <bookmark mark='i'/> gives the identity.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(VGroup(*D[0][0:4])), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(VGroup(*D[0][4:9])), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*D[0][9:11])), run_time=0.5)
        self.remove(*D[0]); self.add(D)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices invertibles, <bookmark mark='i'/> con sus inversas, <bookmark mark='p'/> y su producto.""",
                                    """Take these two invertible matrices, <bookmark mark='i'/> with their inverses, <bookmark mark='p'/> and their product.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(TransformFromCopy(gA[0], gAi[0]), TransformFromCopy(gB[0], gBi[0]),
                      *[FadeIn(g[k]) for g in (gAi, gBi) for k in (1, 2, 3)], FadeIn(nAi[1]), FadeIn(nBi[1]), run_time=0.8)
            self.wait_until_bookmark("p")
            nombra(self, [(gA[0], 0), (gB[0], 1)], nAB, [2], objeto=nAB[1], run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Busquemos la inversa de ese producto. Si lo multiplicamos <bookmark mark='m'/> por las dos inversas en el mismo orden, <bookmark mark='r'/> no obtenemos la identidad.""",
                                    """Let us look for the inverse of that product. If we multiply it <bookmark mark='m'/> by the two inverses in the same order, <bookmark mark='r'/> we do not get the identity.""")) as tracker:
            self.wait_until_bookmark("m")
            nombra(self, [(gAB[0], 0), (gAB[1], 1), *[(gAi[k], 2 + k) for k in range(3)], *[(gBi[k], 5 + k) for k in range(3)]], nMal, [8], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nMal[1]), run_time=0.5)
            self.play(FadeIn(neI, scale=1.4), run_time=0.5)
        self.wait(0.8)
        self.play(*[x.animate.set_opacity(0.35) for x in (nMal, neI)], run_time=0.4)
        
        with self.voiceover(text=tr("""Con las dos inversas <bookmark mark='m'/> en el orden contrario, <bookmark mark='r'/> sí la obtenemos.""",
                                    """With the two inverses <bookmark mark='m'/> in reverse order, <bookmark mark='r'/> we do.""")) as tracker:
            self.wait_until_bookmark("m")
            nombra(self, [(gAB[0], 0), (gAB[1], 1), *[(gBi[k], 2 + k) for k in range(3)], *[(gAi[k], 5 + k) for k in range(3)]], nBien, [8], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nBien[1]), FadeIn(eqI), run_time=0.6)
            self.play(Create(marco(nBien[1])), run_time=0.5)
        self.wait(1.5)

class L05_V02_E02_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La inversa de un producto", "The inverse of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EN, font_size=48), C_EN, 13).move_to([0, 2.25, 0])
        ORD = texto(tr(r"$\Mat{A}$ y $\Mat{B}$ invertibles, de orden $n$", r"$\Mat{A}$ and $\Mat{B}$ invertible, of order $n$"), font_size=30).move_to([0, 1.5, 0])
        P0 = Linea(r"\MN{A}{B}\InvMat{B}\InvMat{A}", kc(a=[0, 5, 6, 7], b=[1, 2, 3, 4]), 8)
        P1 = Linea(r"=\MN{A}{I}\InvMat{A}", kc(a=[1, 3, 4, 5]), 6)
        P2 = Linea(r"=\Mat{A}\InvMat{A}", kc(a=[1, 2, 3, 4]), 5)
        P3 = Linea(r"=\Mat{I}", {}, 2)
        Q0 = Linea(r"\InvMat{B}\InvMat{A}\MN{A}{B}", kc(a=[3, 4, 5, 6], b=[0, 1, 2, 7]), 8)
        Q1 = Linea(r"=\InvMat{B}\MN{I}{B}", kc(b=[1, 2, 3, 5]), 6)
        Q2 = Linea(r"=\InvMat{B}\Mat{B}", kc(b=[1, 2, 3, 4]), 5)
        Q3 = Linea(r"=\Mat{I}", {}, 2)
        coloca_cadena([P0, P1, P2, P3], y_sup=0.55, salto=0.75, x_izq=-6.0)
        coloca_cadena([Q0, Q1, Q2, Q3], y_sup=0.55, salto=0.75, x_izq=3.3)
        XR = -0.15   # la columna de los rótulos, entre las dos cadenas
        r1 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), P1, XR)
        r2 = rotulo(tr("la identidad no cambia la matriz", "the identity does not change the matrix"), P2, XR)
        r3 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), P3, XR)
        # P0 -> P1: A y su inversa se quedan; B y su inversa se funden en la identidad
        f01, m01 = [(0, 1), (5, 3), (6, 4), (7, 5)], [(1, 2), (2, 2), (3, 2), (4, 2)]
        # P1 -> P2: A se queda; la identidad no baja y la inversa de A ocupa su sitio
        f12, m12 = [(1, 1)], [(3, 2), (4, 3), (5, 4)]
        # P2 -> P3: A y su inversa se funden en la identidad
        m23 = [(1, 1), (2, 1), (3, 1), (4, 1)]
        # la segunda cadena: lo mismo, con A y su inversa en el centro
        g01, n01 = [(0, 1), (1, 2), (2, 3), (7, 5)], [(3, 4), (4, 4), (5, 4), (6, 4)]
        g12, n12 = [(1, 1), (2, 2), (3, 3)], [(5, 4)]
        n23 = [(1, 1), (2, 1), (3, 1), (4, 1)]
        
        with self.voiceover(text=tr("""Vamos a demostrar que lo que ha ocurrido en el ejemplo <bookmark mark='e'/> ocurre siempre: el producto de dos matrices invertibles también es invertible, <bookmark mark='r'/> y su inversa es el producto de las inversas en el orden contrario.""",
                                    """We are going to prove that what happened in the example <bookmark mark='e'/> always happens: the product of two invertible matrices is also invertible, <bookmark mark='r'/> and its inverse is the product of the inverses in reverse order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            cruza(self, E, [(1, 10, -PI/2), (2, 7, PI/2)], [7, 8, 9, 10, 11, 12])
        self.wait(0.8)
        
        # lo que hay que ver, según la definición: los dos productos nacen del enunciado
        with self.voiceover(text=tr("""Según la definición, tenemos que ver que, al multiplicar el producto por esa matriz, <bookmark mark='a'/> por la derecha <bookmark mark='b'/> y por la izquierda, obtenemos la identidad.""",
                                    """By the definition, we have to show that, when we multiply the product by that matrix, <bookmark mark='a'/> on the right <bookmark mark='b'/> and on the left, we get the identity.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(E[0][1], P0.g[0]), TransformFromCopy(E[0][2], P0.g[1]),
                      *[TransformFromCopy(E[0][7 + k], P0.g[2 + k]) for k in range(6)], run_time=0.9)
            entera(self, P0)
            self.wait_until_bookmark("b")
            self.play(*[TransformFromCopy(E[0][7 + k], Q0.g[k]) for k in range(6)],
                      TransformFromCopy(E[0][1], Q0.g[6]), TransformFromCopy(E[0][2], Q0.g[7]), run_time=0.9)
            entera(self, Q0)
        self.wait(0.8)
        
        # la pista ya está en pantalla (los dos productos): una sola pausa
        cajas = [marco(P0.tex), marco(Q0.tex)]
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\MN{A}{B}\InvMat{B}\InvMat{A}=\Mat{I}$ y que $\InvMat{B}\InvMat{A}\MN{A}{B}=\Mat{I}$.",
                                             r"Prove that $\MN{A}{B}\InvMat{B}\InvMat{A}=\Mat{I}$ and that $\InvMat{B}\InvMat{A}\MN{A}{B}=\Mat{I}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que estos dos productos dan la identidad.",
                                                 "Pause the video and try to prove that these two products give the identity."),
                               al_invitar=lambda: self.play(*[Create(c) for c in cajas], run_time=0.8))
        self.play(*[FadeOut(c) for c in cajas], run_time=0.5)
        
        with self.voiceover(text=tr("""Empecemos por el primero. Como el producto de matrices es asociativo, podemos multiplicar primero <bookmark mark='c'/> los dos factores del centro: la segunda matriz y su inversa. <bookmark mark='l1'/> Su producto es la identidad, por la definición de matriz inversa.""",
                                    """Let us start with the first one. Since the product of matrices is associative, we can first multiply <bookmark mark='c'/> the two factors in the middle: the second matrix and its inverse. <bookmark mark='l1'/> Their product is the identity, by the definition of the inverse matrix.""")) as tracker:
            self.wait_until_bookmark("c")
            centro = [VGroup(*P0.g[1:5])]; resto = [P0.g[0], VGroup(*P0.g[5:8])]
            antes = destaca(self, centro, atenua=resto, factor=1.15)
            self.wait_until_bookmark("l1")
            suelta(self, [*centro, *resto], antes)
            paso_r(self, P0, P1, r1, f01, m01)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por la identidad no cambia la matriz, <bookmark mark='l2'/> así que podemos quitarla.""",
                                    """Multiplying by the identity does not change the matrix, <bookmark mark='l2'/> so we can remove it.""")) as tracker:
            paso_r(self, P1, P2, r2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Queda la primera matriz por su inversa, <bookmark mark='l3'/> que también es la identidad.""",
                                    """We are left with the first matrix times its inverse, <bookmark mark='l3'/> which is also the identity.""")) as tracker:
            paso_r(self, P2, P3, r3, [], m23, marca="l3")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el segundo producto, <bookmark mark='o'/> en el centro quedan la primera matriz y su inversa, <bookmark mark='s'/> y los pasos son los mismos.""",
                                    """In the second product, <bookmark mark='o'/> the first matrix and its inverse are in the middle, <bookmark mark='s'/> and the steps are the same.""")) as tracker:
            self.wait_until_bookmark("o")
            centro = [VGroup(*Q0.g[3:7])]; resto = [VGroup(*Q0.g[0:3]), Q0.g[7]]
            antes = destaca(self, centro, atenua=resto, factor=1.15)
            self.wait_until_bookmark("s")
            suelta(self, [*centro, *resto], antes)
            de_una_vez(self, [Q0, Q1, Q2, Q3], [(g01, n01), (g12, n12), ([], n23)], [r1, r2, r3])
        self.wait(1.0)
        
        # se señalan los extremos de las dos cadenas y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [P0.tex, P3.g[1], Q0.tex, Q3.g[1]]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, los dos productos dan la identidad: <bookmark mark='e'/> la inversa de un producto es el producto de las inversas, en el orden contrario.""",
                                    """So both products give the identity: <bookmark mark='e'/> the inverse of a product is the product of the inverses, in reverse order.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

class L05_V02_E03_VariasMatrices(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Más de dos matrices", "More than two matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R0 = Linea(r"\Invp{\Mat{A}\Mat{B}\Mat{C}}", kc(a=[1], b=[2], c=[3]), 7, 48)
        R1 = Linea(r"=\Invp{\MN{B}{C}}\InvMat{A}", kc(a=[7, 8, 9], b=[2], c=[3]), 10, 48)
        R2 = Linea(r"=\InvMat{C}\InvMat{B}\InvMat{A}", kc(a=[7, 8, 9], b=[4, 5, 6], c=[1, 2, 3]), 10, 48)
        VGroup(R0.tex, R1.tex, R2.tex).arrange(RIGHT, buff=0.25).move_to([0, 1.3, 0])
        base = R0.g[1].get_bottom()[1]
        for l, k in ((R1, 2), (R2, 4)):   # alineadas por la base de una letra
            l.tex.shift((base - l.g[k].get_bottom()[1])*UP)
        G = tx(GEN, font_size=48).set_color(COLOR_MA).move_to([0, -1.2, 0])
        assert len(G[0]) == 23
        G[0][11].set_color(WHITE)
        rG = texto(tr("matrices invertibles del mismo orden", "invertible matrices of the same order"), font_size=32).next_to(G, DOWN, buff=0.4)
        # R0 -> R1 (la inversa de un producto de dos): el producto de las dos últimas se queda con los paréntesis y el
        # exponente; la primera cruza a la derecha y recibe su exponente
        m01 = [(0, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (1, 7), (5, 8), (6, 9)]
        # R1 -> R2 (la regla otra vez): la inversa de A se queda; B y C se cruzan y cada una recibe el exponente
        f12, m12 = [(7, 7), (8, 8), (9, 9)], [(3, 1), (5, 2), (6, 3), (2, 4), (5, 5), (6, 6)]
        
        with self.voiceover(text=tr("""La regla vale también para más de dos matrices. Tomemos <bookmark mark='t'/> el producto de tres matrices invertibles del mismo orden.""",
                                    """The rule also holds for more than two matrices. Take <bookmark mark='t'/> the product of three invertible matrices of the same order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("t")
            self.play(FadeIn(R0.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='g'/> de las dos últimas es invertible, por lo que acabamos de demostrar. Tenemos así un producto de dos matrices invertibles, <bookmark mark='l1'/> y su inversa es el producto de las inversas en el orden contrario.""",
                                    """The product <bookmark mark='g'/> of the last two is invertible, by what we have just proved. So we have a product of two invertible matrices, <bookmark mark='l1'/> and its inverse is the product of the inverses in reverse order.""")) as tracker:
            self.wait_until_bookmark("g")
            dos = [VGroup(R0.g[2], R0.g[3])]; resto = [R0.g[1]]
            antes = destaca(self, dos, atenua=resto, factor=1.2)
            self.wait(1.6)
            suelta(self, [*dos, *resto], antes)
            nace_l(self, R0, R1, [], m01, [], marca="l1", t_moviles=1.3, arco=-PI/2)
            entera(self, R1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicamos la regla otra vez <bookmark mark='l2'/> al producto que queda.""",
                                    """We apply the rule again <bookmark mark='l2'/> to the product that is left.""")) as tracker:
            queda = [VGroup(*R1.g[1:7])]; resto = [VGroup(*R1.g[7:10])]
            antes = destaca(self, queda, atenua=resto, factor=1.12, borde=RIGHT)
            self.wait_until_bookmark("l2")
            suelta(self, [*queda, *resto], antes)
            nace_l(self, R1, R2, f12, m12, [], t_fijos=0.5, t_moviles=1.2, arco=-PI/2)
            entera(self, R2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con más matrices basta repetir este paso: <bookmark mark='g'/> la inversa de un producto de matrices invertibles es el producto de sus inversas, en el orden contrario.""",
                                    """With more matrices we just repeat this step: <bookmark mark='g'/> the inverse of a product of invertible matrices is the product of their inverses, in reverse order.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(G), FadeIn(rG), run_time=0.8)
            self.play(Create(marco(G)), run_time=0.6)
        self.wait(1.5)

class L05_V02_E04_ProductoInvertible(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si el producto es invertible", "If the product is invertible"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XI, XD = -3.6, 3.6
        H1 = texto(tr(r"$\MN{A}{B}$ y $\Mat{B}$ invertibles", r"$\MN{A}{B}$ and $\Mat{B}$ invertible"), font_size=38, color=WHITE).move_to([XI, 2.1, 0])
        H2 = texto(tr(r"$\MN{A}{B}$ y $\Mat{A}$ invertibles", r"$\MN{A}{B}$ and $\Mat{A}$ invertible"), font_size=38, color=WHITE).move_to([XD, 2.1, 0])
        S0 = Linea(r"\Mat{A}", kc(a=[0]), 1, 48)
        S1 = Linea(r"=\MN{A}{I}", kc(a=[1]), 3, 48)
        S2 = Linea(r"=\MN{A}{B}\InvMat{B}", kc(a=[1], b=[2, 3, 4, 5]), 6, 48)
        U0 = Linea(r"\Mat{B}", kc(b=[0]), 1, 48)
        U1 = Linea(r"=\MN{I}{B}", kc(b=[2]), 3, 48)
        U2 = Linea(r"=\InvMat{A}\MN{A}{B}", kc(a=[1, 2, 3, 4], b=[5]), 6, 48)
        for (l0, l1, l2), x in (((S0, S1, S2), XI), ((U0, U1, U2), XD)):
            VGroup(l0.tex, l1.tex, l2.tex).arrange(RIGHT, buff=0.25).move_to([x, 0.8, 0])
            base = l0.g[0].get_bottom()[1]
            for l in (l1, l2):
                l.tex.shift((base - l.g[1].get_bottom()[1])*UP)
        C1 = texto(tr(r"$\Mat{A}$ es invertible", r"$\Mat{A}$ is invertible"), font_size=38, color=COLOR_ESCALAR).move_to([XI, -0.45, 0])
        C2 = texto(tr(r"$\Mat{B}$ es invertible", r"$\Mat{B}$ is invertible"), font_size=38, color=COLOR_ESCALAR).move_to([XD, -0.45, 0])
        F = texto(tr("Si una de las dos es invertible, el producto es invertible si y solo si lo es la otra.",
                     "If one of the two is invertible, the product is invertible if and only if the other one is."), font_size=34, color=WHITE)
        F.scale_to_fit_width(min(F.width, 12.4)).move_to([0, -2.2, 0])
        
        with self.voiceover(text=tr("""Hemos visto que el producto de dos matrices invertibles es invertible. Supongamos ahora que son invertibles <bookmark mark='h'/> el producto y la segunda matriz.""",
                                    """We have seen that the product of two invertible matrices is invertible. Now suppose that <bookmark mark='h'/> the product and the second matrix are invertible.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("h")
            self.play(FadeIn(H1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por la identidad <bookmark mark='i'/> no cambia la primera matriz, <bookmark mark='s'/> y la identidad es el producto de la segunda matriz por su inversa.""",
                                    """Multiplying by the identity <bookmark mark='i'/> does not change the first matrix, <bookmark mark='s'/> and the identity is the product of the second matrix by its inverse.""")) as tracker:
            self.play(FadeIn(S0.tex), run_time=0.5)
            self.wait_until_bookmark("i")
            nace_l(self, S0, S1, [(0, 1)], [], [2], t_fijos=0.6, t_moviles=0.6)
            entera(self, S1)
            self.wait_until_bookmark("s")
            nace_l(self, S1, S2, [(1, 1)], [(2, 2), (2, 3), (2, 4), (2, 5)], [], t_fijos=0.6, t_moviles=1.0)
            entera(self, S2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, la primera matriz es el producto de dos matrices invertibles: <bookmark mark='p'/> el producto, <bookmark mark='q'/> y la inversa de la segunda. <bookmark mark='c'/> Por tanto, también es invertible.""",
                                    """So the first matrix is the product of two invertible matrices: <bookmark mark='p'/> the product, <bookmark mark='q'/> and the inverse of the second. <bookmark mark='c'/> Therefore it is invertible too.""")) as tracker:
            ab, bi = VGroup(S2.g[1], S2.g[2]), VGroup(*S2.g[3:6])
            self.wait_until_bookmark("p")
            antes = destaca(self, [ab], atenua=[bi], factor=1.2, borde=RIGHT)
            self.wait_until_bookmark("q")
            suelta(self, [ab, bi], antes)
            antes = destaca(self, [bi], atenua=[ab], factor=1.2, borde=LEFT)
            self.wait_until_bookmark("c")
            suelta(self, [bi, ab], antes)
            self.play(FadeIn(C1, shift=0.2*DOWN), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si la matriz invertible es la primera, <bookmark mark='h'/> el razonamiento es el mismo, <bookmark mark='u'/> con la identidad a la izquierda: <bookmark mark='c'/> la segunda matriz también es invertible.""",
                                    """If the invertible matrix is the first one, <bookmark mark='h'/> the argument is the same, <bookmark mark='u'/> with the identity on the left: <bookmark mark='c'/> the second matrix is also invertible.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H2), run_time=0.6)
            self.play(FadeIn(U0.tex), run_time=0.4)
            self.wait_until_bookmark("u")
            nace_l(self, U0, U1, [(0, 2)], [], [1], t_fijos=0.5, t_moviles=0.5)
            entera(self, U1)
            nace_l(self, U1, U2, [(2, 5)], [(1, 1), (1, 2), (1, 3), (1, 4)], [], t_fijos=0.5, t_moviles=0.8)
            entera(self, U2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(C2, shift=0.2*DOWN), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, cuando una de las dos matrices es invertible, <bookmark mark='e'/> el producto es invertible si la otra lo es, y solo en ese caso.""",
                                    """So, when one of the two matrices is invertible, <bookmark mark='e'/> the product is invertible if the other one is, and only in that case.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(F), run_time=0.8)
            self.play(Create(marco(F)), run_time=0.6)
        self.wait(1.5)

class L05_V02_E05_Transpuesta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La inversa de la transpuesta", "The inverse of the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        At_COLS, AIt_COLS = transpuesta(A_COLS), transpuesta(AI_COLS)
        assert producto(At_COLS, AIt_COLS) == I2 == producto(AIt_COLS, At_COLS)
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), kc(a=[0]), 2, [-2.6, 1.75, 0])
        nAi = con_nombre(r"\InvMat{A}=", matriz(AI_COLS), kc(a=[0, 1, 2]), 4, [2.6, 1.75, 0])
        nAt = con_nombre(r"\MatT{A}=", matriz(At_COLS), kc(a=[0, 1]), 3, [-2.6, 0.0, 0])
        nAit = con_nombre(r"\TInvMat{A}=", matriz(AIt_COLS), kc(a=[1, 2, 3, 5]), 7, [2.6, 0.0, 0])
        nPr = con_nombre(r"\MatT{A}\TInvMat{A}=", matriz(I2), kc(a=[0, 1, 3, 4, 5, 7]), 9, [0, -1.9, 0])
        gA, gAi, gAt, gAit = nA[0][0], nAi[0][0], nAt[0][0], nAit[0][0]
        E = colorea(tx(ET, font_size=48), C_ET, 13).move_to([0, 2.25, 0])
        V0 = Linea(r"\MatT{A}\TInvMat{A}", kc(a=[0, 1, 3, 4, 5, 7]), 8)
        V1 = Linea(r"=\big(\InvMat{A}\Mat{A}\big)^\T", kc(a=[2, 3, 4, 5]), 8)
        V2 = Linea(r"=\MatT{I}", {}, 3)
        V3 = Linea(r"=\Mat{I}", {}, 2)
        W0 = Linea(r"\TInvMat{A}\MatT{A}", kc(a=[1, 2, 3, 5, 6, 7]), 8)
        W1 = Linea(r"=\big(\Mat{A}\InvMat{A}\big)^\T", kc(a=[2, 3, 4, 5]), 8)
        W2 = Linea(r"=\MatT{I}", {}, 3)
        W3 = Linea(r"=\Mat{I}", {}, 2)
        coloca_cadena([V0, V1, V2, V3], y_sup=0.75, salto=0.85, x_izq=-6.0)
        coloca_cadena([W0, W1, W2, W3], y_sup=0.75, salto=0.85, x_izq=3.3)
        XR = -0.15
        r1 = rotulo(colorea(tx(TP, font_size=34), kc(a=[2, 3, 6], b=[0, 1, 7]), 10), V1, XR)
        r2 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), V2, XR)
        r3 = rotulo(tr("la identidad es simétrica", "the identity is symmetric"), V3, XR)
        # V0 -> V1 (el producto de dos transpuestas): los dos factores se cruzan; los paréntesis y la T rodean el producto
        m01 = [(3, 2), (4, 3), (5, 4), (0, 5), (2, 1), (6, 6), (7, 7), (1, 7)]
        # V1 -> V2 (definición de inversa): la inversa y la matriz se funden en la identidad; la T se queda con ella
        m12 = [(2, 1), (3, 1), (4, 1), (5, 1), (7, 2)]
        # V2 -> V3 (la identidad es simétrica): la identidad baja sin la T
        f23 = [(1, 1)]
        # la segunda cadena
        n01 = [(6, 2), (1, 3), (2, 4), (3, 5), (0, 1), (4, 6), (5, 7), (7, 7)]
        
        with self.voiceover(text=tr("""Tomemos una matriz invertible <bookmark mark='i'/> y su inversa, <bookmark mark='t'/> y transpongamos las dos.""",
                                    """Take an invertible matrix <bookmark mark='i'/> and its inverse, <bookmark mark='t'/> and transpose both.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), run_time=1)
            self.wait_until_bookmark("i")
            nombra(self, [(gA[0], 0)], nAi, [1, 2, 3], objeto=nAi[1], run_time=0.7)
            self.wait_until_bookmark("t")
            nombra(self, [(gA[0], 0)], nAt, [1, 2], objeto=nAt[1], run_time=0.7)
            nombra(self, [(gAi[0], 1), (gAi[1], 2), (gAi[2], 3)], nAit, [0, 4, 5, 6], objeto=nAit[1], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de las dos transpuestas <bookmark mark='p'/> es la identidad: cada una es la inversa de la otra.""",
                                    """The product of the two transposes <bookmark mark='p'/> is the identity: each one is the inverse of the other.""")) as tracker:
            nombra(self, [(gAt[0], 0), (gAt[1], 1), *[(gAit[k], 2 + k) for k in range(6)]], nPr, [8], run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(nPr[1]), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (nA, nAi, nAt, nAit, nPr)], run_time=0.6)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre siempre: <bookmark mark='e'/> la transpuesta de una matriz invertible es invertible, y su inversa es la transpuesta de la inversa.""",
                                    """We are going to prove that this always happens: <bookmark mark='e'/> the transpose of an invertible matrix is invertible, and its inverse is the transpose of the inverse.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicamos <bookmark mark='m'/> la transpuesta de la matriz por la transpuesta de su inversa. <bookmark mark='r1'/> Ya demostramos que el producto de dos transpuestas <bookmark mark='l1'/> es la transpuesta del producto, con los factores en el orden contrario.""",
                                    """We multiply <bookmark mark='m'/> the transpose of the matrix by the transpose of its inverse. <bookmark mark='r1'/> We have already proved that the product of two transposes <bookmark mark='l1'/> is the transpose of the product, with the factors in reverse order.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(TransformFromCopy(E[0][1], V0.g[0]), TransformFromCopy(E[0][2], V0.g[1]),
                      *[TransformFromCopy(E[0][7 + k], V0.g[2 + k]) for k in range(6)], run_time=0.9)
            entera(self, V0)
            self.wait_until_bookmark("r1")
            paso_r(self, V0, V1, r1, [], m01, marca="l1", t_moviles=1.3, arco=PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Dentro de los paréntesis <bookmark mark='d'/> queda la inversa por la matriz, <bookmark mark='l2'/> que es la identidad.""",
                                    """Inside the parentheses <bookmark mark='d'/> we have the inverse times the matrix, <bookmark mark='l2'/> which is the identity.""")) as tracker:
            self.wait_until_bookmark("d")
            dentro = [VGroup(*V1.g[2:6])]; antes = destaca(self, dentro, factor=1.12)
            self.wait_until_bookmark("l2")
            suelta(self, dentro, antes)
            paso_r(self, V1, V2, r2, [], m12)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la matriz identidad es simétrica: <bookmark mark='l3'/> es igual a su transpuesta.""",
                                    """And the identity matrix is symmetric: <bookmark mark='l3'/> it is equal to its transpose.""")) as tracker:
            paso_r(self, V2, V3, r3, f23, [], marca="l3")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con las dos transpuestas en el otro orden, <bookmark mark='o'/> los pasos son los mismos.""",
                                    """With the two transposes in the other order, <bookmark mark='o'/> the steps are the same.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][7 + k], W0.g[k]) for k in range(6)],
                      TransformFromCopy(E[0][1], W0.g[6]), TransformFromCopy(E[0][2], W0.g[7]), run_time=0.8)
            entera(self, W0)
            self.wait_until_bookmark("o")
            de_una_vez(self, [W0, W1, W2, W3], [([], n01), ([], m12), (f23, [])], [r1, r2, r3], arco=PI/2)
        self.wait(1.0)
        
        # los extremos de las dos cadenas y, sin pausa, la conclusión
        ext = [V0.tex, V3.g[1], W0.tex, W3.g[1]]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> la inversa de la transpuesta es la transpuesta de la inversa.""",
                                    """So <bookmark mark='e'/> the inverse of the transpose is the transpose of the inverse.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

class L05_V02_E06_FilaOColumnaNula(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una fila o una columna nula", "A zero row or a zero column"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        M1, M2 = matriz(N_COL).move_to([-3.0, 0.9, 0]), matriz(N_FIL).move_to([3.0, 0.9, 0])
        fc, ff = franja_columna(M1, 1), franja_fila(M2, 2)
        sing = texto(tr("no tienen inversa: son singulares", "they have no inverse: they are singular"), font_size=40, color=COLOR_ESCALAR).move_to([0, -1.3, 0])
        H = colorea(tx(r"\VectC{A}{j}=\Vect{0}", font_size=44), kc(a=[0], v=[4]), 5)
        X = texto(tr(r"y existe $\InvMat{A}$", r"and $\InvMat{A}$ exists"), font_size=40, color=WHITE)
        VGroup(H, X).arrange(RIGHT, buff=0.5).move_to([-1.6, 2.3, 0])
        X.shift((H[0][0].get_bottom()[1] - X[0][0].get_bottom()[1])*UP)
        SG = texto(tr(r"$\Mat{A}$ es singular", r"$\Mat{A}$ is singular"), font_size=40, color=COLOR_ESCALAR).move_to([4.6, 2.3, 0])
        K0 = Linea(r"\VectC{I}{j}", {}, 3)
        K1 = Linea(r"=\elemR{\big(\InvMat{A}\Mat{A}\big)}{j}", kc(a=[2, 3, 4, 5]), 9)
        K2 = Linea(r"=\InvMat{A}\VectCpE{A}{j}", kc(a=[1, 2, 3, 5]), 9)
        K3 = Linea(r"=\InvMat{A}\Vect{0}", kc(a=[1, 2, 3], v=[4]), 5)
        K4 = Linea(r"=\Vect{0}", kc(v=[1]), 2)
        coloca_cadena([K0, K1, K2, K3, K4], y_sup=1.3, salto=0.7, x_izq=-4.6)
        XR = 2.6
        r1 = rotulo(tr("definición de matriz inversa", "definition of the inverse matrix"), K1, XR)
        r2 = rotulo(tr("definición del producto de matrices", "definition of the matrix product"), K2, XR)
        r3 = rotulo(tr("la columna es nula", "the column is zero"), K3, XR)
        r4 = rotulo(tr("matriz por vector nulo", "matrix times zero vector"), K4, XR)
        NEK = colorea(tx(r"\VectC{I}{j}\ne\Vect{0}", font_size=44), kc(v=[5]), 6).move_to([XR, K0.tex.get_y(), 0])
        NEK[0][3:5].set_color(RED)
        # K0 -> K1 (definición de inversa): la identidad se abre en la inversa por la matriz; el selector se queda a la derecha
        m01, a01 = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 7), (2, 8)], [1, 6]
        # K1 -> K2 (definición del producto): las letras y el selector se quedan; los paréntesis pasan a rodear la columna
        f12, m12 = [(2, 1), (3, 2), (4, 3), (5, 5), (7, 6), (8, 7)], [(1, 4), (6, 8)]
        # K2 -> K3 (la columna es nula): la inversa se queda; la columna se convierte en el vector nulo
        f23, m23 = [(1, 1), (2, 2), (3, 3)], [(4, 4), (5, 4), (6, 4), (7, 4), (8, 4)]
        # K3 -> K4 (una matriz por un vector nulo): todo se funde en el vector nulo
        m34 = [(4, 1), (1, 1), (2, 1), (3, 1)]
        FIL = colorea(tx(r"\VectF{A}{i}=\VectTC{A}{i}=\Vect{0}", font_size=44), kc(a=[2, 5, 6], v=[11]), 12).move_to([-3.3, -2.75, 0])
        TS = texto(tr(r"$\MatT{A}$ singular $\;\Rightarrow\;$ $\Mat{A}$ singular", r"$\MatT{A}$ singular $\;\Rightarrow\;$ $\Mat{A}$ singular"), font_size=40, color=WHITE).move_to([2.9, -2.75, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrar que una matriz cuadrada <bookmark mark='c'/> con una columna nula, <bookmark mark='f'/> o con una fila nula, <bookmark mark='s'/> es singular: no tiene inversa.""",
                                    """We are going to prove that a square matrix <bookmark mark='c'/> with a zero column, <bookmark mark='f'/> or with a zero row, <bookmark mark='s'/> is singular: it has no inverse.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(M1), run_time=0.5)
            self.play(FadeIn(fc), run_time=0.4)
            self.wait_until_bookmark("f")
            self.play(FadeIn(M2), run_time=0.5)
            self.play(FadeIn(ff), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sing), run_time=0.6)
        self.wait(1.2)
        self.play(*[FadeOut(x) for x in (M1, M2, fc, ff, sing)], run_time=0.6)
        
        with self.voiceover(text=tr("""Empecemos por las columnas. Supongamos que una columna de la matriz <bookmark mark='h'/> es nula, <bookmark mark='x'/> y que la matriz tiene inversa.""",
                                    """Let us start with columns. Suppose that one column of the matrix <bookmark mark='h'/> is zero, <bookmark mark='x'/> and that the matrix has an inverse.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(X), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Seleccionamos <bookmark mark='k'/> esa misma columna de la identidad. <bookmark mark='l1'/> La identidad es el producto de la inversa por la matriz.""",
                                    """We select <bookmark mark='k'/> that same column of the identity. <bookmark mark='l1'/> The identity is the product of the inverse by the matrix.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(K0.tex), run_time=0.7)
            self.wait_until_bookmark("l1")
            paso_r(self, K0, K1, r1, [], m01, a01, t_moviles=1.1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='l2'/> esa columna del producto es la inversa por la columna correspondiente de la matriz, <bookmark mark='l3'/> que es nula.""",
                                    """By the definition of the matrix product, <bookmark mark='l2'/> that column of the product is the inverse times the corresponding column of the matrix, <bookmark mark='l3'/> which is zero.""")) as tracker:
            paso_r(self, K1, K2, r2, f12, m12, marca="l2")
            self.wait_until_bookmark("l3")
            paso_r(self, K2, K3, r3, f23, m23, extra=[Indicate(H, color=None, scale_factor=1.15)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz por un vector nulo da un vector nulo: <bookmark mark='l4'/> todos los coeficientes de la combinación lineal son cero.""",
                                    """And a matrix times a zero vector gives a zero vector: <bookmark mark='l4'/> all the coefficients of the linear combination are zero.""")) as tracker:
            paso_r(self, K3, K4, r4, [], m34, marca="l4")
        self.wait(1.0)
        
        # los dos extremos de la cadena; la contradicción
        ext = [K0.tex, K4.g[1]]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Según esta cadena, esa columna de la identidad sería nula. <bookmark mark='n'/> Pero ninguna columna de la identidad es nula: todas tienen un uno. <bookmark mark='c'/> Hemos llegado a una contradicción, así que la matriz no tiene inversa.""",
                                    """According to this chain, that column of the identity would be zero. <bookmark mark='n'/> But no column of the identity is zero: each one has a one. <bookmark mark='c'/> We have reached a contradiction, so the matrix has no inverse.""")) as tracker:
            self.wait_until_bookmark("n")
            suelta(self, ext, antes)
            self.play(FadeIn(NEK, scale=1.2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(Create(Cross(X, stroke_color=RED, stroke_width=5)), run_time=0.6)
            self.play(FadeIn(SG), Create(marco(SG)), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Si la nula <bookmark mark='f'/> es una fila, <bookmark mark='t'/> es una columna nula de la transpuesta, que entonces es singular. <bookmark mark='s'/> Y la matriz también lo es: si tuviera inversa, su transpuesta también la tendría.""",
                                    """If it is <bookmark mark='f'/> a row that is zero, <bookmark mark='t'/> it is a zero column of the transpose, which is then singular. <bookmark mark='s'/> And so is the matrix: if it had an inverse, its transpose would have one too.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*FIL[0][0:3])), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(VGroup(*FIL[0][3:12])), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(TS), run_time=0.7)
        self.wait(1.5)

class L05_V02_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(EN, font_size=48), C_EN, 13)
        f2 = colorea(tx(ET, font_size=48), C_ET, 13)
        f3 = texto(tr("una fila o una columna nula", "a zero row or a zero column"), font_size=44, color=WHITE)
        rotulos = [tr("la inversa de un producto: las inversas, en el orden contrario", "the inverse of a product: the inverses, in reverse order"),
                   tr("la inversa de la transpuesta es la transpuesta de la inversa", "the inverse of the transpose is the transpose of the inverse"),
                   tr("la matriz es singular: no tiene inversa", "the matrix is singular: it has no inverse")]
        filas = VGroup(*[VGroup(f, texto(r, font_size=34)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. La inversa de un producto de matrices invertibles <bookmark mark='a'/> es el producto de las inversas, en el orden contrario.""",
                                    """Let us sum up. The inverse of a product of invertible matrices <bookmark mark='a'/> is the product of the inverses, in reverse order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de la transpuesta <bookmark mark='b'/> es la transpuesta de la inversa.""",
                                    """The inverse of the transpose <bookmark mark='b'/> is the transpose of the inverse.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz cuadrada con una fila o una columna nula <bookmark mark='c'/> es singular: no tiene inversa.""",
                                    """And a square matrix with a zero row or a zero column <bookmark mark='c'/> is singular: it has no inverse.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que las matrices elementales son invertibles.""",
                                    """In the next video we will see that elementary matrices are invertible.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
