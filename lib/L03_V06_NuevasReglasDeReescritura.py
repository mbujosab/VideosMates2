from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Nuevas reglas de reescritura", "New rewriting rules")

COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A               # tanda de las lecciones 3 a 5: A naranja, B morado
COLOR_VA, COLOR_VC = COLOR_A, ManimColor("#57E05A")  # los vectores: a (y b) azul; el segundo, c, verde vivo

A_VEC = [1, 2]                       # el vector a
M_COLS = [[1, 0], [2, 1], [0, 3]]    # la matriz de orden 2 por 3 (B en la escena 2, A en la escena 4): filas (1, 2, 0) y (0, 1, 3)
C_VEC = [1, 1, 2]                    # el vector c: (a B)·c = a·(B c) = 17
N_COLS = [[1, 1, 2], [0, 1, 1]]      # la segunda matriz de la escena 4; su primera columna es el vector c
ESC = 0.8                            # escala de las matrices y vectores numéricos
F_NUM = 38                           # tamaño de los vectores en horizontal (el de las matrices a escala ESC)

# las fórmulas del vídeo (glifos contados con tmp/glifos_L03-V06/glifos.py)
COMP = r"\elemRp*{\VM{a}{B}}{j}=\dotProd{\Vect{a}}{\VectCpE*{B}{j}}"                                         # 14 glifos
T1 = r"\elemLp*{\MV{A}{b}}{i}=\dotProd{\VectFpE*{A}{i}}{\Vect{b}}=\elemL{\MV{A}{b}}{i}"                       # 19 glifos
T2 = COMP + r"=\elemR{\VM{a}{B}}{j}"                                                                         # 19 glifos
T3 = r"\elemLRp*{\MN{A}{B}}{i}{j}=\dotProd{\VectFpE*{A}{i}}{\VectCpE*{B}{j}}=\elemLR{\MN{A}{B}}{i}{j}"        # 27 glifos
EV_I, EV_D = r"\dotProd{(\VM{a}{B})}{\Vect{c}}", r"\dotProd{\Vect{a}}{(\MV{B}{c})}"                           # 6 y 6 glifos
EV = EV_I + "=" + EV_D                                                                                       # 13 glifos
EM = r"(\VM{a}{A})\Mat{B}=\Vect{a}(\MN{A}{B})"                                                               # 11 glifos
DEFC = r"\elemRp*{\MN{A}{B}}{j}=\Mat{A}\VectCpE*{B}{j}"                                                      # 13 glifos
ORDV = r"\Vect{a}\in\R[m],\quad\Mat{B}\in\R[m\times n],\quad\Vect{c}\in\R[n]"                                # 16 glifos
ORDM = r"\Vect{a}\in\R[m],\quad\Mat{A}\in\R[m\times p],\quad\Mat{B}\in\R[p\times n]"                         # 18 glifos
C_COMP = {1: COLOR_VA, 2: COLOR_MB, 7: COLOR_VA, 10: COLOR_MB}
C_T1 = {3: COLOR_MA, 4: COLOR_VA, 10: COLOR_MA, 13: COLOR_VA, 17: COLOR_MA, 18: COLOR_VA}
C_T2 = {**C_COMP, 15: COLOR_VA, 16: COLOR_MB}
C_T3 = {3: COLOR_MA, 4: COLOR_MB, 12: COLOR_MA, 16: COLOR_MB, 23: COLOR_MA, 24: COLOR_MB}
C_EV = {1: COLOR_VA, 2: COLOR_MB, 5: COLOR_VC, 7: COLOR_VA, 10: COLOR_MB, 11: COLOR_VC}
C_EM = {1: COLOR_VA, 2: COLOR_MA, 4: COLOR_MB, 6: COLOR_VA, 8: COLOR_MA, 9: COLOR_MB}
C_DEFC = {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}
C_ORDV = {0: COLOR_VA, 5: COLOR_MB, 12: COLOR_VC}
C_ORDM = {0: COLOR_VA, 5: COLOR_MA, 12: COLOR_MB}

CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def por_izq(v, A_cols):
    """El vector v por la matriz de columnas A_cols: cada componente, el producto punto de v por una columna."""
    return [punto(v, col) for col in A_cols]


def punto(v, w):
    return sum(x*y for x, y in zip(v, w))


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


def hvec(textos, colores=None, font_size=44):
    """Un vector en horizontal, con coma tras cada componente (convenio del libro; L02-V09): ( t0, t1, ..., ). Las
    componentes son las piezas 1, 3, 5..."""
    piezas = ["("]
    for k, t in enumerate(textos):
        piezas += [t, r",\;" if k < len(textos) - 1 else ","]
    piezas += [")"]
    m = MathTex(*piezas, tex_template=myTemplate, font_size=font_size)
    for k, c in enumerate(colores or []):
        if c:
            m[1 + 2*k].set_color(c)
    return m


def hnum(valores):
    """Un vector numérico en horizontal."""
    return hvec([str(x) for x in valores], font_size=F_NUM)


def comps(v):
    """Las componentes de un vector horizontal (hvec)."""
    return [v[1 + 2*k] for k in range((len(v) - 2)//2)]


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


def franja_comp(c, color=COLOR_ESCALAR):
    """Franja translúcida sobre una componente de un vector en horizontal."""
    return Rectangle(width=c.width + 0.25, height=c.height + 0.3, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to(c)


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
    """Panel de herramientas (V06, L02-V06, L02-V07, L03-V02): a la izquierda, las dos reglas ya demostradas; a la
    derecha, la definición del producto de matrices. Cada uso se cuenta con una insignia y la campanita. Las piezas
    llevan los colores de las letras."""
    def __init__(self, escena, y_sup=2.95, font_size=30):
        self.escena, self.usos, self.contadores, self.cajas, self.antes_pista = escena, {}, {}, {}, {}
        self.piezas = {"comp": colorea(tx(COMP, font_size=font_size), C_COMP, 14),
                       "regla": colorea(tx(EV, font_size=font_size), C_EV, 13),
                       "def": colorea(tx(DEFC, font_size=font_size), C_DEFC, 13)}
        titulo = lambda t: Tex(t, font_size=28).set_color(GRAY_B)
        self.izq = VGroup(titulo(tr("Reglas ya demostradas", "Rules already proved")), self.piezas["comp"],
                          self.piezas["regla"]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(LEFT, buff=0.35)
        self.der = VGroup(titulo(tr("Definición del producto", "Definition of the product")),
                          self.piezas["def"]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=1.0)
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
            self.cajas[c] = marco(self.piezas[c]).stretch_to_fit_height(self.piezas[c].height + 0.14)
            self.antes_pista[c] = self.piezas[c].copy()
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


def sin_parentesis(formula, pares, igual):
    """Animaciones con las que el último miembro de la fórmula, sin paréntesis, nace de otro: aparece su igual y cada
    símbolo viaja como copia. pares = [(glifo de origen, glifo de destino)]."""
    g = formula[0]
    return [FadeIn(g[igual]), *[TransformFromCopy(g[o], g[d]) for o, d in pares]]

class L03_V06_NuevasReglasDeReescritura(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        filas = [colorea(tx(T1, font_size=42), C_T1, 19), colorea(tx(T2, font_size=42), C_T2, 19), colorea(tx(T3, font_size=42), C_T3, 27)]
        IG1, IG2 = (6, 6, 8), (14, 14, 20)      # el primer igual y el segundo de cada fila
        PUNTO = (12, 8, 14)                     # el punto del producto punto
        rot = [Tex(t, font_size=30).set_color(GRAY_A) for t in (tr("matriz por vector", "matrix times vector"),
                                                                 tr("vector por matriz", "vector times matrix"),
                                                                 tr("matriz por matriz", "matrix times matrix"))]
        for k, (f, r) in enumerate(zip(filas, rot)):   # alineadas por su primer igual; el rótulo, a la izquierda
            f.move_to([0, 1.5 - 1.5*k, 0]); f.shift((0.2 - f[0][IG1[k]].get_x())*RIGHT)
            r.move_to([0, f.get_y(), 0]).align_to([-6.0, 0, 0], LEFT)
        izq = [VGroup(*f[0][:i]) for f, i in zip(filas, IG1)]                               # la componente de un producto
        der = [VGroup(*f[0][i + 1:j]) for f, i, j in zip(filas, IG1, IG2)]                  # el producto punto
        igual = [f[0][i] for f, i in zip(filas, IG1)]
        SINP = ([(0, 15), (1, 16), (3, 17), (4, 18)], [(1, 15), (2, 16), (4, 17), (5, 18)],
                [(0, 21), (1, 22), (3, 23), (4, 24), (6, 25), (7, 26)])                      # el tercer miembro nace del primero
        
        with self.voiceover(text=tr("""En este vídeo veremos varias expresiones que, desde ahora, escribiremos sin paréntesis.""",
                                    """In this video we will see several expressions that, from now on, we will write without parentheses.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya conocemos tres reglas que se parecen. <bookmark mark='d'/> Cada componente del producto de una matriz por un vector <bookmark mark='p'/> es el producto punto de la fila correspondiente por el vector.""",
                                    """We already know three rules that look alike. <bookmark mark='d'/> Each component of the product of a matrix by a vector <bookmark mark='p'/> is the dot product of the corresponding row and the vector.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(rot[0]), FadeIn(izq[0]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(igual[0]), FadeIn(der[0]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada componente del producto de un vector por una matriz <bookmark mark='p'/> es el producto punto del vector por la columna correspondiente.""",
                                    """Each component of the product of a vector by a matrix <bookmark mark='p'/> is the dot product of the vector and the corresponding column.""")) as tracker:
            self.play(FadeIn(rot[1]), FadeIn(izq[1]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(igual[1]), FadeIn(der[1]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y cada componente del producto de dos matrices <bookmark mark='p'/> es el producto punto de una fila de la primera por una columna de la segunda.""",
                                    """And each component of the product of two matrices <bookmark mark='p'/> is the dot product of a row of the first and a column of the second.""")) as tracker:
            self.play(FadeIn(rot[2]), FadeIn(izq[2]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(igual[2]), FadeIn(der[2]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En las tres, <bookmark mark='i'/> a la izquierda del igual seleccionamos una componente de un producto. <bookmark mark='d'/> A la derecha, los paréntesis dejan juntos dos vectores, <bookmark mark='p'/> y entre ellos escribimos el punto del producto punto.""",
                                    """In all three, <bookmark mark='i'/> on the left of the equals sign we select a component of a product. <bookmark mark='d'/> On the right, the parentheses leave two vectors side by side, <bookmark mark='p'/> and between them we write the dot of the dot product.""")) as tracker:
            self.wait_until_bookmark("i")
            antes = destaca(self, izq, atenua=der, factor=1.12, borde=RIGHT)
            self.wait_until_bookmark("d")
            suelta(self, [*izq, *der], antes)
            antes = destaca(self, der, atenua=izq, factor=1.12, borde=LEFT)
            self.wait_until_bookmark("p")
            self.play(*[Indicate(f[0][k], color=None, scale_factor=3) for f, k in zip(filas, PUNTO)], run_time=1.0)
        self.wait(0.4)
        suelta(self, [*der, *izq], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las dos lecturas dan el mismo resultado. <bookmark mark='s'/> Por eso, desde ahora escribiremos estas expresiones sin paréntesis.""",
                                    """Both readings give the same result. <bookmark mark='s'/> So, from now on, we will write these expressions without parentheses.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[a for f, pares, i in zip(filas, SINP, IG2) for a in sin_parentesis(f, pares, i)], run_time=1.2)
        finales = [VGroup(*f[0][i + 1:]) for f, i in zip(filas, IG2)]
        self.play(*[Create(marco(x)) for x in finales], run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un vector, una matriz y otro vector", "A vector, a matrix and another vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        aB, Bc = por_izq(A_VEC, M_COLS), por(M_COLS, C_VEC)
        assert aB == [1, 4, 6] and Bc == [3, 7] and punto(aB, C_VEC) == punto(A_VEC, Bc) == 17
        na = con_nombre(r"\Vect{a}=", hnum(A_VEC), {0: COLOR_VA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(M_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, ORIGIN)
        VGroup(na, nB, nc).arrange(RIGHT, buff=1.0).move_to([0, 1.55, 0])
        la, lB, lc = na[0][0][0], nB[0][0][0], nc[0][0][0]   # las tres letras
        naB = con_nombre(r"\VM{a}{B}=", hnum(aB), {0: COLOR_VA, 1: COLOR_MB}, 3, [-4.3, -0.6, 0])
        nBc = con_nombre(r"\MV{B}{c}=", vector_col(Bc), {0: COLOR_MB, 1: COLOR_VC}, 3, [-4.3, -2.35, 0])
        fI = colorea(tx(EV_I + r"=1\cdot 1+4\cdot 1+6\cdot 2=17", font_size=40), {1: COLOR_VA, 2: COLOR_MB, 5: COLOR_VC}, 21)
        fD = colorea(tx(EV_D + r"=1\cdot 3+2\cdot 7=17", font_size=40), {0: COLOR_VA, 3: COLOR_MB, 4: COLOR_VC}, 17)
        fI.move_to([0, -0.6, 0]); fI.shift((0.6 - fI[0][6].get_x())*RIGHT)      # alineadas por su primer igual
        fD.move_to([0, -2.35, 0]); fD.shift((0.6 - fD[0][6].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Tomemos este vector, <bookmark mark='m'/> esta matriz <bookmark mark='c'/> y este otro vector.""",
                                    """Take this vector, <bookmark mark='m'/> this matrix <bookmark mark='c'/> and this other vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(na), run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(FadeIn(nB), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nc), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> el vector de la izquierda por la matriz, <bookmark mark='p'/> y calcular después el producto punto del resultado por el vector de la derecha. <bookmark mark='r'/> Obtenemos este número.""",
                                    """We can first multiply <bookmark mark='b'/> the vector on the left by the matrix, <bookmark mark='p'/> and then calculate the dot product of the result and the vector on the right. <bookmark mark='r'/> We get this number.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [la, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(la, 0), (lB, 1)], naB, [2], objeto=naB[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [lc]; antes = destaca(self, letras, factor=1.4)
            self.play(TransformFromCopy(naB[0][0][0], fI[0][1]), TransformFromCopy(naB[0][0][1], fI[0][2]), TransformFromCopy(lc, fI[0][5]),
                      *[FadeIn(fI[0][k]) for k in (0, 3, 4, 6)], run_time=0.9)
            suelta(self, letras, antes)
            self.play(FadeIn(fI[0][7:18]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(fI[0][18:]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O podemos multiplicar primero <bookmark mark='m'/> la matriz por el vector de la derecha, <bookmark mark='p'/> y calcular después el producto punto del vector de la izquierda por el resultado. <bookmark mark='r'/> Obtenemos el mismo número.""",
                                    """Or we can first multiply <bookmark mark='m'/> the matrix by the vector on the right, <bookmark mark='p'/> and then calculate the dot product of the vector on the left and the result. <bookmark mark='r'/> We get the same number.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lB, lc]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lB, 0), (lc, 1)], nBc, [2], objeto=nBc[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [la]; antes = destaca(self, letras, factor=1.4)
            self.play(TransformFromCopy(la, fD[0][0]), TransformFromCopy(nBc[0][0][0], fD[0][3]), TransformFromCopy(nBc[0][0][1], fD[0][4]),
                      *[FadeIn(fD[0][k]) for k in (1, 2, 5, 6)], run_time=0.9)
            suelta(self, letras, antes)
            self.play(FadeIn(fD[0][7:14]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(fD[0][14:]), run_time=0.5)
            self.play(Create(marco(VGroup(*fI[0][19:]))), Create(marco(VGroup(*fD[0][15:]))), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un vector, una matriz y otro vector", "A vector, a matrix and another vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EV, font_size=50), C_EV, 13).move_to([0, 2.2, 0])
        ORD = colorea(tx(ORDV, font_size=32), C_ORDV, 16).move_to([0, 1.45, 0])
        K0 = Linea(EV_D, {0: COLOR_VA, 3: COLOR_MB, 4: COLOR_VC}, 6)
        K1 = Linea(r"=\dotProd{\Vect{a}}{\big(\VectC{B}{1}c_1+\cdots+\VectC{B}{n}c_n\big)}",
                   {1: COLOR_VA, 4: COLOR_MB, 7: COLOR_VC, 8: COLOR_VC, 14: COLOR_MB, 17: COLOR_VC, 18: COLOR_VC}, 20)
        K2 = Linea(r"=\big(\dotProd{\Vect{a}}{\VectCpE*{B}{1}}\big)c_1+\cdots+\big(\dotProd{\Vect{a}}{\VectCpE*{B}{n}}\big)c_n",
                   {2: COLOR_VA, 5: COLOR_MB, 10: COLOR_VC, 11: COLOR_VC, 18: COLOR_VA, 21: COLOR_MB, 26: COLOR_VC, 27: COLOR_VC}, 28)
        K3 = Linea(r"=\elemRp*{\VM{a}{B}}{1}c_1+\cdots+\elemRp*{\VM{a}{B}}{n}c_n",
                   {2: COLOR_VA, 3: COLOR_MB, 7: COLOR_VC, 8: COLOR_VC, 15: COLOR_VA, 16: COLOR_MB, 20: COLOR_VC, 21: COLOR_VC}, 22)
        K4 = Linea("=" + EV_I, {2: COLOR_VA, 3: COLOR_MB, 6: COLOR_VC}, 7)
        cadena = [K0, K1, K2, K3, K4]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85, x_izq=-6.7)
        rk = rotulos_cadena([tr("definición de matriz por vector", "definition of matrix times vector"),
                             tr("el producto punto es lineal", "the dot product is linear"),
                             tr("componentes de vector por matriz", "components of vector times matrix"),
                             tr("definición del producto punto", "definition of the dot product")], cadena)
        # K0 -> K1 (definición de matriz por vector): el vector, el punto y los paréntesis se quedan; B y c viajan a los dos sumandos
        f01, m01 = [(0, 1), (1, 2), (2, 3), (5, 19)], [(3, 4), (3, 14), (4, 7), (4, 17)]
        a01 = [5, 6, 8, 9, 10, 11, 12, 13, 15, 16, 18]
        # K1 -> K2 (linealidad del producto punto): los sumandos se quedan; el vector y el punto viajan a cada uno, con paréntesis nuevos
        f12 = [(4, 5), (5, 6), (6, 7), (7, 10), (8, 11), (9, 12), (10, 13), (11, 14), (12, 15), (13, 16), (14, 21), (15, 22), (16, 23), (17, 26), (18, 27)]
        m12, a12 = [(1, 2), (1, 18), (2, 3), (2, 19)], [1, 4, 8, 9, 17, 20, 24, 25]
        # K2 -> K3 (componentes de vector por matriz): los coeficientes y los signos se quedan; cada producto punto pasa a ser una componente
        f23 = [(10, 7), (11, 8), (12, 9), (13, 10), (14, 11), (15, 12), (16, 13), (26, 20), (27, 21)]
        m23 = [(1, 1), (2, 2), (5, 3), (9, 4), (6, 5), (7, 6), (17, 14), (18, 15), (21, 16), (25, 17), (22, 18), (23, 19)]
        # K3 -> K4 (definición del producto punto, de derecha a izquierda): los dos sumandos se reúnen en un producto punto
        m34 = [(1, 1), (14, 1), (2, 2), (15, 2), (3, 3), (16, 3), (4, 4), (17, 4), (7, 6), (20, 6)]
        
        with self.voiceover(text=tr("""Veamos que esto ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, en este producto de un vector, una matriz y otro vector, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this always happens. <bookmark mark='e'/> We want to prove that, in this product of a vector, a matrix and another vector, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(0, 9), (3, 12)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Partimos del lado derecho. <bookmark mark='a'/> Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de las columnas de la matriz.""",
                                    """We start from the right-hand side. <bookmark mark='a'/> By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of the columns of the matrix.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][7 + k], K0.g[k]) for k in range(6)], run_time=0.9)
            entera(self, K0)
            self.wait_until_bookmark("a")
            nace_l(self, K0, K1, f01, m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.2, tenue=True)
            entera(self, K1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto punto es lineal en el segundo vector, <bookmark mark='l2'/> se distribuye entre los sumandos, <bookmark mark='c'/> y cada coeficiente queda fuera de su producto punto.""",
                                    """Since the dot product is linear in the second vector, <bookmark mark='l2'/> it distributes over the terms of the sum, <bookmark mark='c'/> and each coefficient stays outside its dot product.""")) as tracker:
            nace_l(self, K1, K2, f12, m12, a12, marca="l2", extra=[FadeIn(rk[1])], t_moviles=1.2, tenue=True)
            entera(self, K2)
            self.wait_until_bookmark("c")
            coefs = [VGroup(K2.g[10], K2.g[11]), VGroup(K2.g[26], K2.g[27])]
            antes = destaca(self, coefs, factor=1.3, borde=LEFT)
        self.wait(0.4)
        suelta(self, coefs, antes)
        self.wait(0.5)
        
        # se señalan los dos productos punto de la línea antes del paso que los reescribe
        prods = [VGroup(*K2.g[1:10]), VGroup(*K2.g[17:26])]
        resto = [K2.g[k] for k in (0, 10, 11, 12, 13, 14, 15, 16, 26, 27)]
        antes = destaca(self, prods, atenua=resto, factor=1.06)
        with self.voiceover(text=tr("""Ya sabemos que el producto punto del vector por una columna de la matriz <bookmark mark='l3'/> es la componente correspondiente del producto del vector por la matriz.""",
                                    """We already know that the dot product of the vector and a column of the matrix <bookmark mark='l3'/> is the corresponding component of the product of the vector by the matrix.""")) as tracker:
            self.wait(1.2)
            suelta(self, [*prods, *resto], antes)
            nace_l(self, K2, K3, f23, m23, [], marca="l3", extra=[FadeIn(rk[2])], t_moviles=1.2, tenue=True)
            entera(self, K3)
        self.wait(0.8)
        
        comp3 = [VGroup(*K3.g[1:7]), VGroup(*K3.g[14:20])]
        coef3 = [VGroup(K3.g[7], K3.g[8]), VGroup(K3.g[20], K3.g[21])]
        antes = destaca(self, comp3, atenua=coef3, factor=1.08, borde=RIGHT)
        with self.voiceover(text=tr("""Tenemos así las componentes de un vector <bookmark mark='o'/> multiplicadas por las de otro, y sumadas. <bookmark mark='d'/> Por la definición del producto punto, <bookmark mark='l4'/> es el producto punto de esos dos vectores.""",
                                    """So we have the components of one vector <bookmark mark='o'/> multiplied by those of another, and added up. <bookmark mark='d'/> By the definition of the dot product, <bookmark mark='l4'/> this is the dot product of those two vectors.""")) as tracker:
            self.wait_until_bookmark("o")
            suelta(self, [*comp3, *coef3], antes)
            antes = destaca(self, coef3, atenua=comp3, factor=1.3, borde=LEFT)
            self.wait_until_bookmark("d")
            suelta(self, [*coef3, *comp3], antes)
            nace_l(self, K3, K4, [], m34, [5], marca="l4", extra=[FadeIn(rk[3])], t_moviles=1.2)
            entera(self, K4)
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [K0.tex, VGroup(*K4.g[1:])]
        antes = destaca(self, ext, factor=1.15, borde=LEFT)
        with self.voiceover(text=tr("""Así pues, en este producto <bookmark mark='e'/> podemos desplazar los paréntesis.""",
                                    """So, in this product, <bookmark mark='e'/> we can move the parentheses.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un vector y dos matrices", "A vector and two matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        aA, AB_COLS = por_izq(A_VEC, M_COLS), producto(M_COLS, N_COLS)
        aAB = por_izq(aA, N_COLS)
        assert aAB == por_izq(A_VEC, AB_COLS) == [17, 10] and N_COLS[0] == C_VEC and aAB[0] == punto(aA, C_VEC)
        na = con_nombre(r"\Vect{a}=", hnum(A_VEC), {0: COLOR_VA}, 2, ORIGIN)
        nA = con_nombre(r"\Mat{A}=", matriz(M_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(N_COLS), {0: COLOR_MB}, 2, ORIGIN)
        VGroup(na, nA, nB).arrange(RIGHT, buff=1.0).move_to([0, 1.55, 0])
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, nB.get_center())   # el vector de la escena 2, donde irá B
        la, lA, lB = na[0][0][0], nA[0][0][0], nB[0][0][0]
        naA = con_nombre(r"\VM{a}{A}=", hnum(aA), {0: COLOR_VA, 1: COLOR_MA}, 3, [-3.5, -0.6, 0])
        nI = con_nombre(r"(\VM{a}{A})\Mat{B}=", hnum(aAB), {1: COLOR_VA, 2: COLOR_MA, 4: COLOR_MB}, 6, [-3.5, -2.4, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, [3.5, -0.6, 0])
        nD = con_nombre(r"\Vect{a}(\MN{A}{B})=", hnum(aAB), {0: COLOR_VA, 2: COLOR_MA, 3: COLOR_MB}, 6, [3.5, -2.4, 0])
        
        with self.voiceover(text=tr("""Cambiemos ahora el segundo vector <bookmark mark='t'/> por otra matriz.""",
                                    """Let us now replace the second vector <bookmark mark='t'/> with another matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(na), FadeIn(nA), FadeIn(nc), run_time=1)
            self.wait_until_bookmark("t")
            self.play(FadeTransform(nc, nB), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> el vector por la primera matriz, <bookmark mark='a'/> y después el resultado por la segunda.""",
                                    """We can first multiply <bookmark mark='b'/> the vector by the first matrix, <bookmark mark='a'/> and then the result by the second.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [la, lA]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(la, 0), (lA, 1)], naA, [2], objeto=naA[1], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("a")
            letras = [lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(naA[0][0][0], 1), (naA[0][0][1], 2), (lB, 4)], nI, [0, 3, 5], objeto=nI[1])
            suelta(self, letras, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O multiplicar primero <bookmark mark='m'/> las dos matrices, <bookmark mark='p'/> y después el vector por su producto. <bookmark mark='r'/> Obtenemos el mismo vector.""",
                                    """Or first multiply <bookmark mark='m'/> the two matrices, <bookmark mark='p'/> and then the vector by their product. <bookmark mark='r'/> We get the same vector.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [la]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(la, 0), (nAB[0][0][0], 2), (nAB[0][0][1], 3)], nD, [1, 4, 5], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nD[1]), run_time=0.5)
            marcos = [marco(nI[1]), marco(nD[1])]
            self.play(*[Create(m_) for m_ in marcos], run_time=0.6)
        self.wait(1.0)
        self.play(*[FadeOut(m_) for m_ in marcos], run_time=0.4)
        
        # la idea de la demostración, en el ejemplo: componente a componente, lo que ya se ha visto con dos vectores
        frB = [franja_columna(nB[1], j) for j in range(2)]
        frR = [VGroup(franja_comp(comps(nI[1])[j]), franja_comp(comps(nD[1])[j])) for j in range(2)]
        with self.voiceover(text=tr("""La primera columna de la segunda matriz es el vector de antes. <bookmark mark='g'/> Y la primera componente del resultado es el número que obtuvimos con él.""",
                                    """The first column of the second matrix is the vector from before. <bookmark mark='g'/> And the first component of the result is the number we got with it.""")) as tracker:
            self.play(FadeIn(frB[0]), run_time=0.3)
            self.wait_until_bookmark("g")
            self.play(FadeIn(frR[0]), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Del mismo modo, la segunda componente <bookmark mark='s'/> sale de la segunda columna.""",
                                    """In the same way, the second component <bookmark mark='s'/> comes from the second column.""")) as tracker:
            self.play(ReplacementTransform(frR[0], frR[1]), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(ReplacementTransform(frB[0], frB[1]), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(frB[1]), FadeOut(frR[1]), run_time=0.3)
        self.wait(0.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un vector y dos matrices", "A vector and two matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = colorea(tx(EM, font_size=44), C_EM, 11).move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles
        ORD = colorea(tx(ORDM, font_size=28), C_ORDM, 18).move_to([0, 1.3, 0])
        S0 = Linea(r"\elemR{\big((\VM{a}{A})\Mat{B}\big)}{j}", {2: COLOR_VA, 3: COLOR_MA, 5: COLOR_MB}, 9, 44)
        S1 = Linea(r"=\dotProd{(\VM{a}{A})}{\VectCpE*{B}{j}}", {2: COLOR_VA, 3: COLOR_MA, 7: COLOR_MB}, 11, 44)
        S2 = Linea(r"=\dotProd{\Vect{a}}{\big(\Mat{A}\VectCpE*{B}{j}\big)}", {1: COLOR_VA, 4: COLOR_MA, 6: COLOR_MB}, 11, 44)
        S3 = Linea(r"=\dotProd{\Vect{a}}{\big(\elemRp*{\MN{A}{B}}{j}\big)}", {1: COLOR_VA, 5: COLOR_MA, 6: COLOR_MB}, 11, 44)
        S4 = Linea(r"=\elemR{\big(\Vect{a}(\MN{A}{B})\big)}{j}", {2: COLOR_VA, 4: COLOR_MA, 5: COLOR_MB}, 10, 44)
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.45, salto=0.75)
        # S0 -> S1 (componentes de vector por matriz): el vector a A y la matriz B se quedan; el selector y los paréntesis de fuera pasan a B, y aparece el punto
        f01, m01, a01 = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 7)], [(0, 6), (6, 10), (7, 8), (8, 9)], [5]
        # S1 -> S2 (la regla recién demostrada): la columna de B se queda; el punto y los paréntesis se desplazan
        f12, m12 = [(6, 5), (7, 6), (8, 7), (9, 8), (10, 9)], [(2, 1), (5, 2), (1, 3), (3, 4), (4, 10)]
        # S2 -> S3 (definición del producto, de derecha a izquierda): el vector, el punto y los paréntesis de fuera se quedan; el selector sale de los de dentro
        f23, m23 = [(1, 1), (2, 2), (3, 3), (10, 10)], [(5, 4), (4, 5), (6, 6), (9, 7), (7, 8), (8, 9)]
        # S3 -> S4 (componentes de vector por matriz, de derecha a izquierda): el vector y el producto A B se quedan; el selector sale y el punto desaparece
        f34, m34 = [(1, 2), (4, 3), (5, 4), (6, 5), (7, 6)], [(3, 1), (10, 7), (8, 8), (9, 9)]
        
        with self.voiceover(text=tr("""Veamos que esto también ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, al multiplicar un vector por dos matrices, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this, too, always happens. <bookmark mark='e'/> We want to prove that, when we multiply a vector by two matrices, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(0, 7), (3, 10)])
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente
        lados = [VGroup(*E[0][0:5]), VGroup(*E[0][6:11])]
        antes = destaca(self, lados, factor=1.12)
        with self.voiceover(text=tr("""A cada lado del igual hay un vector. <bookmark mark='c'/> Para demostrar que los dos vectores son iguales, veremos que lo son componente a componente.""",
                                    """There is a vector on each side of the equals sign. <bookmark mark='c'/> To prove that the two vectors are equal, we will show that they are equal component by component.""")) as tracker:
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con dos reglas ya demostradas. <bookmark mark='r1'/> Cada componente del producto de un vector por una matriz es un producto punto. <bookmark mark='r2'/> Y en el producto que acabamos de ver podemos desplazar los paréntesis. <bookmark mark='d1'/> Contamos también con la definición del producto de matrices.""",
                                    """We can use two rules we have already proved. <bookmark mark='r1'/> Each component of the product of a vector by a matrix is a dot product. <bookmark mark='r2'/> And in the product we have just seen, we can move the parentheses. <bookmark mark='d1'/> We can also use the definition of the matrix product.""")) as tracker:
            self.play(FadeIn(panel.izq[0]), run_time=0.5)
            self.wait_until_bookmark("r1")
            self.play(FadeIn(panel.piezas["comp"]), run_time=0.5)
            self.play(panel.enciende("comp"))
            self.wait_until_bookmark("r2")
            self.play(FadeIn(panel.piezas["regla"]), run_time=0.5)
            self.play(panel.enciende("regla"))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("def"))
        self.wait(0.8)
        
        # la pista ya está en el panel: una sola pausa
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\VM{a}{A})\Mat{B}=\Vect{a}(\MN{A}{B})$.",
                                             r"Prove that $(\VM{a}{A})\Mat{B}=\Vect{a}(\MN{A}{B})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que, al multiplicar un vector por dos matrices, podemos desplazar los paréntesis.",
                                                 "Pause the video and try to prove that, when we multiply a vector by two matrices, we can move the parentheses."),
                               al_invitar=lambda: panel.pista("comp", "regla", "def"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> El producto que hay entre paréntesis es un vector. <bookmark mark='v'/> Por eso, esa componente <bookmark mark='l1'/> es el producto punto de ese vector por la columna correspondiente de la segunda matriz.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> The product inside the parentheses is a vector. <bookmark mark='v'/> So that component <bookmark mark='l1'/> is the dot product of that vector and the corresponding column of the second matrix.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], S0.g[1 + k]) for k in range(5)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 6, 7, 8)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            vec = [VGroup(*S0.g[1:5])]; resto = [S0.g[k] for k in (0, 5, 6, 7, 8)]
            antes = destaca(self, vec, atenua=resto, factor=1.15)
            self.wait_until_bookmark("v")
            suelta(self, [*vec, *resto], antes)
            paso(self, panel, "comp", S0, S1, f01, m01, a01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La columna que hemos seleccionado es otro vector. <bookmark mark='v'/> Por la regla que acabamos de demostrar, <bookmark mark='l2'/> podemos desplazar los paréntesis.""",
                                    """The column we have selected is another vector. <bookmark mark='v'/> By the rule we have just proved, <bookmark mark='l2'/> we can move the parentheses.""")) as tracker:
            col = [VGroup(*S1.g[6:11])]; resto = [S1.g[k] for k in (1, 2, 3, 4, 5)]
            antes = destaca(self, col, atenua=resto, factor=1.15, borde=LEFT)
            self.wait_until_bookmark("v")
            suelta(self, [*col, *resto], antes)
            paso(self, panel, "regla", S1, S2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='l3'/> lo que hay ahora entre paréntesis es esa misma columna del producto de las dos matrices.""",
                                    """By the definition of the matrix product, <bookmark mark='l3'/> what is now inside the parentheses is that same column of the product of the two matrices.""")) as tracker:
            paso(self, panel, "def", S2, S3, f23, m23, marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el producto punto de un vector por una columna de una matriz <bookmark mark='l4'/> es la componente correspondiente de su producto. Hemos llegado al lado derecho.""",
                                    """And the dot product of a vector and a column of a matrix <bookmark mark='l4'/> is the corresponding component of their product. We have reached the right-hand side.""")) as tracker:
            paso(self, panel, "comp", S3, S4, f34, m34, marca="l4")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [S0.tex, VGroup(*S4.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, los dos vectores son iguales: <bookmark mark='e'/> al multiplicar un vector por dos matrices podemos desplazar los paréntesis.""",
                                    """So the two vectors are equal: <bookmark mark='e'/> when we multiply a vector by two matrices, we can move the parentheses.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R1 = colorea(tx(EV + r"=\Vect{a}\Mat{B}\Vect{c}", font_size=54), {**C_EV, 14: COLOR_VA, 15: COLOR_MB, 16: COLOR_VC}, 17)
        R2 = colorea(tx(EM + r"=\Vect{a}\Mat{A}\Mat{B}", font_size=54), {**C_EM, 12: COLOR_VA, 13: COLOR_MA, 14: COLOR_MB}, 15)
        for R, k, y in ((R1, 13, 1.1), (R2, 11, -1.1)):   # alineadas por su último igual
            R.move_to([0, y, 0]); R.shift((1.9 - R[0][k].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Como podemos desplazar los paréntesis sin cambiar el resultado, desde ahora no los escribiremos. <bookmark mark='a'/> Así escribiremos el producto de un vector, una matriz y otro vector, <bookmark mark='b'/> y así el de un vector por dos matrices.""",
                                    """Since we can move the parentheses without changing the result, from now on we will not write them. <bookmark mark='a'/> This is how we will write the product of a vector, a matrix and another vector, <bookmark mark='b'/> and this, the product of a vector by two matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(R1[0][:13]), FadeIn(R2[0][:11]), run_time=1)
            self.wait_until_bookmark("a")
            self.play(*sin_parentesis(R1, [(7, 14), (10, 15), (11, 16)], 13), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(*sin_parentesis(R2, [(6, 12), (8, 13), (9, 14)], 11), run_time=1.0)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En la primera fila, con paréntesis <bookmark mark='p'/> hay dos vectores juntos, y por eso escribimos el punto. <bookmark mark='s'/> Sin paréntesis, entre los dos vectores está la matriz, y la expresión no lleva punto.""",
                                    """In the first row, with parentheses, <bookmark mark='p'/> there are two vectors side by side, and that is why we write the dot. <bookmark mark='s'/> Without parentheses, the matrix is between the two vectors, and the expression has no dot.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(Indicate(R1[0][4], color=None, scale_factor=3), Indicate(R1[0][8], color=None, scale_factor=3), run_time=1.2)
            self.wait_until_bookmark("s")
            final = [VGroup(*R1[0][14:])]; resto = [VGroup(*R1[0][:13])]
            antes = destaca(self, final, atenua=resto, factor=1.3, borde=LEFT)
        self.wait(0.8)
        suelta(self, [*final, *resto], antes)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = VGroup(colorea(tx(r"\elemL{\MV{A}{b}}{i}", font_size=48), {2: COLOR_MA, 3: COLOR_VA}, 4),
                    colorea(tx(r"\elemR{\VM{a}{B}}{j}", font_size=48), {0: COLOR_VA, 1: COLOR_MB}, 4),
                    colorea(tx(r"\elemLR{\MN{A}{B}}{i}{j}", font_size=48), {2: COLOR_MA, 3: COLOR_MB}, 6)).arrange(RIGHT, buff=1.2)
        f2 = colorea(tx(EV + r"=\Vect{a}\Mat{B}\Vect{c}", font_size=48), {**C_EV, 14: COLOR_VA, 15: COLOR_MB, 16: COLOR_VC}, 17)
        f3 = colorea(tx(EM + r"=\Vect{a}\Mat{A}\Mat{B}", font_size=48), {**C_EM, 12: COLOR_VA, 13: COLOR_MA, 14: COLOR_MB}, 15)
        rotulos = [tr("componente de un producto o producto punto: sin paréntesis", "component of a product or dot product: no parentheses"),
                   tr("sin paréntesis y sin punto", "no parentheses and no dot"),
                   tr("sin paréntesis", "no parentheses")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36).set_color(GRAY_A)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> Estas tres expresiones se escriben sin paréntesis. Leídas como una componente de un producto o como un producto punto, dan el mismo resultado.""",
                                    """Let us sum up. <bookmark mark='a'/> These three expressions are written without parentheses. Read as a component of a product or as a dot product, they give the same result.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el producto de un vector, una matriz y otro vector <bookmark mark='b'/> podemos desplazar los paréntesis, así que lo escribimos sin paréntesis y sin punto.""",
                                    """In the product of a vector, a matrix and another vector, <bookmark mark='b'/> we can move the parentheses, so we write it without parentheses and without a dot.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y en el producto de un vector por dos matrices <bookmark mark='c'/> también podemos desplazarlos, y tampoco los escribimos.""",
                                    """And in the product of a vector by two matrices <bookmark mark='c'/> we can also move them, so we do not write them either.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo calcularemos la transpuesta de un producto de matrices.""",
                                    """In the next video we will calculate the transpose of a product of matrices.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V06_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V06_E01_DosLecturas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        filas = [colorea(tx(T1, font_size=42), C_T1, 19), colorea(tx(T2, font_size=42), C_T2, 19), colorea(tx(T3, font_size=42), C_T3, 27)]
        IG1, IG2 = (6, 6, 8), (14, 14, 20)      # el primer igual y el segundo de cada fila
        PUNTO = (12, 8, 14)                     # el punto del producto punto
        rot = [Tex(t, font_size=30).set_color(GRAY_A) for t in (tr("matriz por vector", "matrix times vector"),
                                                                 tr("vector por matriz", "vector times matrix"),
                                                                 tr("matriz por matriz", "matrix times matrix"))]
        for k, (f, r) in enumerate(zip(filas, rot)):   # alineadas por su primer igual; el rótulo, a la izquierda
            f.move_to([0, 1.5 - 1.5*k, 0]); f.shift((0.2 - f[0][IG1[k]].get_x())*RIGHT)
            r.move_to([0, f.get_y(), 0]).align_to([-6.0, 0, 0], LEFT)
        izq = [VGroup(*f[0][:i]) for f, i in zip(filas, IG1)]                               # la componente de un producto
        der = [VGroup(*f[0][i + 1:j]) for f, i, j in zip(filas, IG1, IG2)]                  # el producto punto
        igual = [f[0][i] for f, i in zip(filas, IG1)]
        SINP = ([(0, 15), (1, 16), (3, 17), (4, 18)], [(1, 15), (2, 16), (4, 17), (5, 18)],
                [(0, 21), (1, 22), (3, 23), (4, 24), (6, 25), (7, 26)])                      # el tercer miembro nace del primero
        
        with self.voiceover(text=tr("""En este vídeo veremos varias expresiones que, desde ahora, escribiremos sin paréntesis.""",
                                    """In this video we will see several expressions that, from now on, we will write without parentheses.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya conocemos tres reglas que se parecen. <bookmark mark='d'/> Cada componente del producto de una matriz por un vector <bookmark mark='p'/> es el producto punto de la fila correspondiente por el vector.""",
                                    """We already know three rules that look alike. <bookmark mark='d'/> Each component of the product of a matrix by a vector <bookmark mark='p'/> is the dot product of the corresponding row and the vector.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(rot[0]), FadeIn(izq[0]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(igual[0]), FadeIn(der[0]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada componente del producto de un vector por una matriz <bookmark mark='p'/> es el producto punto del vector por la columna correspondiente.""",
                                    """Each component of the product of a vector by a matrix <bookmark mark='p'/> is the dot product of the vector and the corresponding column.""")) as tracker:
            self.play(FadeIn(rot[1]), FadeIn(izq[1]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(igual[1]), FadeIn(der[1]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y cada componente del producto de dos matrices <bookmark mark='p'/> es el producto punto de una fila de la primera por una columna de la segunda.""",
                                    """And each component of the product of two matrices <bookmark mark='p'/> is the dot product of a row of the first and a column of the second.""")) as tracker:
            self.play(FadeIn(rot[2]), FadeIn(izq[2]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(igual[2]), FadeIn(der[2]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En las tres, <bookmark mark='i'/> a la izquierda del igual seleccionamos una componente de un producto. <bookmark mark='d'/> A la derecha, los paréntesis dejan juntos dos vectores, <bookmark mark='p'/> y entre ellos escribimos el punto del producto punto.""",
                                    """In all three, <bookmark mark='i'/> on the left of the equals sign we select a component of a product. <bookmark mark='d'/> On the right, the parentheses leave two vectors side by side, <bookmark mark='p'/> and between them we write the dot of the dot product.""")) as tracker:
            self.wait_until_bookmark("i")
            antes = destaca(self, izq, atenua=der, factor=1.12, borde=RIGHT)
            self.wait_until_bookmark("d")
            suelta(self, [*izq, *der], antes)
            antes = destaca(self, der, atenua=izq, factor=1.12, borde=LEFT)
            self.wait_until_bookmark("p")
            self.play(*[Indicate(f[0][k], color=None, scale_factor=3) for f, k in zip(filas, PUNTO)], run_time=1.0)
        self.wait(0.4)
        suelta(self, [*der, *izq], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las dos lecturas dan el mismo resultado. <bookmark mark='s'/> Por eso, desde ahora escribiremos estas expresiones sin paréntesis.""",
                                    """Both readings give the same result. <bookmark mark='s'/> So, from now on, we will write these expressions without parentheses.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[a for f, pares, i in zip(filas, SINP, IG2) for a in sin_parentesis(f, pares, i)], run_time=1.2)
        finales = [VGroup(*f[0][i + 1:]) for f, i in zip(filas, IG2)]
        self.play(*[Create(marco(x)) for x in finales], run_time=0.6)
        self.wait(1.5)

class L03_V06_E02_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un vector, una matriz y otro vector", "A vector, a matrix and another vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        aB, Bc = por_izq(A_VEC, M_COLS), por(M_COLS, C_VEC)
        assert aB == [1, 4, 6] and Bc == [3, 7] and punto(aB, C_VEC) == punto(A_VEC, Bc) == 17
        na = con_nombre(r"\Vect{a}=", hnum(A_VEC), {0: COLOR_VA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(M_COLS), {0: COLOR_MB}, 2, ORIGIN)
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, ORIGIN)
        VGroup(na, nB, nc).arrange(RIGHT, buff=1.0).move_to([0, 1.55, 0])
        la, lB, lc = na[0][0][0], nB[0][0][0], nc[0][0][0]   # las tres letras
        naB = con_nombre(r"\VM{a}{B}=", hnum(aB), {0: COLOR_VA, 1: COLOR_MB}, 3, [-4.3, -0.6, 0])
        nBc = con_nombre(r"\MV{B}{c}=", vector_col(Bc), {0: COLOR_MB, 1: COLOR_VC}, 3, [-4.3, -2.35, 0])
        fI = colorea(tx(EV_I + r"=1\cdot 1+4\cdot 1+6\cdot 2=17", font_size=40), {1: COLOR_VA, 2: COLOR_MB, 5: COLOR_VC}, 21)
        fD = colorea(tx(EV_D + r"=1\cdot 3+2\cdot 7=17", font_size=40), {0: COLOR_VA, 3: COLOR_MB, 4: COLOR_VC}, 17)
        fI.move_to([0, -0.6, 0]); fI.shift((0.6 - fI[0][6].get_x())*RIGHT)      # alineadas por su primer igual
        fD.move_to([0, -2.35, 0]); fD.shift((0.6 - fD[0][6].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Tomemos este vector, <bookmark mark='m'/> esta matriz <bookmark mark='c'/> y este otro vector.""",
                                    """Take this vector, <bookmark mark='m'/> this matrix <bookmark mark='c'/> and this other vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(na), run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(FadeIn(nB), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nc), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> el vector de la izquierda por la matriz, <bookmark mark='p'/> y calcular después el producto punto del resultado por el vector de la derecha. <bookmark mark='r'/> Obtenemos este número.""",
                                    """We can first multiply <bookmark mark='b'/> the vector on the left by the matrix, <bookmark mark='p'/> and then calculate the dot product of the result and the vector on the right. <bookmark mark='r'/> We get this number.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [la, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(la, 0), (lB, 1)], naB, [2], objeto=naB[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [lc]; antes = destaca(self, letras, factor=1.4)
            self.play(TransformFromCopy(naB[0][0][0], fI[0][1]), TransformFromCopy(naB[0][0][1], fI[0][2]), TransformFromCopy(lc, fI[0][5]),
                      *[FadeIn(fI[0][k]) for k in (0, 3, 4, 6)], run_time=0.9)
            suelta(self, letras, antes)
            self.play(FadeIn(fI[0][7:18]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(fI[0][18:]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O podemos multiplicar primero <bookmark mark='m'/> la matriz por el vector de la derecha, <bookmark mark='p'/> y calcular después el producto punto del vector de la izquierda por el resultado. <bookmark mark='r'/> Obtenemos el mismo número.""",
                                    """Or we can first multiply <bookmark mark='m'/> the matrix by the vector on the right, <bookmark mark='p'/> and then calculate the dot product of the vector on the left and the result. <bookmark mark='r'/> We get the same number.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lB, lc]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lB, 0), (lc, 1)], nBc, [2], objeto=nBc[1])
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [la]; antes = destaca(self, letras, factor=1.4)
            self.play(TransformFromCopy(la, fD[0][0]), TransformFromCopy(nBc[0][0][0], fD[0][3]), TransformFromCopy(nBc[0][0][1], fD[0][4]),
                      *[FadeIn(fD[0][k]) for k in (1, 2, 5, 6)], run_time=0.9)
            suelta(self, letras, antes)
            self.play(FadeIn(fD[0][7:14]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(fD[0][14:]), run_time=0.5)
            self.play(Create(marco(VGroup(*fI[0][19:]))), Create(marco(VGroup(*fD[0][15:]))), run_time=0.6)
        self.wait(1.5)

class L03_V06_E03_VectorMatrizVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un vector, una matriz y otro vector", "A vector, a matrix and another vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = colorea(tx(EV, font_size=50), C_EV, 13).move_to([0, 2.2, 0])
        ORD = colorea(tx(ORDV, font_size=32), C_ORDV, 16).move_to([0, 1.45, 0])
        K0 = Linea(EV_D, {0: COLOR_VA, 3: COLOR_MB, 4: COLOR_VC}, 6)
        K1 = Linea(r"=\dotProd{\Vect{a}}{\big(\VectC{B}{1}c_1+\cdots+\VectC{B}{n}c_n\big)}",
                   {1: COLOR_VA, 4: COLOR_MB, 7: COLOR_VC, 8: COLOR_VC, 14: COLOR_MB, 17: COLOR_VC, 18: COLOR_VC}, 20)
        K2 = Linea(r"=\big(\dotProd{\Vect{a}}{\VectCpE*{B}{1}}\big)c_1+\cdots+\big(\dotProd{\Vect{a}}{\VectCpE*{B}{n}}\big)c_n",
                   {2: COLOR_VA, 5: COLOR_MB, 10: COLOR_VC, 11: COLOR_VC, 18: COLOR_VA, 21: COLOR_MB, 26: COLOR_VC, 27: COLOR_VC}, 28)
        K3 = Linea(r"=\elemRp*{\VM{a}{B}}{1}c_1+\cdots+\elemRp*{\VM{a}{B}}{n}c_n",
                   {2: COLOR_VA, 3: COLOR_MB, 7: COLOR_VC, 8: COLOR_VC, 15: COLOR_VA, 16: COLOR_MB, 20: COLOR_VC, 21: COLOR_VC}, 22)
        K4 = Linea("=" + EV_I, {2: COLOR_VA, 3: COLOR_MB, 6: COLOR_VC}, 7)
        cadena = [K0, K1, K2, K3, K4]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85, x_izq=-6.7)
        rk = rotulos_cadena([tr("definición de matriz por vector", "definition of matrix times vector"),
                             tr("el producto punto es lineal", "the dot product is linear"),
                             tr("componentes de vector por matriz", "components of vector times matrix"),
                             tr("definición del producto punto", "definition of the dot product")], cadena)
        # K0 -> K1 (definición de matriz por vector): el vector, el punto y los paréntesis se quedan; B y c viajan a los dos sumandos
        f01, m01 = [(0, 1), (1, 2), (2, 3), (5, 19)], [(3, 4), (3, 14), (4, 7), (4, 17)]
        a01 = [5, 6, 8, 9, 10, 11, 12, 13, 15, 16, 18]
        # K1 -> K2 (linealidad del producto punto): los sumandos se quedan; el vector y el punto viajan a cada uno, con paréntesis nuevos
        f12 = [(4, 5), (5, 6), (6, 7), (7, 10), (8, 11), (9, 12), (10, 13), (11, 14), (12, 15), (13, 16), (14, 21), (15, 22), (16, 23), (17, 26), (18, 27)]
        m12, a12 = [(1, 2), (1, 18), (2, 3), (2, 19)], [1, 4, 8, 9, 17, 20, 24, 25]
        # K2 -> K3 (componentes de vector por matriz): los coeficientes y los signos se quedan; cada producto punto pasa a ser una componente
        f23 = [(10, 7), (11, 8), (12, 9), (13, 10), (14, 11), (15, 12), (16, 13), (26, 20), (27, 21)]
        m23 = [(1, 1), (2, 2), (5, 3), (9, 4), (6, 5), (7, 6), (17, 14), (18, 15), (21, 16), (25, 17), (22, 18), (23, 19)]
        # K3 -> K4 (definición del producto punto, de derecha a izquierda): los dos sumandos se reúnen en un producto punto
        m34 = [(1, 1), (14, 1), (2, 2), (15, 2), (3, 3), (16, 3), (4, 4), (17, 4), (7, 6), (20, 6)]
        
        with self.voiceover(text=tr("""Veamos que esto ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, en este producto de un vector, una matriz y otro vector, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this always happens. <bookmark mark='e'/> We want to prove that, in this product of a vector, a matrix and another vector, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(0, 9), (3, 12)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Partimos del lado derecho. <bookmark mark='a'/> Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de las columnas de la matriz.""",
                                    """We start from the right-hand side. <bookmark mark='a'/> By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of the columns of the matrix.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][7 + k], K0.g[k]) for k in range(6)], run_time=0.9)
            entera(self, K0)
            self.wait_until_bookmark("a")
            nace_l(self, K0, K1, f01, m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.2, tenue=True)
            entera(self, K1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto punto es lineal en el segundo vector, <bookmark mark='l2'/> se distribuye entre los sumandos, <bookmark mark='c'/> y cada coeficiente queda fuera de su producto punto.""",
                                    """Since the dot product is linear in the second vector, <bookmark mark='l2'/> it distributes over the terms of the sum, <bookmark mark='c'/> and each coefficient stays outside its dot product.""")) as tracker:
            nace_l(self, K1, K2, f12, m12, a12, marca="l2", extra=[FadeIn(rk[1])], t_moviles=1.2, tenue=True)
            entera(self, K2)
            self.wait_until_bookmark("c")
            coefs = [VGroup(K2.g[10], K2.g[11]), VGroup(K2.g[26], K2.g[27])]
            antes = destaca(self, coefs, factor=1.3, borde=LEFT)
        self.wait(0.4)
        suelta(self, coefs, antes)
        self.wait(0.5)
        
        # se señalan los dos productos punto de la línea antes del paso que los reescribe
        prods = [VGroup(*K2.g[1:10]), VGroup(*K2.g[17:26])]
        resto = [K2.g[k] for k in (0, 10, 11, 12, 13, 14, 15, 16, 26, 27)]
        antes = destaca(self, prods, atenua=resto, factor=1.06)
        with self.voiceover(text=tr("""Ya sabemos que el producto punto del vector por una columna de la matriz <bookmark mark='l3'/> es la componente correspondiente del producto del vector por la matriz.""",
                                    """We already know that the dot product of the vector and a column of the matrix <bookmark mark='l3'/> is the corresponding component of the product of the vector by the matrix.""")) as tracker:
            self.wait(1.2)
            suelta(self, [*prods, *resto], antes)
            nace_l(self, K2, K3, f23, m23, [], marca="l3", extra=[FadeIn(rk[2])], t_moviles=1.2, tenue=True)
            entera(self, K3)
        self.wait(0.8)
        
        comp3 = [VGroup(*K3.g[1:7]), VGroup(*K3.g[14:20])]
        coef3 = [VGroup(K3.g[7], K3.g[8]), VGroup(K3.g[20], K3.g[21])]
        antes = destaca(self, comp3, atenua=coef3, factor=1.08, borde=RIGHT)
        with self.voiceover(text=tr("""Tenemos así las componentes de un vector <bookmark mark='o'/> multiplicadas por las de otro, y sumadas. <bookmark mark='d'/> Por la definición del producto punto, <bookmark mark='l4'/> es el producto punto de esos dos vectores.""",
                                    """So we have the components of one vector <bookmark mark='o'/> multiplied by those of another, and added up. <bookmark mark='d'/> By the definition of the dot product, <bookmark mark='l4'/> this is the dot product of those two vectors.""")) as tracker:
            self.wait_until_bookmark("o")
            suelta(self, [*comp3, *coef3], antes)
            antes = destaca(self, coef3, atenua=comp3, factor=1.3, borde=LEFT)
            self.wait_until_bookmark("d")
            suelta(self, [*coef3, *comp3], antes)
            nace_l(self, K3, K4, [], m34, [5], marca="l4", extra=[FadeIn(rk[3])], t_moviles=1.2)
            entera(self, K4)
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [K0.tex, VGroup(*K4.g[1:])]
        antes = destaca(self, ext, factor=1.15, borde=LEFT)
        with self.voiceover(text=tr("""Así pues, en este producto <bookmark mark='e'/> podemos desplazar los paréntesis.""",
                                    """So, in this product, <bookmark mark='e'/> we can move the parentheses.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.3)

class L03_V06_E04_DosMatrices(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un vector y dos matrices", "A vector and two matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        aA, AB_COLS = por_izq(A_VEC, M_COLS), producto(M_COLS, N_COLS)
        aAB = por_izq(aA, N_COLS)
        assert aAB == por_izq(A_VEC, AB_COLS) == [17, 10] and N_COLS[0] == C_VEC and aAB[0] == punto(aA, C_VEC)
        na = con_nombre(r"\Vect{a}=", hnum(A_VEC), {0: COLOR_VA}, 2, ORIGIN)
        nA = con_nombre(r"\Mat{A}=", matriz(M_COLS), {0: COLOR_MA}, 2, ORIGIN)
        nB = con_nombre(r"\Mat{B}=", matriz(N_COLS), {0: COLOR_MB}, 2, ORIGIN)
        VGroup(na, nA, nB).arrange(RIGHT, buff=1.0).move_to([0, 1.55, 0])
        nc = con_nombre(r"\Vect{c}=", vector_col(C_VEC), {0: COLOR_VC}, 2, nB.get_center())   # el vector de la escena 2, donde irá B
        la, lA, lB = na[0][0][0], nA[0][0][0], nB[0][0][0]
        naA = con_nombre(r"\VM{a}{A}=", hnum(aA), {0: COLOR_VA, 1: COLOR_MA}, 3, [-3.5, -0.6, 0])
        nI = con_nombre(r"(\VM{a}{A})\Mat{B}=", hnum(aAB), {1: COLOR_VA, 2: COLOR_MA, 4: COLOR_MB}, 6, [-3.5, -2.4, 0])
        nAB = con_nombre(r"\MN{A}{B}=", matriz(AB_COLS), {0: COLOR_MA, 1: COLOR_MB}, 3, [3.5, -0.6, 0])
        nD = con_nombre(r"\Vect{a}(\MN{A}{B})=", hnum(aAB), {0: COLOR_VA, 2: COLOR_MA, 3: COLOR_MB}, 6, [3.5, -2.4, 0])
        
        with self.voiceover(text=tr("""Cambiemos ahora el segundo vector <bookmark mark='t'/> por otra matriz.""",
                                    """Let us now replace the second vector <bookmark mark='t'/> with another matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(na), FadeIn(nA), FadeIn(nc), run_time=1)
            self.wait_until_bookmark("t")
            self.play(FadeTransform(nc, nB), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Podemos multiplicar primero <bookmark mark='b'/> el vector por la primera matriz, <bookmark mark='a'/> y después el resultado por la segunda.""",
                                    """We can first multiply <bookmark mark='b'/> the vector by the first matrix, <bookmark mark='a'/> and then the result by the second.""")) as tracker:
            self.wait_until_bookmark("b")
            letras = [la, lA]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(la, 0), (lA, 1)], naA, [2], objeto=naA[1], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("a")
            letras = [lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(naA[0][0][0], 1), (naA[0][0][1], 2), (lB, 4)], nI, [0, 3, 5], objeto=nI[1])
            suelta(self, letras, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""O multiplicar primero <bookmark mark='m'/> las dos matrices, <bookmark mark='p'/> y después el vector por su producto. <bookmark mark='r'/> Obtenemos el mismo vector.""",
                                    """Or first multiply <bookmark mark='m'/> the two matrices, <bookmark mark='p'/> and then the vector by their product. <bookmark mark='r'/> We get the same vector.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = [lA, lB]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(lA, 0), (lB, 1)], nAB, [2], objeto=nAB[1], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("p")
            letras = [la]; antes = destaca(self, letras, factor=1.4)
            nombra(self, [(la, 0), (nAB[0][0][0], 2), (nAB[0][0][1], 3)], nD, [1, 4, 5], run_time=0.6)
            suelta(self, letras, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nD[1]), run_time=0.5)
            marcos = [marco(nI[1]), marco(nD[1])]
            self.play(*[Create(m_) for m_ in marcos], run_time=0.6)
        self.wait(1.0)
        self.play(*[FadeOut(m_) for m_ in marcos], run_time=0.4)
        
        # la idea de la demostración, en el ejemplo: componente a componente, lo que ya se ha visto con dos vectores
        frB = [franja_columna(nB[1], j) for j in range(2)]
        frR = [VGroup(franja_comp(comps(nI[1])[j]), franja_comp(comps(nD[1])[j])) for j in range(2)]
        with self.voiceover(text=tr("""La primera columna de la segunda matriz es el vector de antes. <bookmark mark='g'/> Y la primera componente del resultado es el número que obtuvimos con él.""",
                                    """The first column of the second matrix is the vector from before. <bookmark mark='g'/> And the first component of the result is the number we got with it.""")) as tracker:
            self.play(FadeIn(frB[0]), run_time=0.3)
            self.wait_until_bookmark("g")
            self.play(FadeIn(frR[0]), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Del mismo modo, la segunda componente <bookmark mark='s'/> sale de la segunda columna.""",
                                    """In the same way, the second component <bookmark mark='s'/> comes from the second column.""")) as tracker:
            self.play(ReplacementTransform(frR[0], frR[1]), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(ReplacementTransform(frB[0], frB[1]), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(frB[1]), FadeOut(frR[1]), run_time=0.3)
        self.wait(0.5)

class L03_V06_E05_VectorDosMatrices(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un vector y dos matrices", "A vector and two matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = colorea(tx(EM, font_size=44), C_EM, 11).move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles
        ORD = colorea(tx(ORDM, font_size=28), C_ORDM, 18).move_to([0, 1.3, 0])
        S0 = Linea(r"\elemR{\big((\VM{a}{A})\Mat{B}\big)}{j}", {2: COLOR_VA, 3: COLOR_MA, 5: COLOR_MB}, 9, 44)
        S1 = Linea(r"=\dotProd{(\VM{a}{A})}{\VectCpE*{B}{j}}", {2: COLOR_VA, 3: COLOR_MA, 7: COLOR_MB}, 11, 44)
        S2 = Linea(r"=\dotProd{\Vect{a}}{\big(\Mat{A}\VectCpE*{B}{j}\big)}", {1: COLOR_VA, 4: COLOR_MA, 6: COLOR_MB}, 11, 44)
        S3 = Linea(r"=\dotProd{\Vect{a}}{\big(\elemRp*{\MN{A}{B}}{j}\big)}", {1: COLOR_VA, 5: COLOR_MA, 6: COLOR_MB}, 11, 44)
        S4 = Linea(r"=\elemR{\big(\Vect{a}(\MN{A}{B})\big)}{j}", {2: COLOR_VA, 4: COLOR_MA, 5: COLOR_MB}, 10, 44)
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.45, salto=0.75)
        # S0 -> S1 (componentes de vector por matriz): el vector a A y la matriz B se quedan; el selector y los paréntesis de fuera pasan a B, y aparece el punto
        f01, m01, a01 = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 7)], [(0, 6), (6, 10), (7, 8), (8, 9)], [5]
        # S1 -> S2 (la regla recién demostrada): la columna de B se queda; el punto y los paréntesis se desplazan
        f12, m12 = [(6, 5), (7, 6), (8, 7), (9, 8), (10, 9)], [(2, 1), (5, 2), (1, 3), (3, 4), (4, 10)]
        # S2 -> S3 (definición del producto, de derecha a izquierda): el vector, el punto y los paréntesis de fuera se quedan; el selector sale de los de dentro
        f23, m23 = [(1, 1), (2, 2), (3, 3), (10, 10)], [(5, 4), (4, 5), (6, 6), (9, 7), (7, 8), (8, 9)]
        # S3 -> S4 (componentes de vector por matriz, de derecha a izquierda): el vector y el producto A B se quedan; el selector sale y el punto desaparece
        f34, m34 = [(1, 2), (4, 3), (5, 4), (6, 5), (7, 6)], [(3, 1), (10, 7), (8, 8), (9, 9)]
        
        with self.voiceover(text=tr("""Veamos que esto también ocurre siempre. <bookmark mark='e'/> Queremos demostrar que, al multiplicar un vector por dos matrices, <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Let us see that this, too, always happens. <bookmark mark='e'/> We want to prove that, when we multiply a vector by two matrices, <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(ORD), run_time=0.8)
            self.wait_until_bookmark("r")
            desplaza(self, E, [(0, 7), (3, 10)])
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente
        lados = [VGroup(*E[0][0:5]), VGroup(*E[0][6:11])]
        antes = destaca(self, lados, factor=1.12)
        with self.voiceover(text=tr("""A cada lado del igual hay un vector. <bookmark mark='c'/> Para demostrar que los dos vectores son iguales, veremos que lo son componente a componente.""",
                                    """There is a vector on each side of the equals sign. <bookmark mark='c'/> To prove that the two vectors are equal, we will show that they are equal component by component.""")) as tracker:
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con dos reglas ya demostradas. <bookmark mark='r1'/> Cada componente del producto de un vector por una matriz es un producto punto. <bookmark mark='r2'/> Y en el producto que acabamos de ver podemos desplazar los paréntesis. <bookmark mark='d1'/> Contamos también con la definición del producto de matrices.""",
                                    """We can use two rules we have already proved. <bookmark mark='r1'/> Each component of the product of a vector by a matrix is a dot product. <bookmark mark='r2'/> And in the product we have just seen, we can move the parentheses. <bookmark mark='d1'/> We can also use the definition of the matrix product.""")) as tracker:
            self.play(FadeIn(panel.izq[0]), run_time=0.5)
            self.wait_until_bookmark("r1")
            self.play(FadeIn(panel.piezas["comp"]), run_time=0.5)
            self.play(panel.enciende("comp"))
            self.wait_until_bookmark("r2")
            self.play(FadeIn(panel.piezas["regla"]), run_time=0.5)
            self.play(panel.enciende("regla"))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("def"))
        self.wait(0.8)
        
        # la pista ya está en el panel: una sola pausa
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\VM{a}{A})\Mat{B}=\Vect{a}(\MN{A}{B})$.",
                                             r"Prove that $(\VM{a}{A})\Mat{B}=\Vect{a}(\MN{A}{B})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que, al multiplicar un vector por dos matrices, podemos desplazar los paréntesis.",
                                                 "Pause the video and try to prove that, when we multiply a vector by two matrices, we can move the parentheses."),
                               al_invitar=lambda: panel.pista("comp", "regla", "def"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> El producto que hay entre paréntesis es un vector. <bookmark mark='v'/> Por eso, esa componente <bookmark mark='l1'/> es el producto punto de ese vector por la columna correspondiente de la segunda matriz.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> The product inside the parentheses is a vector. <bookmark mark='v'/> So that component <bookmark mark='l1'/> is the dot product of that vector and the corresponding column of the second matrix.""")) as tracker:
            self.play(*[TransformFromCopy(E[0][k], S0.g[1 + k]) for k in range(5)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 6, 7, 8)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            vec = [VGroup(*S0.g[1:5])]; resto = [S0.g[k] for k in (0, 5, 6, 7, 8)]
            antes = destaca(self, vec, atenua=resto, factor=1.15)
            self.wait_until_bookmark("v")
            suelta(self, [*vec, *resto], antes)
            paso(self, panel, "comp", S0, S1, f01, m01, a01, marca="l1")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La columna que hemos seleccionado es otro vector. <bookmark mark='v'/> Por la regla que acabamos de demostrar, <bookmark mark='l2'/> podemos desplazar los paréntesis.""",
                                    """The column we have selected is another vector. <bookmark mark='v'/> By the rule we have just proved, <bookmark mark='l2'/> we can move the parentheses.""")) as tracker:
            col = [VGroup(*S1.g[6:11])]; resto = [S1.g[k] for k in (1, 2, 3, 4, 5)]
            antes = destaca(self, col, atenua=resto, factor=1.15, borde=LEFT)
            self.wait_until_bookmark("v")
            suelta(self, [*col, *resto], antes)
            paso(self, panel, "regla", S1, S2, f12, m12, marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='l3'/> lo que hay ahora entre paréntesis es esa misma columna del producto de las dos matrices.""",
                                    """By the definition of the matrix product, <bookmark mark='l3'/> what is now inside the parentheses is that same column of the product of the two matrices.""")) as tracker:
            paso(self, panel, "def", S2, S3, f23, m23, marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el producto punto de un vector por una columna de una matriz <bookmark mark='l4'/> es la componente correspondiente de su producto. Hemos llegado al lado derecho.""",
                                    """And the dot product of a vector and a column of a matrix <bookmark mark='l4'/> is the corresponding component of their product. We have reached the right-hand side.""")) as tracker:
            paso(self, panel, "comp", S3, S4, f34, m34, marca="l4")
        self.wait(1.0)
        
        # se señalan los dos extremos de la cadena y, sin pausa, la voz concluye; el enunciado se destaca en su palabra
        ext = [S0.tex, VGroup(*S4.g[1:])]
        antes = destaca(self, ext, factor=1.15)
        with self.voiceover(text=tr("""Así pues, los dos vectores son iguales: <bookmark mark='e'/> al multiplicar un vector por dos matrices podemos desplazar los paréntesis.""",
                                    """So the two vectors are equal: <bookmark mark='e'/> when we multiply a vector by two matrices, we can move the parentheses.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(E, color=None, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        self.wait(1.5)

class L03_V06_E06_SinParentesis(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R1 = colorea(tx(EV + r"=\Vect{a}\Mat{B}\Vect{c}", font_size=54), {**C_EV, 14: COLOR_VA, 15: COLOR_MB, 16: COLOR_VC}, 17)
        R2 = colorea(tx(EM + r"=\Vect{a}\Mat{A}\Mat{B}", font_size=54), {**C_EM, 12: COLOR_VA, 13: COLOR_MA, 14: COLOR_MB}, 15)
        for R, k, y in ((R1, 13, 1.1), (R2, 11, -1.1)):   # alineadas por su último igual
            R.move_to([0, y, 0]); R.shift((1.9 - R[0][k].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Como podemos desplazar los paréntesis sin cambiar el resultado, desde ahora no los escribiremos. <bookmark mark='a'/> Así escribiremos el producto de un vector, una matriz y otro vector, <bookmark mark='b'/> y así el de un vector por dos matrices.""",
                                    """Since we can move the parentheses without changing the result, from now on we will not write them. <bookmark mark='a'/> This is how we will write the product of a vector, a matrix and another vector, <bookmark mark='b'/> and this, the product of a vector by two matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(R1[0][:13]), FadeIn(R2[0][:11]), run_time=1)
            self.wait_until_bookmark("a")
            self.play(*sin_parentesis(R1, [(7, 14), (10, 15), (11, 16)], 13), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(*sin_parentesis(R2, [(6, 12), (8, 13), (9, 14)], 11), run_time=1.0)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En la primera fila, con paréntesis <bookmark mark='p'/> hay dos vectores juntos, y por eso escribimos el punto. <bookmark mark='s'/> Sin paréntesis, entre los dos vectores está la matriz, y la expresión no lleva punto.""",
                                    """In the first row, with parentheses, <bookmark mark='p'/> there are two vectors side by side, and that is why we write the dot. <bookmark mark='s'/> Without parentheses, the matrix is between the two vectors, and the expression has no dot.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(Indicate(R1[0][4], color=None, scale_factor=3), Indicate(R1[0][8], color=None, scale_factor=3), run_time=1.2)
            self.wait_until_bookmark("s")
            final = [VGroup(*R1[0][14:])]; resto = [VGroup(*R1[0][:13])]
            antes = destaca(self, final, atenua=resto, factor=1.3, borde=LEFT)
        self.wait(0.8)
        suelta(self, [*final, *resto], antes)
        self.wait(1.5)

class L03_V06_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = VGroup(colorea(tx(r"\elemL{\MV{A}{b}}{i}", font_size=48), {2: COLOR_MA, 3: COLOR_VA}, 4),
                    colorea(tx(r"\elemR{\VM{a}{B}}{j}", font_size=48), {0: COLOR_VA, 1: COLOR_MB}, 4),
                    colorea(tx(r"\elemLR{\MN{A}{B}}{i}{j}", font_size=48), {2: COLOR_MA, 3: COLOR_MB}, 6)).arrange(RIGHT, buff=1.2)
        f2 = colorea(tx(EV + r"=\Vect{a}\Mat{B}\Vect{c}", font_size=48), {**C_EV, 14: COLOR_VA, 15: COLOR_MB, 16: COLOR_VC}, 17)
        f3 = colorea(tx(EM + r"=\Vect{a}\Mat{A}\Mat{B}", font_size=48), {**C_EM, 12: COLOR_VA, 13: COLOR_MA, 14: COLOR_MB}, 15)
        rotulos = [tr("componente de un producto o producto punto: sin paréntesis", "component of a product or dot product: no parentheses"),
                   tr("sin paréntesis y sin punto", "no parentheses and no dot"),
                   tr("sin paréntesis", "no parentheses")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36).set_color(GRAY_A)).arrange(DOWN, buff=0.25)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.7).move_to([0, -0.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> Estas tres expresiones se escriben sin paréntesis. Leídas como una componente de un producto o como un producto punto, dan el mismo resultado.""",
                                    """Let us sum up. <bookmark mark='a'/> These three expressions are written without parentheses. Read as a component of a product or as a dot product, they give the same result.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(filas[0]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el producto de un vector, una matriz y otro vector <bookmark mark='b'/> podemos desplazar los paréntesis, así que lo escribimos sin paréntesis y sin punto.""",
                                    """In the product of a vector, a matrix and another vector, <bookmark mark='b'/> we can move the parentheses, so we write it without parentheses and without a dot.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y en el producto de un vector por dos matrices <bookmark mark='c'/> también podemos desplazarlos, y tampoco los escribimos.""",
                                    """And in the product of a vector by two matrices <bookmark mark='c'/> we can also move them, so we do not write them either.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo calcularemos la transpuesta de un producto de matrices.""",
                                    """In the next video we will calculate the transpose of a product of matrices.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
