from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("El producto de matrices: filas por columnas", "The product of matrices: rows times columns")

COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A   # colores de la tanda de las lecciones 3 a 5: A naranja, B morado
COLOR_VC = COLOR_A                       # los vectores, azul
COLOR_FILA, COLOR_COL = COLOR_ESCALAR, COLOR_C   # franjas: las filas en amarillo, las columnas en verde

A_COLS = [[1, 0, 1], [2, 1, 0]]   # A de orden 3 por 2 (el segundo ejemplo de L03-V01, que también usa L03-V02)
B_COLS = [[1, 1], [2, -1]]        # B de orden 2 por 2; A B tiene las columnas (3, 1, 1) y (0, -1, 2)
A_FILAS = [list(f) for f in zip(*A_COLS)]   # (1, 2), (0, 1), (1, 0)
B_FILAS = [list(f) for f in zip(*B_COLS)]   # (1, 2), (1, -1)

C_AB = {"A": COLOR_MA, "B": COLOR_MB}
# colores de los glifos de las fórmulas del vídeo (índices de la lista de arriba)
K_L0 = {3: COLOR_MA, 4: COLOR_MB}
K_L1 = {5: COLOR_MA, 6: COLOR_MB}
K_L2 = {4: COLOR_MA, 6: COLOR_MB}
K_L3 = {4: COLOR_MA, 8: COLOR_MB}
K_M0 = {4: COLOR_MA, 5: COLOR_MB}
K_M1 = {4: COLOR_MA, 5: COLOR_MB}
K_M3 = {5: COLOR_MA, 7: COLOR_MB}
T_L0 = r"\elemLRp{\MN{A}{B}}{i}{j}"
T_L3 = r"\dotProd{\VectFpE{A}{i}}{\VectCpE{B}{j}}"


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda."""
    return [por(A_cols, b) for b in B_cols]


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
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (un coeficiente y su vector)."""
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


def marco(mob, color=COLOR_ESCALAR, buff=0.1):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_fila(m, i, color=COLOR_FILA):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19): al ser horizontal, se
    ve que se habla de filas."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_columna(m, j, color=COLOR_COL):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m. Aquí, verde: se señalan a la vez una fila de
    una matriz y una columna de la otra."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def recorre(escena, franjas, pausa=0.12):
    """La franja recorre las filas o las columnas: aparece en la primera, pasa a las siguientes y se va."""
    actual = franjas[0]
    escena.play(FadeIn(actual), run_time=0.25)
    for nueva in franjas[1:]:
        escena.wait(pausa)
        escena.play(ReplacementTransform(actual, nueva), run_time=0.3)
        actual = nueva
    escena.wait(pausa)
    escena.play(FadeOut(actual), run_time=0.25)


def hueco(P, i, j, color=WHITE):
    """Recuadro en el sitio de la componente de la fila i y la columna j (desde 0) de la matriz P, de tamaño fijo
    (la componente puede no estar escrita todavía)."""
    return RoundedRectangle(width=0.62, height=0.52, corner_radius=0.08, stroke_width=3,
                            stroke_color=color).move_to(P.get_rows()[i][j])


def hvec(valores, font_size=44):
    """Un vector numérico en horizontal, con coma tras cada componente (convenio del libro): ( x0, x1, ). Las
    componentes son las piezas 1, 3, 5... (L02-V09)."""
    piezas = ["("]
    for k, x in enumerate(valores):
        piezas += [str(x), r",\;" if k < len(valores) - 1 else ","]
    piezas += [")"]
    return MathTex(*piezas, tex_template=myTemplate, font_size=font_size)


def comps(v):
    """Las componentes de un vector horizontal (hvec)."""
    return [v[1 + 2*k] for k in range((len(v) - 2)//2)]


def adorno(v):
    """Los paréntesis y las comas de un vector horizontal (hvec)."""
    return VGroup(*[v[k] for k in range(len(v)) if k in (0, len(v) - 1) or k % 2 == 0])


class Punto:
    """La cuenta de una componente del producto, en una línea: rótulo = a1·b1 + a2·b2 = número. Los primeros factores
    son los de una fila de la primera matriz y los segundos, los de una columna de la segunda. `rot` es la fórmula del
    rótulo (once glifos: ( i | A ) · ( B | j )), con la A en el 3 y la B en el 7."""
    def __init__(self, fila_a, col_b, rot, font_size=44):
        self.rot = colorea(tx(rot, font_size=font_size), {3: COLOR_MA, 7: COLOR_MB}, 11)
        self.ig, self.ig2 = tx("=", font_size=font_size), tx("=", font_size=font_size)
        self.a = [coef(x, font_size) for x in fila_a]
        self.b = [coef(x, font_size) for x in col_b]
        self.pt = [tx(r"\cdot", font_size=font_size) for _ in fila_a]
        self.mas = [tx("+", font_size=font_size) for _ in fila_a[1:]]
        self.res = tx(str(sum(x*y for x, y in zip(fila_a, col_b))), font_size=font_size)
        piezas, pegados = [self.rot, self.ig], []
        for k in range(len(fila_a)):
            if k:
                piezas.append(self.mas[k-1])
            pegados += [len(piezas), len(piezas) + 1]; piezas += [self.a[k], self.pt[k], self.b[k]]
        piezas += [self.ig2, self.res]
        self.g = fila(piezas, pegados=pegados)

    def en(self, punto):
        self.g.move_to(punto)
        return self

    def nace(self, A, i, B, j):
        """Los factores nacen de la fila i de la matriz A y de la columna j de la matriz B (desde 0)."""
        return ([TransformFromCopy(A.get_rows()[i][k], x) for k, x in enumerate(self.a)] +
                [TransformFromCopy(B.get_columns()[j][k], x) for k, x in enumerate(self.b)] +
                [FadeIn(self.ig), *[FadeIn(x) for x in self.pt + self.mas]])

    def resultado(self):
        return [FadeIn(self.ig2), FadeIn(self.res)]

    def a_componente(self, P, i, j):
        """El número viaja a su sitio en la matriz P."""
        return [TransformFromCopy(self.res, P.get_rows()[i][j])]


class CuentaFila:
    """La cuenta de una fila del producto, en una línea: rótulo = a1 (fila 1 de B) + a2 (fila 2 de B) = fila. Los
    coeficientes son las componentes de una fila de la primera matriz y van a la izquierda de cada fila de la segunda
    (como en la definición del producto de un vector por una matriz). `rot` es la fórmula del rótulo (seis glifos:
    ( i | A ) B), con la A en el 3 y la B en el 5."""
    def __init__(self, fila_a, B_filas, rot, font_size=44):
        self.rot = colorea(tx(rot, font_size=font_size), {3: COLOR_MA, 5: COLOR_MB}, 6)
        self.ig, self.ig2 = tx("=", font_size=font_size), tx("=", font_size=font_size)
        self.coefs = [coef(x, font_size) for x in fila_a]
        self.filas = [hvec(f, font_size) for f in B_filas]
        self.mas = [tx("+", font_size=font_size) for _ in fila_a[1:]]
        self.res = hvec([sum(a*f[k] for a, f in zip(fila_a, B_filas)) for k in range(len(B_filas[0]))], font_size)
        piezas, pegados = [self.rot, self.ig], []
        for k, (x, f) in enumerate(zip(self.coefs, self.filas)):
            if k:
                piezas.append(self.mas[k-1])
            pegados.append(len(piezas)); piezas += [x, f]
        piezas += [self.ig2, self.res]
        self.g = fila(piezas, pegados=pegados)

    def en(self, punto):
        self.g.move_to(punto)
        return self

    def nacen_filas(self, B):
        """Las filas nacen de las de la matriz B."""
        return [FadeIn(adorno(f)) for f in self.filas] + [
            TransformFromCopy(B.get_rows()[r][k], c) for r, f in enumerate(self.filas) for k, c in enumerate(comps(f))]

    def coeficientes(self, A, i):
        """Los coeficientes nacen de la fila i (desde 0) de la matriz A, y con ellos llegan el igual y los signos."""
        return [TransformFromCopy(A.get_rows()[i][k], x) for k, x in enumerate(self.coefs)] + [
            FadeIn(self.ig), *[FadeIn(m) for m in self.mas]]

    def resultado(self):
        """El vector nace de las filas y de sus coeficientes."""
        return [FadeIn(self.ig2), FadeIn(adorno(self.res))] + [
            TransformFromCopy(VGroup(*self.coefs, *[comps(f)[k] for f in self.filas]), c)
            for k, c in enumerate(comps(self.res))]


def apila(lineas, x_ig, y, salto=1.05):
    """Coloca una cadena: la primera expresión y «= segunda» en la misma fila, y las siguientes debajo, con los iguales
    (glifo 0 de cada línea desde la segunda) en la columna x_ig. `lineas` son MathTex; devuelve la lista."""
    for k, l in enumerate(lineas[1:]):
        ig = l[0][0]
        l.shift([x_ig - ig.get_x(), y - k*salto - ig.get_y(), 0])
    L0, L1 = lineas[0], lineas[1]
    L0.next_to(L1, LEFT, buff=0.25)
    L0.set_y(y)   # las barras del selector, a la altura del igual
    return lineas


def baja(Lo, Ld, copias=(), viajan=(), aparecen=(), arco=0):
    """Un paso de una cadena, de la línea Lo a la línea Ld: el igual (glifo 0 de Ld) aparece con la línea; los pares
    (a, b) de `copias` se copian del glifo a de Lo al b de Ld; los de `viajan`, también (son los que el paso mueve: van
    con arco si se da); los glifos de `aparecen` nacen en Ld. Lo que no se nombra de Lo, no baja."""
    return ([FadeIn(Ld[0][0])] + [TransformFromCopy(Lo[0][a], Ld[0][b]) for a, b in copias] +
            [TransformFromCopy(Lo[0][a], Ld[0][b], path_arc=arco) for a, b in viajan] +
            [FadeIn(Ld[0][k]) for k in aparecen])


def ordenes(font_size=34):
    """Los órdenes de las dos matrices, bajo el enunciado (la voz no los lee)."""
    return colorea(tx(r"\Mat{A}\in\R[m\times p],\quad \Mat{B}\in\R[p\times n]", GRAY_A, font_size),
                   {0: COLOR_MA, 7: COLOR_MB}, 13)


def enunciado_cc(font_size=56):
    """i|(AB)|j = (i|A)·(B|j): veinte glifos; el lado izquierdo, 0-7; el igual, 8; la fila, 9-13; el punto, 14."""
    return colorea(tx(T_L0 + "=" + T_L3, font_size=font_size), {3: COLOR_MA, 4: COLOR_MB, 12: COLOR_MA, 16: COLOR_MB}, 20)


def enunciado_ff(font_size=56):
    """i|(AB) = (i|A)B: trece glifos; el lado izquierdo, 0-5; el igual, 6."""
    return colorea(tx(r"\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}", font_size=font_size),
                   {3: COLOR_MA, 4: COLOR_MB, 10: COLOR_MA, 12: COLOR_MB}, 13)


def regla_Ab(font_size=40):
    """i|(Ab) = (i|A)·b (L02-V06)."""
    return colorea(tx(r"\elemLp{\MV{A}{b}}{i}=\dotProd{\VectFpE{A}{i}}{\Vect{b}}", font_size=font_size),
                   {3: COLOR_MA, 4: COLOR_VC, 10: COLOR_MA, 13: COLOR_VC}, 14)


def regla_aB(font_size=40):
    """(aB)|j = a·(B|j) (L02-V09)."""
    return colorea(tx(r"\elemRp{\VM{a}{B}}{j}=\dotProd{\Vect{a}}{\VectCpE{B}{j}}", font_size=font_size),
                   {1: COLOR_VC, 2: COLOR_MB, 7: COLOR_VC, 10: COLOR_MB}, 14)


def texto_ab(es, en, font_size=36):
    """Un rótulo de texto con las letras A y B en su color: los trozos entre dólares que son solo \\Mat{A} o \\Mat{B}
    o \\MN{A}{B}."""
    trozos = tr(es, en)
    t = Tex(*trozos, tex_template=myTemplate, font_size=font_size).set_color(GRAY_A)
    for k, s in enumerate(trozos):
        if s == r"$\Mat{A}$":
            t[k].set_color(COLOR_MA)
        elif s == r"$\Mat{B}$":
            t[k].set_color(COLOR_MB)
        elif s == r"$\MN{A}{B}$":
            t[k][0].set_color(COLOR_MA); t[k][1].set_color(COLOR_MB)
    return t

class L03_V05_FilasPorColumnas(MiEscenaConVoz):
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
        ig = tx("=")
        fila([A, B, ig, P], pegados=(0,)).move_to([0, 1.55, 0])
        lA = letra_bajo(A, r"\Mat{A}", COLOR_MA); lB = letra_bajo(B, r"\Mat{B}", COLOR_MB, y=lA.get_y())
        DEF = colorea(tx(r"\elemRp*{\MN{A}{B}}{1}=\Mat{A}\VectCpE*{B}{1}", font_size=44),
                      {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}, 13).move_to([0, -0.75, 0])
        REG = regla_Ab(44).move_to([0, -1.75, 0])
        donde = [0, -2.0, 0]
        C1 = Punto(A_FILAS[1], B_COLS[0], r"\dotProd{\VectFpE{A}{2}}{\VectCpE{B}{1}}").en(donde)
        C2 = Punto(A_FILAS[1], B_COLS[1], r"\dotProd{\VectFpE{A}{2}}{\VectCpE{B}{2}}").en(donde)
        
        with self.voiceover(text=tr("""En este vídeo veremos otras dos maneras de calcular el producto de matrices: componente a componente, y fila a fila.""",
                                    """In this video we will see two other ways of calculating the product of matrices: component by component, and row by row.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices. <bookmark mark='p'/> Por la definición, la primera columna de su producto <bookmark mark='c'/> es la matriz 'A' por la primera columna de B.""",
                                    """Take these two matrices. <bookmark mark='p'/> By definition, the first column of their product <bookmark mark='c'/> is the matrix A times the first column of B.""")) as tracker:
            self.play(FadeIn(A), FadeIn(B), FadeIn(lA), FadeIn(lB), run_time=0.8)
            self.wait_until_bookmark("p")
            frP = franja_columna(P, 0)
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
            self.play(FadeIn(frP), FadeIn(DEF[0][:6]), run_time=0.4)
            self.wait_until_bookmark("c")
            frB = franja_columna(B, 0)
            self.play(FadeIn(frB), FadeIn(DEF[0][6:]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y ya vimos que cada componente del producto de una matriz por un vector <bookmark mark='f'/> es el producto punto de una fila de la matriz por el vector.""",
                                    """And we already saw that each component of the product of a matrix by a vector <bookmark mark='f'/> is the dot product of a row of the matrix and the vector.""")) as tracker:
            self.play(FadeIn(REG[0][:6]), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(REG[0][6:]), run_time=0.5)
            recorre(self, [franja_fila(A, i) for i in range(3)])
        self.wait(0.6)
        
        # la regla ya no toca: en su sitio va la cuenta
        self.play(FadeOut(REG), run_time=0.4)
        
        with self.voiceover(text=tr("""Así, la segunda componente de esa columna <bookmark mark='m'/> es el producto punto de la segunda fila de la matriz 'A' <bookmark mark='b'/> por la primera columna de B.""",
                                    """So the second component of that column <bookmark mark='m'/> is the dot product of the second row of the matrix A <bookmark mark='b'/> and the first column of B.""")) as tracker:
            caja = hueco(P, 1, 0)
            self.play(Create(caja), run_time=0.5)
            self.wait_until_bookmark("m")
            frA = franja_fila(A, 1)
            self.play(FadeIn(frA), FadeIn(C1.rot[0][:5]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(C1.rot[0][5:]), run_time=0.4)
            self.play(*C1.nace(A, 1, B, 0), run_time=1.0)
            self.play(*C1.resultado(), run_time=0.5)
            self.play(*C1.a_componente(P, 1, 0), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La componente de al lado, <bookmark mark='s'/> en la segunda columna, <bookmark mark='c'/> es el producto punto de esa misma fila por la segunda columna de B.""",
                                    """The component next to it, <bookmark mark='s'/> in the second column, <bookmark mark='c'/> is the dot product of that same row and the second column of B.""")) as tracker:
            self.play(FadeOut(C1.g), FadeOut(DEF), Transform(caja, hueco(P, 1, 1)), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(Transform(frP, franja_columna(P, 1)), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(Transform(frB, franja_columna(B, 1)), FadeIn(C2.rot), run_time=0.5)
            self.play(*C2.nace(A, 1, B, 1), run_time=1.0)
            self.play(*C2.resultado(), run_time=0.5)
            self.play(*C2.a_componente(P, 1, 1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás componentes se calculan igual: <bookmark mark='d'/> cada una es el producto punto de una fila de la matriz 'A' por una columna de B.""",
                                    """The other components are calculated in the same way: <bookmark mark='d'/> each one is the dot product of a row of the matrix A and a column of B.""")) as tracker:
            self.play(FadeOut(C2.g), FadeOut(frP), run_time=0.4)
            self.wait_until_bookmark("d")
            for i, j in ((0, 0), (0, 1), (2, 0), (2, 1)):
                self.play(Transform(frA, franja_fila(A, i)), Transform(frB, franja_columna(B, j)),
                          Transform(caja, hueco(P, i, j)), run_time=0.35)
                self.play(TransformFromCopy(VGroup(*A.get_rows()[i], *B.get_columns()[j]), P.get_rows()[i][j]), run_time=0.5)
                self.wait(0.15)
        self.play(FadeOut(frA), FadeOut(frB), FadeOut(caja), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Componente a componente", "Component by component"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = enunciado_cc().move_to([0, 2.15, 0])
        cond = ordenes().next_to(E, DOWN, buff=0.3)
        L0 = colorea(tx(T_L0, font_size=50), K_L0, 8)
        L1 = colorea(tx(r"=\elemLP{\elemRp*{\MN{A}{B}}{j}}{i}", font_size=50), K_L1, 11)
        L2 = colorea(tx(r"=\elemLP{\Mat{A}\VectCpE*{B}{j}}{i}", font_size=50), K_L2, 11)
        L3 = colorea(tx("=" + T_L3, font_size=50), K_L3, 12)
        apila([L0, L1, L2, L3], x_ig=-3.2, y=0.25)
        x_rot = 1.1
        R1 = Tex(tr("da igual el orden de selección", "the order of selection does not matter"), font_size=34).set_color(GRAY_A)
        R1.scale_to_fit_width(min(R1.width, 6.45 - x_rot))   # en inglés es más largo: que no llegue a la marca del borde derecho
        R1.move_to([x_rot, L1[0][0].get_y(), 0], aligned_edge=LEFT)
        R2 = Tex(tr("definición del producto", "definition of the product"), font_size=34).set_color(GRAY_A)
        R2.move_to([x_rot, L2[0][0].get_y(), 0], aligned_edge=LEFT)
        R3 = regla_Ab(40); R3.move_to([x_rot, L3[0][0].get_y(), 0], aligned_edge=LEFT)
        nombre = Tex(tr("filas por columnas", "rows times columns"), font_size=48).set_color(COLOR_ESCALAR).move_to([0, -3.1, 0])
        
        with self.voiceover(text=tr("""Cada componente del producto de dos matrices <bookmark mark='i'/> es el producto punto de la fila correspondiente de la primera matriz <bookmark mark='c'/> por la columna correspondiente de la segunda.""",
                                    """Each component of the product of two matrices <bookmark mark='i'/> is the dot product of the corresponding row of the first matrix <bookmark mark='c'/> and the corresponding column of the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E[0][:8]), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(E[0][8:14]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(E[0][14:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. Empezamos por <bookmark mark='a'/> una componente cualquiera del producto.""",
                                    """Let us prove it. We start with <bookmark mark='a'/> any component of the product.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L0), run_time=0.6)
        self.wait(0.5)
        
        # primer paso: lo que no cambia se copia y los paréntesis grandes nacen alrededor de la selección de la columna
        with self.voiceover(text=tr("""Como da igual el orden de selección, <bookmark mark='b'/> podemos seleccionar primero la columna.""",
                                    """Since the order of selection does not matter, <bookmark mark='b'/> we can select the column first.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*baja(L0, L1, copias=((0, 1), (1, 2), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9)), aparecen=(3, 10)), run_time=1.0)
        self.wait(0.6)
        
        # segundo paso: los paréntesis pequeños pasan de rodear AB a rodear B|j
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='c'/> esa columna es la primera matriz por la columna correspondiente de la segunda.""",
                                    """By the definition of the product of matrices, <bookmark mark='c'/> that column is the first matrix times the corresponding column of the second.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(L1, L2, copias=((1, 1), (2, 2), (3, 3), (10, 10), (5, 4), (6, 6), (8, 7), (9, 8)), viajan=((4, 5), (7, 9))), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: los paréntesis grandes pasan a rodear i|A y aparece el punto (la regla asociativa de L02-V06)
        with self.voiceover(text=tr("""Y ya vimos que cada componente del producto de una matriz por un vector <bookmark mark='d'/> es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """And we already saw that each component of the product of a matrix by a vector <bookmark mark='d'/> is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(FadeIn(R3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(L2, L3, copias=((1, 2), (2, 3), (4, 4), (5, 7), (6, 8), (7, 9), (8, 10), (9, 11)), viajan=((3, 1), (10, 5)),
                            aparecen=(6,)), run_time=1.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> cada componente del producto es el producto punto de una fila de la primera matriz por una columna de la segunda.""",
                                    """So <bookmark mark='x'/> each component of the product is the dot product of a row of the first matrix and a column of the second.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L3[0][1:]]; antes = destaca(self, extremos, factor=1.2)
            self.wait(0.8)
            suelta(self, extremos, antes)
            self.play(Create(marco(E)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta manera de calcular el producto se conoce como <bookmark mark='n'/> multiplicar filas por columnas.""",
                                    """This way of calculating the product is known as <bookmark mark='n'/> multiplying rows times columns.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nombre), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Fila a fila", "Row by row"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        ig = tx("=")
        fila([A, B, ig, P], pegados=(0,)).move_to([0, 1.65, 0])
        lA = letra_bajo(A, r"\Mat{A}", COLOR_MA); lB = letra_bajo(B, r"\Mat{B}", COLOR_MB, y=lA.get_y())
        REG = regla_aB(44).move_to([0, -0.85, 0])
        donde = [0, -2.2, 0]
        F = [CuentaFila(A_FILAS[i], B_FILAS, rf"\VectFpE{{A}}{{{i+1}}}\Mat{{B}}").en(donde) for i in range(3)]
        
        with self.voiceover(text=tr("""Volvamos al ejemplo, <bookmark mark='f'/> y veamos la primera fila del producto.""",
                                    """Let us go back to the example, <bookmark mark='f'/> and look at the first row of the product.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, B, ig, P, lA, lB)], run_time=1.0)
            self.wait_until_bookmark("f")
            frP = franja_fila(P, 0)
            self.play(FadeIn(frP), run_time=0.4)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Sus componentes son los productos punto de la primera fila de la matriz 'A' <bookmark mark='c'/> por cada columna de B.""",
                                    """Its components are the dot products of the first row of the matrix A <bookmark mark='c'/> and each column of B.""")) as tracker:
            frA = franja_fila(A, 0)
            self.play(FadeIn(frA), run_time=0.4)
            self.wait_until_bookmark("c")
            # la franja verde recorre las columnas de B, y en cada una crece la componente correspondiente de la fila del producto
            frB = franja_columna(B, 0)
            self.play(FadeIn(frB), run_time=0.25)
            for j in range(2):
                if j:
                    self.play(Transform(frB, franja_columna(B, j)), run_time=0.3)
                comp = [P.get_rows()[0][j]]; antes = destaca(self, comp, factor=1.4, run_time=0.2)
                self.wait(0.3)
                suelta(self, comp, antes, run_time=0.2)
            self.play(FadeOut(frB), run_time=0.25)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Eso mismo ocurre al multiplicar un vector por una matriz: <bookmark mark='r'/> cada componente del resultado es el producto punto del vector por una columna de la matriz.""",
                                    """The same thing happens when we multiply a vector by a matrix: <bookmark mark='r'/> each component of the result is the dot product of the vector and a column of the matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(REG[0][:6]), run_time=0.5)
            self.play(FadeIn(REG[0][6:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que la primera fila del producto es <bookmark mark='v'/> la primera fila de la matriz 'A' por la matriz B.""",
                                    """So the first row of the product is <bookmark mark='v'/> the first row of the matrix A times the matrix B.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(F[0].rot), run_time=0.6)
            matB = [B]; antes = destaca(self, matB, factor=1.1)
            self.wait(0.5)
            suelta(self, matB, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Es una combinación lineal de las filas de B, <bookmark mark='q'/> cuyos coeficientes son las componentes de esa fila de A. <bookmark mark='r'/> Al hacer la cuenta, obtenemos la primera fila del producto.""",
                                    """It is a linear combination of the rows of B, <bookmark mark='q'/> whose coefficients are the components of that row of A. <bookmark mark='r'/> Working it out, we get the first row of the product.""")) as tracker:
            self.play(*F[0].nacen_filas(B), run_time=1.0)
            self.wait_until_bookmark("q")
            self.play(*F[0].coeficientes(A, 0), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(*F[0].resultado(), run_time=0.9)
            iguales = [VGroup(*comps(F[0].res)), VGroup(*P.get_rows()[0])]; antes = destaca(self, iguales, factor=1.25)
            self.wait(0.6)
            suelta(self, iguales, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las otras dos filas ocurre lo mismo. <bookmark mark='d'/> La segunda fila de la matriz 'A' por B da la segunda fila del producto, <bookmark mark='t'/> y la tercera da la tercera.""",
                                    """The same thing happens with the other two rows. <bookmark mark='d'/> The second row of the matrix A times B gives the second row of the product, <bookmark mark='t'/> and the third gives the third.""")) as tracker:
            self.play(FadeOut(F[0].g), FadeOut(REG), run_time=0.4)
            for i, marca in ((1, "d"), (2, "t")):
                self.wait_until_bookmark(marca)
                if i == 2:
                    self.play(FadeOut(F[1].g), run_time=0.3)
                self.play(Transform(frP, franja_fila(P, i)), Transform(frA, franja_fila(A, i)), FadeIn(F[i].rot), run_time=0.4)
                self.play(*F[i].nacen_filas(B), *F[i].coeficientes(A, i), run_time=0.8)
                self.play(*F[i].resultado(), run_time=0.7)
        self.wait(0.5)
        self.play(FadeOut(frP), FadeOut(frA), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Fila a fila", "Row by row"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = enunciado_ff().move_to([0, 2.3, 0])
        cond = ordenes(32).next_to(E, DOWN, buff=0.25)
        H1 = enunciado_cc(42).move_to([-3.35, 0.55, 0]); cajaH1 = marco(H1, buff=0.15)
        H2 = regla_aB(42).move_to([3.75, 0.55, 0]); cajaH2 = marco(H2, buff=0.15)
        M0 = colorea(tx(r"\elemRP{\elemLp*{\MN{A}{B}}{i}}{j}", font_size=50), K_M0, 10)
        M1 = colorea(tx("=" + T_L0, font_size=50), K_M1, 9)
        M2 = colorea(tx("=" + T_L3, font_size=50), K_L3, 12)
        M3 = colorea(tx(r"=\elemRP{\VectFpE*{A}{i}\Mat{B}}{j}", font_size=50), K_M3, 11)
        apila([M0, M1, M2, M3], x_ig=-2.2, y=-0.85, salto=1.0)
        R1 = Tex(tr("da igual el orden de selección", "the order of selection does not matter"), font_size=34).set_color(GRAY_A)
        R1.scale_to_fit_width(min(R1.width, 6.45 - 1.3))   # en inglés es más largo: que no llegue a la marca del borde derecho
        R1.move_to([1.3, M1[0][0].get_y(), 0], aligned_edge=LEFT)
        comb = texto_ab(["las filas de ", r"$\MN{A}{B}$", " son combinaciones lineales de las filas de ", r"$\Mat{B}$"],
                        ["the rows of ", r"$\MN{A}{B}$", " are linear combinations of the rows of ", r"$\Mat{B}$"], font_size=40)
        comb.move_to([0, -0.6, 0])
        
        with self.voiceover(text=tr("""Cada fila del producto de dos matrices <bookmark mark='e'/> es el producto de la fila correspondiente de la primera matriz por la segunda matriz.""",
                                    """Each row of the product of two matrices <bookmark mark='e'/> is the product of the corresponding row of the first matrix by the second matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E[0][:6]), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E[0][6:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(0.8)
        
        # las dos piezas van antes de la tarjeta y se quedan en pantalla, recuadradas: la tarjeta no las repite (una sola pausa)
        with self.voiceover(text=tr("""Para demostrarlo necesitará <bookmark mark='a'/> la fórmula de las componentes del producto, que acabamos de demostrar.""",
                                    """To prove it you will need <bookmark mark='a'/> the formula for the components of the product, which we have just proved.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(H1), Create(cajaH1), run_time=0.8)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Y necesitará también esta regla: <bookmark mark='h'/> cada componente del producto de un vector por una matriz es el producto punto del vector por la columna correspondiente de la matriz.""",
                                    """And you will also need this rule: <bookmark mark='h'/> each component of the product of a vector by a matrix is the dot product of the vector and the corresponding column of the matrix.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H2), Create(cajaH2), run_time=0.8)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}$.",
                                             r"Prove that $\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarlo.",
                                                 "Pause the video and try to prove it."))
        
        with self.voiceover(text=tr("""Veamos que las dos filas son iguales componente a componente. Empezamos por <bookmark mark='a'/> una componente cualquiera de la fila del producto.""",
                                    """Let us see that the two rows are equal component by component. We start with <bookmark mark='a'/> any component of the row of the product.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0), run_time=0.6)
        self.wait(0.5)
        
        # primer paso: los paréntesis grandes no bajan
        with self.voiceover(text=tr("""Como da igual el orden de selección, <bookmark mark='b'/> podemos quitar los paréntesis de fuera.""",
                                    """Since the order of selection does not matter, <bookmark mark='b'/> we can drop the outer parentheses.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*baja(M0, M1, copias=((1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (8, 7), (9, 8))), run_time=1.0)
        self.wait(0.6)
        
        # segundo paso: la fórmula de las componentes, señalada mientras la voz la usa; los paréntesis de AB se abren a los lados
        with self.voiceover(text=tr("""Acabamos de demostrar que esa componente <bookmark mark='c'/> es el producto punto de una fila por una columna.""",
                                    """We have just proved that this component <bookmark mark='c'/> is the dot product of a row and a column.""")) as tracker:
            pieza = [VGroup(H1, cajaH1)]; antes = destaca(self, pieza, factor=1.1)
            self.wait_until_bookmark("c")
            self.play(*baja(M1, M2, copias=((1, 2), (2, 3), (4, 4), (5, 8), (7, 9), (8, 10)), viajan=((3, 1), (6, 11)),
                            aparecen=(5, 6, 7)), run_time=1.1)
        suelta(self, pieza, antes)
        self.wait(0.6)
        
        # tercer paso: la regla, leída de derecha a izquierda; los paréntesis de B|j pasan a rodear (i|A)B y el punto no baja
        with self.voiceover(text=tr("""Y el producto punto de un vector por una columna de una matriz <bookmark mark='d'/> es una componente del producto del vector por la matriz. Aquí, el vector es la fila de la primera matriz.""",
                                    """And the dot product of a vector and a column of a matrix <bookmark mark='d'/> is a component of the product of the vector by the matrix. Here, the vector is the row of the first matrix.""")) as tracker:
            pieza = [VGroup(H2, cajaH2)]; antes = destaca(self, pieza, factor=1.1)
            self.wait_until_bookmark("d")
            self.play(*baja(M2, M3, copias=((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (8, 7), (9, 9), (10, 10)), viajan=((7, 1), (11, 8))),
                      run_time=1.2)
        suelta(self, pieza, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos filas son iguales componente a componente.""",
                                    """So <bookmark mark='x'/> the two rows are equal component by component.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [M0[0][1:7], M3[0][2:8]]; antes = destaca(self, extremos, factor=1.2)
            self.wait(0.8)
            suelta(self, extremos, antes)
        cajaE = marco(E)
        self.play(Create(cajaE), run_time=0.6)
        self.wait(1.2)
        
        # la demostración se retira; queda el enunciado y, debajo, lo que dice sobre las filas del producto
        self.play(*[FadeOut(x) for x in (M0, M1, M2, M3, R1, H1, cajaH1, H2, cajaH2)], run_time=0.6)
        
        with self.voiceover(text=tr("""El producto de un vector por una matriz es una combinación lineal de las filas de la matriz. <bookmark mark='t'/> Así que las filas del producto son combinaciones lineales de las filas de la segunda matriz.""",
                                    """The product of a vector by a matrix is a linear combination of the rows of the matrix. <bookmark mark='t'/> So the rows of the product are linear combinations of the rows of the second matrix.""")) as tracker:
            lado = [E[0][7:]]; antes = destaca(self, lado, factor=1.1)
            self.wait_until_bookmark("t")
            suelta(self, lado, antes)
            self.play(FadeIn(comb), run_time=0.7)
        self.wait(2.0)   # antes del resumen, algo más

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        x_f = -1.6   # borde izquierdo de las fórmulas; los nombres, a su izquierda
        F1 = colorea(tx(r"\elemRp*{\MN{A}{B}}{j}=\Mat{A}\VectCpE*{B}{j}", font_size=48),
                     {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}, 13)
        F2, F3 = enunciado_cc(48), enunciado_ff(48)
        nombres = [Tex(t, font_size=34).set_color(GRAY_A) for t in (tr("por columnas (definición)", "by columns (definition)"),
                                                                    tr("componente a componente", "component by component"),
                                                                    tr("fila a fila", "row by row"))]
        for f, n, y in zip((F1, F2, F3), nombres, (2.1, 0.95, -0.2)):
            f.move_to([x_f, y, 0], aligned_edge=LEFT)
            n.move_to([x_f - 0.5, y, 0], aligned_edge=RIGHT)
        T1 = texto_ab(["las columnas de ", r"$\MN{A}{B}$", " son combinaciones lineales de las columnas de ", r"$\Mat{A}$"],
                      ["the columns of ", r"$\MN{A}{B}$", " are linear combinations of the columns of ", r"$\Mat{A}$"]).move_to([0, -1.6, 0])
        T2 = texto_ab(["las filas de ", r"$\MN{A}{B}$", " son combinaciones lineales de las filas de ", r"$\Mat{B}$"],
                      ["the rows of ", r"$\MN{A}{B}$", " are linear combinations of the rows of ", r"$\Mat{B}$"]).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. Por la definición, <bookmark mark='c'/> cada columna del producto es la primera matriz por la columna correspondiente de la segunda.""",
                                    """Let us sum up. By definition, <bookmark mark='c'/> each column of the product is the first matrix times the corresponding column of the second.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nombres[0]), FadeIn(F1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Componente a componente, <bookmark mark='k'/> cada una es el producto punto de una fila de la primera matriz por una columna de la segunda.""",
                                    """Component by component, <bookmark mark='k'/> each one is the dot product of a row of the first matrix and a column of the second.""")) as tracker:
            self.play(FadeIn(nombres[1]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(F2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y fila a fila, <bookmark mark='f'/> cada fila del producto es la fila correspondiente de la primera matriz por la segunda matriz.""",
                                    """And row by row, <bookmark mark='f'/> each row of the product is the corresponding row of the first matrix times the second matrix.""")) as tracker:
            self.play(FadeIn(nombres[2]), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(FadeIn(F3), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las columnas del producto son combinaciones lineales de las columnas de la primera matriz, <bookmark mark='r'/> y sus filas son combinaciones lineales de las filas de la segunda.""",
                                    """The columns of the product are linear combinations of the columns of the first matrix, <bookmark mark='r'/> and its rows are linear combinations of the rows of the second.""")) as tracker:
            self.play(FadeIn(T1), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(T2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos nuevas reglas de reescritura, que permiten quitar más paréntesis.""",
                                    """In the next video we will see new rewriting rules, which let us drop more parentheses.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L03_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L03_V05_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        ig = tx("=")
        fila([A, B, ig, P], pegados=(0,)).move_to([0, 1.55, 0])
        lA = letra_bajo(A, r"\Mat{A}", COLOR_MA); lB = letra_bajo(B, r"\Mat{B}", COLOR_MB, y=lA.get_y())
        DEF = colorea(tx(r"\elemRp*{\MN{A}{B}}{1}=\Mat{A}\VectCpE*{B}{1}", font_size=44),
                      {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}, 13).move_to([0, -0.75, 0])
        REG = regla_Ab(44).move_to([0, -1.75, 0])
        donde = [0, -2.0, 0]
        C1 = Punto(A_FILAS[1], B_COLS[0], r"\dotProd{\VectFpE{A}{2}}{\VectCpE{B}{1}}").en(donde)
        C2 = Punto(A_FILAS[1], B_COLS[1], r"\dotProd{\VectFpE{A}{2}}{\VectCpE{B}{2}}").en(donde)
        
        with self.voiceover(text=tr("""En este vídeo veremos otras dos maneras de calcular el producto de matrices: componente a componente, y fila a fila.""",
                                    """In this video we will see two other ways of calculating the product of matrices: component by component, and row by row.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices. <bookmark mark='p'/> Por la definición, la primera columna de su producto <bookmark mark='c'/> es la matriz 'A' por la primera columna de B.""",
                                    """Take these two matrices. <bookmark mark='p'/> By definition, the first column of their product <bookmark mark='c'/> is the matrix A times the first column of B.""")) as tracker:
            self.play(FadeIn(A), FadeIn(B), FadeIn(lA), FadeIn(lB), run_time=0.8)
            self.wait_until_bookmark("p")
            frP = franja_columna(P, 0)
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
            self.play(FadeIn(frP), FadeIn(DEF[0][:6]), run_time=0.4)
            self.wait_until_bookmark("c")
            frB = franja_columna(B, 0)
            self.play(FadeIn(frB), FadeIn(DEF[0][6:]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y ya vimos que cada componente del producto de una matriz por un vector <bookmark mark='f'/> es el producto punto de una fila de la matriz por el vector.""",
                                    """And we already saw that each component of the product of a matrix by a vector <bookmark mark='f'/> is the dot product of a row of the matrix and the vector.""")) as tracker:
            self.play(FadeIn(REG[0][:6]), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(REG[0][6:]), run_time=0.5)
            recorre(self, [franja_fila(A, i) for i in range(3)])
        self.wait(0.6)
        
        # la regla ya no toca: en su sitio va la cuenta
        self.play(FadeOut(REG), run_time=0.4)
        
        with self.voiceover(text=tr("""Así, la segunda componente de esa columna <bookmark mark='m'/> es el producto punto de la segunda fila de la matriz 'A' <bookmark mark='b'/> por la primera columna de B.""",
                                    """So the second component of that column <bookmark mark='m'/> is the dot product of the second row of the matrix A <bookmark mark='b'/> and the first column of B.""")) as tracker:
            caja = hueco(P, 1, 0)
            self.play(Create(caja), run_time=0.5)
            self.wait_until_bookmark("m")
            frA = franja_fila(A, 1)
            self.play(FadeIn(frA), FadeIn(C1.rot[0][:5]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(C1.rot[0][5:]), run_time=0.4)
            self.play(*C1.nace(A, 1, B, 0), run_time=1.0)
            self.play(*C1.resultado(), run_time=0.5)
            self.play(*C1.a_componente(P, 1, 0), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La componente de al lado, <bookmark mark='s'/> en la segunda columna, <bookmark mark='c'/> es el producto punto de esa misma fila por la segunda columna de B.""",
                                    """The component next to it, <bookmark mark='s'/> in the second column, <bookmark mark='c'/> is the dot product of that same row and the second column of B.""")) as tracker:
            self.play(FadeOut(C1.g), FadeOut(DEF), Transform(caja, hueco(P, 1, 1)), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(Transform(frP, franja_columna(P, 1)), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(Transform(frB, franja_columna(B, 1)), FadeIn(C2.rot), run_time=0.5)
            self.play(*C2.nace(A, 1, B, 1), run_time=1.0)
            self.play(*C2.resultado(), run_time=0.5)
            self.play(*C2.a_componente(P, 1, 1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás componentes se calculan igual: <bookmark mark='d'/> cada una es el producto punto de una fila de la matriz 'A' por una columna de B.""",
                                    """The other components are calculated in the same way: <bookmark mark='d'/> each one is the dot product of a row of the matrix A and a column of B.""")) as tracker:
            self.play(FadeOut(C2.g), FadeOut(frP), run_time=0.4)
            self.wait_until_bookmark("d")
            for i, j in ((0, 0), (0, 1), (2, 0), (2, 1)):
                self.play(Transform(frA, franja_fila(A, i)), Transform(frB, franja_columna(B, j)),
                          Transform(caja, hueco(P, i, j)), run_time=0.35)
                self.play(TransformFromCopy(VGroup(*A.get_rows()[i], *B.get_columns()[j]), P.get_rows()[i][j]), run_time=0.5)
                self.wait(0.15)
        self.play(FadeOut(frA), FadeOut(frB), FadeOut(caja), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V05_E02_FilasPorColumnas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Componente a componente", "Component by component"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = enunciado_cc().move_to([0, 2.15, 0])
        cond = ordenes().next_to(E, DOWN, buff=0.3)
        L0 = colorea(tx(T_L0, font_size=50), K_L0, 8)
        L1 = colorea(tx(r"=\elemLP{\elemRp*{\MN{A}{B}}{j}}{i}", font_size=50), K_L1, 11)
        L2 = colorea(tx(r"=\elemLP{\Mat{A}\VectCpE*{B}{j}}{i}", font_size=50), K_L2, 11)
        L3 = colorea(tx("=" + T_L3, font_size=50), K_L3, 12)
        apila([L0, L1, L2, L3], x_ig=-3.2, y=0.25)
        x_rot = 1.1
        R1 = Tex(tr("da igual el orden de selección", "the order of selection does not matter"), font_size=34).set_color(GRAY_A)
        R1.scale_to_fit_width(min(R1.width, 6.45 - x_rot))   # en inglés es más largo: que no llegue a la marca del borde derecho
        R1.move_to([x_rot, L1[0][0].get_y(), 0], aligned_edge=LEFT)
        R2 = Tex(tr("definición del producto", "definition of the product"), font_size=34).set_color(GRAY_A)
        R2.move_to([x_rot, L2[0][0].get_y(), 0], aligned_edge=LEFT)
        R3 = regla_Ab(40); R3.move_to([x_rot, L3[0][0].get_y(), 0], aligned_edge=LEFT)
        nombre = Tex(tr("filas por columnas", "rows times columns"), font_size=48).set_color(COLOR_ESCALAR).move_to([0, -3.1, 0])
        
        with self.voiceover(text=tr("""Cada componente del producto de dos matrices <bookmark mark='i'/> es el producto punto de la fila correspondiente de la primera matriz <bookmark mark='c'/> por la columna correspondiente de la segunda.""",
                                    """Each component of the product of two matrices <bookmark mark='i'/> is the dot product of the corresponding row of the first matrix <bookmark mark='c'/> and the corresponding column of the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E[0][:8]), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(E[0][8:14]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(E[0][14:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. Empezamos por <bookmark mark='a'/> una componente cualquiera del producto.""",
                                    """Let us prove it. We start with <bookmark mark='a'/> any component of the product.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L0), run_time=0.6)
        self.wait(0.5)
        
        # primer paso: lo que no cambia se copia y los paréntesis grandes nacen alrededor de la selección de la columna
        with self.voiceover(text=tr("""Como da igual el orden de selección, <bookmark mark='b'/> podemos seleccionar primero la columna.""",
                                    """Since the order of selection does not matter, <bookmark mark='b'/> we can select the column first.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*baja(L0, L1, copias=((0, 1), (1, 2), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9)), aparecen=(3, 10)), run_time=1.0)
        self.wait(0.6)
        
        # segundo paso: los paréntesis pequeños pasan de rodear AB a rodear B|j
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='c'/> esa columna es la primera matriz por la columna correspondiente de la segunda.""",
                                    """By the definition of the product of matrices, <bookmark mark='c'/> that column is the first matrix times the corresponding column of the second.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(L1, L2, copias=((1, 1), (2, 2), (3, 3), (10, 10), (5, 4), (6, 6), (8, 7), (9, 8)), viajan=((4, 5), (7, 9))), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: los paréntesis grandes pasan a rodear i|A y aparece el punto (la regla asociativa de L02-V06)
        with self.voiceover(text=tr("""Y ya vimos que cada componente del producto de una matriz por un vector <bookmark mark='d'/> es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """And we already saw that each component of the product of a matrix by a vector <bookmark mark='d'/> is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(FadeIn(R3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(L2, L3, copias=((1, 2), (2, 3), (4, 4), (5, 7), (6, 8), (7, 9), (8, 10), (9, 11)), viajan=((3, 1), (10, 5)),
                            aparecen=(6,)), run_time=1.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> cada componente del producto es el producto punto de una fila de la primera matriz por una columna de la segunda.""",
                                    """So <bookmark mark='x'/> each component of the product is the dot product of a row of the first matrix and a column of the second.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [L0, L3[0][1:]]; antes = destaca(self, extremos, factor=1.2)
            self.wait(0.8)
            suelta(self, extremos, antes)
            self.play(Create(marco(E)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta manera de calcular el producto se conoce como <bookmark mark='n'/> multiplicar filas por columnas.""",
                                    """This way of calculating the product is known as <bookmark mark='n'/> multiplying rows times columns.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nombre), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V05_E03_EjemploFilas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Fila a fila", "Row by row"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B, P = matriz(A_COLS), matriz(B_COLS), matriz(producto(A_COLS, B_COLS))
        ig = tx("=")
        fila([A, B, ig, P], pegados=(0,)).move_to([0, 1.65, 0])
        lA = letra_bajo(A, r"\Mat{A}", COLOR_MA); lB = letra_bajo(B, r"\Mat{B}", COLOR_MB, y=lA.get_y())
        REG = regla_aB(44).move_to([0, -0.85, 0])
        donde = [0, -2.2, 0]
        F = [CuentaFila(A_FILAS[i], B_FILAS, rf"\VectFpE{{A}}{{{i+1}}}\Mat{{B}}").en(donde) for i in range(3)]
        
        with self.voiceover(text=tr("""Volvamos al ejemplo, <bookmark mark='f'/> y veamos la primera fila del producto.""",
                                    """Let us go back to the example, <bookmark mark='f'/> and look at the first row of the product.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, B, ig, P, lA, lB)], run_time=1.0)
            self.wait_until_bookmark("f")
            frP = franja_fila(P, 0)
            self.play(FadeIn(frP), run_time=0.4)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Sus componentes son los productos punto de la primera fila de la matriz 'A' <bookmark mark='c'/> por cada columna de B.""",
                                    """Its components are the dot products of the first row of the matrix A <bookmark mark='c'/> and each column of B.""")) as tracker:
            frA = franja_fila(A, 0)
            self.play(FadeIn(frA), run_time=0.4)
            self.wait_until_bookmark("c")
            # la franja verde recorre las columnas de B, y en cada una crece la componente correspondiente de la fila del producto
            frB = franja_columna(B, 0)
            self.play(FadeIn(frB), run_time=0.25)
            for j in range(2):
                if j:
                    self.play(Transform(frB, franja_columna(B, j)), run_time=0.3)
                comp = [P.get_rows()[0][j]]; antes = destaca(self, comp, factor=1.4, run_time=0.2)
                self.wait(0.3)
                suelta(self, comp, antes, run_time=0.2)
            self.play(FadeOut(frB), run_time=0.25)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Eso mismo ocurre al multiplicar un vector por una matriz: <bookmark mark='r'/> cada componente del resultado es el producto punto del vector por una columna de la matriz.""",
                                    """The same thing happens when we multiply a vector by a matrix: <bookmark mark='r'/> each component of the result is the dot product of the vector and a column of the matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(REG[0][:6]), run_time=0.5)
            self.play(FadeIn(REG[0][6:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que la primera fila del producto es <bookmark mark='v'/> la primera fila de la matriz 'A' por la matriz B.""",
                                    """So the first row of the product is <bookmark mark='v'/> the first row of the matrix A times the matrix B.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(F[0].rot), run_time=0.6)
            matB = [B]; antes = destaca(self, matB, factor=1.1)
            self.wait(0.5)
            suelta(self, matB, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Es una combinación lineal de las filas de B, <bookmark mark='q'/> cuyos coeficientes son las componentes de esa fila de A. <bookmark mark='r'/> Al hacer la cuenta, obtenemos la primera fila del producto.""",
                                    """It is a linear combination of the rows of B, <bookmark mark='q'/> whose coefficients are the components of that row of A. <bookmark mark='r'/> Working it out, we get the first row of the product.""")) as tracker:
            self.play(*F[0].nacen_filas(B), run_time=1.0)
            self.wait_until_bookmark("q")
            self.play(*F[0].coeficientes(A, 0), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(*F[0].resultado(), run_time=0.9)
            iguales = [VGroup(*comps(F[0].res)), VGroup(*P.get_rows()[0])]; antes = destaca(self, iguales, factor=1.25)
            self.wait(0.6)
            suelta(self, iguales, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las otras dos filas ocurre lo mismo. <bookmark mark='d'/> La segunda fila de la matriz 'A' por B da la segunda fila del producto, <bookmark mark='t'/> y la tercera da la tercera.""",
                                    """The same thing happens with the other two rows. <bookmark mark='d'/> The second row of the matrix A times B gives the second row of the product, <bookmark mark='t'/> and the third gives the third.""")) as tracker:
            self.play(FadeOut(F[0].g), FadeOut(REG), run_time=0.4)
            for i, marca in ((1, "d"), (2, "t")):
                self.wait_until_bookmark(marca)
                if i == 2:
                    self.play(FadeOut(F[1].g), run_time=0.3)
                self.play(Transform(frP, franja_fila(P, i)), Transform(frA, franja_fila(A, i)), FadeIn(F[i].rot), run_time=0.4)
                self.play(*F[i].nacen_filas(B), *F[i].coeficientes(A, i), run_time=0.8)
                self.play(*F[i].resultado(), run_time=0.7)
        self.wait(0.5)
        self.play(FadeOut(frP), FadeOut(frA), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

class L03_V05_E04_FilaAFila(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Fila a fila", "Row by row"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E = enunciado_ff().move_to([0, 2.3, 0])
        cond = ordenes(32).next_to(E, DOWN, buff=0.25)
        H1 = enunciado_cc(42).move_to([-3.35, 0.55, 0]); cajaH1 = marco(H1, buff=0.15)
        H2 = regla_aB(42).move_to([3.75, 0.55, 0]); cajaH2 = marco(H2, buff=0.15)
        M0 = colorea(tx(r"\elemRP{\elemLp*{\MN{A}{B}}{i}}{j}", font_size=50), K_M0, 10)
        M1 = colorea(tx("=" + T_L0, font_size=50), K_M1, 9)
        M2 = colorea(tx("=" + T_L3, font_size=50), K_L3, 12)
        M3 = colorea(tx(r"=\elemRP{\VectFpE*{A}{i}\Mat{B}}{j}", font_size=50), K_M3, 11)
        apila([M0, M1, M2, M3], x_ig=-2.2, y=-0.85, salto=1.0)
        R1 = Tex(tr("da igual el orden de selección", "the order of selection does not matter"), font_size=34).set_color(GRAY_A)
        R1.scale_to_fit_width(min(R1.width, 6.45 - 1.3))   # en inglés es más largo: que no llegue a la marca del borde derecho
        R1.move_to([1.3, M1[0][0].get_y(), 0], aligned_edge=LEFT)
        comb = texto_ab(["las filas de ", r"$\MN{A}{B}$", " son combinaciones lineales de las filas de ", r"$\Mat{B}$"],
                        ["the rows of ", r"$\MN{A}{B}$", " are linear combinations of the rows of ", r"$\Mat{B}$"], font_size=40)
        comb.move_to([0, -0.6, 0])
        
        with self.voiceover(text=tr("""Cada fila del producto de dos matrices <bookmark mark='e'/> es el producto de la fila correspondiente de la primera matriz por la segunda matriz.""",
                                    """Each row of the product of two matrices <bookmark mark='e'/> is the product of the corresponding row of the first matrix by the second matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E[0][:6]), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E[0][6:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(0.8)
        
        # las dos piezas van antes de la tarjeta y se quedan en pantalla, recuadradas: la tarjeta no las repite (una sola pausa)
        with self.voiceover(text=tr("""Para demostrarlo necesitará <bookmark mark='a'/> la fórmula de las componentes del producto, que acabamos de demostrar.""",
                                    """To prove it you will need <bookmark mark='a'/> the formula for the components of the product, which we have just proved.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(H1), Create(cajaH1), run_time=0.8)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Y necesitará también esta regla: <bookmark mark='h'/> cada componente del producto de un vector por una matriz es el producto punto del vector por la columna correspondiente de la matriz.""",
                                    """And you will also need this rule: <bookmark mark='h'/> each component of the product of a vector by a matrix is the dot product of the vector and the corresponding column of the matrix.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(H2), Create(cajaH2), run_time=0.8)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}$.",
                                             r"Prove that $\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarlo.",
                                                 "Pause the video and try to prove it."))
        
        with self.voiceover(text=tr("""Veamos que las dos filas son iguales componente a componente. Empezamos por <bookmark mark='a'/> una componente cualquiera de la fila del producto.""",
                                    """Let us see that the two rows are equal component by component. We start with <bookmark mark='a'/> any component of the row of the product.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0), run_time=0.6)
        self.wait(0.5)
        
        # primer paso: los paréntesis grandes no bajan
        with self.voiceover(text=tr("""Como da igual el orden de selección, <bookmark mark='b'/> podemos quitar los paréntesis de fuera.""",
                                    """Since the order of selection does not matter, <bookmark mark='b'/> we can drop the outer parentheses.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*baja(M0, M1, copias=((1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (8, 7), (9, 8))), run_time=1.0)
        self.wait(0.6)
        
        # segundo paso: la fórmula de las componentes, señalada mientras la voz la usa; los paréntesis de AB se abren a los lados
        with self.voiceover(text=tr("""Acabamos de demostrar que esa componente <bookmark mark='c'/> es el producto punto de una fila por una columna.""",
                                    """We have just proved that this component <bookmark mark='c'/> is the dot product of a row and a column.""")) as tracker:
            pieza = [VGroup(H1, cajaH1)]; antes = destaca(self, pieza, factor=1.1)
            self.wait_until_bookmark("c")
            self.play(*baja(M1, M2, copias=((1, 2), (2, 3), (4, 4), (5, 8), (7, 9), (8, 10)), viajan=((3, 1), (6, 11)),
                            aparecen=(5, 6, 7)), run_time=1.1)
        suelta(self, pieza, antes)
        self.wait(0.6)
        
        # tercer paso: la regla, leída de derecha a izquierda; los paréntesis de B|j pasan a rodear (i|A)B y el punto no baja
        with self.voiceover(text=tr("""Y el producto punto de un vector por una columna de una matriz <bookmark mark='d'/> es una componente del producto del vector por la matriz. Aquí, el vector es la fila de la primera matriz.""",
                                    """And the dot product of a vector and a column of a matrix <bookmark mark='d'/> is a component of the product of the vector by the matrix. Here, the vector is the row of the first matrix.""")) as tracker:
            pieza = [VGroup(H2, cajaH2)]; antes = destaca(self, pieza, factor=1.1)
            self.wait_until_bookmark("d")
            self.play(*baja(M2, M3, copias=((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (8, 7), (9, 9), (10, 10)), viajan=((7, 1), (11, 8))),
                      run_time=1.2)
        suelta(self, pieza, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos filas son iguales componente a componente.""",
                                    """So <bookmark mark='x'/> the two rows are equal component by component.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [M0[0][1:7], M3[0][2:8]]; antes = destaca(self, extremos, factor=1.2)
            self.wait(0.8)
            suelta(self, extremos, antes)
        cajaE = marco(E)
        self.play(Create(cajaE), run_time=0.6)
        self.wait(1.2)
        
        # la demostración se retira; queda el enunciado y, debajo, lo que dice sobre las filas del producto
        self.play(*[FadeOut(x) for x in (M0, M1, M2, M3, R1, H1, cajaH1, H2, cajaH2)], run_time=0.6)
        
        with self.voiceover(text=tr("""El producto de un vector por una matriz es una combinación lineal de las filas de la matriz. <bookmark mark='t'/> Así que las filas del producto son combinaciones lineales de las filas de la segunda matriz.""",
                                    """The product of a vector by a matrix is a linear combination of the rows of the matrix. <bookmark mark='t'/> So the rows of the product are linear combinations of the rows of the second matrix.""")) as tracker:
            lado = [E[0][7:]]; antes = destaca(self, lado, factor=1.1)
            self.wait_until_bookmark("t")
            suelta(self, lado, antes)
            self.play(FadeIn(comb), run_time=0.7)
        self.wait(2.0)   # antes del resumen, algo más

class L03_V05_E05_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        x_f = -1.6   # borde izquierdo de las fórmulas; los nombres, a su izquierda
        F1 = colorea(tx(r"\elemRp*{\MN{A}{B}}{j}=\Mat{A}\VectCpE*{B}{j}", font_size=48),
                     {1: COLOR_MA, 2: COLOR_MB, 7: COLOR_MA, 9: COLOR_MB}, 13)
        F2, F3 = enunciado_cc(48), enunciado_ff(48)
        nombres = [Tex(t, font_size=34).set_color(GRAY_A) for t in (tr("por columnas (definición)", "by columns (definition)"),
                                                                    tr("componente a componente", "component by component"),
                                                                    tr("fila a fila", "row by row"))]
        for f, n, y in zip((F1, F2, F3), nombres, (2.1, 0.95, -0.2)):
            f.move_to([x_f, y, 0], aligned_edge=LEFT)
            n.move_to([x_f - 0.5, y, 0], aligned_edge=RIGHT)
        T1 = texto_ab(["las columnas de ", r"$\MN{A}{B}$", " son combinaciones lineales de las columnas de ", r"$\Mat{A}$"],
                      ["the columns of ", r"$\MN{A}{B}$", " are linear combinations of the columns of ", r"$\Mat{A}$"]).move_to([0, -1.6, 0])
        T2 = texto_ab(["las filas de ", r"$\MN{A}{B}$", " son combinaciones lineales de las filas de ", r"$\Mat{B}$"],
                      ["the rows of ", r"$\MN{A}{B}$", " are linear combinations of the rows of ", r"$\Mat{B}$"]).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Resumamos. Por la definición, <bookmark mark='c'/> cada columna del producto es la primera matriz por la columna correspondiente de la segunda.""",
                                    """Let us sum up. By definition, <bookmark mark='c'/> each column of the product is the first matrix times the corresponding column of the second.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nombres[0]), FadeIn(F1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Componente a componente, <bookmark mark='k'/> cada una es el producto punto de una fila de la primera matriz por una columna de la segunda.""",
                                    """Component by component, <bookmark mark='k'/> each one is the dot product of a row of the first matrix and a column of the second.""")) as tracker:
            self.play(FadeIn(nombres[1]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(F2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y fila a fila, <bookmark mark='f'/> cada fila del producto es la fila correspondiente de la primera matriz por la segunda matriz.""",
                                    """And row by row, <bookmark mark='f'/> each row of the product is the corresponding row of the first matrix times the second matrix.""")) as tracker:
            self.play(FadeIn(nombres[2]), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(FadeIn(F3), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las columnas del producto son combinaciones lineales de las columnas de la primera matriz, <bookmark mark='r'/> y sus filas son combinaciones lineales de las filas de la segunda.""",
                                    """The columns of the product are linear combinations of the columns of the first matrix, <bookmark mark='r'/> and its rows are linear combinations of the rows of the second.""")) as tracker:
            self.play(FadeIn(T1), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(T2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos nuevas reglas de reescritura, que permiten quitar más paréntesis.""",
                                    """In the next video we will see new rewriting rules, which let us drop more parentheses.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
