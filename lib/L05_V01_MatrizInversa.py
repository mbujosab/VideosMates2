from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("La matriz inversa", "The inverse matrix")

# colores de la tanda de las lecciones 3 a 5: A naranja, B morado, C verde vivo
COLOR_MA, COLOR_MB, COLOR_MC = COLOR_B, PURPLE_A, ManimColor("#57E05A")

ID2 = [[1, 0], [0, 1]]                   # columnas de la identidad de orden dos
EA_COLS = [[2, 1], [1, 1]]               # el ejemplo: A = [2 1; 1 1]
EB_COLS = [[1, -1], [-1, 2]]             # y su inversa, B = [1 -1; -1 2]
SG_COLS = [[1, 0], [0, 0]]               # una matriz singular que no es nula: A = [1 0; 0 0]


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


assert producto(EA_COLS, EB_COLS) == ID2 and producto(EB_COLS, EA_COLS) == ID2   # cada una es la inversa de la otra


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


def resalta(escena, mobs, factor=1.3, run_time=0.25):
    """La indicación habitual para lo que es blanco: crece y se pone en amarillo. Se deshace con suelta."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.scale(factor).set_color(COLOR_ESCALAR) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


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


def numeros(tex, font_size=44):
    """Una propiedad de los números, en amarillo."""
    return MathTex(tex, tex_template=myTemplate, font_size=font_size).set_color(COLOR_ESCALAR)


def copia(origen, destino, pares, **kw):
    """Los glifos de `destino` que nacen de glifos de `origen`: pares (índice en origen, índice en destino)."""
    return [TransformFromCopy(origen[0][a], destino[0][b], **kw) for a, b in pares]


def cadena_unica(x=-3.9, y=0.45, dy=0.72, font_size=52):
    """La cadena de la unicidad (líneas 79-86 del libro, con C en vez de B'): B a la izquierda, «= B I» a su derecha
    y los cuatro pasos siguientes debajo, con los iguales uno bajo el otro."""
    cA, cB, cC = COLOR_MA, COLOR_MB, COLOR_MC
    L0 = colorea(tx(r"\Mat{B}", font_size=font_size), {0: cB}, 1)
    L1 = colorea(tx(r"=\Mat{B}\Mat{I}", font_size=font_size), {1: cB}, 3)
    L2 = colorea(tx(r"=\Mat{B}(\MN{A}{C})", font_size=font_size), {1: cB, 3: cA, 4: cC}, 6)
    L3 = colorea(tx(r"=(\MN{B}{A})\Mat{C}", font_size=font_size), {2: cB, 3: cA, 5: cC}, 6)
    L4 = colorea(tx(r"=\MN{I}{C}", font_size=font_size), {2: cC}, 3)
    L5 = colorea(tx(r"=\Mat{C}", font_size=font_size), {1: cC}, 2)
    L0.move_to([x, y, 0])
    L1.next_to(L0, RIGHT, buff=0.25); L1.shift((L0[0][0].get_y() - L1[0][1].get_y())*UP)   # las dos B, a la misma altura
    for k, L in enumerate((L2, L3, L4, L5), start=1):
        L.shift(L1[0][0].get_center() + k*dy*DOWN - L[0][0].get_center())                  # el igual, bajo el igual
    return L0, L1, L2, L3, L4, L5


def rotulo(texto_o_formula, linea, x=-0.4, font_size=34):
    """El rótulo de un paso, a la derecha de su línea y a la altura de su igual: un texto gris o una fórmula."""
    r = texto_o_formula if isinstance(texto_o_formula, Mobject) else Tex(texto_o_formula, font_size=font_size).set_color(GRAY_A)
    return r.move_to([x, linea[0][0].get_y(), 0], aligned_edge=LEFT)

class L05_V01_MatrizInversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        N1, N2 = numeros(r"2\cdot\tfrac{1}{2}=1", font_size=64), numeros(r"\tfrac{1}{2}\cdot 2=1", font_size=64)
        VGroup(N1, N2).arrange(RIGHT, buff=1.8).move_to([0, 1.0, 0])
        F = colorea(tx(r"\MN{I}{A}=\Mat{A}=\MN{A}{I}", font_size=56), {1: COLOR_MA, 3: COLOR_MA, 5: COLOR_MA}, 7).move_to([0, -0.9, 0])
        A1, B1, P = matriz(EA_COLS), matriz(EB_COLS), matriz(producto(EA_COLS, EB_COLS))
        ig1 = tx("=")
        fila([A1, B1, ig1, P], pegados=(0,)).move_to([0, 1.85, 0])
        lA1, lB1 = letra_bajo(A1, r"\Mat{A}", COLOR_MA), letra_bajo(B1, r"\Mat{B}", COLOR_MB)
        B2, A2, Q = matriz(EB_COLS), matriz(EA_COLS), matriz(producto(EB_COLS, EA_COLS))
        ig2 = tx("=")
        fila([B2, A2, ig2, Q], pegados=(0,)).move_to([0, -0.15, 0])
        lB2, lA2 = letra_bajo(B2, r"\Mat{B}", COLOR_MB), letra_bajo(A2, r"\Mat{A}", COLOR_MA)
        donde = [0, -2.3, 0]
        C1 = Cuenta(EA_COLS, EB_COLS[0], r"\Mat{A}\VectCpE*{B}{1}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C2 = Cuenta(EA_COLS, EB_COLS[1], r"\Mat{A}\VectCpE*{B}{2}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C3 = Cuenta(EB_COLS, EA_COLS[0], r"\Mat{B}\VectCpE*{A}{1}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        C4 = Cuenta(EB_COLS, EA_COLS[1], r"\Mat{B}\VectCpE*{A}{2}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        N3 = numeros(r"2\cdot\tfrac{1}{2}=\tfrac{1}{2}\cdot 2=1", font_size=60).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos la inversa de una matriz, y veremos que, cuando existe, es única.""",
                                    """In this video we will define the inverse of a matrix, and we will see that, when it exists, it is unique.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos por los números. El inverso de dos es un medio: <bookmark mark='a'/> al multiplicarlos, <bookmark mark='b'/> en cualquier orden, obtenemos uno.""",
                                    """Let us start with numbers. The inverse of two is its reciprocal, one half: <bookmark mark='a'/> when we multiply them, <bookmark mark='b'/> in either order, we get one.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(N1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(N2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Entre las matrices, el papel del número uno <bookmark mark='i'/> lo hace la matriz identidad.""",
                                    """Among matrices, the role of the number one <bookmark mark='i'/> is played by the identity matrix.""")) as tracker:
            unos = [N1[0][6], N2[0][6]]; resto = [N1[0][0:6], N2[0][0:6]]   # los dos unos, mientras la voz habla del uno
            antes = destaca(self, unos, atenua=resto, factor=1.4)           # (lo demás, también amarillo, se atenúa)
            self.wait_until_bookmark("i")
            suelta(self, [*unos, *resto], antes)
            self.play(FadeIn(F), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(N1), FadeOut(N2), FadeOut(F), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='p'/> y calculemos su producto.""",
                                    """Take these two matrices <bookmark mark='p'/> and let us calculate their product.""")) as tracker:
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
        self.wait(0.5)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='x'/> es la matriz identidad de orden dos.""",
                                    """The product <bookmark mark='x'/> is the identity matrix of order two.""")) as tracker:
            self.wait_until_bookmark("x")
            prod = [P]; antes = destaca(self, prod, factor=1.12)
        self.wait(0.4)
        suelta(self, prod, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cambiemos ahora <bookmark mark='o'/> el orden de los factores.""",
                                    """Now let us change <bookmark mark='o'/> the order of the factors.""")) as tracker:
            self.wait_until_bookmark("o")
            # las dos matrices bajan cruzándose (en arco, para que no se atraviesen)
            self.play(TransformFromCopy(B1, B2, path_arc=-PI/3), TransformFromCopy(A1, A2, path_arc=-PI/3),
                      TransformFromCopy(lB1, lB2, path_arc=-PI/3), TransformFromCopy(lA1, lA2, path_arc=-PI/3), run_time=1.3)
        self.play(FadeIn(ig2), FadeIn(Q.get_brackets()), run_time=0.5)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule el producto $\MN{B}{A}$.", r"Calculate the product $\MN{B}{A}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule este otro producto.",
                                                 "Pause the video and calculate this other product."))
        
        with self.voiceover(text=tr("""Ahora las columnas son <bookmark mark='u'/> la matriz B por la primera columna de A, <bookmark mark='d'/> y la matriz B por la segunda.""",
                                    """Now the columns are <bookmark mark='u'/> the matrix B times the first column of A, <bookmark mark='d'/> and the matrix B times the second one.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C3, B2, A2, 0, Q, rapido=True)
            self.play(FadeOut(fr), FadeOut(C3.g), run_time=0.3)
            self.wait_until_bookmark("d")
            fr = calcula(self, C4, B2, A2, 1, Q, rapido=True)
        self.wait(0.4)
        self.play(FadeOut(fr), FadeOut(C4.g), run_time=0.4)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Volvemos a obtener <bookmark mark='x'/> la matriz identidad.""",
                                    """Again we get <bookmark mark='x'/> the identity matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            prods = [P, Q]; antes = destaca(self, prods, factor=1.12)
        self.wait(0.4)
        suelta(self, prods, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Estas dos matrices se comportan <bookmark mark='n'/> como un número y su inverso.""",
                                    """These two matrices behave <bookmark mark='n'/> like a number and its inverse.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N3), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matriz invertible", "Invertible matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D1 = Tex(r"$\Mat{A}$", tr(r" es \textbf{invertible} (tiene inversa)", r" is \textbf{invertible} (has an inverse)"),
                 tex_template=myTemplate, font_size=42).move_to([0, 2.35, 0])
        D2 = Tex(tr("si existe otra matriz ", "if there exists another matrix "), r"$\Mat{B}$",
                 tr(" del mismo orden tal que", " of the same order such that"), tex_template=myTemplate, font_size=42).move_to([0, 1.65, 0])
        assert len(D1[0]) == 1 and len(D2[1]) == 1
        D1[0].set_color(COLOR_MA); D2[1].set_color(COLOR_MB)
        DF = colorea(tx(r"\MN{A}{B}=\MN{B}{A}=\Mat{I}", font_size=64),
                     {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}, 7).move_to([0, 0.7, 0])
        Q1 = colorea(tx(r"\Mat{A},\ \Mat{B}\in\R[m\times n]", font_size=44), {0: COLOR_MA, 2: COLOR_MB}, 8)
        Q2 = tx(r"\Rightarrow\quad n=m", font_size=44)
        VGroup(Q1, Q2).arrange(RIGHT, buff=0.5).move_to([0, -0.55, 0])
        Q2.shift((Q1[0][7].get_bottom()[1] - Q2[0][1].get_bottom()[1])*UP)   # las dos n, sobre la misma línea
        # el ejemplo de la escena 1, en pequeño
        ea, eb, eb2, ea2, ei = (matriz(c, escala=0.6) for c in (EA_COLS, EB_COLS, EB_COLS, EA_COLS, ID2))
        g1, g2 = tx("=", font_size=40), tx("=", font_size=40)
        fila([ea, eb, g1, eb2, ea2, g2, ei], pegados=(0, 3)).move_to([0, -2.1, 0])
        letras = VGroup(*[letra_bajo(m, t, c, font_size=34) for m, t, c in ((ea, r"\Mat{A}", COLOR_MA), (eb, r"\Mat{B}", COLOR_MB),
                                                                            (eb2, r"\Mat{B}", COLOR_MB), (ea2, r"\Mat{A}", COLOR_MA),
                                                                            (ei, r"\Mat{I}", WHITE))])
        ejemplo = VGroup(ea, eb, g1, eb2, ea2, g2, ei, letras)
        
        with self.voiceover(text=tr("""Una matriz es invertible, o tiene inversa, <bookmark mark='e'/> si existe otra matriz del mismo orden <bookmark mark='p'/> tal que, al multiplicarlas, <bookmark mark='q'/> con cualquiera de las dos a la izquierda, <bookmark mark='i'/> el resultado es la matriz identidad.""",
                                    """A matrix is invertible, or has an inverse, <bookmark mark='e'/> if there exists another matrix of the same order <bookmark mark='p'/> such that, when we multiply them, <bookmark mark='q'/> with either of the two on the left, <bookmark mark='i'/> the result is the identity matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D1), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(D2), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(DF[0][0:2]), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(DF[0][2:5]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(DF[0][5:]), run_time=0.5)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Las dos matrices tienen que ser cuadradas: <bookmark mark='o'/> como son del mismo orden, <bookmark mark='n'/> su producto solo existe si tienen tantas columnas como filas.""",
                                    """The two matrices have to be square: <bookmark mark='o'/> since they are of the same order, <bookmark mark='n'/> their product only exists if they have as many columns as rows.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(Q1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Q2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las dos matrices que acabamos de multiplicar <bookmark mark='x'/> cumplen la definición: cada una de ellas es invertible.""",
                                    """The two matrices we have just multiplied <bookmark mark='x'/> satisfy the definition: each of them is invertible.""")) as tracker:
            self.play(FadeIn(VGroup(ea, eb, eb2, ea2, letras[:4])), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(g1), FadeIn(g2), FadeIn(ei), FadeIn(letras[4]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La inversa es única", "The inverse is unique"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        H1 = colorea(tx(r"\MN{A}{B}=\MN{B}{A}=\Mat{I}", font_size=50), {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}, 7).move_to([-3.4, 2.35, 0])
        H2 = colorea(tx(r"\MN{A}{C}=\MN{C}{A}=\Mat{I}", font_size=50), {0: COLOR_MA, 1: COLOR_MC, 3: COLOR_MC, 4: COLOR_MA}, 7).move_to([3.4, 2.35, 0])
        Hy = Tex(tr("y", "and"), font_size=40).set_color(GRAY_A).move_to([0, 2.35, 0])
        Et = Tex(tr("entonces", "then"), font_size=40).set_color(GRAY_A)
        E = colorea(tx(r"\Mat{B}=\Mat{C}", font_size=56), {0: COLOR_MB, 2: COLOR_MC}, 3)
        VGroup(Et, E).arrange(RIGHT, buff=0.45).move_to([0, 1.4, 0])
        L0, L1, L2, L3, L4, L5 = cadena_unica()
        R1 = rotulo(tr("una matriz por la identidad", "a matrix times the identity"), L1)
        R2 = rotulo(colorea(tx(r"\MN{A}{C}=\Mat{I}", font_size=40), {0: COLOR_MA, 1: COLOR_MC}, 4), L2)
        R3 = rotulo(tr("el producto es asociativo", "the product is associative"), L3)
        R4 = rotulo(colorea(tx(r"\MN{B}{A}=\Mat{I}", font_size=40), {0: COLOR_MB, 1: COLOR_MA}, 4), L4)
        R5 = rotulo(tr("la identidad por una matriz", "the identity times a matrix"), L5)
        
        with self.voiceover(text=tr("""Una matriz invertible podría tener, en principio, más de una inversa. Vamos a demostrar que no es así.""",
                                    """An invertible matrix could, in principle, have more than one inverse. Let us prove that it does not.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Supongamos que hay dos matrices, <bookmark mark='b'/> B y C, que cumplen la definición con la misma matriz A.""",
                                    """Suppose there are two matrices, <bookmark mark='b'/> B and C, that satisfy the definition with the same matrix A.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(H1), run_time=0.5)
            self.play(FadeIn(Hy), FadeIn(H2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veremos que entonces <bookmark mark='e'/> esas dos matrices son iguales.""",
                                    """We will see that then <bookmark mark='e'/> those two matrices are equal.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(Et), FadeIn(E), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Empezamos por <bookmark mark='a'/> la matriz B. Al multiplicarla <bookmark mark='i'/> por la identidad, no cambia.""",
                                    """We start with <bookmark mark='a'/> the matrix B. When we multiply it <bookmark mark='i'/> by the identity, it does not change.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L0), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(R1), FadeIn(L1[0][0]), *copia(L0, L1, [(0, 1)]), FadeIn(L1[0][2]), run_time=0.9)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""La identidad es <bookmark mark='h'/> el producto de la matriz 'A' por la matriz C, <bookmark mark='s'/> así que podemos sustituirla por ese producto.""",
                                    """The identity is <bookmark mark='h'/> the product of the matrix A by the matrix C, <bookmark mark='s'/> so we can replace it by that product.""")) as tracker:
            self.play(FadeIn(L2[0][0]), *copia(L1, L2, [(1, 1)]), run_time=0.6)   # lo que no cambia
            self.wait_until_bookmark("h")
            usada = [H2[0][0:2], H2[0][6]]; resto = [H2[0][2:6]]
            antes = destaca(self, usada, atenua=resto, factor=1.2)   # la parte de la hipótesis que usa el paso, mientras se habla de ella
            self.play(FadeIn(R2), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(*copia(H2, L2, [(0, 3), (1, 4)]), FadeIn(L2[0][2]), FadeIn(L2[0][5]), run_time=1.0)
        suelta(self, [*usada, *resto], antes)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""El producto de matrices es asociativo, <bookmark mark='d'/> así que podemos desplazar los paréntesis.""",
                                    """The product of matrices is associative, <bookmark mark='d'/> so we can move the parentheses.""")) as tracker:
            self.play(FadeIn(R3), FadeIn(L3[0][0]), *copia(L2, L3, [(1, 2), (3, 3), (4, 5)]), run_time=0.8)   # las letras
            self.wait_until_bookmark("d")
            self.play(*copia(L2, L3, [(2, 1), (5, 4)]), run_time=1.0)                                        # los paréntesis viajan
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Ahora los paréntesis encierran <bookmark mark='h'/> el producto de la matriz B por la matriz A, <bookmark mark='s'/> que también es la identidad.""",
                                    """Now the parentheses enclose <bookmark mark='h'/> the product of the matrix B by the matrix A, <bookmark mark='s'/> which is also the identity.""")) as tracker:
            self.play(FadeIn(L4[0][0]), *copia(L3, L4, [(5, 2)]), run_time=0.6)   # lo que no cambia
            self.wait_until_bookmark("h")
            usada = [H1[0][3:5], H1[0][6]]; resto = [H1[0][0:3], H1[0][5]]
            antes = destaca(self, usada, atenua=resto, factor=1.2)
            self.play(FadeIn(R4), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeTransform(L3[0][1:5].copy(), L4[0][1]), run_time=1.0)   # el paréntesis entero se convierte en la identidad
        suelta(self, [*usada, *resto], antes)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Y la identidad por una matriz <bookmark mark='c'/> da esa misma matriz.""",
                                    """And the identity times a matrix <bookmark mark='c'/> gives that same matrix.""")) as tracker:
            self.play(FadeIn(R5), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(L5[0][0]), *copia(L4, L5, [(2, 1)]), run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales: <bookmark mark='u'/> la inversa de una matriz, si existe, es única.""",
                                    """So <bookmark mark='x'/> the two matrices are equal: <bookmark mark='u'/> the inverse of a matrix, if it exists, is unique.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L5[0][1:]]; antes = destaca(self, extremos, factor=1.25)
            self.wait_until_bookmark("u")
            suelta(self, extremos, antes)
            self.play(Create(marco(E)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La matriz inversa", "The inverse matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = tx(r"\InvMat{A}", COLOR_MA, font_size=110).move_to([-4.9, 1.75, 0])
        assert len(S[0]) == 3
        cD = {k: COLOR_MA for k in (0, 2, 3, 4, 8, 9, 10, 12)}
        D = colorea(tx(r"\Mat{A}\InvMatpE{A}=\InvMatpE{A}\Mat{A}=\Mat{I}", font_size=54), cD, 15).move_to([1.3, 2.2, 0])
        G = colorea(tx(r"\Invp{\InvMat{A}}=\Mat{A}", font_size=54), {k: COLOR_MA for k in (1, 2, 3, 5, 6, 8)}, 9).move_to([1.3, 1.0, 0])
        Dn = colorea(tx(r"\Mat{A}\InvMat{A}=\InvMat{A}\Mat{A}=\Mat{I}", font_size=54),
                     {k: COLOR_MA for k in (0, 1, 2, 3, 5, 6, 7, 8)}, 11).move_to([1.3, -0.35, 0])
        Nn = numeros(r"ab^2=a(b^2)", font_size=48).move_to([-4.6, -0.35, 0])
        P1 = colorea(tx(r"\InvMatp{AB}", font_size=54), {1: COLOR_MA, 2: COLOR_MB}, 6).move_to([-1.6, -1.9, 0])
        P2 = colorea(tx(r"\Mat{A}\InvMat{B}=\Mat{A}\InvMatpE*{B}", font_size=54),
                     {0: COLOR_MA, 5: COLOR_MA, **{k: COLOR_MB for k in (1, 2, 3, 7, 8, 9)}}, 11).move_to([3.0, -1.9, 0])
        
        with self.voiceover(text=tr("""Como la inversa es única, podemos darle un símbolo: <bookmark mark='s'/> la letra de la matriz con el exponente menos uno.""",
                                    """Since the inverse is unique, we can give it a symbol: <bookmark mark='s'/> the letter of the matrix with the exponent minus one.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S[0][0]), run_time=0.5)
            self.play(FadeIn(S[0][1:]), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz inversa es la única matriz <bookmark mark='d'/> que cumple estas igualdades.""",
                                    """The inverse matrix is the only matrix <bookmark mark='d'/> that satisfies these equalities.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(D), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En ellas, <bookmark mark='a'/> la matriz <bookmark mark='b'/> y su inversa intervienen del mismo modo. Así que la inversa también es invertible, <bookmark mark='r'/> y su inversa es la matriz de partida.""",
                                    """In them, <bookmark mark='a'/> the matrix <bookmark mark='b'/> and its inverse play the same role. So the inverse is also invertible, <bookmark mark='r'/> and its inverse is the matrix we started with.""")) as tracker:
            self.wait_until_bookmark("a")
            cosa = [D[0][0], D[0][12]]; antes = destaca(self, cosa, factor=1.3)
            self.wait_until_bookmark("b")
            suelta(self, cosa, antes)
            cosa = [D[0][2:5], D[0][8:11]]; antes = destaca(self, cosa, factor=1.2)
            self.wait(0.8)
            suelta(self, cosa, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(G), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""El exponente menos uno afecta solo a la letra sobre la que está escrito, <bookmark mark='n'/> como el exponente de un número.""",
                                    """The exponent minus one affects only the letter it is written on, <bookmark mark='n'/> like the exponent of a number.""")) as tracker:
            cosa = [S[0][1:]]; antes = resalta(self, cosa, factor=1.25)   # el exponente del símbolo, mientras la voz habla de él
            self.wait_until_bookmark("n")
            suelta(self, cosa, antes)
            self.play(FadeIn(Nn), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso <bookmark mark='q'/> estos paréntesis no son necesarios, <bookmark mark='w'/> y podemos escribir las igualdades sin ellos.""",
                                    """That is why <bookmark mark='q'/> these parentheses are not needed, <bookmark mark='w'/> and we can write the equalities without them.""")) as tracker:
            self.wait_until_bookmark("q")
            par = [D[0][k] for k in (1, 5, 7, 11)]; antes = resalta(self, par, factor=1.2)
            self.wait_until_bookmark("w")
            # todo baja salvo los paréntesis
            self.play(*copia(D, Dn, [(0, 0), (2, 1), (3, 2), (4, 3), (6, 4), (8, 5), (9, 6), (10, 7), (12, 8), (13, 9), (14, 10)]), run_time=1.1)
        suelta(self, par, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Para la inversa de un producto, en cambio, <bookmark mark='p'/> los paréntesis son necesarios: <bookmark mark='s'/> sin ellos, la inversa es solo la de la segunda matriz.""",
                                    """For the inverse of a product, on the other hand, <bookmark mark='p'/> the parentheses are needed: <bookmark mark='s'/> without them, the inverse is only that of the second matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(P1), run_time=0.6)
            par = [P1[0][0], P1[0][3]]; antes = resalta(self, par, factor=1.2)
            self.wait_until_bookmark("s")
            suelta(self, par, antes)
            self.play(FadeIn(P2[0][0:4]), run_time=0.5)
            self.play(FadeIn(P2[0][4:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matriz singular", "Singular matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        T = Tex(tr("una matriz cuadrada que no tiene inversa", "a square matrix that has no inverse"),
                tr(r" es \textbf{singular}", r" is \textbf{singular}"), font_size=42).move_to([0, 2.45, 0])
        N = numeros(r"0\cdot\lambda=0\ne 1", font_size=46).move_to([0, 1.6, 0])
        A = matriz(SG_COLS).move_to([-5.3, 0.1, 0])
        lA = letra_bajo(A, r"\Mat{A}", COLOR_MA)
        K0 = colorea(tx(r"\elemRp*{\MN{B}{A}}{2}"), {1: COLOR_MB, 2: COLOR_MA}, 6)
        K1 = colorea(tx(r"=\Mat{B}\VectCpE*{A}{2}"), {1: COLOR_MB, 3: COLOR_MA}, 7)
        K2 = colorea(tx(r"=\Mat{B}"), {1: COLOR_MB}, 2)
        V2, K3, V3 = vector_col([0, 0]), tx("="), vector_col([0, 0])
        fila([K0, K1, K2, V2, K3, V3], pegados=(2,)).move_to([0.7, 0.1, 0])
        eje = K1[0][0].get_y()   # los iguales y los vectores, a la altura del primer igual; los paréntesis, a la misma altura
        K0.shift((K1[0][2].get_y() - K0[0][0].get_y())*UP)
        for x in (K2, K3):
            x.shift((eje - x[0][0].get_y())*UP)
        for x in (V2, V3):
            x.set_y(eje)
        I2 = tx(r"\VectC{I}{2}=")
        VI = vector_col([0, 1])
        fila([I2, VI]).move_to([0.7, -1.35, 0])
        I2.shift((VI.get_y() - I2[0][3].get_y())*UP)
        NE = colorea(tx(r"\MN{B}{A}\ne\Mat{I}", font_size=52), {0: COLOR_MB, 1: COLOR_MA}, 5).move_to([-3.9, -2.75, 0])
        SG = Tex(r"$\Mat{A}$", tr(" es singular", " is singular"), tex_template=myTemplate, font_size=46).move_to([0.3, -2.75, 0])
        SG[0].set_color(COLOR_MA)
        A0 = colorea(tx(r"\Mat{A}\ne\Mat{0}", font_size=52), {0: COLOR_MA}, 4).move_to([4.3, -2.75, 0])
        
        with self.voiceover(text=tr("""Una matriz cuadrada que no tiene inversa <bookmark mark='s'/> se llama matriz singular.""",
                                    """A square matrix that has no inverse <bookmark mark='s'/> is called a singular matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(T[0]), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(T[1]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Entre los números, <bookmark mark='n'/> el único que no tiene inverso es el cero.""",
                                    """Among numbers, <bookmark mark='n'/> the only one that has no inverse is zero.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Entre las matrices, la matriz nula tampoco tiene inversa, pero no es la única. Tomemos <bookmark mark='m'/> esta matriz, <bookmark mark='c'/> cuya segunda columna es nula.""",
                                    """Among matrices, the zero matrix has no inverse either, but it is not the only one. Take <bookmark mark='m'/> this matrix, <bookmark mark='c'/> whose second column is zero.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(A), FadeIn(lA), run_time=0.6)
            self.wait_until_bookmark("c")
            fr = franja_columna(A, 1)
            self.play(FadeIn(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Escribamos a su izquierda cualquier otra matriz. <bookmark mark='k'/> La segunda columna de ese producto es <bookmark mark='u'/> la matriz nueva por la segunda columna de la nuestra, <bookmark mark='z'/> que es el vector nulo.""",
                                    """Let us write any other matrix on its left. <bookmark mark='k'/> The second column of that product is <bookmark mark='u'/> the new matrix times the second column of ours, <bookmark mark='z'/> which is the zero vector.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(K0), run_time=0.6)
            self.wait_until_bookmark("u")
            # definición del producto: las letras y el selector se copian, los paréntesis viajan
            self.play(FadeIn(K1[0][0]), *copia(K0, K1, [(1, 1), (2, 3), (4, 4), (5, 5), (0, 2), (3, 6)]), run_time=1.0)
            self.wait_until_bookmark("z")
            self.play(FadeIn(K2[0][0]), *copia(K1, K2, [(1, 1)]), FadeIn(V2.get_brackets()),
                      *[TransformFromCopy(A.get_columns()[1][i], V2.get_entries()[i]) for i in range(2)], run_time=1.0)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y una matriz por el vector nulo <bookmark mark='r'/> da el vector nulo.""",
                                    """And a matrix times the zero vector <bookmark mark='r'/> gives the zero vector.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(K3), TransformFromCopy(V2, V3), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, la segunda columna de la identidad <bookmark mark='i'/> no es nula.""",
                                    """The second column of the identity, on the other hand, <bookmark mark='i'/> is not zero.""")) as tracker:
            self.play(FadeIn(I2[0][0:3]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I2[0][3]), FadeIn(VI), run_time=0.5)
            self.play(Create(marco(VI.get_entries()[1])), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que ese producto <bookmark mark='x'/> nunca es la identidad: <bookmark mark='s'/> esta matriz es singular, <bookmark mark='n'/> aunque no es la matriz nula.""",
                                    """So that product <bookmark mark='x'/> is never the identity: <bookmark mark='s'/> this matrix is singular, <bookmark mark='n'/> although it is not the zero matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(NE), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SG), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(A0), run_time=0.5)
        self.wait(2.0)   # antes del resumen, algo más

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t1 = Tex(r"$\Mat{A}$", tr(" es invertible si existe ", " is invertible if there exists "), r"$\Mat{B}$",
                 tr(" tal que", " such that"), tex_template=myTemplate, font_size=40)
        assert len(t1[0]) == 1 and len(t1[2]) == 1
        t1[0].set_color(COLOR_MA); t1[2].set_color(COLOR_MB)
        f1 = colorea(tx(r"\MN{A}{B}=\MN{B}{A}=\Mat{I}", font_size=52), {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}, 7)
        VGroup(t1, f1).arrange(RIGHT, buff=0.5).move_to([0, 2.2, 0])
        f2 = colorea(tx(r"\Mat{A}\InvMat{A}=\InvMat{A}\Mat{A}=\Mat{I}", font_size=56),
                     {k: COLOR_MA for k in (0, 1, 2, 3, 5, 6, 7, 8)}, 11).move_to([0, 0.9, 0])
        f3 = colorea(tx(r"\Invp{\InvMat{A}}=\Mat{A}", font_size=56), {k: COLOR_MA for k in (1, 2, 3, 5, 6, 8)}, 9).move_to([0, -0.45, 0])
        t4 = Tex(tr(r"matriz \textbf{singular}: matriz cuadrada que no tiene inversa",
                    r"\textbf{singular} matrix: a square matrix that has no inverse"), font_size=42).move_to([0, -1.8, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una matriz es invertible <bookmark mark='a'/> si existe otra matriz tal que el producto de las dos, en cualquier orden, es la identidad.""",
                                    """Let us sum up. A matrix is invertible <bookmark mark='a'/> if there exists another matrix such that the product of the two, in either order, is the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(t1), FadeIn(f1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa otra matriz es única: <bookmark mark='b'/> es la matriz inversa, y se escribe con el exponente menos uno.""",
                                    """That other matrix is unique: <bookmark mark='b'/> it is the inverse matrix, and it is written with the exponent minus one.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(f2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de la inversa <bookmark mark='c'/> es la matriz de partida.""",
                                    """The inverse of the inverse <bookmark mark='c'/> is the matrix we started with.""")) as tracker:
            self.play(FadeIn(f3[0][0:7]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(f3[0][7:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz cuadrada que no tiene inversa <bookmark mark='d'/> se llama singular.""",
                                    """And a square matrix that has no inverse <bookmark mark='d'/> is called singular.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(t4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las propiedades de la matriz inversa.""",
                                    """In the next video we will see the properties of the inverse matrix.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V01_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        N1, N2 = numeros(r"2\cdot\tfrac{1}{2}=1", font_size=64), numeros(r"\tfrac{1}{2}\cdot 2=1", font_size=64)
        VGroup(N1, N2).arrange(RIGHT, buff=1.8).move_to([0, 1.0, 0])
        F = colorea(tx(r"\MN{I}{A}=\Mat{A}=\MN{A}{I}", font_size=56), {1: COLOR_MA, 3: COLOR_MA, 5: COLOR_MA}, 7).move_to([0, -0.9, 0])
        A1, B1, P = matriz(EA_COLS), matriz(EB_COLS), matriz(producto(EA_COLS, EB_COLS))
        ig1 = tx("=")
        fila([A1, B1, ig1, P], pegados=(0,)).move_to([0, 1.85, 0])
        lA1, lB1 = letra_bajo(A1, r"\Mat{A}", COLOR_MA), letra_bajo(B1, r"\Mat{B}", COLOR_MB)
        B2, A2, Q = matriz(EB_COLS), matriz(EA_COLS), matriz(producto(EB_COLS, EA_COLS))
        ig2 = tx("=")
        fila([B2, A2, ig2, Q], pegados=(0,)).move_to([0, -0.15, 0])
        lB2, lA2 = letra_bajo(B2, r"\Mat{B}", COLOR_MB), letra_bajo(A2, r"\Mat{A}", COLOR_MA)
        donde = [0, -2.3, 0]
        C1 = Cuenta(EA_COLS, EB_COLS[0], r"\Mat{A}\VectCpE*{B}{1}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C2 = Cuenta(EA_COLS, EB_COLS[1], r"\Mat{A}\VectCpE*{B}{2}", {0: COLOR_MA, 2: COLOR_MB}).en(donde)
        C3 = Cuenta(EB_COLS, EA_COLS[0], r"\Mat{B}\VectCpE*{A}{1}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        C4 = Cuenta(EB_COLS, EA_COLS[1], r"\Mat{B}\VectCpE*{A}{2}", {0: COLOR_MB, 2: COLOR_MA}).en(donde)
        N3 = numeros(r"2\cdot\tfrac{1}{2}=\tfrac{1}{2}\cdot 2=1", font_size=60).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos la inversa de una matriz, y veremos que, cuando existe, es única.""",
                                    """In this video we will define the inverse of a matrix, and we will see that, when it exists, it is unique.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empecemos por los números. El inverso de dos es un medio: <bookmark mark='a'/> al multiplicarlos, <bookmark mark='b'/> en cualquier orden, obtenemos uno.""",
                                    """Let us start with numbers. The inverse of two is its reciprocal, one half: <bookmark mark='a'/> when we multiply them, <bookmark mark='b'/> in either order, we get one.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(N1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(N2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Entre las matrices, el papel del número uno <bookmark mark='i'/> lo hace la matriz identidad.""",
                                    """Among matrices, the role of the number one <bookmark mark='i'/> is played by the identity matrix.""")) as tracker:
            unos = [N1[0][6], N2[0][6]]; resto = [N1[0][0:6], N2[0][0:6]]   # los dos unos, mientras la voz habla del uno
            antes = destaca(self, unos, atenua=resto, factor=1.4)           # (lo demás, también amarillo, se atenúa)
            self.wait_until_bookmark("i")
            suelta(self, [*unos, *resto], antes)
            self.play(FadeIn(F), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(N1), FadeOut(N2), FadeOut(F), run_time=0.5)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices <bookmark mark='p'/> y calculemos su producto.""",
                                    """Take these two matrices <bookmark mark='p'/> and let us calculate their product.""")) as tracker:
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
        self.wait(0.5)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='x'/> es la matriz identidad de orden dos.""",
                                    """The product <bookmark mark='x'/> is the identity matrix of order two.""")) as tracker:
            self.wait_until_bookmark("x")
            prod = [P]; antes = destaca(self, prod, factor=1.12)
        self.wait(0.4)
        suelta(self, prod, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cambiemos ahora <bookmark mark='o'/> el orden de los factores.""",
                                    """Now let us change <bookmark mark='o'/> the order of the factors.""")) as tracker:
            self.wait_until_bookmark("o")
            # las dos matrices bajan cruzándose (en arco, para que no se atraviesen)
            self.play(TransformFromCopy(B1, B2, path_arc=-PI/3), TransformFromCopy(A1, A2, path_arc=-PI/3),
                      TransformFromCopy(lB1, lB2, path_arc=-PI/3), TransformFromCopy(lA1, lA2, path_arc=-PI/3), run_time=1.3)
        self.play(FadeIn(ig2), FadeIn(Q.get_brackets()), run_time=0.5)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr(r"Calcule el producto $\MN{B}{A}$.", r"Calculate the product $\MN{B}{A}$."),
                               invitacion_voz=tr("Pause el vídeo y calcule este otro producto.",
                                                 "Pause the video and calculate this other product."))
        
        with self.voiceover(text=tr("""Ahora las columnas son <bookmark mark='u'/> la matriz B por la primera columna de A, <bookmark mark='d'/> y la matriz B por la segunda.""",
                                    """Now the columns are <bookmark mark='u'/> the matrix B times the first column of A, <bookmark mark='d'/> and the matrix B times the second one.""")) as tracker:
            self.wait_until_bookmark("u")
            fr = calcula(self, C3, B2, A2, 0, Q, rapido=True)
            self.play(FadeOut(fr), FadeOut(C3.g), run_time=0.3)
            self.wait_until_bookmark("d")
            fr = calcula(self, C4, B2, A2, 1, Q, rapido=True)
        self.wait(0.4)
        self.play(FadeOut(fr), FadeOut(C4.g), run_time=0.4)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Volvemos a obtener <bookmark mark='x'/> la matriz identidad.""",
                                    """Again we get <bookmark mark='x'/> the identity matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            prods = [P, Q]; antes = destaca(self, prods, factor=1.12)
        self.wait(0.4)
        suelta(self, prods, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Estas dos matrices se comportan <bookmark mark='n'/> como un número y su inverso.""",
                                    """These two matrices behave <bookmark mark='n'/> like a number and its inverse.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N3), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V01_E02_Invertible(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matriz invertible", "Invertible matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D1 = Tex(r"$\Mat{A}$", tr(r" es \textbf{invertible} (tiene inversa)", r" is \textbf{invertible} (has an inverse)"),
                 tex_template=myTemplate, font_size=42).move_to([0, 2.35, 0])
        D2 = Tex(tr("si existe otra matriz ", "if there exists another matrix "), r"$\Mat{B}$",
                 tr(" del mismo orden tal que", " of the same order such that"), tex_template=myTemplate, font_size=42).move_to([0, 1.65, 0])
        assert len(D1[0]) == 1 and len(D2[1]) == 1
        D1[0].set_color(COLOR_MA); D2[1].set_color(COLOR_MB)
        DF = colorea(tx(r"\MN{A}{B}=\MN{B}{A}=\Mat{I}", font_size=64),
                     {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}, 7).move_to([0, 0.7, 0])
        Q1 = colorea(tx(r"\Mat{A},\ \Mat{B}\in\R[m\times n]", font_size=44), {0: COLOR_MA, 2: COLOR_MB}, 8)
        Q2 = tx(r"\Rightarrow\quad n=m", font_size=44)
        VGroup(Q1, Q2).arrange(RIGHT, buff=0.5).move_to([0, -0.55, 0])
        Q2.shift((Q1[0][7].get_bottom()[1] - Q2[0][1].get_bottom()[1])*UP)   # las dos n, sobre la misma línea
        # el ejemplo de la escena 1, en pequeño
        ea, eb, eb2, ea2, ei = (matriz(c, escala=0.6) for c in (EA_COLS, EB_COLS, EB_COLS, EA_COLS, ID2))
        g1, g2 = tx("=", font_size=40), tx("=", font_size=40)
        fila([ea, eb, g1, eb2, ea2, g2, ei], pegados=(0, 3)).move_to([0, -2.1, 0])
        letras = VGroup(*[letra_bajo(m, t, c, font_size=34) for m, t, c in ((ea, r"\Mat{A}", COLOR_MA), (eb, r"\Mat{B}", COLOR_MB),
                                                                            (eb2, r"\Mat{B}", COLOR_MB), (ea2, r"\Mat{A}", COLOR_MA),
                                                                            (ei, r"\Mat{I}", WHITE))])
        ejemplo = VGroup(ea, eb, g1, eb2, ea2, g2, ei, letras)
        
        with self.voiceover(text=tr("""Una matriz es invertible, o tiene inversa, <bookmark mark='e'/> si existe otra matriz del mismo orden <bookmark mark='p'/> tal que, al multiplicarlas, <bookmark mark='q'/> con cualquiera de las dos a la izquierda, <bookmark mark='i'/> el resultado es la matriz identidad.""",
                                    """A matrix is invertible, or has an inverse, <bookmark mark='e'/> if there exists another matrix of the same order <bookmark mark='p'/> such that, when we multiply them, <bookmark mark='q'/> with either of the two on the left, <bookmark mark='i'/> the result is the identity matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(D1), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(D2), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(DF[0][0:2]), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(FadeIn(DF[0][2:5]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(DF[0][5:]), run_time=0.5)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Las dos matrices tienen que ser cuadradas: <bookmark mark='o'/> como son del mismo orden, <bookmark mark='n'/> su producto solo existe si tienen tantas columnas como filas.""",
                                    """The two matrices have to be square: <bookmark mark='o'/> since they are of the same order, <bookmark mark='n'/> their product only exists if they have as many columns as rows.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(Q1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Q2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las dos matrices que acabamos de multiplicar <bookmark mark='x'/> cumplen la definición: cada una de ellas es invertible.""",
                                    """The two matrices we have just multiplied <bookmark mark='x'/> satisfy the definition: each of them is invertible.""")) as tracker:
            self.play(FadeIn(VGroup(ea, eb, eb2, ea2, letras[:4])), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(g1), FadeIn(g2), FadeIn(ei), FadeIn(letras[4]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V01_E03_Unica(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La inversa es única", "The inverse is unique"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        H1 = colorea(tx(r"\MN{A}{B}=\MN{B}{A}=\Mat{I}", font_size=50), {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}, 7).move_to([-3.4, 2.35, 0])
        H2 = colorea(tx(r"\MN{A}{C}=\MN{C}{A}=\Mat{I}", font_size=50), {0: COLOR_MA, 1: COLOR_MC, 3: COLOR_MC, 4: COLOR_MA}, 7).move_to([3.4, 2.35, 0])
        Hy = Tex(tr("y", "and"), font_size=40).set_color(GRAY_A).move_to([0, 2.35, 0])
        Et = Tex(tr("entonces", "then"), font_size=40).set_color(GRAY_A)
        E = colorea(tx(r"\Mat{B}=\Mat{C}", font_size=56), {0: COLOR_MB, 2: COLOR_MC}, 3)
        VGroup(Et, E).arrange(RIGHT, buff=0.45).move_to([0, 1.4, 0])
        L0, L1, L2, L3, L4, L5 = cadena_unica()
        R1 = rotulo(tr("una matriz por la identidad", "a matrix times the identity"), L1)
        R2 = rotulo(colorea(tx(r"\MN{A}{C}=\Mat{I}", font_size=40), {0: COLOR_MA, 1: COLOR_MC}, 4), L2)
        R3 = rotulo(tr("el producto es asociativo", "the product is associative"), L3)
        R4 = rotulo(colorea(tx(r"\MN{B}{A}=\Mat{I}", font_size=40), {0: COLOR_MB, 1: COLOR_MA}, 4), L4)
        R5 = rotulo(tr("la identidad por una matriz", "the identity times a matrix"), L5)
        
        with self.voiceover(text=tr("""Una matriz invertible podría tener, en principio, más de una inversa. Vamos a demostrar que no es así.""",
                                    """An invertible matrix could, in principle, have more than one inverse. Let us prove that it does not.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Supongamos que hay dos matrices, <bookmark mark='b'/> B y C, que cumplen la definición con la misma matriz A.""",
                                    """Suppose there are two matrices, <bookmark mark='b'/> B and C, that satisfy the definition with the same matrix A.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(H1), run_time=0.5)
            self.play(FadeIn(Hy), FadeIn(H2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veremos que entonces <bookmark mark='e'/> esas dos matrices son iguales.""",
                                    """We will see that then <bookmark mark='e'/> those two matrices are equal.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(Et), FadeIn(E), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Empezamos por <bookmark mark='a'/> la matriz B. Al multiplicarla <bookmark mark='i'/> por la identidad, no cambia.""",
                                    """We start with <bookmark mark='a'/> the matrix B. When we multiply it <bookmark mark='i'/> by the identity, it does not change.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L0), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(R1), FadeIn(L1[0][0]), *copia(L0, L1, [(0, 1)]), FadeIn(L1[0][2]), run_time=0.9)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""La identidad es <bookmark mark='h'/> el producto de la matriz 'A' por la matriz C, <bookmark mark='s'/> así que podemos sustituirla por ese producto.""",
                                    """The identity is <bookmark mark='h'/> the product of the matrix A by the matrix C, <bookmark mark='s'/> so we can replace it by that product.""")) as tracker:
            self.play(FadeIn(L2[0][0]), *copia(L1, L2, [(1, 1)]), run_time=0.6)   # lo que no cambia
            self.wait_until_bookmark("h")
            usada = [H2[0][0:2], H2[0][6]]; resto = [H2[0][2:6]]
            antes = destaca(self, usada, atenua=resto, factor=1.2)   # la parte de la hipótesis que usa el paso, mientras se habla de ella
            self.play(FadeIn(R2), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(*copia(H2, L2, [(0, 3), (1, 4)]), FadeIn(L2[0][2]), FadeIn(L2[0][5]), run_time=1.0)
        suelta(self, [*usada, *resto], antes)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""El producto de matrices es asociativo, <bookmark mark='d'/> así que podemos desplazar los paréntesis.""",
                                    """The product of matrices is associative, <bookmark mark='d'/> so we can move the parentheses.""")) as tracker:
            self.play(FadeIn(R3), FadeIn(L3[0][0]), *copia(L2, L3, [(1, 2), (3, 3), (4, 5)]), run_time=0.8)   # las letras
            self.wait_until_bookmark("d")
            self.play(*copia(L2, L3, [(2, 1), (5, 4)]), run_time=1.0)                                        # los paréntesis viajan
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Ahora los paréntesis encierran <bookmark mark='h'/> el producto de la matriz B por la matriz A, <bookmark mark='s'/> que también es la identidad.""",
                                    """Now the parentheses enclose <bookmark mark='h'/> the product of the matrix B by the matrix A, <bookmark mark='s'/> which is also the identity.""")) as tracker:
            self.play(FadeIn(L4[0][0]), *copia(L3, L4, [(5, 2)]), run_time=0.6)   # lo que no cambia
            self.wait_until_bookmark("h")
            usada = [H1[0][3:5], H1[0][6]]; resto = [H1[0][0:3], H1[0][5]]
            antes = destaca(self, usada, atenua=resto, factor=1.2)
            self.play(FadeIn(R4), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeTransform(L3[0][1:5].copy(), L4[0][1]), run_time=1.0)   # el paréntesis entero se convierte en la identidad
        suelta(self, [*usada, *resto], antes)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Y la identidad por una matriz <bookmark mark='c'/> da esa misma matriz.""",
                                    """And the identity times a matrix <bookmark mark='c'/> gives that same matrix.""")) as tracker:
            self.play(FadeIn(R5), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(L5[0][0]), *copia(L4, L5, [(2, 1)]), run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales: <bookmark mark='u'/> la inversa de una matriz, si existe, es única.""",
                                    """So <bookmark mark='x'/> the two matrices are equal: <bookmark mark='u'/> the inverse of a matrix, if it exists, is unique.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L5[0][1:]]; antes = destaca(self, extremos, factor=1.25)
            self.wait_until_bookmark("u")
            suelta(self, extremos, antes)
            self.play(Create(marco(E)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V01_E04_Inversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La matriz inversa", "The inverse matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = tx(r"\InvMat{A}", COLOR_MA, font_size=110).move_to([-4.9, 1.75, 0])
        assert len(S[0]) == 3
        cD = {k: COLOR_MA for k in (0, 2, 3, 4, 8, 9, 10, 12)}
        D = colorea(tx(r"\Mat{A}\InvMatpE{A}=\InvMatpE{A}\Mat{A}=\Mat{I}", font_size=54), cD, 15).move_to([1.3, 2.2, 0])
        G = colorea(tx(r"\Invp{\InvMat{A}}=\Mat{A}", font_size=54), {k: COLOR_MA for k in (1, 2, 3, 5, 6, 8)}, 9).move_to([1.3, 1.0, 0])
        Dn = colorea(tx(r"\Mat{A}\InvMat{A}=\InvMat{A}\Mat{A}=\Mat{I}", font_size=54),
                     {k: COLOR_MA for k in (0, 1, 2, 3, 5, 6, 7, 8)}, 11).move_to([1.3, -0.35, 0])
        Nn = numeros(r"ab^2=a(b^2)", font_size=48).move_to([-4.6, -0.35, 0])
        P1 = colorea(tx(r"\InvMatp{AB}", font_size=54), {1: COLOR_MA, 2: COLOR_MB}, 6).move_to([-1.6, -1.9, 0])
        P2 = colorea(tx(r"\Mat{A}\InvMat{B}=\Mat{A}\InvMatpE*{B}", font_size=54),
                     {0: COLOR_MA, 5: COLOR_MA, **{k: COLOR_MB for k in (1, 2, 3, 7, 8, 9)}}, 11).move_to([3.0, -1.9, 0])
        
        with self.voiceover(text=tr("""Como la inversa es única, podemos darle un símbolo: <bookmark mark='s'/> la letra de la matriz con el exponente menos uno.""",
                                    """Since the inverse is unique, we can give it a symbol: <bookmark mark='s'/> the letter of the matrix with the exponent minus one.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S[0][0]), run_time=0.5)
            self.play(FadeIn(S[0][1:]), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz inversa es la única matriz <bookmark mark='d'/> que cumple estas igualdades.""",
                                    """The inverse matrix is the only matrix <bookmark mark='d'/> that satisfies these equalities.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(D), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En ellas, <bookmark mark='a'/> la matriz <bookmark mark='b'/> y su inversa intervienen del mismo modo. Así que la inversa también es invertible, <bookmark mark='r'/> y su inversa es la matriz de partida.""",
                                    """In them, <bookmark mark='a'/> the matrix <bookmark mark='b'/> and its inverse play the same role. So the inverse is also invertible, <bookmark mark='r'/> and its inverse is the matrix we started with.""")) as tracker:
            self.wait_until_bookmark("a")
            cosa = [D[0][0], D[0][12]]; antes = destaca(self, cosa, factor=1.3)
            self.wait_until_bookmark("b")
            suelta(self, cosa, antes)
            cosa = [D[0][2:5], D[0][8:11]]; antes = destaca(self, cosa, factor=1.2)
            self.wait(0.8)
            suelta(self, cosa, antes)
            self.wait_until_bookmark("r")
            self.play(FadeIn(G), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""El exponente menos uno afecta solo a la letra sobre la que está escrito, <bookmark mark='n'/> como el exponente de un número.""",
                                    """The exponent minus one affects only the letter it is written on, <bookmark mark='n'/> like the exponent of a number.""")) as tracker:
            cosa = [S[0][1:]]; antes = resalta(self, cosa, factor=1.25)   # el exponente del símbolo, mientras la voz habla de él
            self.wait_until_bookmark("n")
            suelta(self, cosa, antes)
            self.play(FadeIn(Nn), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso <bookmark mark='q'/> estos paréntesis no son necesarios, <bookmark mark='w'/> y podemos escribir las igualdades sin ellos.""",
                                    """That is why <bookmark mark='q'/> these parentheses are not needed, <bookmark mark='w'/> and we can write the equalities without them.""")) as tracker:
            self.wait_until_bookmark("q")
            par = [D[0][k] for k in (1, 5, 7, 11)]; antes = resalta(self, par, factor=1.2)
            self.wait_until_bookmark("w")
            # todo baja salvo los paréntesis
            self.play(*copia(D, Dn, [(0, 0), (2, 1), (3, 2), (4, 3), (6, 4), (8, 5), (9, 6), (10, 7), (12, 8), (13, 9), (14, 10)]), run_time=1.1)
        suelta(self, par, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Para la inversa de un producto, en cambio, <bookmark mark='p'/> los paréntesis son necesarios: <bookmark mark='s'/> sin ellos, la inversa es solo la de la segunda matriz.""",
                                    """For the inverse of a product, on the other hand, <bookmark mark='p'/> the parentheses are needed: <bookmark mark='s'/> without them, the inverse is only that of the second matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(P1), run_time=0.6)
            par = [P1[0][0], P1[0][3]]; antes = resalta(self, par, factor=1.2)
            self.wait_until_bookmark("s")
            suelta(self, par, antes)
            self.play(FadeIn(P2[0][0:4]), run_time=0.5)
            self.play(FadeIn(P2[0][4:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V01_E05_Singular(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matriz singular", "Singular matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        T = Tex(tr("una matriz cuadrada que no tiene inversa", "a square matrix that has no inverse"),
                tr(r" es \textbf{singular}", r" is \textbf{singular}"), font_size=42).move_to([0, 2.45, 0])
        N = numeros(r"0\cdot\lambda=0\ne 1", font_size=46).move_to([0, 1.6, 0])
        A = matriz(SG_COLS).move_to([-5.3, 0.1, 0])
        lA = letra_bajo(A, r"\Mat{A}", COLOR_MA)
        K0 = colorea(tx(r"\elemRp*{\MN{B}{A}}{2}"), {1: COLOR_MB, 2: COLOR_MA}, 6)
        K1 = colorea(tx(r"=\Mat{B}\VectCpE*{A}{2}"), {1: COLOR_MB, 3: COLOR_MA}, 7)
        K2 = colorea(tx(r"=\Mat{B}"), {1: COLOR_MB}, 2)
        V2, K3, V3 = vector_col([0, 0]), tx("="), vector_col([0, 0])
        fila([K0, K1, K2, V2, K3, V3], pegados=(2,)).move_to([0.7, 0.1, 0])
        eje = K1[0][0].get_y()   # los iguales y los vectores, a la altura del primer igual; los paréntesis, a la misma altura
        K0.shift((K1[0][2].get_y() - K0[0][0].get_y())*UP)
        for x in (K2, K3):
            x.shift((eje - x[0][0].get_y())*UP)
        for x in (V2, V3):
            x.set_y(eje)
        I2 = tx(r"\VectC{I}{2}=")
        VI = vector_col([0, 1])
        fila([I2, VI]).move_to([0.7, -1.35, 0])
        I2.shift((VI.get_y() - I2[0][3].get_y())*UP)
        NE = colorea(tx(r"\MN{B}{A}\ne\Mat{I}", font_size=52), {0: COLOR_MB, 1: COLOR_MA}, 5).move_to([-3.9, -2.75, 0])
        SG = Tex(r"$\Mat{A}$", tr(" es singular", " is singular"), tex_template=myTemplate, font_size=46).move_to([0.3, -2.75, 0])
        SG[0].set_color(COLOR_MA)
        A0 = colorea(tx(r"\Mat{A}\ne\Mat{0}", font_size=52), {0: COLOR_MA}, 4).move_to([4.3, -2.75, 0])
        
        with self.voiceover(text=tr("""Una matriz cuadrada que no tiene inversa <bookmark mark='s'/> se llama matriz singular.""",
                                    """A square matrix that has no inverse <bookmark mark='s'/> is called a singular matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(T[0]), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(T[1]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Entre los números, <bookmark mark='n'/> el único que no tiene inverso es el cero.""",
                                    """Among numbers, <bookmark mark='n'/> the only one that has no inverse is zero.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(N), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Entre las matrices, la matriz nula tampoco tiene inversa, pero no es la única. Tomemos <bookmark mark='m'/> esta matriz, <bookmark mark='c'/> cuya segunda columna es nula.""",
                                    """Among matrices, the zero matrix has no inverse either, but it is not the only one. Take <bookmark mark='m'/> this matrix, <bookmark mark='c'/> whose second column is zero.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(A), FadeIn(lA), run_time=0.6)
            self.wait_until_bookmark("c")
            fr = franja_columna(A, 1)
            self.play(FadeIn(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Escribamos a su izquierda cualquier otra matriz. <bookmark mark='k'/> La segunda columna de ese producto es <bookmark mark='u'/> la matriz nueva por la segunda columna de la nuestra, <bookmark mark='z'/> que es el vector nulo.""",
                                    """Let us write any other matrix on its left. <bookmark mark='k'/> The second column of that product is <bookmark mark='u'/> the new matrix times the second column of ours, <bookmark mark='z'/> which is the zero vector.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(K0), run_time=0.6)
            self.wait_until_bookmark("u")
            # definición del producto: las letras y el selector se copian, los paréntesis viajan
            self.play(FadeIn(K1[0][0]), *copia(K0, K1, [(1, 1), (2, 3), (4, 4), (5, 5), (0, 2), (3, 6)]), run_time=1.0)
            self.wait_until_bookmark("z")
            self.play(FadeIn(K2[0][0]), *copia(K1, K2, [(1, 1)]), FadeIn(V2.get_brackets()),
                      *[TransformFromCopy(A.get_columns()[1][i], V2.get_entries()[i]) for i in range(2)], run_time=1.0)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y una matriz por el vector nulo <bookmark mark='r'/> da el vector nulo.""",
                                    """And a matrix times the zero vector <bookmark mark='r'/> gives the zero vector.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(K3), TransformFromCopy(V2, V3), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En cambio, la segunda columna de la identidad <bookmark mark='i'/> no es nula.""",
                                    """The second column of the identity, on the other hand, <bookmark mark='i'/> is not zero.""")) as tracker:
            self.play(FadeIn(I2[0][0:3]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I2[0][3]), FadeIn(VI), run_time=0.5)
            self.play(Create(marco(VI.get_entries()[1])), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que ese producto <bookmark mark='x'/> nunca es la identidad: <bookmark mark='s'/> esta matriz es singular, <bookmark mark='n'/> aunque no es la matriz nula.""",
                                    """So that product <bookmark mark='x'/> is never the identity: <bookmark mark='s'/> this matrix is singular, <bookmark mark='n'/> although it is not the zero matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(NE), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SG), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(A0), run_time=0.5)
        self.wait(2.0)   # antes del resumen, algo más

class L05_V01_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t1 = Tex(r"$\Mat{A}$", tr(" es invertible si existe ", " is invertible if there exists "), r"$\Mat{B}$",
                 tr(" tal que", " such that"), tex_template=myTemplate, font_size=40)
        assert len(t1[0]) == 1 and len(t1[2]) == 1
        t1[0].set_color(COLOR_MA); t1[2].set_color(COLOR_MB)
        f1 = colorea(tx(r"\MN{A}{B}=\MN{B}{A}=\Mat{I}", font_size=52), {0: COLOR_MA, 1: COLOR_MB, 3: COLOR_MB, 4: COLOR_MA}, 7)
        VGroup(t1, f1).arrange(RIGHT, buff=0.5).move_to([0, 2.2, 0])
        f2 = colorea(tx(r"\Mat{A}\InvMat{A}=\InvMat{A}\Mat{A}=\Mat{I}", font_size=56),
                     {k: COLOR_MA for k in (0, 1, 2, 3, 5, 6, 7, 8)}, 11).move_to([0, 0.9, 0])
        f3 = colorea(tx(r"\Invp{\InvMat{A}}=\Mat{A}", font_size=56), {k: COLOR_MA for k in (1, 2, 3, 5, 6, 8)}, 9).move_to([0, -0.45, 0])
        t4 = Tex(tr(r"matriz \textbf{singular}: matriz cuadrada que no tiene inversa",
                    r"\textbf{singular} matrix: a square matrix that has no inverse"), font_size=42).move_to([0, -1.8, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una matriz es invertible <bookmark mark='a'/> si existe otra matriz tal que el producto de las dos, en cualquier orden, es la identidad.""",
                                    """Let us sum up. A matrix is invertible <bookmark mark='a'/> if there exists another matrix such that the product of the two, in either order, is the identity.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(t1), FadeIn(f1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa otra matriz es única: <bookmark mark='b'/> es la matriz inversa, y se escribe con el exponente menos uno.""",
                                    """That other matrix is unique: <bookmark mark='b'/> it is the inverse matrix, and it is written with the exponent minus one.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(f2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La inversa de la inversa <bookmark mark='c'/> es la matriz de partida.""",
                                    """The inverse of the inverse <bookmark mark='c'/> is the matrix we started with.""")) as tracker:
            self.play(FadeIn(f3[0][0:7]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(f3[0][7:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz cuadrada que no tiene inversa <bookmark mark='d'/> se llama singular.""",
                                    """And a square matrix that has no inverse <bookmark mark='d'/> is called singular.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(t4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las propiedades de la matriz inversa.""",
                                    """In the next video we will see the properties of the inverse matrix.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
