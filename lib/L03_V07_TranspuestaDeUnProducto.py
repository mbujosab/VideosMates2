from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("La transpuesta de un producto", "The transpose of a product")

COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A            # tanda de las lecciones 3 a 5: A naranja, B morado
COLOR_FILA, COLOR_COL = COLOR_ESCALAR, COLOR_C    # franjas: las filas en amarillo, las columnas en verde (L03-V05)

A_COLS = [[1, 0], [2, 1]]            # escena 1: A de orden 2 por 2
B_COLS = [[1, 1], [0, 1], [2, 0]]    # B de orden 2 por 3; A B tiene las columnas (3, 1), (2, 1) y (2, 0)
S_COLS = [[1, 0], [2, 1], [0, 1]]    # escena 3: la matriz de orden 2 por 3 que se multiplica por su transpuesta
Q_A = [[1, 0], [2, 1]]               # escena 4: dos matrices cuadradas; la transpuesta de A B tiene las columnas (3, 2) y
Q_B = [[1, 1], [0, 1]]               # (1, 1), y A por la transpuesta de B, las columnas (1, 0) y (3, 1)
ESC = 0.72                           # escala de las matrices numéricas

# las fórmulas del vídeo (glifos contados con tmp/glifos_L03-V07/glifos.py)
EN = r"\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}"                    # 10 glifos
NE = r"\Transp{\MN{A}{B}}\ne\Mat{A}\MatT{B}"                   # 10 glifos (el signo distinto son dos: 5 y 6)
ESCF = r"\Transp{\lambda\Mat{A}}=\lambda\MatT{A}"              # 9 glifos
ORDEN = r"\Mat{A}\in\R[m\times p],\quad\Mat{B}\in\R[p\times n]"  # 13 glifos
P_TRANS = r"\VectTC{A}{j}=\VectF{A}{j}"                        # 10 glifos
P_LADO = r"\VM{a}{B}=\MTV{B}{a}"                               # 6 glifos
P_DEF = r"\elemRp*{\MN{A}{B}}{j}=\Mat{A}\VectCpE*{B}{j}"       # 13 glifos
P_FILAS = r"\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}"       # 13 glifos
C_EN = {1: COLOR_MA, 2: COLOR_MB, 6: COLOR_MB, 7: COLOR_MB, 8: COLOR_MA, 9: COLOR_MA}
C_NE = {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 8: COLOR_MB, 9: COLOR_MB}

CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador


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
    """El rótulo de un producto o de una transpuesta nace de las letras de sus factores: origenes = [(glifo de origen,
    índice en el rótulo)]; los glifos de `aparecen` (paréntesis, la T, el igual) surgen, y con ellos el objeto, si se da."""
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


def parejas(m, n):
    """Las parejas de componentes de la matriz cuadrada m, de orden n, simétricas respecto a la diagonal."""
    e = m.get_entries()
    return [VGroup(e[i*n + j], e[j*n + i]) for i in range(n) for j in range(i + 1, n)]


def cruza(escena, formula, viajes, apagados, run_time=1.4):
    """Escenifica «con los factores en orden inverso» en un enunciado: el segundo miembro se atenúa y las letras del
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
    def __init__(self, tex, colores, n, font_size=40):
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


def en_fila(lineas, letras, centro, buff=0.22):
    """Una cadena corta en horizontal, centrada en `centro`: las líneas una tras otra, alineadas por la base de una
    letra de cada una (letras = índice de ese glifo en cada línea)."""
    VGroup(*[l.tex for l in lineas]).arrange(RIGHT, buff=buff).move_to(centro)
    base = lineas[0].g[letras[0]].get_bottom()[1]
    for l, k in zip(lineas[1:], letras[1:]):
        l.tex.shift((base - l.g[k].get_bottom()[1])*UP)


class Panel:
    """Panel de herramientas (V06, L02-V06, L03-V02) con dos columnas de dos piezas: a la izquierda, las reglas de la
    transposición; a la derecha, las dos maneras de calcular el producto de matrices. Las piezas van en blanco, con las
    letras de su enunciado. Cada uso se cuenta con una insignia y la campanita."""
    def __init__(self, escena, y_sup=2.95, font_size=30):
        self.escena, self.usos, self.contadores, self.cajas, self.antes_pista = escena, {}, {}, {}, {}
        self.piezas = {"trans": colorea(tx(P_TRANS, font_size=font_size), {}, 10),
                       "lado": colorea(tx(P_LADO, font_size=font_size), {}, 6),
                       "def": colorea(tx(P_DEF, font_size=font_size), {}, 13),
                       "filas": colorea(tx(P_FILAS, font_size=font_size), {}, 13)}
        def columna(titulo, claves):
            return VGroup(Tex(titulo, font_size=28).set_color(GRAY_B), *[self.piezas[c] for c in claves]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        self.izq = columna(tr("Transposición", "Transposition"), ("trans", "lado")).to_edge(LEFT, buff=0.35)
        self.der = columna(tr("Producto de matrices", "Matrix product"), ("def", "filas")).to_edge(RIGHT, buff=1.0)
        for g in (self.izq, self.der):
            g.align_to([0, y_sup, 0], UP)

    def enciende(self, clave, run_time=0.5):
        """Al nombrarla al presentar el panel: la pieza crece un instante."""
        return Indicate(self.piezas[clave], color=None, scale_factor=1.12, run_time=run_time)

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

    def pista(self, *claves):
        """Las piezas que hacen falta pasan a amarillo y se recuadran."""
        for c in claves:
            self.cajas[c] = marco(self.piezas[c]); self.antes_pista[c] = self.piezas[c].copy()
        self.escena.play(*[self.piezas[c].animate.set_color(COLOR_ESCALAR) for c in claves],
                         *[Create(self.cajas[c]) for c in claves], run_time=0.8)

    def quita_pista(self):
        """Las piezas recuperan su color (copias hechas al dar la pista) y los recuadros se van."""
        self.escena.play(*[Transform(self.piezas[c], a) for c, a in self.antes_pista.items()],
                         *[FadeOut(b) for b in self.cajas.values()], run_time=0.5)
        self.cajas, self.antes_pista = {}, {}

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


def paso(escena, panel, clave, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.1, tenue=True, arco=0):
    """Un paso con panel (L02-V06; Marcos, 2026-12-14). La pieza del panel queda señalada (amarilla y algo mayor) todo
    el tiempo que la voz habla de ella: desde ya hasta que la voz acaba la frase. Entonces la pieza vuelve y sube su
    contador con la campanita."""
    antes = panel.sostiene([clave])
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, t_moviles=t_moviles, tenue=tenue, arco=arco)
    entera(escena, ld)
    escena.wait(max(0.1, escena.current_tracker.get_remaining_duration()))
    panel.suelta([clave], antes)
    panel.cuenta(clave)

class L03_V07_TranspuestaDeUnProducto(MiEscenaConVoz):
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
        At_COLS, Bt_COLS, ABt_COLS = transpuesta(A_COLS), transpuesta(B_COLS), transpuesta(AB_COLS)
        assert producto(Bt_COLS, At_COLS) == ABt_COLS
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, ORIGIN)
        VGroup(nA, nB, nAB).arrange(RIGHT, buff=0.9).move_to([0, 1.75, 0])
        lA, lB = nA[0][0][0], nB[0][0][0]   # las dos letras
        nABt = con_nombre(r"\Transp{\MN{A}{B}}=", matriz(ABt_COLS), {1: COLOR_MA, 2: COLOR_MB}, 6, [-4.2, -0.3, 0])
        nAt = con_nombre(r"\MatT{A}=", matriz(At_COLS), {0: COLOR_MA, 1: COLOR_MA}, 3, [1.3, -0.3, 0])
        nBt = con_nombre(r"\MatT{B}=", matriz(Bt_COLS), {0: COLOR_MB, 1: COLOR_MB}, 3, [4.9, -0.3, 0])
        nBtAt = con_nombre(r"\MatT{B}\MatT{A}=", matriz(ABt_COLS), {0: COLOR_MB, 1: COLOR_MB, 2: COLOR_MA, 3: COLOR_MA}, 5, [-4.2, -2.45, 0])
        nBtAt.align_to(nABt, RIGHT)   # las dos matrices iguales, una bajo la otra
        CX = colorea(tx(r"\MatT{A}\MatT{B}", font_size=42), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MB, 3: COLOR_MB}, 4).move_to([1.6, -2.45, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=40).set_color(RED).next_to(CX, RIGHT, buff=0.6)
        
        with self.voiceover(text=tr("""En este vídeo veremos que la transpuesta de un producto de matrices es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """In this video we will see that the transpose of a product of matrices is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='p'/> y su producto.""",
                                    """Take these two matrices <bookmark mark='p'/> and their product.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("p")
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1], run_time=0.7)
        self.wait(0.8)
        
        # la transpuesta del producto: una fila del producto es una columna de su transpuesta
        fr = [franja_fila(nAB[1], 0), franja_columna(nABt[1], 0, color=COLOR_FILA)]
        with self.voiceover(text=tr("""Al transponer el producto, <bookmark mark='t'/> sus filas pasan a ser columnas.""",
                                    """When we transpose the product, <bookmark mark='t'/> its rows become columns.""")) as tracker:
            self.wait_until_bookmark("t")
            nombra(self, [(nAB[0][0][0], 1), (nAB[0][0][1], 2)], nABt, [0, 3, 4, 5], objeto=nABt[1], run_time=0.7)
            self.play(FadeIn(fr[0]), run_time=0.3)
            self.play(TransformFromCopy(fr[0], fr[1]), run_time=0.7)
        self.wait(0.6)
        self.play(*[FadeOut(f) for f in fr], run_time=0.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Transpongamos ahora <bookmark mark='a'/> cada una de las dos matrices.""",
                                    """Now let us transpose <bookmark mark='a'/> each of the two matrices.""")) as tracker:
            self.wait_until_bookmark("a")
            nombra(self, [(lA, 0)], nAt, [1, 2], objeto=nAt[1], run_time=0.6)
            nombra(self, [(lB, 0)], nBt, [1, 2], objeto=nBt[1], run_time=0.6)
        self.wait(0.8)
        
        # en el mismo orden, el producto de las transpuestas no está definido: dos columnas frente a tres filas
        frC = VGroup(*[franja_columna(nAt[1], j) for j in range(2)])
        frF = VGroup(*[franja_fila(nBt[1], i) for i in range(3)])
        with self.voiceover(text=tr("""Si intentamos multiplicar <bookmark mark='m'/> las dos transpuestas en el mismo orden, <bookmark mark='x'/> la primera tiene dos columnas <bookmark mark='y'/> y la segunda tres filas, <bookmark mark='z'/> así que el producto no está definido.""",
                                    """If we try to multiply <bookmark mark='m'/> the two transposes in the same order, <bookmark mark='x'/> the first has two columns <bookmark mark='y'/> and the second has three rows, <bookmark mark='z'/> so the product is not defined.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[TransformFromCopy(nAt[0][0][k], CX[0][k]) for k in (0, 1)],
                      *[TransformFromCopy(nBt[0][0][k], CX[0][2 + k]) for k in (0, 1)], run_time=0.8)
            self.wait_until_bookmark("x")
            self.play(LaggedStart(*[FadeIn(f) for f in frC], lag_ratio=0.5), run_time=0.6)
            self.wait_until_bookmark("y")
            self.play(LaggedStart(*[FadeIn(f) for f in frF], lag_ratio=0.4), run_time=0.7)
            self.wait_until_bookmark("z")
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(frC), FadeOut(frF), *[x.animate.set_opacity(0.3) for x in (CX, aspa, no_def)], run_time=0.4)
        
        with self.voiceover(text=tr("""Con los factores en orden inverso, <bookmark mark='i'/> el producto sí está definido, <bookmark mark='r'/> y obtenemos la misma matriz que al transponer el producto.""",
                                    """With the factors in reverse order, <bookmark mark='i'/> the product is defined, <bookmark mark='r'/> and we get the same matrix as when we transpose the product.""")) as tracker:
            self.wait_until_bookmark("i")
            nombra(self, [(nBt[0][0][0], 0), (nBt[0][0][1], 1), (nAt[0][0][0], 2), (nAt[0][0][1], 3)], nBtAt, [4], run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nBtAt[1]), run_time=0.6)
            self.play(Create(marco(nBtAt[1])), Create(marco(nABt[1])), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La demostración", "The proof"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = colorea(tx(EN, font_size=44), C_EN, 10).move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles
        ORD = colorea(tx(ORDEN, font_size=28), {0: COLOR_MA, 7: COLOR_MB}, 13).move_to([0, 1.4, 0])
        T0 = Linea(r"\elemR{\big((\MN{A}{B})^\T\big)}{j}", {2: COLOR_MA, 3: COLOR_MB}, 9, 44)
        T1 = Linea(r"=\elemLp{\MN{A}{B}}{j}", {4: COLOR_MA, 5: COLOR_MB}, 7, 44)
        T2 = Linea(r"=\VectFpE{A}{j}\Mat{B}", {4: COLOR_MA, 6: COLOR_MB}, 7, 44)
        T3 = Linea(r"=\MatT{B}\VectFpE{A}{j}", {1: COLOR_MB, 2: COLOR_MB, 6: COLOR_MA}, 8, 44)
        T4 = Linea(r"=\MatT{B}\VectTCpE{A}{j}", {1: COLOR_MB, 2: COLOR_MB, 5: COLOR_MA, 6: COLOR_MA}, 11, 44)
        T5 = Linea(r"=\elemR{\big(\MatT{B}\MatT{A}\big)}{j}", {2: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA, 5: COLOR_MA}, 9, 44)
        coloca_cadena([T0, T1, T2, T3, T4, T5], y_sup=0.6, salto=0.7)
        # T0 -> T1 (las columnas de la transpuesta son las filas): el producto se queda; el índice y su barra cambian de lado
        f01, m01 = [(1, 3), (2, 4), (3, 5), (4, 6)], [(8, 1), (7, 2)]
        # T1 -> T2 (las filas del producto): el índice y las letras se quedan; los paréntesis pasan a rodear la fila de A
        f12, m12 = [(1, 2), (2, 3), (4, 4), (5, 6)], [(3, 1), (6, 5)]
        # T2 -> T3 (transponer cambia de lado el vector): la fila de A se queda; B cruza a la izquierda y aparece su T
        f23, m23, a23 = [(1, 3), (2, 4), (3, 5), (4, 6), (5, 7)], [(6, 1)], [2]
        # T3 -> T4 (la fila es una columna de la transpuesta): B traspuesta se queda; el índice vuelve a la derecha de A
        f34, m34, a34 = [(1, 1), (2, 2), (3, 3), (7, 10)], [(6, 5), (5, 8), (4, 9)], [4, 6, 7]
        # T4 -> T5 (definición del producto, de derecha a izquierda): las letras se quedan; el selector sale y los paréntesis rodean el producto
        f45, m45 = [(1, 2), (2, 3), (5, 4), (6, 5)], [(3, 1), (10, 6), (8, 7), (9, 8)]
        
        with self.voiceover(text=tr("""Vamos a demostrar que lo que ha ocurrido en el ejemplo <bookmark mark='e'/> ocurre siempre: <bookmark mark='r'/> al transponer un producto, se transpone cada factor y los factores cambian de sitio.""",
                                    """We are going to prove that what happened in the example <bookmark mark='e'/> always happens: <bookmark mark='r'/> when we transpose a product, each factor is transposed and the factors change places.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            cruza(self, E, [(1, 8, -PI/2), (2, 6, PI/2)], [6, 7, 8, 9])
        self.wait(0.8)
        
        # la estrategia: los dos lados son matrices, y se comparan columna a columna
        lados = [VGroup(*E[0][0:5]), VGroup(*E[0][6:10])]
        antes = destaca(self, lados, factor=1.12)
        with self.voiceover(text=tr("""A cada lado del igual hay una matriz. <bookmark mark='c'/> Para demostrar que las dos matrices son iguales, veremos que lo son columna a columna.""",
                                    """There is a matrix on each side of the equals sign. <bookmark mark='c'/> To prove that the two matrices are equal, we will show that they are equal column by column.""")) as tracker:
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con <bookmark mark='t'/> dos reglas de la transposición, <bookmark mark='d'/> y con dos maneras de calcular el producto de matrices: <bookmark mark='c'/> columna a columna, <bookmark mark='f'/> y fila a fila.""",
                                    """We can use <bookmark mark='t'/> two rules of transposition, <bookmark mark='d'/> and two ways of calculating the product of matrices: <bookmark mark='c'/> column by column, <bookmark mark='f'/> and row by row.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(panel.izq), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(panel.enciende("def"))
            self.wait_until_bookmark("f")
            self.play(panel.enciende("filas"))
        self.wait(0.8)
        
        # la pista ya está en el panel: una sola pausa
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}$.",
                                             r"Prove that $\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la transpuesta de un producto es el producto de las transpuestas en orden inverso.",
                                                 "Pause the video and try to prove that the transpose of a product is the product of the transposes in reverse order."),
                               al_invitar=lambda: panel.pista("trans", "lado", "def", "filas"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='k'/> Las columnas de la transpuesta son las filas de la matriz, <bookmark mark='l1'/> así que podemos quitar la transposición cambiando de lado el índice.""",
                                    """We select any column of the left-hand side. <bookmark mark='k'/> The columns of the transpose are the rows of the matrix, <bookmark mark='l1'/> so we can remove the transposition by moving the index to the other side.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], T0.g[1 + k]) for k in range(5)], run_time=0.9)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 6, 7, 8)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, T0)
            self.wait_until_bookmark("k")
            paso(self, panel, "trans", T0, T1, f01, m01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos obtenido una fila del producto. <bookmark mark='f'/> Ya demostramos que cada fila del producto <bookmark mark='l2'/> es la fila correspondiente de la primera matriz por la segunda matriz.""",
                                    """We have got a row of the product. <bookmark mark='f'/> We have already proved that each row of the product <bookmark mark='l2'/> is the corresponding row of the first matrix times the second matrix.""")) as tracker:
            fila = [VGroup(*T1.g[1:])]; antes = destaca(self, fila, factor=1.15, borde=LEFT)
            self.wait_until_bookmark("f")
            suelta(self, fila, antes)
            paso(self, panel, "filas", T1, T2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa fila es un vector. <bookmark mark='v'/> Tenemos así un vector por una matriz, <bookmark mark='l3'/> y transponer la matriz cambia de lado el vector.""",
                                    """That row is a vector. <bookmark mark='v'/> So we have a vector times a matrix, <bookmark mark='l3'/> and transposing the matrix moves the vector to the other side.""")) as tracker:
            fila = [VGroup(*T2.g[1:6])]; resto = [T2.g[6]]
            antes = destaca(self, fila, atenua=resto, factor=1.15)
            self.wait_until_bookmark("v")
            suelta(self, [*fila, *resto], antes)
            paso(self, panel, "lado", T2, T3, f23, m23, a23, marca="l3", arco=PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa fila de la primera matriz <bookmark mark='l4'/> es una columna de su transpuesta, y el índice vuelve a la derecha.""",
                                    """That row of the first matrix <bookmark mark='l4'/> is a column of its transpose, and the index goes back to the right.""")) as tracker:
            paso(self, panel, "trans", T3, T4, f34, m34, a34, marca="l4")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto de matrices, <bookmark mark='l5'/> una matriz por una columna de otra es esa misma columna de su producto.""",
                                    """And by the definition of the matrix product, <bookmark mark='l5'/> a matrix times a column of another matrix is that same column of their product.""")) as tracker:
            paso(self, panel, "def", T4, T5, f45, m45, marca="l5")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [T0.tex, VGroup(*T5.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, las dos matrices son iguales columna a columna: <bookmark mark='e'/> la transpuesta de un producto es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """So the two matrices are equal column by column: <bookmark mark='e'/> the transpose of a product is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una matriz por su transpuesta", "A matrix times its transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        St_COLS = transpuesta(S_COLS)
        AtA_COLS, AAt_COLS = producto(St_COLS, S_COLS), producto(S_COLS, St_COLS)
        assert transpuesta(AtA_COLS) == AtA_COLS and transpuesta(AAt_COLS) == AAt_COLS
        nS = con_nombre(r"\Mat{A}=", matriz(S_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nSt = con_nombre(r"\MatT{A}=", matriz(St_COLS), {0: COLOR_MA, 1: COLOR_MA}, 3, ORIGIN)
        VGroup(nS, nSt).arrange(RIGHT, buff=1.2).move_to([0, 1.85, 0])
        lS = nS[0][0][0]
        nAtA = con_nombre(r"\MatT{A}\Mat{A}=", matriz(AtA_COLS), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 4, [-3.5, -0.5, 0])
        nAAt = con_nombre(r"\Mat{A}\MatT{A}=", matriz(AAt_COLS), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 4, [3.5, -0.5, 0])
        NAR = COLOR_MA
        M0 = Linea(r"(\MatT{A}\Mat{A})^\T", {1: NAR, 2: NAR, 3: NAR}, 6, 40)
        M1 = Linea(r"=\MatT{A}(\MatT{A})^\T", {1: NAR, 2: NAR, 4: NAR, 5: NAR}, 8, 40)
        M2 = Linea(r"=\MatT{A}\Mat{A}", {1: NAR, 2: NAR, 3: NAR}, 4, 40)
        N0 = Linea(r"(\Mat{A}\MatT{A})^\T", {1: NAR, 2: NAR, 3: NAR}, 6, 40)
        N1 = Linea(r"=(\MatT{A})^\T\MatT{A}", {2: NAR, 3: NAR, 6: NAR, 7: NAR}, 8, 40)
        N2 = Linea(r"=\Mat{A}\MatT{A}", {1: NAR, 2: NAR, 3: NAR}, 4, 40)
        en_fila([M0, M1, M2], [1, 1, 1], [-3.5, -2.6, 0])
        en_fila([N0, N1, N2], [1, 2, 1], [3.5, -2.6, 0])
        # M0 -> M1 (transpuesta de un producto): los dos factores se cruzan; la T de fuera va a cada uno
        m01 = [(3, 1), (5, 2), (1, 4), (2, 5), (0, 3), (4, 6), (5, 7)]
        # M1 -> M2 (la transpuesta de la transpuesta): el primer factor se queda; del segundo queda la letra
        f12, m12 = [(1, 1), (2, 2)], [(4, 3)]
        # N0 -> N1 y N1 -> N2: lo mismo, con los factores en el otro orden
        n01 = [(2, 2), (3, 3), (0, 1), (4, 4), (5, 5), (1, 6), (5, 7)]
        g12, n12 = [(6, 2), (7, 3)], [(2, 1)]
        
        with self.voiceover(text=tr("""Veamos una consecuencia. Tomemos esta matriz <bookmark mark='t'/> y su transpuesta.""",
                                    """Let us see a consequence. Take this matrix <bookmark mark='t'/> and its transpose.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(nS), run_time=0.6)
            self.wait_until_bookmark("t")
            nombra(self, [(lS, 0)], nSt, [1, 2], objeto=nSt[1], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de la transpuesta por la matriz <bookmark mark='p'/> es una matriz simétrica: <bookmark mark='s'/> es igual a su transpuesta.""",
                                    """The product of the transpose by the matrix <bookmark mark='p'/> is a symmetric matrix: <bookmark mark='s'/> it is equal to its transpose.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra(self, [(nSt[0][0][0], 0), (nSt[0][0][1], 1), (lS, 2)], nAtA, [3], objeto=nAtA[1], run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(LaggedStart(*[Indicate(p, color=COLOR_ESCALAR, scale_factor=1.4) for p in parejas(nAtA[1], 3)], lag_ratio=0.6), run_time=1.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el producto de la matriz por su transpuesta <bookmark mark='q'/> es otra matriz, <bookmark mark='s'/> también simétrica.""",
                                    """And the product of the matrix by its transpose <bookmark mark='q'/> is another matrix, <bookmark mark='s'/> also symmetric.""")) as tracker:
            self.wait_until_bookmark("q")
            nombra(self, [(lS, 0), (nSt[0][0][0], 1), (nSt[0][0][1], 2)], nAAt, [3], objeto=nAAt[1], run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(*[Indicate(p, color=COLOR_ESCALAR, scale_factor=1.4) for p in parejas(nAAt[1], 2)], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Estos ejemplos solo lo ilustran. Para demostrarlo, <bookmark mark='c'/> transponemos el primer producto.""",
                                    """These examples only illustrate it. To prove it, <bookmark mark='c'/> we transpose the first product.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(nAtA[0][0][k], M0.g[1 + k]) for k in range(3)], run_time=0.8)
            self.play(*[FadeIn(M0.g[k]) for k in (0, 4, 5)], run_time=0.5)
            entera(self, M0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La transpuesta de un producto es el producto de las transpuestas <bookmark mark='l1'/> en orden inverso.""",
                                    """The transpose of a product is the product of the transposes <bookmark mark='l1'/> in reverse order.""")) as tracker:
            nace_l(self, M0, M1, [], m01, [], marca="l1", t_moviles=1.3, arco=PI/2)
            entera(self, M1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la transpuesta de la transpuesta <bookmark mark='l2'/> es la matriz original.""",
                                    """And the transpose of the transpose <bookmark mark='l2'/> is the original matrix.""")) as tracker:
            doble = [VGroup(*M1.g[3:8])]; antes = destaca(self, doble, factor=1.2, borde=LEFT)
            self.wait_until_bookmark("l2")
            suelta(self, doble, antes)
            nace_l(self, M1, M2, f12, m12, [], t_fijos=0.5, t_moviles=0.8)
            entera(self, M2)
        self.wait(0.8)
        
        # los dos extremos de la cadena: el producto es igual a su transpuesta
        ext = [M0.tex, VGroup(*M2.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Hemos llegado al producto de partida: <bookmark mark='e'/> es igual a su transpuesta, así que es una matriz simétrica.""",
                                    """We have arrived at the product we started from: <bookmark mark='e'/> it is equal to its transpose, so it is a symmetric matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(VGroup(M0.tex, M1.tex, M2.tex))), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con el otro producto, <bookmark mark='o'/> los pasos son los mismos.""",
                                    """With the other product, <bookmark mark='o'/> the steps are the same.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(*[TransformFromCopy(nAAt[0][0][k], N0.g[1 + k]) for k in range(3)], *[FadeIn(N0.g[k]) for k in (0, 4, 5)], run_time=0.7)
            entera(self, N0)
            nace_l(self, N0, N1, [], n01, [], t_moviles=1.0, arco=PI/2)
            entera(self, N1)
            nace_l(self, N1, N2, g12, n12, [], t_fijos=0.5, t_moviles=0.7)
            entera(self, N2)
            self.play(Create(marco(VGroup(N0.tex, N1.tex, N2.tex))), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Los paréntesis son necesarios", "The parentheses are needed"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F = colorea(tx(NE, font_size=54), C_NE, 10).move_to([0, 2.2, 0])
        g = F[0]
        QAB_t = transpuesta(producto(Q_A, Q_B)); QA_Bt = producto(Q_A, transpuesta(Q_B))
        assert QAB_t != QA_Bt
        nA = con_nombre(r"\Mat{A}=", matriz(Q_A), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(Q_B), {0: COLOR_MB}, 2, ORIGIN)
        VGroup(nA, nB).arrange(RIGHT, buff=1.2).move_to([0, 0.55, 0])
        lA, lB = nA[0][0][0], nB[0][0][0]
        nI = con_nombre(r"\Transp{\MN{A}{B}}=", matriz(QAB_t), {1: COLOR_MA, 2: COLOR_MB}, 6, [-3.2, -1.25, 0])
        nD = con_nombre(r"\Mat{A}\MatT{B}=", matriz(QA_Bt), {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_MB}, 4, [3.2, -1.25, 0])
        EL = colorea(tx(ESCF, font_size=44), {1: COLOR_ESCALAR, 2: COLOR_MA, 6: COLOR_ESCALAR, 7: COLOR_MA, 8: COLOR_MA}, 9).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""En la transpuesta de un producto, <bookmark mark='p'/> los paréntesis son necesarios.""",
                                    """In the transpose of a product, <bookmark mark='p'/> the parentheses are needed.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(*g[0:5])), run_time=1)
            self.wait_until_bookmark("p")
            par = [g[0], g[3]]; antes = destaca(self, par, factor=1.35)
        self.wait(0.4)
        suelta(self, par, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El símbolo de transposición afecta solo a la letra sobre la que está escrito, como el exponente de un número. <bookmark mark='s'/> Sin los paréntesis, <bookmark mark='b'/> solo se transpone la segunda matriz.""",
                                    """The transposition symbol affects only the letter on which it is written, like the exponent of a number. <bookmark mark='s'/> Without the parentheses, <bookmark mark='b'/> only the second matrix is transposed.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(g[1], g[7]), TransformFromCopy(g[2], g[8]), TransformFromCopy(g[4], g[9]), run_time=0.9)
            self.wait_until_bookmark("b")
            bt = [VGroup(g[8], g[9])]; antes = destaca(self, bt, atenua=[g[7]], factor=1.3, borde=LEFT)
        self.wait(0.5)
        suelta(self, [*bt, g[7]], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices cuadradas. <bookmark mark='x'/> La transpuesta de su producto es esta matriz, <bookmark mark='y'/> y el producto de la primera por la transpuesta de la segunda es esta otra. <bookmark mark='n'/> Son distintas.""",
                                    """Take these two square matrices. <bookmark mark='x'/> The transpose of their product is this matrix, <bookmark mark='y'/> and the product of the first by the transpose of the second is this other one. <bookmark mark='n'/> They are different.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("x")
            nombra(self, [(lA, 1), (lB, 2)], nI, [0, 3, 4, 5], objeto=nI[1], run_time=0.8)
            self.wait_until_bookmark("y")
            nombra(self, [(lA, 0), (lB, 1)], nD, [2, 3], objeto=nD[1], run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(g[5], g[6]), scale=1.6), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, la transposición no es asociativa respecto al producto de matrices: <bookmark mark='c'/> para transponer un producto hay que escribir los paréntesis.""",
                                    """So transposition is not associative with respect to the product of matrices: <bookmark mark='c'/> to transpose a product we must write the parentheses.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(marco(VGroup(*g[0:5]))), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, sí es asociativa respecto al producto de una matriz por un escalar: <bookmark mark='l'/> ahí da igual transponer antes o después de multiplicar.""",
                                    """It is, however, associative with respect to the product of a matrix by a scalar: <bookmark mark='l'/> there it does not matter whether we transpose before or after multiplying.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(EL), run_time=0.8)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(EN, font_size=48), C_EN, 10)
        f2 = VGroup(colorea(tx(r"\MatT{A}\Mat{A}", font_size=48), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 3),
                    colorea(tx(r"\Mat{A}\MatT{A}", font_size=48), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 3)).arrange(RIGHT, buff=1.2)
        f3 = colorea(tx(NE, font_size=48), C_NE, 10)
        rotulos = [tr("los factores, en orden inverso", "the factors, in reverse order"),
                   tr("son matrices simétricas", "are symmetric matrices"),
                   tr("para transponer un producto, los paréntesis son necesarios", "to transpose a product, the parentheses are needed")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36).set_color(GRAY_A)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. La transpuesta de un producto de matrices <bookmark mark='a'/> es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """Let us sum up. The transpose of a product of matrices <bookmark mark='a'/> is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, <bookmark mark='b'/> al multiplicar una matriz por su transpuesta, o la transpuesta por la matriz, obtenemos una matriz simétrica.""",
                                    """That is why, <bookmark mark='b'/> when we multiply a matrix by its transpose, or the transpose by the matrix, we get a symmetric matrix.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y para transponer un producto <bookmark mark='c'/> hay que escribir los paréntesis: sin ellos, solo se transpone el segundo factor.""",
                                    """And to transpose a product <bookmark mark='c'/> we must write the parentheses: without them, only the second factor is transposed.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la tercera lección. En el próximo vídeo empezaremos la cuarta lección, con las transformaciones elementales y las matrices elementales.""",
                                    """This video ends the third lecture. In the next video we will start the fourth lecture, with elementary operations and elementary matrices.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V07_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V07_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        AB_COLS = producto(A_COLS, B_COLS)
        At_COLS, Bt_COLS, ABt_COLS = transpuesta(A_COLS), transpuesta(B_COLS), transpuesta(AB_COLS)
        assert producto(Bt_COLS, At_COLS) == ABt_COLS
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, ORIGIN)
        VGroup(nA, nB, nAB).arrange(RIGHT, buff=0.9).move_to([0, 1.75, 0])
        lA, lB = nA[0][0][0], nB[0][0][0]   # las dos letras
        nABt = con_nombre(r"\Transp{\MN{A}{B}}=", matriz(ABt_COLS), {1: COLOR_MA, 2: COLOR_MB}, 6, [-4.2, -0.3, 0])
        nAt = con_nombre(r"\MatT{A}=", matriz(At_COLS), {0: COLOR_MA, 1: COLOR_MA}, 3, [1.3, -0.3, 0])
        nBt = con_nombre(r"\MatT{B}=", matriz(Bt_COLS), {0: COLOR_MB, 1: COLOR_MB}, 3, [4.9, -0.3, 0])
        nBtAt = con_nombre(r"\MatT{B}\MatT{A}=", matriz(ABt_COLS), {0: COLOR_MB, 1: COLOR_MB, 2: COLOR_MA, 3: COLOR_MA}, 5, [-4.2, -2.45, 0])
        nBtAt.align_to(nABt, RIGHT)   # las dos matrices iguales, una bajo la otra
        CX = colorea(tx(r"\MatT{A}\MatT{B}", font_size=42), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MB, 3: COLOR_MB}, 4).move_to([1.6, -2.45, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=40).set_color(RED).next_to(CX, RIGHT, buff=0.6)
        
        with self.voiceover(text=tr("""En este vídeo veremos que la transpuesta de un producto de matrices es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """In this video we will see that the transpose of a product of matrices is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='p'/> y su producto.""",
                                    """Take these two matrices <bookmark mark='p'/> and their product.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("p")
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1], run_time=0.7)
        self.wait(0.8)
        
        # la transpuesta del producto: una fila del producto es una columna de su transpuesta
        fr = [franja_fila(nAB[1], 0), franja_columna(nABt[1], 0, color=COLOR_FILA)]
        with self.voiceover(text=tr("""Al transponer el producto, <bookmark mark='t'/> sus filas pasan a ser columnas.""",
                                    """When we transpose the product, <bookmark mark='t'/> its rows become columns.""")) as tracker:
            self.wait_until_bookmark("t")
            nombra(self, [(nAB[0][0][0], 1), (nAB[0][0][1], 2)], nABt, [0, 3, 4, 5], objeto=nABt[1], run_time=0.7)
            self.play(FadeIn(fr[0]), run_time=0.3)
            self.play(TransformFromCopy(fr[0], fr[1]), run_time=0.7)
        self.wait(0.6)
        self.play(*[FadeOut(f) for f in fr], run_time=0.3)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Transpongamos ahora <bookmark mark='a'/> cada una de las dos matrices.""",
                                    """Now let us transpose <bookmark mark='a'/> each of the two matrices.""")) as tracker:
            self.wait_until_bookmark("a")
            nombra(self, [(lA, 0)], nAt, [1, 2], objeto=nAt[1], run_time=0.6)
            nombra(self, [(lB, 0)], nBt, [1, 2], objeto=nBt[1], run_time=0.6)
        self.wait(0.8)
        
        # en el mismo orden, el producto de las transpuestas no está definido: dos columnas frente a tres filas
        frC = VGroup(*[franja_columna(nAt[1], j) for j in range(2)])
        frF = VGroup(*[franja_fila(nBt[1], i) for i in range(3)])
        with self.voiceover(text=tr("""Si intentamos multiplicar <bookmark mark='m'/> las dos transpuestas en el mismo orden, <bookmark mark='x'/> la primera tiene dos columnas <bookmark mark='y'/> y la segunda tres filas, <bookmark mark='z'/> así que el producto no está definido.""",
                                    """If we try to multiply <bookmark mark='m'/> the two transposes in the same order, <bookmark mark='x'/> the first has two columns <bookmark mark='y'/> and the second has three rows, <bookmark mark='z'/> so the product is not defined.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(*[TransformFromCopy(nAt[0][0][k], CX[0][k]) for k in (0, 1)],
                      *[TransformFromCopy(nBt[0][0][k], CX[0][2 + k]) for k in (0, 1)], run_time=0.8)
            self.wait_until_bookmark("x")
            self.play(LaggedStart(*[FadeIn(f) for f in frC], lag_ratio=0.5), run_time=0.6)
            self.wait_until_bookmark("y")
            self.play(LaggedStart(*[FadeIn(f) for f in frF], lag_ratio=0.4), run_time=0.7)
            self.wait_until_bookmark("z")
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(frC), FadeOut(frF), *[x.animate.set_opacity(0.3) for x in (CX, aspa, no_def)], run_time=0.4)
        
        with self.voiceover(text=tr("""Con los factores en orden inverso, <bookmark mark='i'/> el producto sí está definido, <bookmark mark='r'/> y obtenemos la misma matriz que al transponer el producto.""",
                                    """With the factors in reverse order, <bookmark mark='i'/> the product is defined, <bookmark mark='r'/> and we get the same matrix as when we transpose the product.""")) as tracker:
            self.wait_until_bookmark("i")
            nombra(self, [(nBt[0][0][0], 0), (nBt[0][0][1], 1), (nAt[0][0][0], 2), (nAt[0][0][1], 3)], nBtAt, [4], run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nBtAt[1]), run_time=0.6)
            self.play(Create(marco(nBtAt[1])), Create(marco(nABt[1])), run_time=0.6)
        self.wait(1.5)

class L03_V07_E02_Demostracion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La demostración", "The proof"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = colorea(tx(EN, font_size=44), C_EN, 10).move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles
        ORD = colorea(tx(ORDEN, font_size=28), {0: COLOR_MA, 7: COLOR_MB}, 13).move_to([0, 1.4, 0])
        T0 = Linea(r"\elemR{\big((\MN{A}{B})^\T\big)}{j}", {2: COLOR_MA, 3: COLOR_MB}, 9, 44)
        T1 = Linea(r"=\elemLp{\MN{A}{B}}{j}", {4: COLOR_MA, 5: COLOR_MB}, 7, 44)
        T2 = Linea(r"=\VectFpE{A}{j}\Mat{B}", {4: COLOR_MA, 6: COLOR_MB}, 7, 44)
        T3 = Linea(r"=\MatT{B}\VectFpE{A}{j}", {1: COLOR_MB, 2: COLOR_MB, 6: COLOR_MA}, 8, 44)
        T4 = Linea(r"=\MatT{B}\VectTCpE{A}{j}", {1: COLOR_MB, 2: COLOR_MB, 5: COLOR_MA, 6: COLOR_MA}, 11, 44)
        T5 = Linea(r"=\elemR{\big(\MatT{B}\MatT{A}\big)}{j}", {2: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA, 5: COLOR_MA}, 9, 44)
        coloca_cadena([T0, T1, T2, T3, T4, T5], y_sup=0.6, salto=0.7)
        # T0 -> T1 (las columnas de la transpuesta son las filas): el producto se queda; el índice y su barra cambian de lado
        f01, m01 = [(1, 3), (2, 4), (3, 5), (4, 6)], [(8, 1), (7, 2)]
        # T1 -> T2 (las filas del producto): el índice y las letras se quedan; los paréntesis pasan a rodear la fila de A
        f12, m12 = [(1, 2), (2, 3), (4, 4), (5, 6)], [(3, 1), (6, 5)]
        # T2 -> T3 (transponer cambia de lado el vector): la fila de A se queda; B cruza a la izquierda y aparece su T
        f23, m23, a23 = [(1, 3), (2, 4), (3, 5), (4, 6), (5, 7)], [(6, 1)], [2]
        # T3 -> T4 (la fila es una columna de la transpuesta): B traspuesta se queda; el índice vuelve a la derecha de A
        f34, m34, a34 = [(1, 1), (2, 2), (3, 3), (7, 10)], [(6, 5), (5, 8), (4, 9)], [4, 6, 7]
        # T4 -> T5 (definición del producto, de derecha a izquierda): las letras se quedan; el selector sale y los paréntesis rodean el producto
        f45, m45 = [(1, 2), (2, 3), (5, 4), (6, 5)], [(3, 1), (10, 6), (8, 7), (9, 8)]
        
        with self.voiceover(text=tr("""Vamos a demostrar que lo que ha ocurrido en el ejemplo <bookmark mark='e'/> ocurre siempre: <bookmark mark='r'/> al transponer un producto, se transpone cada factor y los factores cambian de sitio.""",
                                    """We are going to prove that what happened in the example <bookmark mark='e'/> always happens: <bookmark mark='r'/> when we transpose a product, each factor is transposed and the factors change places.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            cruza(self, E, [(1, 8, -PI/2), (2, 6, PI/2)], [6, 7, 8, 9])
        self.wait(0.8)
        
        # la estrategia: los dos lados son matrices, y se comparan columna a columna
        lados = [VGroup(*E[0][0:5]), VGroup(*E[0][6:10])]
        antes = destaca(self, lados, factor=1.12)
        with self.voiceover(text=tr("""A cada lado del igual hay una matriz. <bookmark mark='c'/> Para demostrar que las dos matrices son iguales, veremos que lo son columna a columna.""",
                                    """There is a matrix on each side of the equals sign. <bookmark mark='c'/> To prove that the two matrices are equal, we will show that they are equal column by column.""")) as tracker:
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con <bookmark mark='t'/> dos reglas de la transposición, <bookmark mark='d'/> y con dos maneras de calcular el producto de matrices: <bookmark mark='c'/> columna a columna, <bookmark mark='f'/> y fila a fila.""",
                                    """We can use <bookmark mark='t'/> two rules of transposition, <bookmark mark='d'/> and two ways of calculating the product of matrices: <bookmark mark='c'/> column by column, <bookmark mark='f'/> and row by row.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(panel.izq), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(panel.enciende("def"))
            self.wait_until_bookmark("f")
            self.play(panel.enciende("filas"))
        self.wait(0.8)
        
        # la pista ya está en el panel: una sola pausa
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}$.",
                                             r"Prove that $\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la transpuesta de un producto es el producto de las transpuestas en orden inverso.",
                                                 "Pause the video and try to prove that the transpose of a product is the product of the transposes in reverse order."),
                               al_invitar=lambda: panel.pista("trans", "lado", "def", "filas"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='k'/> Las columnas de la transpuesta son las filas de la matriz, <bookmark mark='l1'/> así que podemos quitar la transposición cambiando de lado el índice.""",
                                    """We select any column of the left-hand side. <bookmark mark='k'/> The columns of the transpose are the rows of the matrix, <bookmark mark='l1'/> so we can remove the transposition by moving the index to the other side.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], T0.g[1 + k]) for k in range(5)], run_time=0.9)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 6, 7, 8)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, T0)
            self.wait_until_bookmark("k")
            paso(self, panel, "trans", T0, T1, f01, m01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos obtenido una fila del producto. <bookmark mark='f'/> Ya demostramos que cada fila del producto <bookmark mark='l2'/> es la fila correspondiente de la primera matriz por la segunda matriz.""",
                                    """We have got a row of the product. <bookmark mark='f'/> We have already proved that each row of the product <bookmark mark='l2'/> is the corresponding row of the first matrix times the second matrix.""")) as tracker:
            fila = [VGroup(*T1.g[1:])]; antes = destaca(self, fila, factor=1.15, borde=LEFT)
            self.wait_until_bookmark("f")
            suelta(self, fila, antes)
            paso(self, panel, "filas", T1, T2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa fila es un vector. <bookmark mark='v'/> Tenemos así un vector por una matriz, <bookmark mark='l3'/> y transponer la matriz cambia de lado el vector.""",
                                    """That row is a vector. <bookmark mark='v'/> So we have a vector times a matrix, <bookmark mark='l3'/> and transposing the matrix moves the vector to the other side.""")) as tracker:
            fila = [VGroup(*T2.g[1:6])]; resto = [T2.g[6]]
            antes = destaca(self, fila, atenua=resto, factor=1.15)
            self.wait_until_bookmark("v")
            suelta(self, [*fila, *resto], antes)
            paso(self, panel, "lado", T2, T3, f23, m23, a23, marca="l3", arco=PI/2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa fila de la primera matriz <bookmark mark='l4'/> es una columna de su transpuesta, y el índice vuelve a la derecha.""",
                                    """That row of the first matrix <bookmark mark='l4'/> is a column of its transpose, and the index goes back to the right.""")) as tracker:
            paso(self, panel, "trans", T3, T4, f34, m34, a34, marca="l4")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto de matrices, <bookmark mark='l5'/> una matriz por una columna de otra es esa misma columna de su producto.""",
                                    """And by the definition of the matrix product, <bookmark mark='l5'/> a matrix times a column of another matrix is that same column of their product.""")) as tracker:
            paso(self, panel, "def", T4, T5, f45, m45, marca="l5")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [T0.tex, VGroup(*T5.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, las dos matrices son iguales columna a columna: <bookmark mark='e'/> la transpuesta de un producto es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """So the two matrices are equal column by column: <bookmark mark='e'/> the transpose of a product is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

class L03_V07_E03_Simetricas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una matriz por su transpuesta", "A matrix times its transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        St_COLS = transpuesta(S_COLS)
        AtA_COLS, AAt_COLS = producto(St_COLS, S_COLS), producto(S_COLS, St_COLS)
        assert transpuesta(AtA_COLS) == AtA_COLS and transpuesta(AAt_COLS) == AAt_COLS
        nS = con_nombre(r"\Mat{A}=", matriz(S_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nSt = con_nombre(r"\MatT{A}=", matriz(St_COLS), {0: COLOR_MA, 1: COLOR_MA}, 3, ORIGIN)
        VGroup(nS, nSt).arrange(RIGHT, buff=1.2).move_to([0, 1.85, 0])
        lS = nS[0][0][0]
        nAtA = con_nombre(r"\MatT{A}\Mat{A}=", matriz(AtA_COLS), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 4, [-3.5, -0.5, 0])
        nAAt = con_nombre(r"\Mat{A}\MatT{A}=", matriz(AAt_COLS), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 4, [3.5, -0.5, 0])
        NAR = COLOR_MA
        M0 = Linea(r"(\MatT{A}\Mat{A})^\T", {1: NAR, 2: NAR, 3: NAR}, 6, 40)
        M1 = Linea(r"=\MatT{A}(\MatT{A})^\T", {1: NAR, 2: NAR, 4: NAR, 5: NAR}, 8, 40)
        M2 = Linea(r"=\MatT{A}\Mat{A}", {1: NAR, 2: NAR, 3: NAR}, 4, 40)
        N0 = Linea(r"(\Mat{A}\MatT{A})^\T", {1: NAR, 2: NAR, 3: NAR}, 6, 40)
        N1 = Linea(r"=(\MatT{A})^\T\MatT{A}", {2: NAR, 3: NAR, 6: NAR, 7: NAR}, 8, 40)
        N2 = Linea(r"=\Mat{A}\MatT{A}", {1: NAR, 2: NAR, 3: NAR}, 4, 40)
        en_fila([M0, M1, M2], [1, 1, 1], [-3.5, -2.6, 0])
        en_fila([N0, N1, N2], [1, 2, 1], [3.5, -2.6, 0])
        # M0 -> M1 (transpuesta de un producto): los dos factores se cruzan; la T de fuera va a cada uno
        m01 = [(3, 1), (5, 2), (1, 4), (2, 5), (0, 3), (4, 6), (5, 7)]
        # M1 -> M2 (la transpuesta de la transpuesta): el primer factor se queda; del segundo queda la letra
        f12, m12 = [(1, 1), (2, 2)], [(4, 3)]
        # N0 -> N1 y N1 -> N2: lo mismo, con los factores en el otro orden
        n01 = [(2, 2), (3, 3), (0, 1), (4, 4), (5, 5), (1, 6), (5, 7)]
        g12, n12 = [(6, 2), (7, 3)], [(2, 1)]
        
        with self.voiceover(text=tr("""Veamos una consecuencia. Tomemos esta matriz <bookmark mark='t'/> y su transpuesta.""",
                                    """Let us see a consequence. Take this matrix <bookmark mark='t'/> and its transpose.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(nS), run_time=0.6)
            self.wait_until_bookmark("t")
            nombra(self, [(lS, 0)], nSt, [1, 2], objeto=nSt[1], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de la transpuesta por la matriz <bookmark mark='p'/> es una matriz simétrica: <bookmark mark='s'/> es igual a su transpuesta.""",
                                    """The product of the transpose by the matrix <bookmark mark='p'/> is a symmetric matrix: <bookmark mark='s'/> it is equal to its transpose.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra(self, [(nSt[0][0][0], 0), (nSt[0][0][1], 1), (lS, 2)], nAtA, [3], objeto=nAtA[1], run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(LaggedStart(*[Indicate(p, color=COLOR_ESCALAR, scale_factor=1.4) for p in parejas(nAtA[1], 3)], lag_ratio=0.6), run_time=1.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el producto de la matriz por su transpuesta <bookmark mark='q'/> es otra matriz, <bookmark mark='s'/> también simétrica.""",
                                    """And the product of the matrix by its transpose <bookmark mark='q'/> is another matrix, <bookmark mark='s'/> also symmetric.""")) as tracker:
            self.wait_until_bookmark("q")
            nombra(self, [(lS, 0), (nSt[0][0][0], 1), (nSt[0][0][1], 2)], nAAt, [3], objeto=nAAt[1], run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(*[Indicate(p, color=COLOR_ESCALAR, scale_factor=1.4) for p in parejas(nAAt[1], 2)], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Estos ejemplos solo lo ilustran. Para demostrarlo, <bookmark mark='c'/> transponemos el primer producto.""",
                                    """These examples only illustrate it. To prove it, <bookmark mark='c'/> we transpose the first product.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(nAtA[0][0][k], M0.g[1 + k]) for k in range(3)], run_time=0.8)
            self.play(*[FadeIn(M0.g[k]) for k in (0, 4, 5)], run_time=0.5)
            entera(self, M0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La transpuesta de un producto es el producto de las transpuestas <bookmark mark='l1'/> en orden inverso.""",
                                    """The transpose of a product is the product of the transposes <bookmark mark='l1'/> in reverse order.""")) as tracker:
            nace_l(self, M0, M1, [], m01, [], marca="l1", t_moviles=1.3, arco=PI/2)
            entera(self, M1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la transpuesta de la transpuesta <bookmark mark='l2'/> es la matriz original.""",
                                    """And the transpose of the transpose <bookmark mark='l2'/> is the original matrix.""")) as tracker:
            doble = [VGroup(*M1.g[3:8])]; antes = destaca(self, doble, factor=1.2, borde=LEFT)
            self.wait_until_bookmark("l2")
            suelta(self, doble, antes)
            nace_l(self, M1, M2, f12, m12, [], t_fijos=0.5, t_moviles=0.8)
            entera(self, M2)
        self.wait(0.8)
        
        # los dos extremos de la cadena: el producto es igual a su transpuesta
        ext = [M0.tex, VGroup(*M2.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Hemos llegado al producto de partida: <bookmark mark='e'/> es igual a su transpuesta, así que es una matriz simétrica.""",
                                    """We have arrived at the product we started from: <bookmark mark='e'/> it is equal to its transpose, so it is a symmetric matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(VGroup(M0.tex, M1.tex, M2.tex))), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con el otro producto, <bookmark mark='o'/> los pasos son los mismos.""",
                                    """With the other product, <bookmark mark='o'/> the steps are the same.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(*[TransformFromCopy(nAAt[0][0][k], N0.g[1 + k]) for k in range(3)], *[FadeIn(N0.g[k]) for k in (0, 4, 5)], run_time=0.7)
            entera(self, N0)
            nace_l(self, N0, N1, [], n01, [], t_moviles=1.0, arco=PI/2)
            entera(self, N1)
            nace_l(self, N1, N2, g12, n12, [], t_fijos=0.5, t_moviles=0.7)
            entera(self, N2)
            self.play(Create(marco(VGroup(N0.tex, N1.tex, N2.tex))), run_time=0.6)
        self.wait(1.5)

class L03_V07_E04_ConParentesis(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Los paréntesis son necesarios", "The parentheses are needed"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F = colorea(tx(NE, font_size=54), C_NE, 10).move_to([0, 2.2, 0])
        g = F[0]
        QAB_t = transpuesta(producto(Q_A, Q_B)); QA_Bt = producto(Q_A, transpuesta(Q_B))
        assert QAB_t != QA_Bt
        nA = con_nombre(r"\Mat{A}=", matriz(Q_A), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(Q_B), {0: COLOR_MB}, 2, ORIGIN)
        VGroup(nA, nB).arrange(RIGHT, buff=1.2).move_to([0, 0.55, 0])
        lA, lB = nA[0][0][0], nB[0][0][0]
        nI = con_nombre(r"\Transp{\MN{A}{B}}=", matriz(QAB_t), {1: COLOR_MA, 2: COLOR_MB}, 6, [-3.2, -1.25, 0])
        nD = con_nombre(r"\Mat{A}\MatT{B}=", matriz(QA_Bt), {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_MB}, 4, [3.2, -1.25, 0])
        EL = colorea(tx(ESCF, font_size=44), {1: COLOR_ESCALAR, 2: COLOR_MA, 6: COLOR_ESCALAR, 7: COLOR_MA, 8: COLOR_MA}, 9).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""En la transpuesta de un producto, <bookmark mark='p'/> los paréntesis son necesarios.""",
                                    """In the transpose of a product, <bookmark mark='p'/> the parentheses are needed.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(*g[0:5])), run_time=1)
            self.wait_until_bookmark("p")
            par = [g[0], g[3]]; antes = destaca(self, par, factor=1.35)
        self.wait(0.4)
        suelta(self, par, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El símbolo de transposición afecta solo a la letra sobre la que está escrito, como el exponente de un número. <bookmark mark='s'/> Sin los paréntesis, <bookmark mark='b'/> solo se transpone la segunda matriz.""",
                                    """The transposition symbol affects only the letter on which it is written, like the exponent of a number. <bookmark mark='s'/> Without the parentheses, <bookmark mark='b'/> only the second matrix is transposed.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(g[1], g[7]), TransformFromCopy(g[2], g[8]), TransformFromCopy(g[4], g[9]), run_time=0.9)
            self.wait_until_bookmark("b")
            bt = [VGroup(g[8], g[9])]; antes = destaca(self, bt, atenua=[g[7]], factor=1.3, borde=LEFT)
        self.wait(0.5)
        suelta(self, [*bt, g[7]], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices cuadradas. <bookmark mark='x'/> La transpuesta de su producto es esta matriz, <bookmark mark='y'/> y el producto de la primera por la transpuesta de la segunda es esta otra. <bookmark mark='n'/> Son distintas.""",
                                    """Take these two square matrices. <bookmark mark='x'/> The transpose of their product is this matrix, <bookmark mark='y'/> and the product of the first by the transpose of the second is this other one. <bookmark mark='n'/> They are different.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("x")
            nombra(self, [(lA, 1), (lB, 2)], nI, [0, 3, 4, 5], objeto=nI[1], run_time=0.8)
            self.wait_until_bookmark("y")
            nombra(self, [(lA, 0), (lB, 1)], nD, [2, 3], objeto=nD[1], run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(g[5], g[6]), scale=1.6), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, la transposición no es asociativa respecto al producto de matrices: <bookmark mark='c'/> para transponer un producto hay que escribir los paréntesis.""",
                                    """So transposition is not associative with respect to the product of matrices: <bookmark mark='c'/> to transpose a product we must write the parentheses.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(marco(VGroup(*g[0:5]))), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, sí es asociativa respecto al producto de una matriz por un escalar: <bookmark mark='l'/> ahí da igual transponer antes o después de multiplicar.""",
                                    """It is, however, associative with respect to the product of a matrix by a scalar: <bookmark mark='l'/> there it does not matter whether we transpose before or after multiplying.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(EL), run_time=0.8)
        self.wait(1.5)

class L03_V07_E05_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(EN, font_size=48), C_EN, 10)
        f2 = VGroup(colorea(tx(r"\MatT{A}\Mat{A}", font_size=48), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 3),
                    colorea(tx(r"\Mat{A}\MatT{A}", font_size=48), {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}, 3)).arrange(RIGHT, buff=1.2)
        f3 = colorea(tx(NE, font_size=48), C_NE, 10)
        rotulos = [tr("los factores, en orden inverso", "the factors, in reverse order"),
                   tr("son matrices simétricas", "are symmetric matrices"),
                   tr("para transponer un producto, los paréntesis son necesarios", "to transpose a product, the parentheses are needed")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36).set_color(GRAY_A)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. La transpuesta de un producto de matrices <bookmark mark='a'/> es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """Let us sum up. The transpose of a product of matrices <bookmark mark='a'/> is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, <bookmark mark='b'/> al multiplicar una matriz por su transpuesta, o la transpuesta por la matriz, obtenemos una matriz simétrica.""",
                                    """That is why, <bookmark mark='b'/> when we multiply a matrix by its transpose, or the transpose by the matrix, we get a symmetric matrix.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y para transponer un producto <bookmark mark='c'/> hay que escribir los paréntesis: sin ellos, solo se transpone el segundo factor.""",
                                    """And to transpose a product <bookmark mark='c'/> we must write the parentheses: without them, only the second factor is transposed.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la tercera lección. En el próximo vídeo empezaremos la cuarta lección, con las transformaciones elementales y las matrices elementales.""",
                                    """This video ends the third lecture. In the next video we will start the fourth lecture, with elementary operations and elementary matrices.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
