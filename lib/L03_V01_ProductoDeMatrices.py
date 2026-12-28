from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("El producto de matrices", "The product of matrices")

COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A   # colores de la tanda de las lecciones 3 a 5: A naranja, B morado
COLOR_VC = COLOR_A                       # los vectores, azul

A_COLS = [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]   # ejemplo 3.1.1 del libro: columnas de A
B_COLS = [[-2, 1, 1], [1, 1, -2]]               # y de B; A B tiene las columnas (-3, -3, 6) y (6, -3, -3)
A2_COLS = [[1, 0, 1], [2, 1, 0]]                # el ejemplo de la tarjeta de pausa: A de orden 3 por 2
B2_COLS = [[1, 1], [2, -1]]                     # y B de orden 2 por 2; A B tiene las columnas (3, 1, 1) y (0, -1, 2)

# las fórmulas del vídeo (glifos contados con tmp/glifos_L03-V01/glifos.py)
COLM = r"\begin{bmatrix}\Mat{A}\VectCpE*{B}{1};&\cdots&\Mat{A}\VectCpE*{B}{n};\end{bmatrix}"
DEF = r"\MN{A}{B}=" + COLM                                  # 22 glifos
COL = r"\elemRp*{\MN{A}{B}}{j}=\Mat{A}\VectCpE*{B}{j}"      # 13 glifos
COR = r"\Mat{A}(\Mat{B}\Vect{c})=" + COLM + r"\Vect{c}"     # 26 glifos
C_DEF = {0: COLOR_MA, 1: COLOR_MB, 4: COLOR_MA, 6: COLOR_MB, 14: COLOR_MA, 16: COLOR_MB}
C_COL = {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}
C_COR = {0: COLOR_MA, 2: COLOR_MB, 3: COLOR_VC, 7: COLOR_MA, 9: COLOR_MB, 17: COLOR_MA, 19: COLOR_MB, 25: COLOR_VC}


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, colores=None, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    for col, c in zip(m.get_columns(), colores or []):
        col.set_color(c)
    return m.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada)."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m


def coef(k, font_size=48, color=WHITE):
    """Un coeficiente numérico; si es negativo, entre paréntesis (nunca «+ −2»)."""
    return tx(str(k) if k >= 0 else rf"({k})", color, font_size)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (columna y su coeficiente)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def con_nombre(tex, mob, colores, n, font_size=48):
    """«A = » delante de una matriz, con la letra en su color."""
    return VGroup(colorea(tx(tex, font_size=font_size), colores, n), mob).arrange(RIGHT, buff=0.2)


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def senala(escena, mobs, factor=1.2, run_time=0.25):
    """La indicación habitual (más grande y en amarillo, sin recuadro). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def resalta(escena, mobs, color=COLOR_ESCALAR, factor=1.4, run_time=0.3):
    """Resaltado inmediato y sostenido (color y tamaño), como en L02-V05."""
    escena.play(*[x.animate.set_color(color).scale(factor) for x in mobs], run_time=run_time)


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def recorre(escena, franjas, pausa=0.12):
    """La franja recorre las filas o las columnas: aparece en la primera, pasa a las siguientes y se va. Cada elemento
    de `franjas` puede ser un grupo de franjas (la misma fila en dos matrices)."""
    actual = franjas[0]
    escena.play(FadeIn(actual), run_time=0.25)
    for nueva in franjas[1:]:
        escena.wait(pausa)
        escena.play(ReplacementTransform(actual, nueva), run_time=0.3)
        actual = nueva
    escena.wait(pausa)
    escena.play(FadeOut(actual), run_time=0.25)


def nace_vector(origenes, destino, run_time=1.0):
    """Las componentes de destino nacen de copias de las de los origenes (una lista de mobjects por componente) y
    sus paréntesis aparecen (L02-V05)."""
    return [FadeIn(destino.get_brackets())] + [TransformFromCopy(VGroup(*o), d)
                                               for o, d in zip(origenes, destino.get_entries())]


class Cuenta:
    """La cuenta de una columna del producto, en una línea: A(B|j) = columna·coeficiente + ... = vector. Las columnas
    son las de la primera matriz y los coeficientes, las componentes de la columna j de la segunda (a la derecha de
    cada columna, como en la definición del producto de una matriz por un vector)."""
    def __init__(self, A_cols, b, j, font_size=44, escala=0.8):
        self.rot = colorea(tx(rf"\Mat{{A}}\VectCpE*{{B}}{{{j}}}", font_size=font_size), {0: COLOR_MA, 2: COLOR_MB}, 6)
        self.ig, self.ig2 = tx("=", font_size=font_size), tx("=", font_size=font_size)
        self.cols = [vector_col(c, escala=escala) for c in A_cols]
        self.coefs = [coef(x, font_size) for x in b]
        self.mas = [tx("+", font_size=font_size) for _ in A_cols[1:]]
        self.res = vector_col(por(A_cols, b), escala=escala)
        piezas, pegados = [self.rot, self.ig], []
        for k, (c, x) in enumerate(zip(self.cols, self.coefs)):
            if k:
                piezas.append(self.mas[k-1])
            pegados.append(len(piezas)); piezas += [c, x]
        piezas += [self.ig2, self.res]
        self.g = fila(piezas, pegados=pegados)

    def bajo(self, otra, y):
        """Esta cuenta, a la altura y, con su primer igual bajo el de la otra."""
        self.g.set_y(y)
        self.g.shift((otra.ig.get_x() - self.ig.get_x())*RIGHT)
        return self

    def columnas(self, A):
        """Las columnas nacen de las de la matriz A."""
        return [FadeIn(c.get_brackets()) for c in self.cols] + [
            TransformFromCopy(A.get_columns()[j][i], c.get_entries()[i])
            for j, c in enumerate(self.cols) for i in range(len(c.get_entries()))]

    def coeficientes(self, B, j):
        """Los coeficientes nacen de la columna j (desde 0) de la matriz B, y con ellos llegan el igual y los signos."""
        return [TransformFromCopy(B.get_columns()[j][i], x) for i, x in enumerate(self.coefs)] + [
            FadeIn(self.ig), *[FadeIn(m) for m in self.mas]]

    def resultado(self):
        """El vector nace de las columnas y de sus coeficientes."""
        n = len(self.res.get_entries())
        return [FadeIn(self.ig2)] + nace_vector([[c.get_entries()[i] for c in self.cols] + list(self.coefs)
                                                 for i in range(n)], self.res)

    def a_columna(self, P, j):
        """El vector viaja a la columna j (desde 0) de la matriz P."""
        return [TransformFromCopy(e, P.get_columns()[j][i]) for i, e in enumerate(self.res.get_entries())]


def rotulo_columnas(font_size=40):
    """«columnas de AB: combinaciones lineales de las columnas de A», con las letras en su color."""
    r = Tex(tr("columnas de ", "columns of "), r"$\MN{A}{B}$",
            tr(": combinaciones lineales de las columnas de ", ": linear combinations of the columns of "), r"$\Mat{A}$",
            tex_template=myTemplate, font_size=font_size)
    assert len(r[1]) == 2 and len(r[3]) == 1
    r[1][0].set_color(COLOR_MA); r[1][1].set_color(COLOR_MB); r[3][0].set_color(COLOR_MA)
    return r


def ordenes(font_size=50):
    """Los órdenes con las letras del libro: A de m por p, B de p por n y A B de m por n."""
    o = [colorea(tx(r"\Mat{A}\in\R[m\times p]", font_size=font_size), {0: COLOR_MA}, 6),
         colorea(tx(r"\Mat{B}\in\R[p\times n]", font_size=font_size), {0: COLOR_MB}, 6),
         colorea(tx(r"\MN{A}{B}\in\R[m\times n]", font_size=font_size), {0: COLOR_MA, 1: COLOR_MB}, 7)]
    return VGroup(*o).arrange(RIGHT, buff=1.2)

class L03_V01_ProductoDeMatrices(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        nA = con_nombre(r"\Mat{A}=", A, {0: COLOR_MA}, 2)
        nB = con_nombre(r"\Mat{B}=", B, {0: COLOR_MB}, 2)
        nP = con_nombre(r"\MN{A}{B}=", P, {0: COLOR_MA, 1: COLOR_MB}, 3)
        VGroup(nA, nB, nP).arrange(RIGHT, buff=0.9).move_to([0, 1.8, 0])
        C1 = Cuenta(A_COLS, B_COLS[0], 1); C1.g.move_to([0, -0.3, 0])
        C2 = Cuenta(A_COLS, B_COLS[1], 2).bajo(C1, -2.35)
        
        with self.voiceover(text=tr("""En este vídeo definiremos el producto de dos matrices.""",
                                    """In this video we will define the product of two matrices.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices. <bookmark mark='c'/> Las columnas de la matriz B son vectores, <bookmark mark='m'/> así que podemos multiplicar la matriz 'A' por cada una de ellas.""",
                                    """Take these two matrices. <bookmark mark='c'/> The columns of the matrix B are vectors, <bookmark mark='m'/> so we can multiply the matrix A by each of them.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(B, j) for j in range(2)])
            self.wait_until_bookmark("m")
            letra = [nA[0][0][0]]; antes = destaca(self, letra, factor=1.4)
        self.wait(0.4)
        suelta(self, letra, antes)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Empecemos por la primera columna. <bookmark mark='c'/> El producto es una combinación lineal de las columnas de A, <bookmark mark='k'/> y sus coeficientes son las componentes de esa columna de B. Al hacer la cuenta, <bookmark mark='r'/> obtenemos este vector.""",
                                    """Let us start with the first column. <bookmark mark='c'/> The product is a linear combination of the columns of A, <bookmark mark='k'/> and its coefficients are the components of that column of B. Working it out, <bookmark mark='r'/> we get this vector.""")) as tracker:
            fr = franja_columna(B, 0)   # la columna que se está usando, bajo una franja mientras dura su cuenta
            self.play(FadeIn(fr), FadeIn(C1.rot), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(*C1.columnas(A), run_time=1.2)
            self.play(*[c.animate.set_opacity(0.4) for c in C1.cols], run_time=0.3)   # atenuadas hasta que llegan los coeficientes
            self.wait_until_bookmark("k")
            self.play(*C1.coeficientes(B, 0), *[c.animate.set_opacity(1) for c in C1.cols], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(*C1.resultado(), run_time=1.0)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Hacemos lo mismo <bookmark mark='d'/> con la segunda columna, <bookmark mark='r'/> y obtenemos otro vector.""",
                                    """We do the same <bookmark mark='d'/> with the second column, <bookmark mark='r'/> and we get another vector.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = franja_columna(B, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.4)
            self.play(*C2.columnas(A), *C2.coeficientes(B, 1), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(*C2.resultado(), run_time=1.0)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con estos dos vectores <bookmark mark='f'/> formamos una nueva matriz: <bookmark mark='p'/> el primero es su primera columna <bookmark mark='s'/> y el segundo es la segunda.""",
                                    """With these two vectors <bookmark mark='f'/> we form a new matrix: <bookmark mark='p'/> the first one is its first column <bookmark mark='s'/> and the second one is its second column.""")) as tracker:
            vs = [C1.res, C2.res]; antes = senala(self, vs, factor=1.12)
            self.wait_until_bookmark("f")
            suelta(self, vs, antes)
            self.play(FadeIn(P.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(*C1.a_columna(P, 0), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(*C2.a_columna(P, 1), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta nueva matriz es <bookmark mark='n'/> el producto de la matriz 'A' por la matriz B.""",
                                    """This new matrix is <bookmark mark='n'/> the product of the matrix A by the matrix B.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nP[0]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = colorea(tx(DEF, font_size=54), C_DEF, 22).move_to([0, 2.0, 0])
        S = colorea(tx(COL, font_size=54), C_COL, 13).move_to([0, 0.45, 0])
        rot = rotulo_columnas().move_to([0, -0.85, 0])
        K = colorea(tx(COR, font_size=46), C_COR, 26).move_to([0, -2.3, 0])
        prods = [D[0][4:10], D[0][14:20]]      # A ( B | 1 )  y  A ( B | n )
        colsB = [D[0][5:10], D[0][15:20]]      # ( B | 1 )  y  ( B | n )
        
        with self.voiceover(text=tr("""El producto de dos matrices <bookmark mark='d'/> es la matriz cuyas columnas son <bookmark mark='p'/> los productos de la primera matriz <bookmark mark='c'/> por cada columna de la segunda.""",
                                    """The product of two matrices <bookmark mark='d'/> is the matrix whose columns are <bookmark mark='p'/> the products of the first matrix <bookmark mark='c'/> by each column of the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D[0][0:2]), run_time=1.0)
            self.wait_until_bookmark("d")
            self.play(FadeIn(D[0][2:]), run_time=0.8)
            self.wait_until_bookmark("p")
            antes = destaca(self, prods, factor=1.15)
            self.wait_until_bookmark("c")
            suelta(self, prods, antes)
            antes = destaca(self, colsB, factor=1.2)
        self.wait(0.5)
        suelta(self, colsB, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con el selector lo escribimos así: <bookmark mark='i'/> cada columna del producto <bookmark mark='e'/> es la primera matriz por la columna correspondiente de la segunda.""",
                                    """With the selector we write it like this: <bookmark mark='i'/> each column of the product <bookmark mark='e'/> is the first matrix times the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(S[0][0:6]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(S[0][6:]), run_time=0.6)
        caja = marco(S)
        self.play(Create(caja), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como cada columna es el producto de una matriz por un vector, <bookmark mark='c'/> es una combinación lineal de las columnas de la primera matriz.""",
                                    """Since each column is the product of a matrix by a vector, <bookmark mark='c'/> it is a linear combination of the columns of the first matrix.""")) as tracker:
            lado = [S[0][7:13]]; antes = destaca(self, lado, factor=1.15)
            self.wait_until_bookmark("c")
            suelta(self, lado, antes)
            self.play(FadeIn(rot), run_time=0.6)
            las_a = [S[0][7], D[0][4], D[0][14], rot[3][0]]; antes = destaca(self, las_a, factor=1.25)
        self.wait(0.6)
        suelta(self, las_a, antes)
        self.wait(0.8)
        
        # Enlace con L02-V07 (lo pide el plan): la matriz ya apareció, sin nombre, en el corolario 2.2.3. Locución aparte: si
        # sobra, se quita este bloque y la fórmula K, sin tocar nada más
        with self.voiceover(text=tr("""Esta matriz ya apareció <bookmark mark='v'/> al multiplicar una matriz por una combinación lineal de vectores. <bookmark mark='n'/> Ahora ya tiene nombre.""",
                                    """This matrix already appeared <bookmark mark='v'/> when we multiplied a matrix by a linear combination of vectors. <bookmark mark='n'/> Now it has a name.""")) as tracker:
            m_def = [D[0][3:22]]; antes = destaca(self, m_def, factor=1.08)
            self.wait_until_bookmark("v")
            suelta(self, m_def, antes)
            self.play(FadeIn(K), run_time=0.6)
            m_cor = [K[0][6:25]]; antes = destaca(self, m_cor, factor=1.1)
            self.wait_until_bookmark("n")
            suelta(self, m_cor, antes)
            nombre = [D[0][0:2]]; antes = destaca(self, nombre, factor=1.4)
        self.wait(0.6)
        suelta(self, nombre, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        ig = tx("=")
        FP = fila([A, B, ig, P], pegados=(0,)).move_to([0, 1.6, 0])
        ORD = ordenes().move_to([0, -0.3, 0])
        CB, CA = matriz(B_COLS), matriz(A_COLS)   # las mismas matrices, en el otro orden
        CX = fila([CB, CA], pegados=(0,)).move_to([-1.6, -2.3, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=44).set_color(RED).next_to(CX, RIGHT, buff=0.7)
        
        with self.voiceover(text=tr("""Para que el producto esté definido, <bookmark mark='k'/> la primera matriz debe tener tantas columnas <bookmark mark='q'/> como filas tiene la segunda.""",
                                    """For the product to be defined, <bookmark mark='k'/> the first matrix must have as many columns <bookmark mark='q'/> as the second matrix has rows.""")) as tracker:
            self.play(Write(cabecera), FadeIn(FP), run_time=1)
            self.wait_until_bookmark("k")
            self.play(FadeIn(ORD[0]), run_time=0.3)
            resalta(self, [ORD[0][0][5]])
            recorre(self, [franja_columna(A, j) for j in range(3)], pausa=0.05)
            self.wait_until_bookmark("q")
            self.play(FadeIn(ORD[1]), run_time=0.3)
            resalta(self, [ORD[1][0][3]])
            recorre(self, [franja_fila(B, i) for i in range(3)], pausa=0.05)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, al multiplicar la primera matriz por una columna de la segunda, <bookmark mark='u'/> hay un coeficiente para cada columna.""",
                                    """That way, when we multiply the first matrix by a column of the second, <bookmark mark='u'/> there is one coefficient for each column.""")) as tracker:
            fr = franja_columna(B, 0)
            self.play(FadeIn(fr), run_time=0.3)
            self.wait_until_bookmark("u")
            cajas = []
            for j in range(3):   # cada columna de la primera con su coeficiente, una pareja tras otra
                nuevas = [marco(A.get_columns()[j]), marco(B.get_columns()[0][j])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.wait(0.3)
        self.play(*[FadeOut(c_) for c_ in cajas], FadeOut(fr), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Si intercambiamos las dos matrices, en cambio, <bookmark mark='t'/> la primera tiene dos columnas <bookmark mark='u'/> y la segunda tres filas, <bookmark mark='x'/> así que el producto no está definido.""",
                                    """If we swap the two matrices, on the other hand, <bookmark mark='t'/> the first one has two columns <bookmark mark='u'/> and the second one has three rows, <bookmark mark='x'/> so the product is not defined.""")) as tracker:
            self.play(TransformFromCopy(B, CB), TransformFromCopy(A, CA), run_time=1.2)   # las dos bajan y cambian de lado
            self.wait_until_bookmark("t")
            recorre(self, [franja_columna(CB, j) for j in range(2)], pausa=0.05)
            self.wait_until_bookmark("u")
            recorre(self, [franja_fila(CA, i) for i in range(3)], pausa=0.05)
            self.wait_until_bookmark("x")
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(2.0)
        
        # el contraejemplo se suelta antes de hablar del producto de arriba (como en L02-V05)
        self.play(*[x.animate.set_opacity(0.3) for x in (CB, CA, aspa, no_def)], run_time=0.4)
        
        with self.voiceover(text=tr("""El producto tiene <bookmark mark='f'/> tantas filas como la primera matriz <bookmark mark='c'/> y tantas columnas como la segunda.""",
                                    """The product has <bookmark mark='f'/> as many rows as the first matrix <bookmark mark='c'/> and as many columns as the second.""")) as tracker:
            pr = [P]; antes = senala(self, pr, factor=1.12)
            self.play(FadeIn(ORD[2]), run_time=0.3)
            self.wait_until_bookmark("f")
            suelta(self, pr, antes)
            resalta(self, [ORD[0][0][3], ORD[2][0][4]])
            recorre(self, [VGroup(franja_fila(A, i), franja_fila(P, i)) for i in range(3)], pausa=0.05)
            self.wait_until_bookmark("c")
            resalta(self, [ORD[1][0][5], ORD[2][0][6]])
            recorre(self, [VGroup(franja_columna(B, j), franja_columna(P, j)) for j in range(2)], pausa=0.05)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Otro ejemplo", "Another example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B, P = matriz(A2_COLS), matriz(B2_COLS), matriz(producto(A2_COLS, B2_COLS))
        nA = con_nombre(r"\Mat{A}=", A, {0: COLOR_MA}, 2)
        nB = con_nombre(r"\Mat{B}=", B, {0: COLOR_MB}, 2)
        nP = con_nombre(r"\MN{A}{B}=", P, {0: COLOR_MA, 1: COLOR_MB}, 3)
        VGroup(nA, nB, nP).arrange(RIGHT, buff=1.1).move_to([0, 1.8, 0])
        C1 = Cuenta(A2_COLS, B2_COLS[0], 1); C1.g.move_to([0, -0.3, 0])
        C2 = Cuenta(A2_COLS, B2_COLS[1], 2).bajo(C1, -2.35)
        
        with self.voiceover(text=tr("""Tomemos ahora estas dos matrices.""",
                                    """Now take these two matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nB), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\MN{A}{B}$.", r"Calculate $\MN{A}{B}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el producto de estas dos matrices.",
                                                 "Pause the video and calculate the product of these two matrices."),
                               al_invitar=lambda: self.play(FadeIn(nP[0]), FadeIn(P.get_brackets()), run_time=0.5))
        
        with self.voiceover(text=tr("""La primera columna del producto es <bookmark mark='u'/> la matriz 'A' por la primera columna de B: <bookmark mark='c'/> una combinación lineal de las columnas de A.""",
                                    """The first column of the product is <bookmark mark='u'/> the matrix A times the first column of B: <bookmark mark='c'/> a linear combination of the columns of A.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = franja_columna(B, 0)
            self.play(FadeIn(fr), FadeIn(C1.rot), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*C1.columnas(A), *C1.coeficientes(B, 0), run_time=1.1)
        self.play(*C1.resultado(), run_time=0.9)
        self.play(*C1.a_columna(P, 0), FadeOut(fr), run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y la segunda columna del producto es <bookmark mark='d'/> la matriz 'A' por la segunda columna de B.""",
                                    """And the second column of the product is <bookmark mark='d'/> the matrix A times the second column of B.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = franja_columna(B, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.5)
            self.play(*C2.columnas(A), *C2.coeficientes(B, 1), run_time=1.1)
        self.play(*C2.resultado(), run_time=0.9)
        self.play(*C2.a_columna(P, 1), FadeOut(fr), run_time=0.9)
        self.wait(2.0)   # antes del resumen, algo más: tiempo para comparar con la cuenta propia

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = colorea(tx(DEF, font_size=52), C_DEF, 22).move_to([0, 2.0, 0])
        S = colorea(tx(COL, font_size=52), C_COL, 13).move_to([0, 0.6, 0])
        rot = rotulo_columnas().move_to([0, -0.5, 0])
        ORD = ordenes(font_size=48).move_to([0, -2.0, 0])
        cond = Tex(tr("tantas columnas en la primera como filas en la segunda", "as many columns in the first as rows in the second"),
                   font_size=36).set_color(GRAY_A).next_to(ORD, DOWN, buff=0.35)
        
        with self.voiceover(text=tr("""Resumamos. El producto de dos matrices <bookmark mark='d'/> es la matriz cuyas columnas son los productos de la primera matriz por cada columna de la segunda.""",
                                    """Let us sum up. The product of two matrices <bookmark mark='d'/> is the matrix whose columns are the products of the first matrix by each column of the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D[0][0:2]), run_time=1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(D[0][2:]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna del producto <bookmark mark='c'/> es una combinación lineal de las columnas de la primera matriz.""",
                                    """Each column of the product <bookmark mark='c'/> is a linear combination of the columns of the first matrix.""")) as tracker:
            self.play(FadeIn(S), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(rot), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto solo está definido si la primera matriz tiene tantas columnas <bookmark mark='q'/> como filas tiene la segunda.""",
                                    """The product is only defined if the first matrix has as many columns <bookmark mark='q'/> as the second matrix has rows.""")) as tracker:
            self.play(FadeIn(ORD), run_time=0.6)
            resalta(self, [ORD[0][0][5]])
            self.wait_until_bookmark("q")
            resalta(self, [ORD[1][0][3]])
            self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el producto de matrices es asociativo.""",
                                    """In the next video we will see that the product of matrices is associative.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V01_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        nA = con_nombre(r"\Mat{A}=", A, {0: COLOR_MA}, 2)
        nB = con_nombre(r"\Mat{B}=", B, {0: COLOR_MB}, 2)
        nP = con_nombre(r"\MN{A}{B}=", P, {0: COLOR_MA, 1: COLOR_MB}, 3)
        VGroup(nA, nB, nP).arrange(RIGHT, buff=0.9).move_to([0, 1.8, 0])
        C1 = Cuenta(A_COLS, B_COLS[0], 1); C1.g.move_to([0, -0.3, 0])
        C2 = Cuenta(A_COLS, B_COLS[1], 2).bajo(C1, -2.35)
        
        with self.voiceover(text=tr("""En este vídeo definiremos el producto de dos matrices.""",
                                    """In this video we will define the product of two matrices.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices. <bookmark mark='c'/> Las columnas de la matriz B son vectores, <bookmark mark='m'/> así que podemos multiplicar la matriz 'A' por cada una de ellas.""",
                                    """Take these two matrices. <bookmark mark='c'/> The columns of the matrix B are vectors, <bookmark mark='m'/> so we can multiply the matrix A by each of them.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(nB), run_time=0.8)
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(B, j) for j in range(2)])
            self.wait_until_bookmark("m")
            letra = [nA[0][0][0]]; antes = destaca(self, letra, factor=1.4)
        self.wait(0.4)
        suelta(self, letra, antes)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Empecemos por la primera columna. <bookmark mark='c'/> El producto es una combinación lineal de las columnas de A, <bookmark mark='k'/> y sus coeficientes son las componentes de esa columna de B. Al hacer la cuenta, <bookmark mark='r'/> obtenemos este vector.""",
                                    """Let us start with the first column. <bookmark mark='c'/> The product is a linear combination of the columns of A, <bookmark mark='k'/> and its coefficients are the components of that column of B. Working it out, <bookmark mark='r'/> we get this vector.""")) as tracker:
            fr = franja_columna(B, 0)   # la columna que se está usando, bajo una franja mientras dura su cuenta
            self.play(FadeIn(fr), FadeIn(C1.rot), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(*C1.columnas(A), run_time=1.2)
            self.play(*[c.animate.set_opacity(0.4) for c in C1.cols], run_time=0.3)   # atenuadas hasta que llegan los coeficientes
            self.wait_until_bookmark("k")
            self.play(*C1.coeficientes(B, 0), *[c.animate.set_opacity(1) for c in C1.cols], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(*C1.resultado(), run_time=1.0)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Hacemos lo mismo <bookmark mark='d'/> con la segunda columna, <bookmark mark='r'/> y obtenemos otro vector.""",
                                    """We do the same <bookmark mark='d'/> with the second column, <bookmark mark='r'/> and we get another vector.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = franja_columna(B, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.4)
            self.play(*C2.columnas(A), *C2.coeficientes(B, 1), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(*C2.resultado(), run_time=1.0)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con estos dos vectores <bookmark mark='f'/> formamos una nueva matriz: <bookmark mark='p'/> el primero es su primera columna <bookmark mark='s'/> y el segundo es la segunda.""",
                                    """With these two vectors <bookmark mark='f'/> we form a new matrix: <bookmark mark='p'/> the first one is its first column <bookmark mark='s'/> and the second one is its second column.""")) as tracker:
            vs = [C1.res, C2.res]; antes = senala(self, vs, factor=1.12)
            self.wait_until_bookmark("f")
            suelta(self, vs, antes)
            self.play(FadeIn(P.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(*C1.a_columna(P, 0), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(*C2.a_columna(P, 1), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta nueva matriz es <bookmark mark='n'/> el producto de la matriz 'A' por la matriz B.""",
                                    """This new matrix is <bookmark mark='n'/> the product of the matrix A by the matrix B.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nP[0]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V01_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = colorea(tx(DEF, font_size=54), C_DEF, 22).move_to([0, 2.0, 0])
        S = colorea(tx(COL, font_size=54), C_COL, 13).move_to([0, 0.45, 0])
        rot = rotulo_columnas().move_to([0, -0.85, 0])
        K = colorea(tx(COR, font_size=46), C_COR, 26).move_to([0, -2.3, 0])
        prods = [D[0][4:10], D[0][14:20]]      # A ( B | 1 )  y  A ( B | n )
        colsB = [D[0][5:10], D[0][15:20]]      # ( B | 1 )  y  ( B | n )
        
        with self.voiceover(text=tr("""El producto de dos matrices <bookmark mark='d'/> es la matriz cuyas columnas son <bookmark mark='p'/> los productos de la primera matriz <bookmark mark='c'/> por cada columna de la segunda.""",
                                    """The product of two matrices <bookmark mark='d'/> is the matrix whose columns are <bookmark mark='p'/> the products of the first matrix <bookmark mark='c'/> by each column of the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D[0][0:2]), run_time=1.0)
            self.wait_until_bookmark("d")
            self.play(FadeIn(D[0][2:]), run_time=0.8)
            self.wait_until_bookmark("p")
            antes = destaca(self, prods, factor=1.15)
            self.wait_until_bookmark("c")
            suelta(self, prods, antes)
            antes = destaca(self, colsB, factor=1.2)
        self.wait(0.5)
        suelta(self, colsB, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con el selector lo escribimos así: <bookmark mark='i'/> cada columna del producto <bookmark mark='e'/> es la primera matriz por la columna correspondiente de la segunda.""",
                                    """With the selector we write it like this: <bookmark mark='i'/> each column of the product <bookmark mark='e'/> is the first matrix times the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(S[0][0:6]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(S[0][6:]), run_time=0.6)
        caja = marco(S)
        self.play(Create(caja), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como cada columna es el producto de una matriz por un vector, <bookmark mark='c'/> es una combinación lineal de las columnas de la primera matriz.""",
                                    """Since each column is the product of a matrix by a vector, <bookmark mark='c'/> it is a linear combination of the columns of the first matrix.""")) as tracker:
            lado = [S[0][7:13]]; antes = destaca(self, lado, factor=1.15)
            self.wait_until_bookmark("c")
            suelta(self, lado, antes)
            self.play(FadeIn(rot), run_time=0.6)
            las_a = [S[0][7], D[0][4], D[0][14], rot[3][0]]; antes = destaca(self, las_a, factor=1.25)
        self.wait(0.6)
        suelta(self, las_a, antes)
        self.wait(0.8)
        
        # Enlace con L02-V07 (lo pide el plan): la matriz ya apareció, sin nombre, en el corolario 2.2.3. Locución aparte: si
        # sobra, se quita este bloque y la fórmula K, sin tocar nada más
        with self.voiceover(text=tr("""Esta matriz ya apareció <bookmark mark='v'/> al multiplicar una matriz por una combinación lineal de vectores. <bookmark mark='n'/> Ahora ya tiene nombre.""",
                                    """This matrix already appeared <bookmark mark='v'/> when we multiplied a matrix by a linear combination of vectors. <bookmark mark='n'/> Now it has a name.""")) as tracker:
            m_def = [D[0][3:22]]; antes = destaca(self, m_def, factor=1.08)
            self.wait_until_bookmark("v")
            suelta(self, m_def, antes)
            self.play(FadeIn(K), run_time=0.6)
            m_cor = [K[0][6:25]]; antes = destaca(self, m_cor, factor=1.1)
            self.wait_until_bookmark("n")
            suelta(self, m_cor, antes)
            nombre = [D[0][0:2]]; antes = destaca(self, nombre, factor=1.4)
        self.wait(0.6)
        suelta(self, nombre, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V01_E03_Condicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        ig = tx("=")
        FP = fila([A, B, ig, P], pegados=(0,)).move_to([0, 1.6, 0])
        ORD = ordenes().move_to([0, -0.3, 0])
        CB, CA = matriz(B_COLS), matriz(A_COLS)   # las mismas matrices, en el otro orden
        CX = fila([CB, CA], pegados=(0,)).move_to([-1.6, -2.3, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=44).set_color(RED).next_to(CX, RIGHT, buff=0.7)
        
        with self.voiceover(text=tr("""Para que el producto esté definido, <bookmark mark='k'/> la primera matriz debe tener tantas columnas <bookmark mark='q'/> como filas tiene la segunda.""",
                                    """For the product to be defined, <bookmark mark='k'/> the first matrix must have as many columns <bookmark mark='q'/> as the second matrix has rows.""")) as tracker:
            self.play(Write(cabecera), FadeIn(FP), run_time=1)
            self.wait_until_bookmark("k")
            self.play(FadeIn(ORD[0]), run_time=0.3)
            resalta(self, [ORD[0][0][5]])
            recorre(self, [franja_columna(A, j) for j in range(3)], pausa=0.05)
            self.wait_until_bookmark("q")
            self.play(FadeIn(ORD[1]), run_time=0.3)
            resalta(self, [ORD[1][0][3]])
            recorre(self, [franja_fila(B, i) for i in range(3)], pausa=0.05)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, al multiplicar la primera matriz por una columna de la segunda, <bookmark mark='u'/> hay un coeficiente para cada columna.""",
                                    """That way, when we multiply the first matrix by a column of the second, <bookmark mark='u'/> there is one coefficient for each column.""")) as tracker:
            fr = franja_columna(B, 0)
            self.play(FadeIn(fr), run_time=0.3)
            self.wait_until_bookmark("u")
            cajas = []
            for j in range(3):   # cada columna de la primera con su coeficiente, una pareja tras otra
                nuevas = [marco(A.get_columns()[j]), marco(B.get_columns()[0][j])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.wait(0.3)
        self.play(*[FadeOut(c_) for c_ in cajas], FadeOut(fr), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Si intercambiamos las dos matrices, en cambio, <bookmark mark='t'/> la primera tiene dos columnas <bookmark mark='u'/> y la segunda tres filas, <bookmark mark='x'/> así que el producto no está definido.""",
                                    """If we swap the two matrices, on the other hand, <bookmark mark='t'/> the first one has two columns <bookmark mark='u'/> and the second one has three rows, <bookmark mark='x'/> so the product is not defined.""")) as tracker:
            self.play(TransformFromCopy(B, CB), TransformFromCopy(A, CA), run_time=1.2)   # las dos bajan y cambian de lado
            self.wait_until_bookmark("t")
            recorre(self, [franja_columna(CB, j) for j in range(2)], pausa=0.05)
            self.wait_until_bookmark("u")
            recorre(self, [franja_fila(CA, i) for i in range(3)], pausa=0.05)
            self.wait_until_bookmark("x")
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(2.0)
        
        # el contraejemplo se suelta antes de hablar del producto de arriba (como en L02-V05)
        self.play(*[x.animate.set_opacity(0.3) for x in (CB, CA, aspa, no_def)], run_time=0.4)
        
        with self.voiceover(text=tr("""El producto tiene <bookmark mark='f'/> tantas filas como la primera matriz <bookmark mark='c'/> y tantas columnas como la segunda.""",
                                    """The product has <bookmark mark='f'/> as many rows as the first matrix <bookmark mark='c'/> and as many columns as the second.""")) as tracker:
            pr = [P]; antes = senala(self, pr, factor=1.12)
            self.play(FadeIn(ORD[2]), run_time=0.3)
            self.wait_until_bookmark("f")
            suelta(self, pr, antes)
            resalta(self, [ORD[0][0][3], ORD[2][0][4]])
            recorre(self, [VGroup(franja_fila(A, i), franja_fila(P, i)) for i in range(3)], pausa=0.05)
            self.wait_until_bookmark("c")
            resalta(self, [ORD[1][0][5], ORD[2][0][6]])
            recorre(self, [VGroup(franja_columna(B, j), franja_columna(P, j)) for j in range(2)], pausa=0.05)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V01_E04_OtroEjemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Otro ejemplo", "Another example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B, P = matriz(A2_COLS), matriz(B2_COLS), matriz(producto(A2_COLS, B2_COLS))
        nA = con_nombre(r"\Mat{A}=", A, {0: COLOR_MA}, 2)
        nB = con_nombre(r"\Mat{B}=", B, {0: COLOR_MB}, 2)
        nP = con_nombre(r"\MN{A}{B}=", P, {0: COLOR_MA, 1: COLOR_MB}, 3)
        VGroup(nA, nB, nP).arrange(RIGHT, buff=1.1).move_to([0, 1.8, 0])
        C1 = Cuenta(A2_COLS, B2_COLS[0], 1); C1.g.move_to([0, -0.3, 0])
        C2 = Cuenta(A2_COLS, B2_COLS[1], 2).bajo(C1, -2.35)
        
        with self.voiceover(text=tr("""Tomemos ahora estas dos matrices.""",
                                    """Now take these two matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nB), run_time=1)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\MN{A}{B}$.", r"Calculate $\MN{A}{B}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el producto de estas dos matrices.",
                                                 "Pause the video and calculate the product of these two matrices."),
                               al_invitar=lambda: self.play(FadeIn(nP[0]), FadeIn(P.get_brackets()), run_time=0.5))
        
        with self.voiceover(text=tr("""La primera columna del producto es <bookmark mark='u'/> la matriz 'A' por la primera columna de B: <bookmark mark='c'/> una combinación lineal de las columnas de A.""",
                                    """The first column of the product is <bookmark mark='u'/> the matrix A times the first column of B: <bookmark mark='c'/> a linear combination of the columns of A.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = franja_columna(B, 0)
            self.play(FadeIn(fr), FadeIn(C1.rot), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*C1.columnas(A), *C1.coeficientes(B, 0), run_time=1.1)
        self.play(*C1.resultado(), run_time=0.9)
        self.play(*C1.a_columna(P, 0), FadeOut(fr), run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y la segunda columna del producto es <bookmark mark='d'/> la matriz 'A' por la segunda columna de B.""",
                                    """And the second column of the product is <bookmark mark='d'/> the matrix A times the second column of B.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = franja_columna(B, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.5)
            self.play(*C2.columnas(A), *C2.coeficientes(B, 1), run_time=1.1)
        self.play(*C2.resultado(), run_time=0.9)
        self.play(*C2.a_columna(P, 1), FadeOut(fr), run_time=0.9)
        self.wait(2.0)   # antes del resumen, algo más: tiempo para comparar con la cuenta propia

class L03_V01_E05_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = colorea(tx(DEF, font_size=52), C_DEF, 22).move_to([0, 2.0, 0])
        S = colorea(tx(COL, font_size=52), C_COL, 13).move_to([0, 0.6, 0])
        rot = rotulo_columnas().move_to([0, -0.5, 0])
        ORD = ordenes(font_size=48).move_to([0, -2.0, 0])
        cond = Tex(tr("tantas columnas en la primera como filas en la segunda", "as many columns in the first as rows in the second"),
                   font_size=36).set_color(GRAY_A).next_to(ORD, DOWN, buff=0.35)
        
        with self.voiceover(text=tr("""Resumamos. El producto de dos matrices <bookmark mark='d'/> es la matriz cuyas columnas son los productos de la primera matriz por cada columna de la segunda.""",
                                    """Let us sum up. The product of two matrices <bookmark mark='d'/> is the matrix whose columns are the products of the first matrix by each column of the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D[0][0:2]), run_time=1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(D[0][2:]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna del producto <bookmark mark='c'/> es una combinación lineal de las columnas de la primera matriz.""",
                                    """Each column of the product <bookmark mark='c'/> is a linear combination of the columns of the first matrix.""")) as tracker:
            self.play(FadeIn(S), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(rot), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto solo está definido si la primera matriz tiene tantas columnas <bookmark mark='q'/> como filas tiene la segunda.""",
                                    """The product is only defined if the first matrix has as many columns <bookmark mark='q'/> as the second matrix has rows.""")) as tracker:
            self.play(FadeIn(ORD), run_time=0.6)
            resalta(self, [ORD[0][0][5]])
            self.wait_until_bookmark("q")
            resalta(self, [ORD[1][0][3]])
            self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el producto de matrices es asociativo.""",
                                    """In the next video we will see that the product of matrices is associative.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
