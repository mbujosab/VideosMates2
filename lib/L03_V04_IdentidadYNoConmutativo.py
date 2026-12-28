from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("La identidad y el orden de los factores", "The identity and the order of the factors")

COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A   # colores de la tanda de las lecciones 3 a 5: A naranja, B morado
COLOR_VC = COLOR_A                       # los vectores, azul

ID2 = [[1, 0], [0, 1]]                   # columnas de la identidad de orden dos
ID3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]  # y de la de orden tres
E_COLS = [[1, 4], [2, 5], [3, 6]]        # el ejemplo de la identidad: una matriz de orden 2 por 3
NA_COLS = [[1, 0], [1, 1]]               # ejemplo del libro (línea 418): A = [1 1; 0 1]
NB_COLS = [[1, 0], [0, 3]]               # y B = [1 0; 0 3]; A B = [1 3; 0 3] y B A = [1 1; 0 3]
ID_COLS = [[1, 0], [0, 0]]               # A = [1 0; 0 0], igual a su cuadrado (línea 437)
NIL_COLS = [[1, -1], [1, -1]]            # B = [1 1; -1 -1], de cuadrado nulo (línea 447)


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


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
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


def letra_bajo(m, tex, color, y=None, font_size=40):
    """La letra de una matriz numérica, debajo de ella (a la altura y, si se da, para igualar varias letras)."""
    l = tx(tex, color, font_size).next_to(m, DOWN, buff=0.22)
    if y is not None:
        l.set_y(y)
    return l


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def recorre(escena, franjas, pausa=0.12):
    """La franja recorre las columnas: aparece en la primera, pasa a las siguientes y se va."""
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
    """La cuenta de una columna de un producto, en una línea: rótulo = columna·coeficiente + ... = vector (L03-V01).
    Las columnas son las de la primera matriz y los coeficientes, las componentes de la columna de la segunda (a la
    derecha de cada columna). `rot` es la fórmula del rótulo (seis glifos: letra, paréntesis, letra, barra, número,
    paréntesis) y `colores`, los de sus glifos."""
    def __init__(self, A_cols, b, rot, colores, font_size=44, escala=0.8):
        self.rot = colorea(tx(rot, font_size=font_size), colores, 6)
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

    def en(self, punto):
        self.g.move_to(punto)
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


def calcula(escena, C, A, B, j, P, marca_cuenta=None, marca_res=None, rapido=False):
    """La cuenta C de la columna j (desde 0) del producto P = A B, en una locución: franja en la columna de B y rótulo;
    en `marca_cuenta`, la combinación lineal; en `marca_res`, el vector, que viaja a su columna de P. Devuelve la franja
    (la retira quien llama, con la cuenta, cuando acaba la locución)."""
    t = 0.7 if rapido else 1.0
    fr = franja_columna(B, j)
    escena.play(FadeIn(fr), FadeIn(C.rot), run_time=0.4)
    if marca_cuenta:
        escena.wait_until_bookmark(marca_cuenta)
    escena.play(*C.columnas(A), *C.coeficientes(B, j), run_time=t)
    if marca_res:
        escena.wait_until_bookmark(marca_res)
    escena.play(*C.resultado(), run_time=0.9*t)
    escena.play(*C.a_columna(P, j), run_time=0.9*t)
    return fr


def cadena(izq, medio, der, colores, y, x=-3.4, font_size=54):
    """Cadena de dos pasos: «izq = medio» en una fila y «= der» debajo, con los iguales uno bajo el otro. `colores`
    son los de cada trozo. Glifos: izq ( X Y ) | j; medio = X ( Y | j ); der = A | j."""
    L0 = colorea(tx(izq, font_size=font_size), colores[0], 6)
    L1 = colorea(tx("=" + medio, font_size=font_size), colores[1], 7)
    L2 = colorea(tx("=" + der, font_size=font_size), colores[2], 4)
    L0.move_to([x, y, 0])
    L1.next_to(L0, RIGHT, buff=0.25); L1.shift((L0[0][0].get_y() - L1[0][2].get_y())*UP)   # paréntesis a la misma altura
    L2.shift(L1[0][0].get_center() + 0.95*DOWN - L2[0][0].get_center())                    # el igual, bajo el igual
    return L0, L1, L2


def paso_def(L0, L1, run_time=1.0):
    """Definición del producto: (X Y)|j = X(Y|j). Las letras y el selector se copian; los paréntesis viajan."""
    return [FadeIn(L1[0][0])] + [TransformFromCopy(L0[0][a], L1[0][b])
                                 for a, b in ((1, 1), (2, 3), (4, 4), (5, 5), (0, 2), (3, 6))]


def paso_caso(L1, L2, letra):
    """El caso especial: de X(Y|j) queda A|j. `letra` es el índice de la A en L1 (3 en I(A|j), 1 en A(I|j)); lo demás
    (la identidad y los paréntesis) no baja."""
    return [FadeIn(L2[0][0])] + [TransformFromCopy(L1[0][a], L2[0][b]) for a, b in ((letra, 1), (4, 2), (5, 3))]


def numeros(tex_es, tex_en, font_size=44):
    """Una propiedad de los números, con el escalar en amarillo."""
    return MathTex(tr(tex_es, tex_en), tex_template=myTemplate, font_size=font_size).set_color(COLOR_ESCALAR)


def ordenes_identidad(letra, font_size=36):
    """«I de orden m, A de orden m por n», bajo el enunciado (la voz no lo lee)."""
    t = Tex(tr(rf"$\Mat{{I}}$ de orden ${letra}$, \quad $\Mat{{A}}\in\R[m\times n]$",
               rf"$\Mat{{I}}$ of order ${letra}$, \quad $\Mat{{A}}\in\R[m\times n]$"),
            tex_template=myTemplate, font_size=font_size).set_color(GRAY_A)
    return t

class L03_V04_IdentidadYNoConmutativo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        I2m, A, P = matriz(ID2), matriz(E_COLS), matriz(E_COLS)
        ig = tx("=")
        fila([I2m, A, ig, P], pegados=(0,)).move_to([0, 1.75, 0])
        lI, lA = letra_bajo(I2m, r"\Mat{I}", WHITE), letra_bajo(A, r"\Mat{A}", COLOR_MA)
        C1 = Cuenta(ID2, E_COLS[0], r"\Mat{I}\VectCpE*{A}{1}", {2: COLOR_MA}).en([0, -0.9, 0])
        E = colorea(tx(r"\MN{I}{A}=\Mat{A}", font_size=60), {1: COLOR_MA, 3: COLOR_MA}, 4).move_to([0, 0.05, 0])
        cond = ordenes_identidad("m").next_to(E, DOWN, buff=0.3)
        L0, L1, L2 = cadena(r"\elemRp*{\MN{I}{A}}{j}", r"\Mat{I}\VectCpE*{A}{j}", r"\VectC{A}{j}",
                            ({2: COLOR_MA}, {3: COLOR_MA}, {1: COLOR_MA}), y=-1.75)
        R1 = Tex(tr("definición del producto", "definition of the product"), font_size=34).set_color(GRAY_A)
        R1.move_to([1.3, L1.get_y(), 0], aligned_edge=LEFT)
        R2 = colorea(tx(r"\MV{I}{a}=\Vect{a}", font_size=40), {1: COLOR_VC, 3: COLOR_VC}, 4)
        R2.move_to([1.3, L2.get_y(), 0], aligned_edge=LEFT)
        
        with self.voiceover(text=tr("""En este vídeo veremos qué ocurre al multiplicar una matriz por la identidad, y tres cosas que distinguen el producto de matrices del producto de números.""",
                                    """In this video we will see what happens when we multiply a matrix by the identity, and three things that set the product of matrices apart from the product of numbers.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la matriz identidad de orden dos <bookmark mark='a'/> por esta matriz.""",
                                    """Let us multiply the identity matrix of order two <bookmark mark='a'/> by this matrix.""")) as tracker:
            self.play(FadeIn(I2m), FadeIn(lI), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), FadeIn(lA), run_time=0.6)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La primera columna del producto es <bookmark mark='u'/> la identidad por la primera columna de esta matriz. <bookmark mark='c'/> Al hacer la cuenta, <bookmark mark='r'/> obtenemos esa misma columna.""",
                                    """The first column of the product is <bookmark mark='u'/> the identity times the first column of this matrix. <bookmark mark='c'/> Working it out, <bookmark mark='r'/> we get that same column.""")) as tracker:
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, I2m, A, 0, P, marca_cuenta="c", marca_res="r")
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con las otras dos columnas <bookmark mark='d'/> ocurre lo mismo, <bookmark mark='p'/> así que el producto es la matriz de partida.""",
                                    """With the other two columns <bookmark mark='d'/> the same thing happens, <bookmark mark='p'/> so the product is the matrix we started with.""")) as tracker:
            self.play(FadeOut(C1.g), run_time=0.4)   # la cuenta ya no toca
            self.wait_until_bookmark("d")
            for j in (1, 2):
                fr = franja_columna(A, j)
                self.play(FadeIn(fr), run_time=0.15)
                self.play(*[TransformFromCopy(A.get_columns()[j][i], P.get_columns()[j][i]) for i in range(2)], FadeOut(fr), run_time=0.45)
            self.wait_until_bookmark("p")
            iguales = [A, P]; antes = destaca(self, iguales, factor=1.1)
        self.wait(0.5)
        suelta(self, iguales, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz identidad por una matriz <bookmark mark='e'/> da esa misma matriz.""",
                                    """The identity matrix times a matrix <bookmark mark='e'/> gives that same matrix.""")) as tracker:
            self.play(FadeIn(E[0][0:2]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E[0][2:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. Empezamos por <bookmark mark='a'/> una columna cualquiera del producto.""",
                                    """Let us prove it. We start with <bookmark mark='a'/> any column of the product.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L0), run_time=0.6)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='b'/> es la identidad por la columna correspondiente de la segunda matriz.""",
                                    """By the definition of the product of matrices, <bookmark mark='b'/> it is the identity times the corresponding column of the second matrix.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*paso_def(L0, L1), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y la matriz identidad por un vector <bookmark mark='c'/> da ese mismo vector.""",
                                    """And the identity matrix times a vector <bookmark mark='c'/> gives that same vector.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*paso_caso(L1, L2, 3), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L2[0][1:]]; antes = destaca(self, extremos, factor=1.2)
        suelta(self, extremos, antes)
        self.play(Create(marco(E)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una matriz por la identidad", "A matrix times the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, I3m, P = matriz(E_COLS), matriz(ID3), matriz(E_COLS)
        ig = tx("=")
        fila([A, I3m, ig, P], pegados=(0,)).move_to([0, 1.85, 0])
        lI = letra_bajo(I3m, r"\Mat{I}", WHITE); lA = letra_bajo(A, r"\Mat{A}", COLOR_MA, y=lI.get_y())
        C2 = Cuenta(E_COLS, ID3[1], r"\Mat{A}\VectCpE*{I}{2}", {0: COLOR_MA}).en([0, -1.0, 0])
        E = colorea(tx(r"\MN{A}{I}=\Mat{A}", font_size=60), {0: COLOR_MA, 3: COLOR_MA}, 4).move_to([-3.6, -0.15, 0])
        cond = ordenes_identidad("n").next_to(E, DOWN, buff=0.3)
        H = colorea(tx(r"\Mat{A}\VectCpE*{I}{j}=\VectC{A}{j}", font_size=48), {0: COLOR_MA, 7: COLOR_MA}, 10).move_to([3.6, -0.15, 0])
        cajaH = marco(H)
        L0, L1, L2 = cadena(r"\elemRp*{\MN{A}{I}}{j}", r"\Mat{A}\VectCpE*{I}{j}", r"\VectC{A}{j}",
                            ({1: COLOR_MA}, {1: COLOR_MA}, {1: COLOR_MA}), y=-1.75, x=-2.2)
        R1 = Tex(tr("definición del producto", "definition of the product"), font_size=34).set_color(GRAY_A)
        R1.move_to([2.4, L1.get_y(), 0], aligned_edge=LEFT)
        N1 = numeros(r"1\cdot\lambda=\lambda=\lambda\cdot 1", r"1\cdot\lambda=\lambda=\lambda\cdot 1", font_size=52).move_to([0, -1.5, 0])
        F = colorea(tx(r"\MN{I}{A}=\Mat{A}=\MN{A}{I}", font_size=60), {1: COLOR_MA, 3: COLOR_MA, 5: COLOR_MA}, 7).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Multipliquemos ahora esta matriz por la identidad, con la identidad a la derecha. <bookmark mark='c'/> Como la matriz tiene tres columnas, <bookmark mark='i'/> la identidad debe ser de orden tres.""",
                                    """Now let us multiply this matrix by the identity, with the identity on the right. <bookmark mark='c'/> Since the matrix has three columns, <bookmark mark='i'/> the identity must be of order three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(A, j) for j in range(3)], pausa=0.05)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3m), FadeIn(lI), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La segunda columna del producto es <bookmark mark='u'/> la matriz por la segunda columna de la identidad. <bookmark mark='c'/> En esta combinación lineal solo queda la columna multiplicada por uno, <bookmark mark='r'/> que es la segunda columna de la matriz.""",
                                    """The second column of the product is <bookmark mark='u'/> the matrix times the second column of the identity. <bookmark mark='c'/> In this linear combination only the column multiplied by one is left, <bookmark mark='r'/> which is the second column of the matrix.""")) as tracker:
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("u")
            fr = franja_columna(I3m, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(*C2.columnas(A), *C2.coeficientes(I3m, 1), run_time=1.0)
            ceros = [C2.cols[0], C2.coefs[0], C2.cols[2], C2.coefs[2]]   # los sumandos con coeficiente cero, atenuados
            self.play(*[x.animate.set_opacity(0.4) for x in ceros], run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(C2.ig2), FadeIn(C2.res.get_brackets()),
                      *[TransformFromCopy(C2.cols[1].get_entries()[i], C2.res.get_entries()[i]) for i in range(2)], run_time=0.8)
            self.play(*C2.a_columna(P, 1), run_time=0.8)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con las otras dos columnas <bookmark mark='d'/> ocurre lo mismo, <bookmark mark='p'/> y el producto vuelve a ser la matriz de partida.""",
                                    """With the other two columns <bookmark mark='d'/> the same thing happens, <bookmark mark='p'/> and the product is again the matrix we started with.""")) as tracker:
            self.play(FadeOut(C2.g), run_time=0.4)   # la cuenta ya no toca
            self.wait_until_bookmark("d")
            for j in (0, 2):
                fr = franja_columna(I3m, j)
                self.play(FadeIn(fr), run_time=0.15)
                self.play(*[TransformFromCopy(A.get_columns()[j][i], P.get_columns()[j][i]) for i in range(2)], FadeOut(fr), run_time=0.45)
            self.wait_until_bookmark("p")
            iguales = [A, P]; antes = destaca(self, iguales, factor=1.1)
        self.wait(0.5)
        suelta(self, iguales, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz por la matriz identidad <bookmark mark='e'/> también da esa misma matriz.""",
                                    """A matrix times the identity matrix <bookmark mark='e'/> also gives that same matrix.""")) as tracker:
            self.play(FadeIn(E[0][0:2]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E[0][2:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(0.8)
        
        # la pista va antes de la tarjeta y se queda en pantalla, recuadrada: la tarjeta no la repite (una sola pausa)
        with self.voiceover(text=tr("""Para demostrarlo necesitará la definición del producto de matrices y esta regla: <bookmark mark='h'/> una matriz por una columna de la identidad da la columna correspondiente de la matriz.""",
                                    """To prove it you will need the definition of the product of matrices and this rule: <bookmark mark='h'/> a matrix times a column of the identity gives the corresponding column of the matrix.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H), Create(cajaH), run_time=0.8)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\MN{A}{I}=\Mat{A}$.", r"Prove that $\MN{A}{I}=\Mat{A}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarlo.",
                                                 "Pause the video and try to prove it."))
        
        with self.voiceover(text=tr("""Una columna cualquiera del producto <bookmark mark='b'/> es la matriz por la columna correspondiente de la identidad, por la definición del producto.""",
                                    """Any column of the product <bookmark mark='b'/> is the matrix times the corresponding column of the identity, by the definition of the product.""")) as tracker:
            self.play(FadeIn(L0), FadeIn(R1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(*paso_def(L0, L1), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y ya sabemos que <bookmark mark='c'/> eso da la columna correspondiente de la matriz.""",
                                    """And we already know that <bookmark mark='c'/> this gives the corresponding column of the matrix.""")) as tracker:
            regla = [H]; antes = destaca(self, regla, factor=1.12)   # la regla, señalada mientras la voz la usa
            self.wait_until_bookmark("c")
            self.play(*paso_caso(L1, L2, 1), run_time=1.0)
        suelta(self, regla, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L2[0][1:]]; antes = destaca(self, extremos, factor=1.2)
        suelta(self, extremos, antes)
        cajaE = marco(E)
        self.play(Create(cajaE), run_time=0.6)
        self.wait(1.2)
        
        # la demostración se retira; quedan el ejemplo y, debajo, las dos propiedades juntas
        self.play(*[FadeOut(x) for x in (L0, L1, L2, R1, H, cajaH, E, cajaE, cond)], run_time=0.6)
        
        with self.voiceover(text=tr("""La matriz identidad hace el papel <bookmark mark='n'/> del número uno: <bookmark mark='f'/> al multiplicar por ella, <bookmark mark='l'/> por la izquierda <bookmark mark='r'/> o por la derecha, la matriz no cambia.""",
                                    """The identity matrix plays the role <bookmark mark='n'/> of the number one: <bookmark mark='f'/> when we multiply by it, <bookmark mark='l'/> on the left <bookmark mark='r'/> or on the right, the matrix does not change.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N1), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(F), run_time=0.6)
            self.wait_until_bookmark("l")
            lado = [F[0][0:2]]; antes = destaca(self, lado, factor=1.25)
            self.wait_until_bookmark("r")
            suelta(self, lado, antes)
            lado = [F[0][5:7]]; antes = destaca(self, lado, factor=1.25)
        self.wait(0.4)
        suelta(self, lado, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El orden de los factores", "The order of the factors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = numeros(r"2\cdot 3=3\cdot 2", r"2\cdot 3=3\cdot 2", font_size=64).move_to([0, 1.0, 0])
        A1, B1, P = matriz(NA_COLS), matriz(NB_COLS), matriz(producto(NA_COLS, NB_COLS))
        ig1 = tx("=")
        fila([A1, B1, ig1, P], pegados=(0,)).move_to([0, 2.05, 0])
        lA1, lB1 = letra_bajo(A1, r"\Mat{A}", COLOR_MA), letra_bajo(B1, r"\Mat{B}", COLOR_MB)
        B2, A2, Q = matriz(NB_COLS), matriz(NA_COLS), matriz(producto(NB_COLS, NA_COLS))
        ig2 = tx("=")
        fila([B2, A2, ig2, Q], pegados=(0,)).move_to([0, 0.2, 0])
        lB2, lA2 = letra_bajo(B2, r"\Mat{B}", COLOR_MB), letra_bajo(A2, r"\Mat{A}", COLOR_MA)
        donde = [0, -2.0, 0]
        C1 = Cuenta(NA_COLS, NB_COLS[0], r"\Mat{A}\VectCpE*{B}{1}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C2 = Cuenta(NA_COLS, NB_COLS[1], r"\Mat{A}\VectCpE*{B}{2}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C3 = Cuenta(NB_COLS, NA_COLS[0], r"\Mat{B}\VectCpE*{A}{1}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        C4 = Cuenta(NB_COLS, NA_COLS[1], r"\Mat{B}\VectCpE*{A}{2}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        NE = colorea(tx(r"\MN{A}{B}\ne\MN{B}{A}", font_size=64), {0: COLOR_MA, 1: COLOR_MB, 4: COLOR_MB, 5: COLOR_MA}, 6).move_to([0, -1.9, 0])
        rot = Tex(tr("el producto de matrices no es conmutativo", "the product of matrices is not commutative"),
                  font_size=38).set_color(GRAY_A).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Al multiplicar dos números, <bookmark mark='n'/> da igual el orden de los factores. Con las matrices, en cambio, el orden importa.""",
                                    """When we multiply two numbers, <bookmark mark='n'/> the order of the factors does not matter. With matrices, on the other hand, the order matters.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.6)
        self.play(FadeOut(N), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='p'/> y calculemos el producto de la matriz 'A' por la matriz B.""",
                                    """Take these two matrices <bookmark mark='p'/> and let us calculate the product of the matrix A by the matrix B.""")) as tracker:
            self.play(FadeIn(A1), FadeIn(B1), FadeIn(lA1), FadeIn(lB1), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(ig1), FadeIn(P.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Su primera columna es <bookmark mark='u'/> la matriz 'A' por la primera columna de B, <bookmark mark='r'/> que da este vector.""",
                                    """Its first column is <bookmark mark='u'/> the matrix A times the first column of B, <bookmark mark='r'/> which gives this vector.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, A1, B1, 0, P, marca_res="r")
        self.play(FadeOut(fr), FadeOut(C1.g), run_time=0.4)
        self.wait(0.3)
        
        with self.voiceover(text=tr("""Y la segunda columna es <bookmark mark='d'/> la matriz 'A' por la segunda columna de B.""",
                                    """And its second column is <bookmark mark='d'/> the matrix A times the second column of B.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = calcula(self, C2, A1, B1, 1, P)
        self.play(FadeOut(fr), FadeOut(C2.g), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cambiemos ahora el orden de los factores: <bookmark mark='o'/> calculemos el producto de la matriz B por la matriz A.""",
                                    """Now let us change the order of the factors: <bookmark mark='o'/> let us calculate the product of the matrix B by the matrix A.""")) as tracker:
            self.wait_until_bookmark("o")
            # las dos matrices bajan cruzándose (en arco, para que no se atraviesen)
            self.play(TransformFromCopy(B1, B2, path_arc=-PI/3), TransformFromCopy(A1, A2, path_arc=-PI/3),
                      TransformFromCopy(lB1, lB2, path_arc=-PI/3), TransformFromCopy(lA1, lA2, path_arc=-PI/3), run_time=1.3)
            self.play(FadeIn(ig2), FadeIn(Q.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ahora las columnas son <bookmark mark='u'/> la matriz B por la primera columna de A, <bookmark mark='d'/> y la matriz B por la segunda.""",
                                    """Now the columns are <bookmark mark='u'/> the matrix B times the first column of A, <bookmark mark='d'/> and the matrix B times the second one.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C3, B2, A2, 0, Q, rapido=True)
            self.play(FadeOut(fr), FadeOut(C3.g), run_time=0.3)
            self.wait_until_bookmark("d")
            fr = calcula(self, C4, B2, A2, 1, Q, rapido=True)
        self.wait(0.4)
        self.play(FadeOut(fr), FadeOut(C4.g), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los dos productos <bookmark mark='x'/> son distintos.""",
                                    """The two products <bookmark mark='x'/> are different.""")) as tracker:
            prods = [P, Q]; antes = destaca(self, prods, factor=1.1)
            self.wait_until_bookmark("x")
            suelta(self, prods, antes)
            # las componentes que no coinciden: la de la primera fila y la segunda columna
            self.play(Create(marco(P.get_columns()[1][0])), Create(marco(Q.get_columns()[1][0])), FadeIn(NE), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de matrices no es conmutativo: <bookmark mark='c'/> al cambiar el orden de los factores, <bookmark mark='r'/> el resultado puede cambiar.""",
                                    """The product of matrices is not commutative: <bookmark mark='c'/> when we change the order of the factors, <bookmark mark='r'/> the result may change.""")) as tracker:
            self.play(FadeIn(rot), run_time=0.6)
            self.wait_until_bookmark("c")
            lado = [NE[0][0:2]]; antes = destaca(self, lado, factor=1.25)
            self.wait_until_bookmark("r")
            suelta(self, lado, antes)
            lado = [NE[0][4:6]]; antes = destaca(self, lado, factor=1.25)
        self.wait(0.4)
        suelta(self, lado, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una matriz igual a su cuadrado", "A matrix equal to its square"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = colorea(tx(r"\Mat{A}^2=\MN{A}{A}", font_size=54), {0: COLOR_MA, 3: COLOR_MA, 4: COLOR_MA}, 5).move_to([-3.9, 2.25, 0])
        N = numeros(r"\lambda^2=\lambda\ \Rightarrow\ \lambda=0\ \text{ o }\ \lambda=1",
                    r"\lambda^2=\lambda\ \Rightarrow\ \lambda=0\ \text{ or }\ \lambda=1").move_to([3.2, 2.25, 0])
        A1, A2, P = matriz(ID_COLS), matriz(ID_COLS), matriz(producto(ID_COLS, ID_COLS))
        ig = tx("=")
        fila([A1, A2, ig, P], pegados=(0,)).move_to([0, 0.6, 0])
        lA1, lA2 = letra_bajo(A1, r"\Mat{A}", COLOR_MA), letra_bajo(A2, r"\Mat{A}", COLOR_MA)
        donde = [0, -1.9, 0]
        C1 = Cuenta(ID_COLS, ID_COLS[0], r"\Mat{A}\VectCpE*{A}{1}", {0: COLOR_MA, 2: COLOR_MA}).en(donde)
        C2 = Cuenta(ID_COLS, ID_COLS[1], r"\Mat{A}\VectCpE*{A}{2}", {0: COLOR_MA, 2: COLOR_MA}).en(donde)
        K1 = colorea(tx(r"\Mat{A}^2=\Mat{A}", font_size=56), {0: COLOR_MA, 3: COLOR_MA}, 4).move_to([-3.6, -1.9, 0])
        K2 = colorea(tx(r"\Mat{A}\ne\Mat{0}", font_size=56), {0: COLOR_MA}, 4).move_to([0.3, -1.9, 0])
        K3 = colorea(tx(r"\Mat{A}\ne\Mat{I}", font_size=56), {0: COLOR_MA}, 4).move_to([3.8, -1.9, 0])
        
        with self.voiceover(text=tr("""El producto de una matriz cuadrada por sí misma <bookmark mark='a'/> se escribe como un cuadrado.""",
                                    """The product of a square matrix by itself <bookmark mark='a'/> is written as a square.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D[0][3:]), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(D[0][:3]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Entre los números, <bookmark mark='n'/> solo el cero y el uno son iguales a su cuadrado.""",
                                    """Among numbers, <bookmark mark='n'/> only zero and one are equal to their square.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las matrices hay más posibilidades. Multipliquemos <bookmark mark='m'/> esta matriz por sí misma.""",
                                    """With matrices there are more possibilities. Let us multiply <bookmark mark='m'/> this matrix by itself.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(A1), FadeIn(lA1), run_time=0.6)
            self.play(TransformFromCopy(A1, A2), TransformFromCopy(lA1, lA2), run_time=0.8)
        self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""La primera columna del producto es <bookmark mark='u'/> la matriz por su primera columna, <bookmark mark='r'/> y da esa misma columna.""",
                                    """The first column of the product is <bookmark mark='u'/> the matrix times its first column, <bookmark mark='r'/> and it gives that same column.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, A1, A2, 0, P, marca_res="r")
        self.play(FadeOut(fr), FadeOut(C1.g), run_time=0.4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""La segunda columna de la matriz es nula, <bookmark mark='z'/> así que todos los coeficientes son cero <bookmark mark='r'/> y el resultado es el vector nulo.""",
                                    """The second column of the matrix is zero, <bookmark mark='z'/> so all the coefficients are zero <bookmark mark='r'/> and the result is the zero vector.""")) as tracker:
            fr = franja_columna(A2, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.4)
            self.wait_until_bookmark("z")
            self.play(*C2.columnas(A1), *C2.coeficientes(A2, 1), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(*C2.resultado(), run_time=0.9)
            self.play(*C2.a_columna(P, 1), run_time=0.9)
        self.play(FadeOut(fr), FadeOut(C2.g), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Hemos obtenido la misma matriz: <bookmark mark='c'/> es igual a su cuadrado, <bookmark mark='n'/> y no es la matriz nula <bookmark mark='i'/> ni la identidad.""",
                                    """We have obtained the same matrix: <bookmark mark='c'/> it is equal to its square, <bookmark mark='n'/> and it is neither the zero matrix <bookmark mark='i'/> nor the identity.""")) as tracker:
            iguales = [A1, P]; antes = destaca(self, iguales, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, iguales, antes)
            self.play(FadeIn(K1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(K2), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(K3), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una matriz no nula con cuadrado nulo", "A nonzero matrix whose square is zero"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = numeros(r"\lambda^2=0\ \Rightarrow\ \lambda=0", r"\lambda^2=0\ \Rightarrow\ \lambda=0", font_size=48).move_to([0, 2.3, 0])
        B1, B2, P = matriz(NIL_COLS), matriz(NIL_COLS), matriz(producto(NIL_COLS, NIL_COLS))
        ig = tx("=")
        fila([B1, B2, ig, P], pegados=(0,)).move_to([0, 0.7, 0])
        lB1, lB2 = letra_bajo(B1, r"\Mat{B}", COLOR_MB), letra_bajo(B2, r"\Mat{B}", COLOR_MB)
        donde = [0, -1.85, 0]
        C1 = Cuenta(NIL_COLS, NIL_COLS[0], r"\Mat{B}\VectCpE*{B}{1}", {0: COLOR_MB, 2: COLOR_MB}).en(donde)
        C2 = Cuenta(NIL_COLS, NIL_COLS[1], r"\Mat{B}\VectCpE*{B}{2}", {0: COLOR_MB, 2: COLOR_MB}).en(donde)
        K1 = colorea(tx(r"\Mat{B}^2=\Mat{0}", font_size=56), {0: COLOR_MB}, 4).move_to([-2.2, -1.9, 0])
        K2 = colorea(tx(r"\Mat{B}\ne\Mat{0}", font_size=56), {0: COLOR_MB}, 4).move_to([2.2, -1.9, 0])
        
        with self.voiceover(text=tr("""Entre los números, <bookmark mark='n'/> el único cuyo cuadrado es cero es el propio cero.""",
                                    """Among numbers, <bookmark mark='n'/> the only one whose square is zero is zero itself.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='m'/> esta matriz, que no es nula.""",
                                    """Now take <bookmark mark='m'/> this matrix, which is not zero.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(B1), FadeIn(lB1), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\Mat{B}^2$.", r"Calculate $\Mat{B}^2$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el cuadrado de esta matriz.",
                                                 "Pause the video and calculate the square of this matrix."),
                               al_invitar=lambda: self.play(TransformFromCopy(B1, B2), TransformFromCopy(lB1, lB2),
                                                            FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.8))
        
        with self.voiceover(text=tr("""La primera columna del cuadrado es <bookmark mark='u'/> la matriz por su primera columna. <bookmark mark='c'/> Las dos columnas de la matriz son iguales, y los coeficientes son uno y menos uno, <bookmark mark='r'/> así que el resultado es el vector nulo.""",
                                    """The first column of the square is <bookmark mark='u'/> the matrix times its first column. <bookmark mark='c'/> The two columns of the matrix are equal, and the coefficients are one and minus one, <bookmark mark='r'/> so the result is the zero vector.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, B1, B2, 0, P, marca_cuenta="c", marca_res="r")
        self.play(FadeOut(fr), FadeOut(C1.g), run_time=0.4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Con la segunda columna <bookmark mark='d'/> ocurre lo mismo.""",
                                    """With the second column <bookmark mark='d'/> the same thing happens.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = calcula(self, C2, B1, B2, 1, P, rapido=True)
        self.wait(0.4)
        self.play(FadeOut(fr), FadeOut(C2.g), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El cuadrado de esta matriz es <bookmark mark='c'/> la matriz nula, <bookmark mark='n'/> aunque ella no lo es.""",
                                    """The square of this matrix is <bookmark mark='c'/> the zero matrix, <bookmark mark='n'/> although the matrix itself is not zero.""")) as tracker:
            prod = [P]; antes = destaca(self, prod, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, prod, antes)
            self.play(FadeIn(K1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(K2), run_time=0.5)
        self.wait(2.0)   # antes del resumen, algo más

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F = colorea(tx(r"\MN{I}{A}=\Mat{A}=\MN{A}{I}", font_size=56), {1: COLOR_MA, 3: COLOR_MA, 5: COLOR_MA}, 7).move_to([0, 2.2, 0])
        NE = colorea(tx(r"\MN{A}{B}\ne\MN{B}{A}", font_size=56), {0: COLOR_MA, 1: COLOR_MB, 4: COLOR_MB, 5: COLOR_MA}, 6)
        gen = Tex(tr("en general,", "in general,"), font_size=40).set_color(GRAY_A)
        VGroup(gen, NE).arrange(RIGHT, buff=0.4).move_to([0, 0.85, 0])
        S1 = Tex(r"$\Mat{A}^2=\Mat{A}$", tr(r"\ \ no implica que\ \ ", r"\ \ does not imply that\ \ "), r"$\Mat{A}$",
                 tr(" sea ", " is "), r"$\Mat{0}$", tr(" o ", " or "), r"$\Mat{I}$", tex_template=myTemplate, font_size=44).move_to([0, -0.6, 0])
        S2 = Tex(r"$\Mat{B}^2=\Mat{0}$", tr(r"\ \ no implica que\ \ ", r"\ \ does not imply that\ \ "), r"$\Mat{B}$",
                 tr(" sea ", " is "), r"$\Mat{0}$", tex_template=myTemplate, font_size=44).move_to([0, -1.9, 0])
        assert len(S1[0]) == 4 and len(S1[2]) == 1 and len(S2[0]) == 4 and len(S2[2]) == 1
        for x in (S1[0][0], S1[0][3], S1[2][0]):
            x.set_color(COLOR_MA)
        for x in (S2[0][0], S2[2][0]):
            x.set_color(COLOR_MB)
        
        with self.voiceover(text=tr("""Resumamos. Multiplicar una matriz por la identidad, <bookmark mark='i'/> por la izquierda o por la derecha, da esa misma matriz.""",
                                    """Let us sum up. Multiplying a matrix by the identity, <bookmark mark='i'/> on the left or on the right, gives that same matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(F), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de matrices no es conmutativo: <bookmark mark='n'/> al cambiar el orden de los factores, el resultado puede cambiar.""",
                                    """The product of matrices is not commutative: <bookmark mark='n'/> when we change the order of the factors, the result may change.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(gen), FadeIn(NE), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz puede ser igual a su cuadrado <bookmark mark='a'/> sin ser la matriz nula ni la identidad.""",
                                    """A matrix can be equal to its square <bookmark mark='a'/> without being the zero matrix or the identity.""")) as tracker:
            self.play(FadeIn(S1[0]), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S1[1:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el cuadrado de una matriz puede ser la matriz nula <bookmark mark='b'/> sin que ella lo sea.""",
                                    """And the square of a matrix can be the zero matrix <bookmark mark='b'/> without the matrix itself being zero.""")) as tracker:
            self.play(FadeIn(S2[0]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S2[1:]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos otras dos maneras de calcular el producto de matrices.""",
                                    """In the next video we will see two other ways of calculating the product of matrices.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V04_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V04_E01_IdentidadIzquierda(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        I2m, A, P = matriz(ID2), matriz(E_COLS), matriz(E_COLS)
        ig = tx("=")
        fila([I2m, A, ig, P], pegados=(0,)).move_to([0, 1.75, 0])
        lI, lA = letra_bajo(I2m, r"\Mat{I}", WHITE), letra_bajo(A, r"\Mat{A}", COLOR_MA)
        C1 = Cuenta(ID2, E_COLS[0], r"\Mat{I}\VectCpE*{A}{1}", {2: COLOR_MA}).en([0, -0.9, 0])
        E = colorea(tx(r"\MN{I}{A}=\Mat{A}", font_size=60), {1: COLOR_MA, 3: COLOR_MA}, 4).move_to([0, 0.05, 0])
        cond = ordenes_identidad("m").next_to(E, DOWN, buff=0.3)
        L0, L1, L2 = cadena(r"\elemRp*{\MN{I}{A}}{j}", r"\Mat{I}\VectCpE*{A}{j}", r"\VectC{A}{j}",
                            ({2: COLOR_MA}, {3: COLOR_MA}, {1: COLOR_MA}), y=-1.75)
        R1 = Tex(tr("definición del producto", "definition of the product"), font_size=34).set_color(GRAY_A)
        R1.move_to([1.3, L1.get_y(), 0], aligned_edge=LEFT)
        R2 = colorea(tx(r"\MV{I}{a}=\Vect{a}", font_size=40), {1: COLOR_VC, 3: COLOR_VC}, 4)
        R2.move_to([1.3, L2.get_y(), 0], aligned_edge=LEFT)
        
        with self.voiceover(text=tr("""En este vídeo veremos qué ocurre al multiplicar una matriz por la identidad, y tres cosas que distinguen el producto de matrices del producto de números.""",
                                    """In this video we will see what happens when we multiply a matrix by the identity, and three things that set the product of matrices apart from the product of numbers.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la matriz identidad de orden dos <bookmark mark='a'/> por esta matriz.""",
                                    """Let us multiply the identity matrix of order two <bookmark mark='a'/> by this matrix.""")) as tracker:
            self.play(FadeIn(I2m), FadeIn(lI), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), FadeIn(lA), run_time=0.6)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La primera columna del producto es <bookmark mark='u'/> la identidad por la primera columna de esta matriz. <bookmark mark='c'/> Al hacer la cuenta, <bookmark mark='r'/> obtenemos esa misma columna.""",
                                    """The first column of the product is <bookmark mark='u'/> the identity times the first column of this matrix. <bookmark mark='c'/> Working it out, <bookmark mark='r'/> we get that same column.""")) as tracker:
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, I2m, A, 0, P, marca_cuenta="c", marca_res="r")
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con las otras dos columnas <bookmark mark='d'/> ocurre lo mismo, <bookmark mark='p'/> así que el producto es la matriz de partida.""",
                                    """With the other two columns <bookmark mark='d'/> the same thing happens, <bookmark mark='p'/> so the product is the matrix we started with.""")) as tracker:
            self.play(FadeOut(C1.g), run_time=0.4)   # la cuenta ya no toca
            self.wait_until_bookmark("d")
            for j in (1, 2):
                fr = franja_columna(A, j)
                self.play(FadeIn(fr), run_time=0.15)
                self.play(*[TransformFromCopy(A.get_columns()[j][i], P.get_columns()[j][i]) for i in range(2)], FadeOut(fr), run_time=0.45)
            self.wait_until_bookmark("p")
            iguales = [A, P]; antes = destaca(self, iguales, factor=1.1)
        self.wait(0.5)
        suelta(self, iguales, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz identidad por una matriz <bookmark mark='e'/> da esa misma matriz.""",
                                    """The identity matrix times a matrix <bookmark mark='e'/> gives that same matrix.""")) as tracker:
            self.play(FadeIn(E[0][0:2]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E[0][2:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. Empezamos por <bookmark mark='a'/> una columna cualquiera del producto.""",
                                    """Let us prove it. We start with <bookmark mark='a'/> any column of the product.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L0), run_time=0.6)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='b'/> es la identidad por la columna correspondiente de la segunda matriz.""",
                                    """By the definition of the product of matrices, <bookmark mark='b'/> it is the identity times the corresponding column of the second matrix.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*paso_def(L0, L1), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y la matriz identidad por un vector <bookmark mark='c'/> da ese mismo vector.""",
                                    """And the identity matrix times a vector <bookmark mark='c'/> gives that same vector.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*paso_caso(L1, L2, 3), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L2[0][1:]]; antes = destaca(self, extremos, factor=1.2)
        suelta(self, extremos, antes)
        self.play(Create(marco(E)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V04_E02_IdentidadDerecha(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una matriz por la identidad", "A matrix times the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, I3m, P = matriz(E_COLS), matriz(ID3), matriz(E_COLS)
        ig = tx("=")
        fila([A, I3m, ig, P], pegados=(0,)).move_to([0, 1.85, 0])
        lI = letra_bajo(I3m, r"\Mat{I}", WHITE); lA = letra_bajo(A, r"\Mat{A}", COLOR_MA, y=lI.get_y())
        C2 = Cuenta(E_COLS, ID3[1], r"\Mat{A}\VectCpE*{I}{2}", {0: COLOR_MA}).en([0, -1.0, 0])
        E = colorea(tx(r"\MN{A}{I}=\Mat{A}", font_size=60), {0: COLOR_MA, 3: COLOR_MA}, 4).move_to([-3.6, -0.15, 0])
        cond = ordenes_identidad("n").next_to(E, DOWN, buff=0.3)
        H = colorea(tx(r"\Mat{A}\VectCpE*{I}{j}=\VectC{A}{j}", font_size=48), {0: COLOR_MA, 7: COLOR_MA}, 10).move_to([3.6, -0.15, 0])
        cajaH = marco(H)
        L0, L1, L2 = cadena(r"\elemRp*{\MN{A}{I}}{j}", r"\Mat{A}\VectCpE*{I}{j}", r"\VectC{A}{j}",
                            ({1: COLOR_MA}, {1: COLOR_MA}, {1: COLOR_MA}), y=-1.75, x=-2.2)
        R1 = Tex(tr("definición del producto", "definition of the product"), font_size=34).set_color(GRAY_A)
        R1.move_to([2.4, L1.get_y(), 0], aligned_edge=LEFT)
        N1 = numeros(r"1\cdot\lambda=\lambda=\lambda\cdot 1", r"1\cdot\lambda=\lambda=\lambda\cdot 1", font_size=52).move_to([0, -1.5, 0])
        F = colorea(tx(r"\MN{I}{A}=\Mat{A}=\MN{A}{I}", font_size=60), {1: COLOR_MA, 3: COLOR_MA, 5: COLOR_MA}, 7).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Multipliquemos ahora esta matriz por la identidad, con la identidad a la derecha. <bookmark mark='c'/> Como la matriz tiene tres columnas, <bookmark mark='i'/> la identidad debe ser de orden tres.""",
                                    """Now let us multiply this matrix by the identity, with the identity on the right. <bookmark mark='c'/> Since the matrix has three columns, <bookmark mark='i'/> the identity must be of order three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(A, j) for j in range(3)], pausa=0.05)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3m), FadeIn(lI), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La segunda columna del producto es <bookmark mark='u'/> la matriz por la segunda columna de la identidad. <bookmark mark='c'/> En esta combinación lineal solo queda la columna multiplicada por uno, <bookmark mark='r'/> que es la segunda columna de la matriz.""",
                                    """The second column of the product is <bookmark mark='u'/> the matrix times the second column of the identity. <bookmark mark='c'/> In this linear combination only the column multiplied by one is left, <bookmark mark='r'/> which is the second column of the matrix.""")) as tracker:
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("u")
            fr = franja_columna(I3m, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(*C2.columnas(A), *C2.coeficientes(I3m, 1), run_time=1.0)
            ceros = [C2.cols[0], C2.coefs[0], C2.cols[2], C2.coefs[2]]   # los sumandos con coeficiente cero, atenuados
            self.play(*[x.animate.set_opacity(0.4) for x in ceros], run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(C2.ig2), FadeIn(C2.res.get_brackets()),
                      *[TransformFromCopy(C2.cols[1].get_entries()[i], C2.res.get_entries()[i]) for i in range(2)], run_time=0.8)
            self.play(*C2.a_columna(P, 1), run_time=0.8)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con las otras dos columnas <bookmark mark='d'/> ocurre lo mismo, <bookmark mark='p'/> y el producto vuelve a ser la matriz de partida.""",
                                    """With the other two columns <bookmark mark='d'/> the same thing happens, <bookmark mark='p'/> and the product is again the matrix we started with.""")) as tracker:
            self.play(FadeOut(C2.g), run_time=0.4)   # la cuenta ya no toca
            self.wait_until_bookmark("d")
            for j in (0, 2):
                fr = franja_columna(I3m, j)
                self.play(FadeIn(fr), run_time=0.15)
                self.play(*[TransformFromCopy(A.get_columns()[j][i], P.get_columns()[j][i]) for i in range(2)], FadeOut(fr), run_time=0.45)
            self.wait_until_bookmark("p")
            iguales = [A, P]; antes = destaca(self, iguales, factor=1.1)
        self.wait(0.5)
        suelta(self, iguales, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz por la matriz identidad <bookmark mark='e'/> también da esa misma matriz.""",
                                    """A matrix times the identity matrix <bookmark mark='e'/> also gives that same matrix.""")) as tracker:
            self.play(FadeIn(E[0][0:2]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E[0][2:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(0.8)
        
        # la pista va antes de la tarjeta y se queda en pantalla, recuadrada: la tarjeta no la repite (una sola pausa)
        with self.voiceover(text=tr("""Para demostrarlo necesitará la definición del producto de matrices y esta regla: <bookmark mark='h'/> una matriz por una columna de la identidad da la columna correspondiente de la matriz.""",
                                    """To prove it you will need the definition of the product of matrices and this rule: <bookmark mark='h'/> a matrix times a column of the identity gives the corresponding column of the matrix.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H), Create(cajaH), run_time=0.8)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\MN{A}{I}=\Mat{A}$.", r"Prove that $\MN{A}{I}=\Mat{A}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarlo.",
                                                 "Pause the video and try to prove it."))
        
        with self.voiceover(text=tr("""Una columna cualquiera del producto <bookmark mark='b'/> es la matriz por la columna correspondiente de la identidad, por la definición del producto.""",
                                    """Any column of the product <bookmark mark='b'/> is the matrix times the corresponding column of the identity, by the definition of the product.""")) as tracker:
            self.play(FadeIn(L0), FadeIn(R1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(*paso_def(L0, L1), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y ya sabemos que <bookmark mark='c'/> eso da la columna correspondiente de la matriz.""",
                                    """And we already know that <bookmark mark='c'/> this gives the corresponding column of the matrix.""")) as tracker:
            regla = [H]; antes = destaca(self, regla, factor=1.12)   # la regla, señalada mientras la voz la usa
            self.wait_until_bookmark("c")
            self.play(*paso_caso(L1, L2, 1), run_time=1.0)
        suelta(self, regla, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L2[0][1:]]; antes = destaca(self, extremos, factor=1.2)
        suelta(self, extremos, antes)
        cajaE = marco(E)
        self.play(Create(cajaE), run_time=0.6)
        self.wait(1.2)
        
        # la demostración se retira; quedan el ejemplo y, debajo, las dos propiedades juntas
        self.play(*[FadeOut(x) for x in (L0, L1, L2, R1, H, cajaH, E, cajaE, cond)], run_time=0.6)
        
        with self.voiceover(text=tr("""La matriz identidad hace el papel <bookmark mark='n'/> del número uno: <bookmark mark='f'/> al multiplicar por ella, <bookmark mark='l'/> por la izquierda <bookmark mark='r'/> o por la derecha, la matriz no cambia.""",
                                    """The identity matrix plays the role <bookmark mark='n'/> of the number one: <bookmark mark='f'/> when we multiply by it, <bookmark mark='l'/> on the left <bookmark mark='r'/> or on the right, the matrix does not change.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N1), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(F), run_time=0.6)
            self.wait_until_bookmark("l")
            lado = [F[0][0:2]]; antes = destaca(self, lado, factor=1.25)
            self.wait_until_bookmark("r")
            suelta(self, lado, antes)
            lado = [F[0][5:7]]; antes = destaca(self, lado, factor=1.25)
        self.wait(0.4)
        suelta(self, lado, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V04_E03_Orden(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El orden de los factores", "The order of the factors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = numeros(r"2\cdot 3=3\cdot 2", r"2\cdot 3=3\cdot 2", font_size=64).move_to([0, 1.0, 0])
        A1, B1, P = matriz(NA_COLS), matriz(NB_COLS), matriz(producto(NA_COLS, NB_COLS))
        ig1 = tx("=")
        fila([A1, B1, ig1, P], pegados=(0,)).move_to([0, 2.05, 0])
        lA1, lB1 = letra_bajo(A1, r"\Mat{A}", COLOR_MA), letra_bajo(B1, r"\Mat{B}", COLOR_MB)
        B2, A2, Q = matriz(NB_COLS), matriz(NA_COLS), matriz(producto(NB_COLS, NA_COLS))
        ig2 = tx("=")
        fila([B2, A2, ig2, Q], pegados=(0,)).move_to([0, 0.2, 0])
        lB2, lA2 = letra_bajo(B2, r"\Mat{B}", COLOR_MB), letra_bajo(A2, r"\Mat{A}", COLOR_MA)
        donde = [0, -2.0, 0]
        C1 = Cuenta(NA_COLS, NB_COLS[0], r"\Mat{A}\VectCpE*{B}{1}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C2 = Cuenta(NA_COLS, NB_COLS[1], r"\Mat{A}\VectCpE*{B}{2}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C3 = Cuenta(NB_COLS, NA_COLS[0], r"\Mat{B}\VectCpE*{A}{1}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        C4 = Cuenta(NB_COLS, NA_COLS[1], r"\Mat{B}\VectCpE*{A}{2}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        NE = colorea(tx(r"\MN{A}{B}\ne\MN{B}{A}", font_size=64), {0: COLOR_MA, 1: COLOR_MB, 4: COLOR_MB, 5: COLOR_MA}, 6).move_to([0, -1.9, 0])
        rot = Tex(tr("el producto de matrices no es conmutativo", "the product of matrices is not commutative"),
                  font_size=38).set_color(GRAY_A).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Al multiplicar dos números, <bookmark mark='n'/> da igual el orden de los factores. Con las matrices, en cambio, el orden importa.""",
                                    """When we multiply two numbers, <bookmark mark='n'/> the order of the factors does not matter. With matrices, on the other hand, the order matters.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.6)
        self.play(FadeOut(N), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='p'/> y calculemos el producto de la matriz 'A' por la matriz B.""",
                                    """Take these two matrices <bookmark mark='p'/> and let us calculate the product of the matrix A by the matrix B.""")) as tracker:
            self.play(FadeIn(A1), FadeIn(B1), FadeIn(lA1), FadeIn(lB1), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(ig1), FadeIn(P.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Su primera columna es <bookmark mark='u'/> la matriz 'A' por la primera columna de B, <bookmark mark='r'/> que da este vector.""",
                                    """Its first column is <bookmark mark='u'/> the matrix A times the first column of B, <bookmark mark='r'/> which gives this vector.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, A1, B1, 0, P, marca_res="r")
        self.play(FadeOut(fr), FadeOut(C1.g), run_time=0.4)
        self.wait(0.3)
        
        with self.voiceover(text=tr("""Y la segunda columna es <bookmark mark='d'/> la matriz 'A' por la segunda columna de B.""",
                                    """And its second column is <bookmark mark='d'/> the matrix A times the second column of B.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = calcula(self, C2, A1, B1, 1, P)
        self.play(FadeOut(fr), FadeOut(C2.g), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cambiemos ahora el orden de los factores: <bookmark mark='o'/> calculemos el producto de la matriz B por la matriz A.""",
                                    """Now let us change the order of the factors: <bookmark mark='o'/> let us calculate the product of the matrix B by the matrix A.""")) as tracker:
            self.wait_until_bookmark("o")
            # las dos matrices bajan cruzándose (en arco, para que no se atraviesen)
            self.play(TransformFromCopy(B1, B2, path_arc=-PI/3), TransformFromCopy(A1, A2, path_arc=-PI/3),
                      TransformFromCopy(lB1, lB2, path_arc=-PI/3), TransformFromCopy(lA1, lA2, path_arc=-PI/3), run_time=1.3)
            self.play(FadeIn(ig2), FadeIn(Q.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ahora las columnas son <bookmark mark='u'/> la matriz B por la primera columna de A, <bookmark mark='d'/> y la matriz B por la segunda.""",
                                    """Now the columns are <bookmark mark='u'/> the matrix B times the first column of A, <bookmark mark='d'/> and the matrix B times the second one.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C3, B2, A2, 0, Q, rapido=True)
            self.play(FadeOut(fr), FadeOut(C3.g), run_time=0.3)
            self.wait_until_bookmark("d")
            fr = calcula(self, C4, B2, A2, 1, Q, rapido=True)
        self.wait(0.4)
        self.play(FadeOut(fr), FadeOut(C4.g), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los dos productos <bookmark mark='x'/> son distintos.""",
                                    """The two products <bookmark mark='x'/> are different.""")) as tracker:
            prods = [P, Q]; antes = destaca(self, prods, factor=1.1)
            self.wait_until_bookmark("x")
            suelta(self, prods, antes)
            # las componentes que no coinciden: la de la primera fila y la segunda columna
            self.play(Create(marco(P.get_columns()[1][0])), Create(marco(Q.get_columns()[1][0])), FadeIn(NE), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de matrices no es conmutativo: <bookmark mark='c'/> al cambiar el orden de los factores, <bookmark mark='r'/> el resultado puede cambiar.""",
                                    """The product of matrices is not commutative: <bookmark mark='c'/> when we change the order of the factors, <bookmark mark='r'/> the result may change.""")) as tracker:
            self.play(FadeIn(rot), run_time=0.6)
            self.wait_until_bookmark("c")
            lado = [NE[0][0:2]]; antes = destaca(self, lado, factor=1.25)
            self.wait_until_bookmark("r")
            suelta(self, lado, antes)
            lado = [NE[0][4:6]]; antes = destaca(self, lado, factor=1.25)
        self.wait(0.4)
        suelta(self, lado, antes)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V04_E04_IgualASuCuadrado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una matriz igual a su cuadrado", "A matrix equal to its square"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = colorea(tx(r"\Mat{A}^2=\MN{A}{A}", font_size=54), {0: COLOR_MA, 3: COLOR_MA, 4: COLOR_MA}, 5).move_to([-3.9, 2.25, 0])
        N = numeros(r"\lambda^2=\lambda\ \Rightarrow\ \lambda=0\ \text{ o }\ \lambda=1",
                    r"\lambda^2=\lambda\ \Rightarrow\ \lambda=0\ \text{ or }\ \lambda=1").move_to([3.2, 2.25, 0])
        A1, A2, P = matriz(ID_COLS), matriz(ID_COLS), matriz(producto(ID_COLS, ID_COLS))
        ig = tx("=")
        fila([A1, A2, ig, P], pegados=(0,)).move_to([0, 0.6, 0])
        lA1, lA2 = letra_bajo(A1, r"\Mat{A}", COLOR_MA), letra_bajo(A2, r"\Mat{A}", COLOR_MA)
        donde = [0, -1.9, 0]
        C1 = Cuenta(ID_COLS, ID_COLS[0], r"\Mat{A}\VectCpE*{A}{1}", {0: COLOR_MA, 2: COLOR_MA}).en(donde)
        C2 = Cuenta(ID_COLS, ID_COLS[1], r"\Mat{A}\VectCpE*{A}{2}", {0: COLOR_MA, 2: COLOR_MA}).en(donde)
        K1 = colorea(tx(r"\Mat{A}^2=\Mat{A}", font_size=56), {0: COLOR_MA, 3: COLOR_MA}, 4).move_to([-3.6, -1.9, 0])
        K2 = colorea(tx(r"\Mat{A}\ne\Mat{0}", font_size=56), {0: COLOR_MA}, 4).move_to([0.3, -1.9, 0])
        K3 = colorea(tx(r"\Mat{A}\ne\Mat{I}", font_size=56), {0: COLOR_MA}, 4).move_to([3.8, -1.9, 0])
        
        with self.voiceover(text=tr("""El producto de una matriz cuadrada por sí misma <bookmark mark='a'/> se escribe como un cuadrado.""",
                                    """The product of a square matrix by itself <bookmark mark='a'/> is written as a square.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D[0][3:]), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(D[0][:3]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Entre los números, <bookmark mark='n'/> solo el cero y el uno son iguales a su cuadrado.""",
                                    """Among numbers, <bookmark mark='n'/> only zero and one are equal to their square.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las matrices hay más posibilidades. Multipliquemos <bookmark mark='m'/> esta matriz por sí misma.""",
                                    """With matrices there are more possibilities. Let us multiply <bookmark mark='m'/> this matrix by itself.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(A1), FadeIn(lA1), run_time=0.6)
            self.play(TransformFromCopy(A1, A2), TransformFromCopy(lA1, lA2), run_time=0.8)
        self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""La primera columna del producto es <bookmark mark='u'/> la matriz por su primera columna, <bookmark mark='r'/> y da esa misma columna.""",
                                    """The first column of the product is <bookmark mark='u'/> the matrix times its first column, <bookmark mark='r'/> and it gives that same column.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, A1, A2, 0, P, marca_res="r")
        self.play(FadeOut(fr), FadeOut(C1.g), run_time=0.4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""La segunda columna de la matriz es nula, <bookmark mark='z'/> así que todos los coeficientes son cero <bookmark mark='r'/> y el resultado es el vector nulo.""",
                                    """The second column of the matrix is zero, <bookmark mark='z'/> so all the coefficients are zero <bookmark mark='r'/> and the result is the zero vector.""")) as tracker:
            fr = franja_columna(A2, 1)
            self.play(FadeIn(fr), FadeIn(C2.rot), run_time=0.4)
            self.wait_until_bookmark("z")
            self.play(*C2.columnas(A1), *C2.coeficientes(A2, 1), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(*C2.resultado(), run_time=0.9)
            self.play(*C2.a_columna(P, 1), run_time=0.9)
        self.play(FadeOut(fr), FadeOut(C2.g), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Hemos obtenido la misma matriz: <bookmark mark='c'/> es igual a su cuadrado, <bookmark mark='n'/> y no es la matriz nula <bookmark mark='i'/> ni la identidad.""",
                                    """We have obtained the same matrix: <bookmark mark='c'/> it is equal to its square, <bookmark mark='n'/> and it is neither the zero matrix <bookmark mark='i'/> nor the identity.""")) as tracker:
            iguales = [A1, P]; antes = destaca(self, iguales, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, iguales, antes)
            self.play(FadeIn(K1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(K2), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(K3), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V04_E05_CuadradoNulo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una matriz no nula con cuadrado nulo", "A nonzero matrix whose square is zero"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = numeros(r"\lambda^2=0\ \Rightarrow\ \lambda=0", r"\lambda^2=0\ \Rightarrow\ \lambda=0", font_size=48).move_to([0, 2.3, 0])
        B1, B2, P = matriz(NIL_COLS), matriz(NIL_COLS), matriz(producto(NIL_COLS, NIL_COLS))
        ig = tx("=")
        fila([B1, B2, ig, P], pegados=(0,)).move_to([0, 0.7, 0])
        lB1, lB2 = letra_bajo(B1, r"\Mat{B}", COLOR_MB), letra_bajo(B2, r"\Mat{B}", COLOR_MB)
        donde = [0, -1.85, 0]
        C1 = Cuenta(NIL_COLS, NIL_COLS[0], r"\Mat{B}\VectCpE*{B}{1}", {0: COLOR_MB, 2: COLOR_MB}).en(donde)
        C2 = Cuenta(NIL_COLS, NIL_COLS[1], r"\Mat{B}\VectCpE*{B}{2}", {0: COLOR_MB, 2: COLOR_MB}).en(donde)
        K1 = colorea(tx(r"\Mat{B}^2=\Mat{0}", font_size=56), {0: COLOR_MB}, 4).move_to([-2.2, -1.9, 0])
        K2 = colorea(tx(r"\Mat{B}\ne\Mat{0}", font_size=56), {0: COLOR_MB}, 4).move_to([2.2, -1.9, 0])
        
        with self.voiceover(text=tr("""Entre los números, <bookmark mark='n'/> el único cuyo cuadrado es cero es el propio cero.""",
                                    """Among numbers, <bookmark mark='n'/> the only one whose square is zero is zero itself.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos ahora <bookmark mark='m'/> esta matriz, que no es nula.""",
                                    """Now take <bookmark mark='m'/> this matrix, which is not zero.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(B1), FadeIn(lB1), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule $\Mat{B}^2$.", r"Calculate $\Mat{B}^2$."),
                               invitacion_voz=tr("Pause el vídeo y calcule el cuadrado de esta matriz.",
                                                 "Pause the video and calculate the square of this matrix."),
                               al_invitar=lambda: self.play(TransformFromCopy(B1, B2), TransformFromCopy(lB1, lB2),
                                                            FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.8))
        
        with self.voiceover(text=tr("""La primera columna del cuadrado es <bookmark mark='u'/> la matriz por su primera columna. <bookmark mark='c'/> Las dos columnas de la matriz son iguales, y los coeficientes son uno y menos uno, <bookmark mark='r'/> así que el resultado es el vector nulo.""",
                                    """The first column of the square is <bookmark mark='u'/> the matrix times its first column. <bookmark mark='c'/> The two columns of the matrix are equal, and the coefficients are one and minus one, <bookmark mark='r'/> so the result is the zero vector.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C1, B1, B2, 0, P, marca_cuenta="c", marca_res="r")
        self.play(FadeOut(fr), FadeOut(C1.g), run_time=0.4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Con la segunda columna <bookmark mark='d'/> ocurre lo mismo.""",
                                    """With the second column <bookmark mark='d'/> the same thing happens.""")) as tracker:
            self.wait_until_bookmark("d")
            fr = calcula(self, C2, B1, B2, 1, P, rapido=True)
        self.wait(0.4)
        self.play(FadeOut(fr), FadeOut(C2.g), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El cuadrado de esta matriz es <bookmark mark='c'/> la matriz nula, <bookmark mark='n'/> aunque ella no lo es.""",
                                    """The square of this matrix is <bookmark mark='c'/> the zero matrix, <bookmark mark='n'/> although the matrix itself is not zero.""")) as tracker:
            prod = [P]; antes = destaca(self, prod, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, prod, antes)
            self.play(FadeIn(K1), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(K2), run_time=0.5)
        self.wait(2.0)   # antes del resumen, algo más

class L03_V04_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F = colorea(tx(r"\MN{I}{A}=\Mat{A}=\MN{A}{I}", font_size=56), {1: COLOR_MA, 3: COLOR_MA, 5: COLOR_MA}, 7).move_to([0, 2.2, 0])
        NE = colorea(tx(r"\MN{A}{B}\ne\MN{B}{A}", font_size=56), {0: COLOR_MA, 1: COLOR_MB, 4: COLOR_MB, 5: COLOR_MA}, 6)
        gen = Tex(tr("en general,", "in general,"), font_size=40).set_color(GRAY_A)
        VGroup(gen, NE).arrange(RIGHT, buff=0.4).move_to([0, 0.85, 0])
        S1 = Tex(r"$\Mat{A}^2=\Mat{A}$", tr(r"\ \ no implica que\ \ ", r"\ \ does not imply that\ \ "), r"$\Mat{A}$",
                 tr(" sea ", " is "), r"$\Mat{0}$", tr(" o ", " or "), r"$\Mat{I}$", tex_template=myTemplate, font_size=44).move_to([0, -0.6, 0])
        S2 = Tex(r"$\Mat{B}^2=\Mat{0}$", tr(r"\ \ no implica que\ \ ", r"\ \ does not imply that\ \ "), r"$\Mat{B}$",
                 tr(" sea ", " is "), r"$\Mat{0}$", tex_template=myTemplate, font_size=44).move_to([0, -1.9, 0])
        assert len(S1[0]) == 4 and len(S1[2]) == 1 and len(S2[0]) == 4 and len(S2[2]) == 1
        for x in (S1[0][0], S1[0][3], S1[2][0]):
            x.set_color(COLOR_MA)
        for x in (S2[0][0], S2[2][0]):
            x.set_color(COLOR_MB)
        
        with self.voiceover(text=tr("""Resumamos. Multiplicar una matriz por la identidad, <bookmark mark='i'/> por la izquierda o por la derecha, da esa misma matriz.""",
                                    """Let us sum up. Multiplying a matrix by the identity, <bookmark mark='i'/> on the left or on the right, gives that same matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(F), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de matrices no es conmutativo: <bookmark mark='n'/> al cambiar el orden de los factores, el resultado puede cambiar.""",
                                    """The product of matrices is not commutative: <bookmark mark='n'/> when we change the order of the factors, the result may change.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(gen), FadeIn(NE), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz puede ser igual a su cuadrado <bookmark mark='a'/> sin ser la matriz nula ni la identidad.""",
                                    """A matrix can be equal to its square <bookmark mark='a'/> without being the zero matrix or the identity.""")) as tracker:
            self.play(FadeIn(S1[0]), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S1[1:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el cuadrado de una matriz puede ser la matriz nula <bookmark mark='b'/> sin que ella lo sea.""",
                                    """And the square of a matrix can be the zero matrix <bookmark mark='b'/> without the matrix itself being zero.""")) as tracker:
            self.play(FadeIn(S2[0]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S2[1:]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos otras dos maneras de calcular el producto de matrices.""",
                                    """In the next video we will see two other ways of calculating the product of matrices.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
