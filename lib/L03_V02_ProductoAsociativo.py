from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("El producto de matrices es asociativo", "The product of matrices is associative")

COLOR_MA, COLOR_MB, COLOR_MC = COLOR_B, PURPLE_A, ManimColor("#57E05A")   # tanda de las lecciones 3 a 5: A naranja, B morado, C verde vivo
COLOR_VC = COLOR_A                                                        # los vectores, azul

A_COLS = [[1, 0, 1], [2, 1, 0]]   # A de orden 3 por 2 (el segundo ejemplo de L03-V01)
B_COLS = [[1, 1], [2, -1]]        # B de orden 2 por 2; A B tiene las columnas (3, 1, 1) y (0, -1, 2)
C_VEC = [2, 1]                    # el vector: B c = (4, 1) y A (B c) = (A B) c = (6, 1, 4)
C_COLS = [[2, 1], [1, -1]]        # la tercera matriz; su primera columna es el vector. B C tiene las columnas (4, 1) y
                                  # (-1, 2), y A (B C) = (A B) C, las columnas (6, 1, 4) y (3, 2, -1)
ESC = 0.72                        # escala de las matrices y vectores numéricos

# las fórmulas del vídeo (glifos contados con tmp/glifos_L03-V02/glifos.py)
COLM = r"\begin{bmatrix}\Mat{A}\VectCpE*{B}{1};&\cdots&\Mat{A}\VectCpE*{B}{n};\end{bmatrix}"
V0 = r"\Mat{A}(\Mat{B}\Vect{c})"                               # 5 glifos
V2 = r"(\MN{A}{B})\Vect{c}"                                    # 5 glifos
EV = V0 + "=" + V2                                             # 11 glifos
EM = r"\Mat{A}(\MN{B}{C})=(\MN{A}{B})\Mat{C}"                  # 11 glifos
DEFC = r"\elemRp*{\MN{A}{B}}{j}=\Mat{A}\VectCpE*{B}{j}"        # 13 glifos
ORDV = r"\Mat{A}\in\R[m\times p],\quad\Mat{B}\in\R[p\times n],\quad\Vect{c}\in\R[n]"        # 18 glifos
ORDM = r"\Mat{A}\in\R[m\times p],\quad\Mat{B}\in\R[p\times q],\quad\Mat{C}\in\R[q\times n]"  # 20 glifos
C_EV = {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_VC, 7: COLOR_MA, 8: COLOR_MB, 10: COLOR_VC}
C_EM = {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_MC, 7: COLOR_MA, 8: COLOR_MB, 10: COLOR_MC}
C_DEFC = {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}
C_ORDV = {0: COLOR_MA, 7: COLOR_MB, 14: COLOR_VC}
C_ORDM = {0: COLOR_MA, 7: COLOR_MB, 14: COLOR_MC}

CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


def vector_col(valores, color=WHITE, escala=ESC):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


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
    """«A = » delante de una matriz o de un vector, con las letras en su color, centrado en pos. El rótulo es [0] y
    sus glifos [0][0]; el objeto, [1]."""
    return VGroup(colorea(tx(tex, font_size=font_size), colores, n), mob).arrange(RIGHT, buff=0.2).move_to(pos)


def nombra(escena, origenes, rotulo, aparecen, objeto=None, run_time=0.9):
    """El rótulo de un producto nace de las letras de sus factores: origenes = [(glifo de origen, índice en el
    rótulo)]; los glifos de `aparecen` (paréntesis, el igual) surgen, y con ellos el objeto, si se da."""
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


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def franja_vector(v, color=COLOR_ESCALAR):
    """Franja translúcida sobre un vector en vertical."""
    return Rectangle(width=v.get_entries().width + 0.3, height=v.get_brackets()[0].height, stroke_width=0,
                     fill_color=color, fill_opacity=0.25).move_to(v)


def desplaza(escena, formula, pares, run_time=1.3):
    """Escenifica «podemos desplazar los paréntesis» en un enunciado (como `rehace` de L02-V02): los paréntesis del
    segundo miembro se atenúan y se vuelven a formar con copias de los del primero, que viajan a su sitio.
    pares = [(glifo de origen, glifo de destino)]."""
    g = formula[0]
    escena.play(*[g[d].animate.set_opacity(0.15) for _, d in pares], run_time=0.3)
    viajeros = [g[o].copy() for o, _ in pares]
    escena.play(*[v.animate.move_to(g[d]) for v, (_, d) in zip(viajeros, pares)], run_time=run_time)
    escena.remove(*viajeros)
    for _, d in pares:
        g[d].set_opacity(1)


class Linea:
    """Una línea de cadena: una sola MathTex con sus colores por glifo. Si empieza por «=», su igual es el glifo 0."""
    def __init__(self, tex, colores, n, font_size=40):
        self.tex = colorea(tx(tex, font_size=font_size), colores, n)
        self.g = self.tex[0]
        self.igual = [0] if tex.startswith("=") else []


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9, tenue=False,
           con_moviles=()):
    """Una línea nace de la anterior (L02-V02 y L02-V07). Índices de glifos de lo y ld. Primero lo que no cambia
    (fijos), que baja atenuado si tenue=True; en la marca viaja lo que el paso mueve (moviles) y surge lo nuevo
    (aparecen). El igual llega con lo que el paso mueve, salvo que haya fijos sin atenuar. con_moviles: animaciones que
    van a la vez que lo que el paso mueve. Comprueba que cada glifo del destino tiene origen o aparece."""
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
            anims.append(Transform(viajero, ld.g[j].copy()))
        else:
            vistos.add(j); anims.append(TransformFromCopy(lo.g[i], ld.g[j]))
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


def rotulos_cadena(textos, lineas, font_size=30, hueco=0.45):
    """Un rótulo a la derecha de cada línea (desde la segunda), todos alineados por la izquierda."""
    rs = [Tex(t, font_size=font_size).set_color(GRAY_A) for t in textos]
    x_r = max(l.tex.get_right()[0] for l in lineas) + hueco
    for r, l in zip(rs, lineas[1:]):
        r.move_to([0, l.tex.get_y(), 0]).align_to([x_r, 0, 0], LEFT)
    return rs


class Panel:
    """Panel de herramientas (V06, L02-V06, L02-V07) con dos columnas: la regla ya demostrada y la definición. Cada
    uso se cuenta con una insignia y la campanita. Las piezas llevan los colores de las letras."""
    def __init__(self, escena, y_sup=2.95, font_size=30):
        self.escena, self.usos, self.contadores, self.cajas, self.antes_pista = escena, {}, {}, {}, {}
        self.piezas = {"regla": colorea(tx(EV, font_size=font_size), C_EV, 11),
                       "def": colorea(tx(DEFC, font_size=font_size), C_DEFC, 13)}
        cols = [VGroup(Tex(t, font_size=28).set_color(GRAY_B), self.piezas[c]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
                for c, t in (("regla", tr("Regla ya demostrada", "Rule already proved")),
                             ("def", tr("Definición del producto", "Definition of the product")))]
        self.izq = cols[0].to_edge(LEFT, buff=0.35)
        self.der = cols[1].to_edge(RIGHT, buff=1.0)
        for g in cols:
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
        """Las piezas recuperan sus colores (copias hechas al dar la pista) y los recuadros se van."""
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


def paso(escena, panel, clave, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.1, tenue=True):
    """Un paso con panel (L02-V06; Marcos, 2026-12-14). La pieza del panel queda señalada (amarilla y algo mayor) todo
    el tiempo que la voz habla de ella: desde ya hasta que la voz acaba la frase. Entonces la pieza vuelve y sube su
    contador con la campanita."""
    antes = panel.sostiene([clave])
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, t_moviles=t_moviles, tenue=tenue)
    entera(escena, ld)
    escena.wait(max(0.1, escena.current_tracker.get_remaining_duration()))
    panel.suelta([clave], antes)
    panel.cuenta(clave)


def sin_parentesis(escena, formula, pares, igual, run_time=1.0):
    """El último miembro de la fórmula, sin paréntesis, nace del anterior: aparece su igual y cada letra viaja como
    copia. pares = [(glifo de origen, glifo de destino)]."""
    g = formula[0]
    escena.play(FadeIn(g[igual]), *[TransformFromCopy(g[o], g[d]) for o, d in pares], run_time=run_time)

class L03_V02_ProductoAsociativo(MiEscenaConVoz):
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
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, ORIGIN)
        VGroup(nA, nB, nc).arrange(RIGHT, buff=1.0).move_to([0, 1.75, 0])
        lA, lB, lc = nA[0][0][0], nB[0][0][0], nc[0][0][0]   # las tres letras
        nBc = con_nombre(r"\Mat{B}\Vect{c}=", vector_col(por(B_COLS, C_VEC)), {0: COLOR_MB, 1: COLOR_VC}, 3, [-3.5, -0.3, 0])
        nI = con_nombre(r"\Mat{A}(\Mat{B}\Vect{c})=", vector_col(por(A_COLS, por(B_COLS, C_VEC))),
                        {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_VC}, 6, [-3.5, -2.3, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, [3.5, -0.3, 0])
        nD = con_nombre(r"(\MN{A}{B})\Vect{c}=", vector_col(por(AB_COLS, C_VEC)),
                        {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_VC}, 6, [3.5, -2.3, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que el producto de matrices es asociativo: al multiplicar tres matrices, da igual por qué producto empecemos.""",
                                    """In this video we will see that the product of matrices is associative: when we multiply three matrices, it does not matter which product we calculate first.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='c'/> y este vector.""",
                                    """Take these two matrices <bookmark mark='c'/> and this vector.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nc), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> la matriz B por el vector, <bookmark mark='a'/> y después la matriz 'A' por el resultado. <bookmark mark='r'/> Obtenemos este vector.""",
                                    """We can first multiply <bookmark mark='b'/> the matrix B by the vector, <bookmark mark='a'/> and then the matrix A by the result. <bookmark mark='r'/> We get this vector.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [lB, lc]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lB, 0), (lc, 1)], nBc, [2], objeto=nBc[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("a")
            letras = [lA]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (nBc[0][0][0], 2), (nBc[0][0][1], 3)], nI, [1, 4, 5])
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nI[1]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O podemos multiplicar primero <bookmark mark='m'/> las dos matrices, <bookmark mark='p'/> y después su producto por el vector. <bookmark mark='r'/> Obtenemos el mismo vector.""",
                                    """Or we can first multiply <bookmark mark='m'/> the two matrices, <bookmark mark='p'/> and then their product by the vector. <bookmark mark='r'/> We get the same vector.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [lc]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(nAB[0][0][0], 1), (nAB[0][0][1], 2), (lc, 4)], nD, [0, 3, 5])
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nD[1]), run_time=0.6)
            self.play(Create(marco(nI[1])), Create(marco(nD[1])), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos matrices y un vector", "Two matrices and a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EV, font_size=50), C_EV, 11).move_to([0, 2.15, 0])
        ORD = colorea(tx(ORDV, font_size=32), C_ORDV, 18).move_to([0, 1.35, 0])
        K0 = Linea(V0, {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_VC}, 5, 44)
        K1 = Linea("=" + COLM + r"\Vect{c}", {2: COLOR_MA, 4: COLOR_MB, 12: COLOR_MA, 14: COLOR_MB, 20: COLOR_VC}, 21, 44)
        K2 = Linea("=" + V2, {2: COLOR_MA, 3: COLOR_MB, 5: COLOR_VC}, 6, 44)
        cadena = [K0, K1, K2]
        coloca_cadena(cadena, y_sup=0.2, salto=1.15, x_izq=-6.4)
        rk = rotulos_cadena([tr("matriz por una combinación lineal", "a matrix times a linear combination"),
                             tr("definición del producto de matrices", "definition of the matrix product")], cadena)
        # K0 -> K1 (matriz por una combinación lineal): A y B viajan a las dos columnas; el vector, a la derecha de la matriz
        m01 = [(0, 2), (0, 12), (2, 4), (2, 14), (3, 20)]
        a01 = [1, 3, 5, 6, 7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19]
        # K1 -> K2 (definición del producto, de derecha a izquierda): las dos columnas se reúnen en el producto A B
        m12 = [(1, 1), (2, 2), (12, 2), (4, 3), (14, 3), (19, 4), (20, 5)]
        
        with self.voiceover(text=tr("""Veamos que esto ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, al multiplicar dos matrices y un vector, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this always happens. <bookmark mark='e'/> We want to prove that, when we multiply two matrices and a vector, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(1, 6), (4, 9)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Partimos del lado izquierdo. <bookmark mark='a'/> Lo que hay entre paréntesis es una combinación lineal de las columnas de B.""",
                                    """We start from the left-hand side. <bookmark mark='a'/> What is inside the parentheses is a linear combination of the columns of B.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], K0.g[k]) for k in range(5)], run_time=0.9)
            entera(self, K0)
            self.wait_until_bookmark("a")
            dentro = [VGroup(*K0.g[1:5])]; antes = destaca(self, dentro, atenua=[K0.g[0]], factor=1.2, borde=LEFT)
        self.wait(0.5)
        suelta(self, [*dentro, K0.g[0]], antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ya demostramos que una matriz por una combinación lineal de vectores <bookmark mark='l1'/> es otra combinación lineal, <bookmark mark='c'/> con el mismo vector de coeficientes. <bookmark mark='p'/> Los vectores que se combinan ahora son los productos de la matriz 'A' por cada columna de B.""",
                                    """We have already proved that a matrix times a linear combination of vectors <bookmark mark='l1'/> is another linear combination, <bookmark mark='c'/> with the same vector of coefficients. <bookmark mark='p'/> The vectors being combined are now the products of the matrix A by each column of B.""")) as tracker:
            nace_l(self, K0, K1, [], m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.2)
            entera(self, K1)
            self.wait_until_bookmark("c")
            ces = [K0.g[3], K1.g[20]]; antes = destaca(self, ces, factor=1.5)
            self.wait_until_bookmark("p")
            suelta(self, ces, antes)
            prods = [VGroup(*K1.g[2:8]), VGroup(*K1.g[12:18])]   # A ( B | 1 )  y  A ( B | n ); lo demás de la línea se atenúa
            resto = [K1.g[k] for k in (0, 1, 8, 9, 10, 11, 18, 19, 20)]
            antes = destaca(self, prods, atenua=resto, factor=1.06)
        self.wait(0.5)
        suelta(self, [*prods, *resto], antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y por la definición del producto de matrices, <bookmark mark='l2'/> esa matriz es el producto de la matriz 'A' por la matriz B.""",
                                    """And by the definition of the matrix product, <bookmark mark='l2'/> that matrix is the product of the matrix A by the matrix B.""")) as tracker:
            nace_l(self, K1, K2, [], m12, [], marca="l2", extra=[FadeIn(rk[1])], t_moviles=1.2)
            entera(self, K2)
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [K0.tex, VGroup(*K2.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, al multiplicar dos matrices y un vector <bookmark mark='e'/> podemos desplazar los paréntesis.""",
                                    """So, when we multiply two matrices and a vector, <bookmark mark='e'/> we can move the parentheses.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Con tres matrices", "With three matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        AB_COLS, BC_COLS = producto(A_COLS, B_COLS), producto(B_COLS, C_COLS)
        ABC_COLS = producto(AB_COLS, C_COLS)
        assert ABC_COLS == producto(A_COLS, BC_COLS) and ABC_COLS[0] == por(AB_COLS, C_VEC) and C_COLS[0] == C_VEC
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nC = con_nombre(r"\Mat{C}=", matriz(C_COLS), {0: COLOR_MC}, 2, ORIGIN)
        VGroup(nA, nB, nC).arrange(RIGHT, buff=1.0).move_to([0, 1.65, 0])
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, nC.get_center())   # el vector de la escena 1, donde irá C
        lA, lB, lC = nA[0][0][0], nB[0][0][0], nC[0][0][0]
        nBC = con_nombre(r"\MN{B}{C}=", matriz(BC_COLS), {0: COLOR_MB, 1: COLOR_MC}, 3, [-3.5, -0.4, 0])
        nI = con_nombre(r"\Mat{A}(\MN{B}{C})=", matriz(ABC_COLS), {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_MC}, 6, [-3.5, -2.4, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, [3.5, -0.4, 0])
        nD = con_nombre(r"(\MN{A}{B})\Mat{C}=", matriz(ABC_COLS), {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_MC}, 6, [3.5, -2.4, 0])
        
        with self.voiceover(text=tr("""Cambiemos ahora el vector <bookmark mark='t'/> por una tercera matriz.""",
                                    """Let us now replace the vector <bookmark mark='t'/> with a third matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nB), FadeIn(nc), run_time=1)
            self.wait_until_bookmark("t")
            self.play(FadeTransform(nc, nC), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> las dos últimas, <bookmark mark='a'/> y después la matriz 'A' por su producto.""",
                                    """We can first multiply <bookmark mark='b'/> the last two, <bookmark mark='a'/> and then the matrix A by their product.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [lB, lC]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lB, 0), (lC, 1)], nBC, [2], objeto=nBC[1], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("a")
            letras = [lA]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (nBC[0][0][0], 2), (nBC[0][0][1], 3)], nI, [1, 4, 5], objeto=nI[1])
            suelta(self, letras, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O multiplicar primero <bookmark mark='m'/> las dos primeras, <bookmark mark='p'/> y después su producto por la tercera. <bookmark mark='r'/> Obtenemos la misma matriz.""",
                                    """Or first multiply <bookmark mark='m'/> the first two, <bookmark mark='p'/> and then their product by the third. <bookmark mark='r'/> We get the same matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [lC]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(nAB[0][0][0], 1), (nAB[0][0][1], 2), (lC, 4)], nD, [0, 3, 5])
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nD[1]), run_time=0.6)
            marcos = [marco(nI[1]), marco(nD[1])]
            self.play(*[Create(m_) for m_ in marcos], run_time=0.6)
        self.wait(1.0)
        self.play(*[FadeOut(m_) for m_ in marcos], run_time=0.4)
        
        # la idea de la demostración, en el ejemplo: columna a columna, lo que ya se ha visto con un vector
        frC = [franja_columna(nC[1], j) for j in range(2)]
        frR = [VGroup(franja_columna(nI[1], j), franja_columna(nD[1], j)) for j in range(2)]
        with self.voiceover(text=tr("""La primera columna de la tercera matriz es el vector de antes. <bookmark mark='g'/> Y la primera columna del resultado es el vector que obtuvimos con él.""",
                                    """The first column of the third matrix is the vector from before. <bookmark mark='g'/> And the first column of the result is the vector we got with it.""")) as tracker:
            self.play(FadeIn(frC[0]), run_time=0.3)
            self.wait_until_bookmark("g")
            self.play(FadeIn(frR[0]), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la segunda columna <bookmark mark='s'/> ocurre lo mismo.""",
                                    """The same happens <bookmark mark='s'/> with the second column.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(ReplacementTransform(frC[0], frC[1]), ReplacementTransform(frR[0], frR[1]), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(frC[1]), FadeOut(frR[1]), run_time=0.3)
        self.wait(0.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El producto de matrices es asociativo", "The product of matrices is associative"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = colorea(tx(EM, font_size=44), C_EM, 11).move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles
        ORD = colorea(tx(ORDM, font_size=28), C_ORDM, 20).move_to([0, 1.3, 0])
        S0 = Linea(r"\elemR{\big(\Mat{A}(\MN{B}{C})\big)}{j}", {1: COLOR_MA, 3: COLOR_MB, 4: COLOR_MC}, 9, 44)
        S1 = Linea(r"=\Mat{A}\big(\elemRp*{\MN{B}{C}}{j}\big)", {1: COLOR_MA, 4: COLOR_MB, 5: COLOR_MC}, 10, 44)
        S2 = Linea(r"=\Mat{A}\big(\Mat{B}\VectCpE*{C}{j}\big)", {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_MC}, 10, 44)
        S3 = Linea(r"=(\MN{A}{B})\VectCpE*{C}{j}", {2: COLOR_MA, 3: COLOR_MB, 6: COLOR_MC}, 10, 44)
        S4 = Linea(r"=\elemR{\big((\MN{A}{B})\Mat{C}\big)}{j}", {3: COLOR_MA, 4: COLOR_MB, 6: COLOR_MC}, 10, 44)
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.45, salto=0.75)
        # S0 -> S1 (definición): A y el producto B C se quedan; el selector y los paréntesis de fuera pasan al segundo factor
        f01, m01 = [(1, 1), (2, 3), (3, 4), (4, 5), (5, 6)], [(0, 2), (6, 9), (7, 7), (8, 8)]
        # S1 -> S2 (definición): A, B y C se quedan; el selector y los paréntesis de dentro pasan a C
        f12, m12 = [(1, 1), (2, 2), (4, 3), (5, 5), (9, 9)], [(3, 4), (6, 8), (7, 6), (8, 7)]
        # S2 -> S3 (la regla): la columna de C se queda; los paréntesis de fuera pasan a rodear A B
        f23, m23 = [(4, 5), (5, 6), (6, 7), (7, 8), (8, 9)], [(2, 1), (1, 2), (3, 3), (9, 4)]
        # S3 -> S4 (definición, de derecha a izquierda): A B y C se quedan; el selector sale y sus paréntesis rodean el producto
        f34, m34 = [(1, 2), (2, 3), (3, 4), (4, 5), (6, 6)], [(5, 1), (9, 7), (7, 8), (8, 9)]
        
        with self.voiceover(text=tr("""Veamos que esto también ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, al multiplicar tres matrices, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this, too, always happens. <bookmark mark='e'/> We want to prove that, when we multiply three matrices, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(1, 6), (4, 9)])
        self.wait(0.8)
        
        # la estrategia: los dos lados son matrices, y se comparan columna a columna
        lados = [VGroup(*E[0][0:5]), VGroup(*E[0][6:11])]
        antes = destaca(self, lados, factor=1.12)
        with self.voiceover(text=tr("""A cada lado del igual hay una matriz. <bookmark mark='c'/> Para demostrar que las dos matrices son iguales, veremos que lo son columna a columna.""",
                                    """There is a matrix on each side of the equals sign. <bookmark mark='c'/> To prove that the two matrices are equal, we will show that they are equal column by column.""")) as tracker:
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con la regla que acabamos de demostrar <bookmark mark='r1'/> para dos matrices y un vector. <bookmark mark='d1'/> Y contamos con la definición del producto de matrices: cada columna del producto es la primera matriz por la columna correspondiente de la segunda.""",
                                    """We can use the rule we have just proved <bookmark mark='r1'/> for two matrices and a vector. <bookmark mark='d1'/> And we can use the definition of the matrix product: each column of the product is the first matrix times the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("r1")
            self.play(FadeIn(panel.izq), run_time=0.6)
            self.play(panel.enciende("regla"))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("def"))
        self.wait(0.8)
        
        # la pista ya está en el panel: una sola pausa
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\MN{B}{C})=(\MN{A}{B})\Mat{C}$.",
                                             r"Prove that $\Mat{A}(\MN{B}{C})=(\MN{A}{B})\Mat{C}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de matrices es asociativo.",
                                                 "Pause the video and try to prove that the product of matrices is associative."),
                               al_invitar=lambda: panel.pista("regla", "def"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='k'/> Por la definición del producto de matrices, <bookmark mark='l1'/> es la matriz 'A' por esa columna del producto que hay entre paréntesis.""",
                                    """We select any column of the left-hand side. <bookmark mark='k'/> By the definition of the matrix product, <bookmark mark='l1'/> it is the matrix A times that column of the product inside the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], S0.g[1 + k]) for k in range(5)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 6, 7, 8)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, "def", S0, S1, f01, m01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la misma definición, <bookmark mark='l2'/> esa columna es la matriz B por la columna correspondiente de la tercera matriz.""",
                                    """By the same definition, <bookmark mark='l2'/> that column is the matrix B times the corresponding column of the third matrix.""")) as tracker:
            paso(self, panel, "def", S1, S2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La columna que hemos seleccionado es un vector. <bookmark mark='v'/> Tenemos así dos matrices y un vector, <bookmark mark='l3'/> y podemos desplazar los paréntesis.""",
                                    """The column we have selected is a vector. <bookmark mark='v'/> So we have two matrices and a vector, <bookmark mark='l3'/> and we can move the parentheses.""")) as tracker:
            col = [VGroup(*S2.g[4:9])]; resto = [S2.g[1], S2.g[3]]
            antes = destaca(self, col, atenua=resto, factor=1.2)
            self.wait_until_bookmark("v")
            suelta(self, [*col, *resto], antes)
            paso(self, panel, "regla", S2, S3, f23, m23, marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y de nuevo por la definición del producto de matrices, <bookmark mark='l4'/> el resultado es esa misma columna del lado derecho.""",
                                    """And again by the definition of the matrix product, <bookmark mark='l4'/> the result is that same column of the right-hand side.""")) as tracker:
            paso(self, panel, "def", S3, S4, f34, m34, marca="l4")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [S0.tex, VGroup(*S4.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, las dos matrices son iguales: <bookmark mark='e'/> el producto de matrices es asociativo.""",
                                    """So the two matrices are equal: <bookmark mark='e'/> the product of matrices is associative.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R1 = colorea(tx(EM + r"=\Mat{A}\Mat{B}\Mat{C}", font_size=50), {**C_EM, 12: COLOR_MA, 13: COLOR_MB, 14: COLOR_MC}, 15)
        R2 = colorea(tx(EV + r"=\Mat{A}\Mat{B}\Vect{c}", font_size=50), {**C_EV, 12: COLOR_MA, 13: COLOR_MB, 14: COLOR_VC}, 15)
        R3 = colorea(tx(DEFC + r"=\Mat{A}\VectC{B}{j}", font_size=50), {**C_DEFC, 14: COLOR_MA, 15: COLOR_MB}, 18)
        for R, k, y in ((R1, 11, 1.7), (R2, 11, 0.2), (R3, 13, -1.3)):   # alineadas por su último igual
            R.move_to([0, y, 0]); R.shift((1.3 - R[0][k].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Como podemos desplazar los paréntesis sin cambiar el resultado, desde ahora no los escribiremos. <bookmark mark='a'/> Así escribiremos el producto de tres matrices, <bookmark mark='b'/> y así el de dos matrices y un vector.""",
                                    """Since we can move the parentheses without changing the result, from now on we will not write them. <bookmark mark='a'/> This is how we will write the product of three matrices, <bookmark mark='b'/> and this, the product of two matrices and a vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(R1[0][:11]), FadeIn(R2[0][:11]), run_time=1)
            self.wait_until_bookmark("a")
            sin_parentesis(self, R1, [(7, 12), (8, 13), (10, 14)], 11)
            self.wait_until_bookmark("b")
            sin_parentesis(self, R2, [(7, 12), (8, 13), (10, 14)], 11)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La definición del producto de matrices <bookmark mark='d'/> tiene la misma forma. Seleccionar una columna del producto es multiplicar la primera matriz por esa columna de la segunda. <bookmark mark='s'/> Tampoco ahí escribiremos los paréntesis.""",
                                    """The definition of the matrix product <bookmark mark='d'/> has the same form. Selecting a column of the product is the same as multiplying the first matrix by that column of the second. <bookmark mark='s'/> We will not write the parentheses there either.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(R3[0][:13]), run_time=0.6)
            desplaza(self, R3, [(0, 8), (3, 12)])
            self.wait_until_bookmark("s")
            sin_parentesis(self, R3, [(7, 14), (9, 15), (10, 16), (11, 17)], 13)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En todas estas expresiones, <bookmark mark='o'/> cada factor sigue en su sitio.""",
                                    """In all these expressions, <bookmark mark='o'/> each factor stays in its place.""")) as tracker:
            self.wait_until_bookmark("o")
            finales = [VGroup(*R1[0][12:]), VGroup(*R2[0][12:]), VGroup(*R3[0][14:])]
            antes = destaca(self, finales, factor=1.25)
        self.wait(0.8)
        suelta(self, finales, antes)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(EV, font_size=48), C_EV, 11)
        f2 = colorea(tx(EM, font_size=48), C_EM, 11)
        f3 = VGroup(colorea(tx(r"\Mat{A}\Mat{B}\Vect{c}", font_size=48), {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_VC}, 3),
                    colorea(tx(r"\Mat{A}\Mat{B}\Mat{C}", font_size=48), {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_MC}, 3),
                    colorea(tx(r"\Mat{A}\VectC{B}{j}", font_size=48), {0: COLOR_MA, 1: COLOR_MB}, 4)).arrange(RIGHT, buff=1.2)
        rotulos = [tr("dos matrices y un vector: podemos desplazar los paréntesis", "two matrices and a vector: we can move the parentheses"),
                   tr("el producto de matrices es asociativo", "the product of matrices is associative"),
                   tr("sin paréntesis", "without parentheses")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36).set_color(GRAY_A)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. Al multiplicar dos matrices y un vector <bookmark mark='a'/> podemos desplazar los paréntesis.""",
                                    """Let us sum up. When we multiply two matrices and a vector, <bookmark mark='a'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También podemos desplazarlos <bookmark mark='b'/> al multiplicar tres matrices: el producto de matrices es asociativo.""",
                                    """We can also move them <bookmark mark='b'/> when we multiply three matrices: the product of matrices is associative.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso <bookmark mark='c'/> escribimos estos productos sin paréntesis.""",
                                    """That is why <bookmark mark='c'/> we write these products without parentheses.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el producto de matrices es lineal en cada una de las dos matrices.""",
                                    """In the next video we will see that the product of matrices is linear in each of the two matrices.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V02_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V02_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        AB_COLS = producto(A_COLS, B_COLS)
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, ORIGIN)
        VGroup(nA, nB, nc).arrange(RIGHT, buff=1.0).move_to([0, 1.75, 0])
        lA, lB, lc = nA[0][0][0], nB[0][0][0], nc[0][0][0]   # las tres letras
        nBc = con_nombre(r"\Mat{B}\Vect{c}=", vector_col(por(B_COLS, C_VEC)), {0: COLOR_MB, 1: COLOR_VC}, 3, [-3.5, -0.3, 0])
        nI = con_nombre(r"\Mat{A}(\Mat{B}\Vect{c})=", vector_col(por(A_COLS, por(B_COLS, C_VEC))),
                        {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_VC}, 6, [-3.5, -2.3, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, [3.5, -0.3, 0])
        nD = con_nombre(r"(\MN{A}{B})\Vect{c}=", vector_col(por(AB_COLS, C_VEC)),
                        {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_VC}, 6, [3.5, -2.3, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos que el producto de matrices es asociativo: al multiplicar tres matrices, da igual por qué producto empecemos.""",
                                    """In this video we will see that the product of matrices is associative: when we multiply three matrices, it does not matter which product we calculate first.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='c'/> y este vector.""",
                                    """Take these two matrices <bookmark mark='c'/> and this vector.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nc), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> la matriz B por el vector, <bookmark mark='a'/> y después la matriz 'A' por el resultado. <bookmark mark='r'/> Obtenemos este vector.""",
                                    """We can first multiply <bookmark mark='b'/> the matrix B by the vector, <bookmark mark='a'/> and then the matrix A by the result. <bookmark mark='r'/> We get this vector.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [lB, lc]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lB, 0), (lc, 1)], nBc, [2], objeto=nBc[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("a")
            letras = [lA]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (nBc[0][0][0], 2), (nBc[0][0][1], 3)], nI, [1, 4, 5])
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nI[1]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O podemos multiplicar primero <bookmark mark='m'/> las dos matrices, <bookmark mark='p'/> y después su producto por el vector. <bookmark mark='r'/> Obtenemos el mismo vector.""",
                                    """Or we can first multiply <bookmark mark='m'/> the two matrices, <bookmark mark='p'/> and then their product by the vector. <bookmark mark='r'/> We get the same vector.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [lc]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(nAB[0][0][0], 1), (nAB[0][0][1], 2), (lc, 4)], nD, [0, 3, 5])
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nD[1]), run_time=0.6)
            self.play(Create(marco(nI[1])), Create(marco(nD[1])), run_time=0.6)
        self.wait(1.5)

class L03_V02_E02_ConUnVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos matrices y un vector", "Two matrices and a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EV, font_size=50), C_EV, 11).move_to([0, 2.15, 0])
        ORD = colorea(tx(ORDV, font_size=32), C_ORDV, 18).move_to([0, 1.35, 0])
        K0 = Linea(V0, {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_VC}, 5, 44)
        K1 = Linea("=" + COLM + r"\Vect{c}", {2: COLOR_MA, 4: COLOR_MB, 12: COLOR_MA, 14: COLOR_MB, 20: COLOR_VC}, 21, 44)
        K2 = Linea("=" + V2, {2: COLOR_MA, 3: COLOR_MB, 5: COLOR_VC}, 6, 44)
        cadena = [K0, K1, K2]
        coloca_cadena(cadena, y_sup=0.2, salto=1.15, x_izq=-6.4)
        rk = rotulos_cadena([tr("matriz por una combinación lineal", "a matrix times a linear combination"),
                             tr("definición del producto de matrices", "definition of the matrix product")], cadena)
        # K0 -> K1 (matriz por una combinación lineal): A y B viajan a las dos columnas; el vector, a la derecha de la matriz
        m01 = [(0, 2), (0, 12), (2, 4), (2, 14), (3, 20)]
        a01 = [1, 3, 5, 6, 7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19]
        # K1 -> K2 (definición del producto, de derecha a izquierda): las dos columnas se reúnen en el producto A B
        m12 = [(1, 1), (2, 2), (12, 2), (4, 3), (14, 3), (19, 4), (20, 5)]
        
        with self.voiceover(text=tr("""Veamos que esto ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, al multiplicar dos matrices y un vector, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this always happens. <bookmark mark='e'/> We want to prove that, when we multiply two matrices and a vector, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(1, 6), (4, 9)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Partimos del lado izquierdo. <bookmark mark='a'/> Lo que hay entre paréntesis es una combinación lineal de las columnas de B.""",
                                    """We start from the left-hand side. <bookmark mark='a'/> What is inside the parentheses is a linear combination of the columns of B.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], K0.g[k]) for k in range(5)], run_time=0.9)
            entera(self, K0)
            self.wait_until_bookmark("a")
            dentro = [VGroup(*K0.g[1:5])]; antes = destaca(self, dentro, atenua=[K0.g[0]], factor=1.2, borde=LEFT)
        self.wait(0.5)
        suelta(self, [*dentro, K0.g[0]], antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ya demostramos que una matriz por una combinación lineal de vectores <bookmark mark='l1'/> es otra combinación lineal, <bookmark mark='c'/> con el mismo vector de coeficientes. <bookmark mark='p'/> Los vectores que se combinan ahora son los productos de la matriz 'A' por cada columna de B.""",
                                    """We have already proved that a matrix times a linear combination of vectors <bookmark mark='l1'/> is another linear combination, <bookmark mark='c'/> with the same vector of coefficients. <bookmark mark='p'/> The vectors being combined are now the products of the matrix A by each column of B.""")) as tracker:
            nace_l(self, K0, K1, [], m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.2)
            entera(self, K1)
            self.wait_until_bookmark("c")
            ces = [K0.g[3], K1.g[20]]; antes = destaca(self, ces, factor=1.5)
            self.wait_until_bookmark("p")
            suelta(self, ces, antes)
            prods = [VGroup(*K1.g[2:8]), VGroup(*K1.g[12:18])]   # A ( B | 1 )  y  A ( B | n ); lo demás de la línea se atenúa
            resto = [K1.g[k] for k in (0, 1, 8, 9, 10, 11, 18, 19, 20)]
            antes = destaca(self, prods, atenua=resto, factor=1.06)
        self.wait(0.5)
        suelta(self, [*prods, *resto], antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y por la definición del producto de matrices, <bookmark mark='l2'/> esa matriz es el producto de la matriz 'A' por la matriz B.""",
                                    """And by the definition of the matrix product, <bookmark mark='l2'/> that matrix is the product of the matrix A by the matrix B.""")) as tracker:
            nace_l(self, K1, K2, [], m12, [], marca="l2", extra=[FadeIn(rk[1])], t_moviles=1.2)
            entera(self, K2)
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [K0.tex, VGroup(*K2.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, al multiplicar dos matrices y un vector <bookmark mark='e'/> podemos desplazar los paréntesis.""",
                                    """So, when we multiply two matrices and a vector, <bookmark mark='e'/> we can move the parentheses.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.3)

class L03_V02_E03_TresMatrices(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con tres matrices", "With three matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        AB_COLS, BC_COLS = producto(A_COLS, B_COLS), producto(B_COLS, C_COLS)
        ABC_COLS = producto(AB_COLS, C_COLS)
        assert ABC_COLS == producto(A_COLS, BC_COLS) and ABC_COLS[0] == por(AB_COLS, C_VEC) and C_COLS[0] == C_VEC
        nA = con_nombre(r"\Mat{A}=", matriz(A_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(B_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nC = con_nombre(r"\Mat{C}=", matriz(C_COLS), {0: COLOR_MC}, 2, ORIGIN)
        VGroup(nA, nB, nC).arrange(RIGHT, buff=1.0).move_to([0, 1.65, 0])
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, nC.get_center())   # el vector de la escena 1, donde irá C
        lA, lB, lC = nA[0][0][0], nB[0][0][0], nC[0][0][0]
        nBC = con_nombre(r"\MN{B}{C}=", matriz(BC_COLS), {0: COLOR_MB, 1: COLOR_MC}, 3, [-3.5, -0.4, 0])
        nI = con_nombre(r"\Mat{A}(\MN{B}{C})=", matriz(ABC_COLS), {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_MC}, 6, [-3.5, -2.4, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, [3.5, -0.4, 0])
        nD = con_nombre(r"(\MN{A}{B})\Mat{C}=", matriz(ABC_COLS), {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_MC}, 6, [3.5, -2.4, 0])
        
        with self.voiceover(text=tr("""Cambiemos ahora el vector <bookmark mark='t'/> por una tercera matriz.""",
                                    """Let us now replace the vector <bookmark mark='t'/> with a third matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nB), FadeIn(nc), run_time=1)
            self.wait_until_bookmark("t")
            self.play(FadeTransform(nc, nC), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> las dos últimas, <bookmark mark='a'/> y después la matriz 'A' por su producto.""",
                                    """We can first multiply <bookmark mark='b'/> the last two, <bookmark mark='a'/> and then the matrix A by their product.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [lB, lC]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lB, 0), (lC, 1)], nBC, [2], objeto=nBC[1], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("a")
            letras = [lA]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (nBC[0][0][0], 2), (nBC[0][0][1], 3)], nI, [1, 4, 5], objeto=nI[1])
            suelta(self, letras, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O multiplicar primero <bookmark mark='m'/> las dos primeras, <bookmark mark='p'/> y después su producto por la tercera. <bookmark mark='r'/> Obtenemos la misma matriz.""",
                                    """Or first multiply <bookmark mark='m'/> the first two, <bookmark mark='p'/> and then their product by the third. <bookmark mark='r'/> We get the same matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [lC]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(nAB[0][0][0], 1), (nAB[0][0][1], 2), (lC, 4)], nD, [0, 3, 5])
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nD[1]), run_time=0.6)
            marcos = [marco(nI[1]), marco(nD[1])]
            self.play(*[Create(m_) for m_ in marcos], run_time=0.6)
        self.wait(1.0)
        self.play(*[FadeOut(m_) for m_ in marcos], run_time=0.4)
        
        # la idea de la demostración, en el ejemplo: columna a columna, lo que ya se ha visto con un vector
        frC = [franja_columna(nC[1], j) for j in range(2)]
        frR = [VGroup(franja_columna(nI[1], j), franja_columna(nD[1], j)) for j in range(2)]
        with self.voiceover(text=tr("""La primera columna de la tercera matriz es el vector de antes. <bookmark mark='g'/> Y la primera columna del resultado es el vector que obtuvimos con él.""",
                                    """The first column of the third matrix is the vector from before. <bookmark mark='g'/> And the first column of the result is the vector we got with it.""")) as tracker:
            self.play(FadeIn(frC[0]), run_time=0.3)
            self.wait_until_bookmark("g")
            self.play(FadeIn(frR[0]), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la segunda columna <bookmark mark='s'/> ocurre lo mismo.""",
                                    """The same happens <bookmark mark='s'/> with the second column.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(ReplacementTransform(frC[0], frC[1]), ReplacementTransform(frR[0], frR[1]), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(frC[1]), FadeOut(frR[1]), run_time=0.3)
        self.wait(0.5)

class L03_V02_E04_Asociativo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El producto de matrices es asociativo", "The product of matrices is associative"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = colorea(tx(EM, font_size=44), C_EM, 11).move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles
        ORD = colorea(tx(ORDM, font_size=28), C_ORDM, 20).move_to([0, 1.3, 0])
        S0 = Linea(r"\elemR{\big(\Mat{A}(\MN{B}{C})\big)}{j}", {1: COLOR_MA, 3: COLOR_MB, 4: COLOR_MC}, 9, 44)
        S1 = Linea(r"=\Mat{A}\big(\elemRp*{\MN{B}{C}}{j}\big)", {1: COLOR_MA, 4: COLOR_MB, 5: COLOR_MC}, 10, 44)
        S2 = Linea(r"=\Mat{A}\big(\Mat{B}\VectCpE*{C}{j}\big)", {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_MC}, 10, 44)
        S3 = Linea(r"=(\MN{A}{B})\VectCpE*{C}{j}", {2: COLOR_MA, 3: COLOR_MB, 6: COLOR_MC}, 10, 44)
        S4 = Linea(r"=\elemR{\big((\MN{A}{B})\Mat{C}\big)}{j}", {3: COLOR_MA, 4: COLOR_MB, 6: COLOR_MC}, 10, 44)
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.45, salto=0.75)
        # S0 -> S1 (definición): A y el producto B C se quedan; el selector y los paréntesis de fuera pasan al segundo factor
        f01, m01 = [(1, 1), (2, 3), (3, 4), (4, 5), (5, 6)], [(0, 2), (6, 9), (7, 7), (8, 8)]
        # S1 -> S2 (definición): A, B y C se quedan; el selector y los paréntesis de dentro pasan a C
        f12, m12 = [(1, 1), (2, 2), (4, 3), (5, 5), (9, 9)], [(3, 4), (6, 8), (7, 6), (8, 7)]
        # S2 -> S3 (la regla): la columna de C se queda; los paréntesis de fuera pasan a rodear A B
        f23, m23 = [(4, 5), (5, 6), (6, 7), (7, 8), (8, 9)], [(2, 1), (1, 2), (3, 3), (9, 4)]
        # S3 -> S4 (definición, de derecha a izquierda): A B y C se quedan; el selector sale y sus paréntesis rodean el producto
        f34, m34 = [(1, 2), (2, 3), (3, 4), (4, 5), (6, 6)], [(5, 1), (9, 7), (7, 8), (8, 9)]
        
        with self.voiceover(text=tr("""Veamos que esto también ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, al multiplicar tres matrices, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this, too, always happens. <bookmark mark='e'/> We want to prove that, when we multiply three matrices, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(1, 6), (4, 9)])
        self.wait(0.8)
        
        # la estrategia: los dos lados son matrices, y se comparan columna a columna
        lados = [VGroup(*E[0][0:5]), VGroup(*E[0][6:11])]
        antes = destaca(self, lados, factor=1.12)
        with self.voiceover(text=tr("""A cada lado del igual hay una matriz. <bookmark mark='c'/> Para demostrar que las dos matrices son iguales, veremos que lo son columna a columna.""",
                                    """There is a matrix on each side of the equals sign. <bookmark mark='c'/> To prove that the two matrices are equal, we will show that they are equal column by column.""")) as tracker:
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con la regla que acabamos de demostrar <bookmark mark='r1'/> para dos matrices y un vector. <bookmark mark='d1'/> Y contamos con la definición del producto de matrices: cada columna del producto es la primera matriz por la columna correspondiente de la segunda.""",
                                    """We can use the rule we have just proved <bookmark mark='r1'/> for two matrices and a vector. <bookmark mark='d1'/> And we can use the definition of the matrix product: each column of the product is the first matrix times the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("r1")
            self.play(FadeIn(panel.izq), run_time=0.6)
            self.play(panel.enciende("regla"))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("def"))
        self.wait(0.8)
        
        # la pista ya está en el panel: una sola pausa
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\MN{B}{C})=(\MN{A}{B})\Mat{C}$.",
                                             r"Prove that $\Mat{A}(\MN{B}{C})=(\MN{A}{B})\Mat{C}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de matrices es asociativo.",
                                                 "Pause the video and try to prove that the product of matrices is associative."),
                               al_invitar=lambda: panel.pista("regla", "def"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una columna cualquiera del lado izquierdo. <bookmark mark='k'/> Por la definición del producto de matrices, <bookmark mark='l1'/> es la matriz 'A' por esa columna del producto que hay entre paréntesis.""",
                                    """We select any column of the left-hand side. <bookmark mark='k'/> By the definition of the matrix product, <bookmark mark='l1'/> it is the matrix A times that column of the product inside the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], S0.g[1 + k]) for k in range(5)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 6, 7, 8)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, "def", S0, S1, f01, m01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la misma definición, <bookmark mark='l2'/> esa columna es la matriz B por la columna correspondiente de la tercera matriz.""",
                                    """By the same definition, <bookmark mark='l2'/> that column is the matrix B times the corresponding column of the third matrix.""")) as tracker:
            paso(self, panel, "def", S1, S2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La columna que hemos seleccionado es un vector. <bookmark mark='v'/> Tenemos así dos matrices y un vector, <bookmark mark='l3'/> y podemos desplazar los paréntesis.""",
                                    """The column we have selected is a vector. <bookmark mark='v'/> So we have two matrices and a vector, <bookmark mark='l3'/> and we can move the parentheses.""")) as tracker:
            col = [VGroup(*S2.g[4:9])]; resto = [S2.g[1], S2.g[3]]
            antes = destaca(self, col, atenua=resto, factor=1.2)
            self.wait_until_bookmark("v")
            suelta(self, [*col, *resto], antes)
            paso(self, panel, "regla", S2, S3, f23, m23, marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y de nuevo por la definición del producto de matrices, <bookmark mark='l4'/> el resultado es esa misma columna del lado derecho.""",
                                    """And again by the definition of the matrix product, <bookmark mark='l4'/> the result is that same column of the right-hand side.""")) as tracker:
            paso(self, panel, "def", S3, S4, f34, m34, marca="l4")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [S0.tex, VGroup(*S4.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, las dos matrices son iguales: <bookmark mark='e'/> el producto de matrices es asociativo.""",
                                    """So the two matrices are equal: <bookmark mark='e'/> the product of matrices is associative.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

class L03_V02_E05_SinParentesis(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R1 = colorea(tx(EM + r"=\Mat{A}\Mat{B}\Mat{C}", font_size=50), {**C_EM, 12: COLOR_MA, 13: COLOR_MB, 14: COLOR_MC}, 15)
        R2 = colorea(tx(EV + r"=\Mat{A}\Mat{B}\Vect{c}", font_size=50), {**C_EV, 12: COLOR_MA, 13: COLOR_MB, 14: COLOR_VC}, 15)
        R3 = colorea(tx(DEFC + r"=\Mat{A}\VectC{B}{j}", font_size=50), {**C_DEFC, 14: COLOR_MA, 15: COLOR_MB}, 18)
        for R, k, y in ((R1, 11, 1.7), (R2, 11, 0.2), (R3, 13, -1.3)):   # alineadas por su último igual
            R.move_to([0, y, 0]); R.shift((1.3 - R[0][k].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Como podemos desplazar los paréntesis sin cambiar el resultado, desde ahora no los escribiremos. <bookmark mark='a'/> Así escribiremos el producto de tres matrices, <bookmark mark='b'/> y así el de dos matrices y un vector.""",
                                    """Since we can move the parentheses without changing the result, from now on we will not write them. <bookmark mark='a'/> This is how we will write the product of three matrices, <bookmark mark='b'/> and this, the product of two matrices and a vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(R1[0][:11]), FadeIn(R2[0][:11]), run_time=1)
            self.wait_until_bookmark("a")
            sin_parentesis(self, R1, [(7, 12), (8, 13), (10, 14)], 11)
            self.wait_until_bookmark("b")
            sin_parentesis(self, R2, [(7, 12), (8, 13), (10, 14)], 11)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La definición del producto de matrices <bookmark mark='d'/> tiene la misma forma. Seleccionar una columna del producto es multiplicar la primera matriz por esa columna de la segunda. <bookmark mark='s'/> Tampoco ahí escribiremos los paréntesis.""",
                                    """The definition of the matrix product <bookmark mark='d'/> has the same form. Selecting a column of the product is the same as multiplying the first matrix by that column of the second. <bookmark mark='s'/> We will not write the parentheses there either.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(R3[0][:13]), run_time=0.6)
            desplaza(self, R3, [(0, 8), (3, 12)])
            self.wait_until_bookmark("s")
            sin_parentesis(self, R3, [(7, 14), (9, 15), (10, 16), (11, 17)], 13)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En todas estas expresiones, <bookmark mark='o'/> cada factor sigue en su sitio.""",
                                    """In all these expressions, <bookmark mark='o'/> each factor stays in its place.""")) as tracker:
            self.wait_until_bookmark("o")
            finales = [VGroup(*R1[0][12:]), VGroup(*R2[0][12:]), VGroup(*R3[0][14:])]
            antes = destaca(self, finales, factor=1.25)
        self.wait(0.8)
        suelta(self, finales, antes)
        self.wait(1.5)

class L03_V02_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = colorea(tx(EV, font_size=48), C_EV, 11)
        f2 = colorea(tx(EM, font_size=48), C_EM, 11)
        f3 = VGroup(colorea(tx(r"\Mat{A}\Mat{B}\Vect{c}", font_size=48), {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_VC}, 3),
                    colorea(tx(r"\Mat{A}\Mat{B}\Mat{C}", font_size=48), {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_MC}, 3),
                    colorea(tx(r"\Mat{A}\VectC{B}{j}", font_size=48), {0: COLOR_MA, 1: COLOR_MB}, 4)).arrange(RIGHT, buff=1.2)
        rotulos = [tr("dos matrices y un vector: podemos desplazar los paréntesis", "two matrices and a vector: we can move the parentheses"),
                   tr("el producto de matrices es asociativo", "the product of matrices is associative"),
                   tr("sin paréntesis", "without parentheses")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36).set_color(GRAY_A)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. Al multiplicar dos matrices y un vector <bookmark mark='a'/> podemos desplazar los paréntesis.""",
                                    """Let us sum up. When we multiply two matrices and a vector, <bookmark mark='a'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También podemos desplazarlos <bookmark mark='b'/> al multiplicar tres matrices: el producto de matrices es asociativo.""",
                                    """We can also move them <bookmark mark='b'/> when we multiply three matrices: the product of matrices is associative.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso <bookmark mark='c'/> escribimos estos productos sin paréntesis.""",
                                    """That is why <bookmark mark='c'/> we write these products without parentheses.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el producto de matrices es lineal en cada una de las dos matrices.""",
                                    """In the next video we will see that the product of matrices is linear in each of the two matrices.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
