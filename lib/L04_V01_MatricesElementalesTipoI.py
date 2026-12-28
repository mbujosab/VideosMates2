from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Transformaciones elementales de Tipo I", "Elementary operations of Type I")

COLOR_TAU = ManimColor("#4FC3F7")   # transformaciones elementales y matrices elementales (lecciones 4 y 5): celeste


def t_su(l, i, j):
    r"""LaTeX de una transformación elemental de Tipo I, \OEsu{l}{i}{j}: suma l veces el vector i al vector j."""
    return rf"\OEsu{{{l}}}{{{i}}}{{{j}}}"


def t_Msu(l, i, j, M="A", par=""):
    r"""LaTeX de la matriz M con la transformación de Tipo I como subíndice a la derecha (sobre las columnas):
    \TESC{l}{i}{j}{\Mat{M}}. `par`: "" sin paréntesis; "pE" o "PE", toda la expresión entre paréntesis pequeños o
    grandes (el libro usa los grandes al seleccionar una columna y al multiplicar)."""
    return rf"\TESC{par}{{{l}}}{{{i}}}{{{j}}}{{\Mat{{{M}}}}}"


def k_tau(k0, nl=1):
    """Colores de los glifos de una transformación de Tipo I cuyo glifo tau es el k0 (tau [ ( l ) i + j ]: 8 + nl
    glifos, con nl glifos para el número): todo celeste y el número amarillo."""
    k = {k0 + d: COLOR_TAU for d in range(8 + nl)}
    k.update({k0 + 3 + d: COLOR_ESCALAR for d in range(nl)})
    return k


def partes_tau(m, k0=0, nl=1):
    """Las piezas de una transformación de Tipo I dentro de la fórmula m (su glifo tau es el k0)."""
    g = m[0]
    return {"tau": g[k0], "corchetes": VGroup(g[k0 + 1], g[k0 + 7 + nl]),
            "escalar": VGroup(*g[k0 + 2:k0 + 4 + nl]),   # el número, con sus paréntesis
            "i": g[k0 + 4 + nl], "mas": g[k0 + 5 + nl], "j": g[k0 + 6 + nl]}


def tau_su(l, i, j, font_size=44, nl=1):
    """La transformación de Tipo I sola (tau con sus detalles debajo), con sus colores."""
    m = MathTex(t_su(l, i, j), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 8 + nl, (m.tex_string, len(m[0]))
    for k, c in k_tau(0, nl).items():
        m[0][k].set_color(c)
    return m


def subindice(m, op, k0=0, dx=0.06):
    """Coloca la transformación op (una MathTex cuyo glifo tau es el k0) como subíndice a la derecha de la matriz
    numérica m, que ya debe estar en su sitio: tau a la altura del pie del corchete, los detalles debajo."""
    op.shift([m.get_right()[0] + dx - op.get_left()[0], m.get_bottom()[1] + 0.02 - op[0][k0].get_y(), 0])
    return op


def identidad(n):
    """Las columnas de la matriz identidad de orden n."""
    return [[1 if f == c else 0 for f in range(n)] for c in range(n)]


def suma_columna(cols, l, i, j):
    """Transformación elemental de Tipo I sobre una matriz dada por sus columnas: suma l veces la columna i a la
    columna j (índices desde 1, como en el libro; j distinto de i). Devuelve las columnas nuevas."""
    assert i != j, "en una transformación de Tipo I los dos índices son distintos"
    nuevas = [list(c) for c in cols]
    nuevas[j-1] = [l*a + b for a, b in zip(cols[i-1], cols[j-1])]
    return nuevas

COLOR_MA = COLOR_B   # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)

A_COLS = [[1, 2], [0, 1], [1, 1]]          # la matriz del ejemplo, de orden 2 por 3
OP = (2, 1, 3)                             # la transformación: suma 2 veces la columna 1 a la columna 3
AT_COLS = suma_columna(A_COLS, *OP)        # columnas (1, 2), (0, 1) y (3, 5)
E_COLS = suma_columna(identidad(3), *OP)   # la matriz elemental: la identidad con un 2 en la fila 1 y la columna 3

# colores de los glifos de las fórmulas (índices de las listas de arriba)
T_E = t_Msu(r"\lambda", "i", "j") + r"=\Mat{A}" + t_Msu(r"\lambda", "i", "j", "I", "PE")
K_E = {0: COLOR_MA, **k_tau(1), 11: COLOR_MA, 13: COLOR_TAU, **k_tau(14)}
K_C0 = {1: COLOR_MA, **k_tau(2)}
K_C1 = {1: COLOR_ESCALAR, 2: COLOR_MA, 6: COLOR_MA}
K_C2 = {1: COLOR_ESCALAR, 2: COLOR_MA, 9: COLOR_MA}
K_C3 = {1: COLOR_MA, 3: COLOR_ESCALAR}
K_C4 = {1: COLOR_MA, 3: COLOR_TAU, **k_tau(4)}


def col_T(M, k, par="PE"):
    r"""LaTeX de la columna k de la matriz M transformada: \elemR{\TESCPE{\lambda}{i}{j}{\Mat{M}}}{k}."""
    return rf"\elemR{{{t_Msu(chr(92) + 'lambda', 'i', 'j', M, par)}}}{{{k}}}"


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
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (un coeficiente y su vector)."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def marco(mob, color=COLOR_ESCALAR, buff=0.12):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=3)


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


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
    """La franja recorre las columnas: aparece en la primera, pasa a las siguientes y se va. Cada elemento de
    `franjas` puede ser un grupo de franjas (la misma columna en dos matrices)."""
    actual = franjas[0]
    escena.play(FadeIn(actual), run_time=0.25)
    for nueva in franjas[1:]:
        escena.wait(pausa)
        escena.play(ReplacementTransform(actual, nueva), run_time=0.3)
        actual = nueva
    escena.wait(pausa)
    escena.play(FadeOut(actual), run_time=0.25)


def nace_vector(origenes, destino):
    """Las componentes de destino nacen de copias de las de los origenes (una lista de mobjects por componente) y
    sus paréntesis aparecen (L02-V05)."""
    return [FadeIn(destino.get_brackets())] + [TransformFromCopy(VGroup(*o), d)
                                               for o, d in zip(origenes, destino.get_entries())]


def copia_columna(M, c, v):
    """El vector v nace de la columna c (desde 0) de la matriz M."""
    return [FadeIn(v.get_brackets())] + [TransformFromCopy(a, b) for a, b in zip(M.get_columns()[c], v.get_entries())]


class CuentaCol:
    """La cuenta de una columna de un producto, en una línea: columna·coeficiente + ... = vector. Las columnas son las
    de la primera matriz y los coeficientes, las componentes de una columna de la segunda (a la derecha de cada
    columna, como en la definición del producto de una matriz por un vector). `colores`: color de algún coeficiente."""
    def __init__(self, A_cols, b, font_size=44, escala=0.8, colores=None):
        self.cols = [vector_col(c, escala=escala) for c in A_cols]
        self.coefs = [coef(x, font_size, (colores or {}).get(k, WHITE)) for k, x in enumerate(b)]
        self.mas = [tx("+", font_size=font_size) for _ in A_cols[1:]]
        self.ig = tx("=", font_size=font_size)
        self.res = vector_col(por(A_cols, b), escala=escala)
        piezas, pegados = [], []
        for k, (c, x) in enumerate(zip(self.cols, self.coefs)):
            if k:
                piezas.append(self.mas[k-1])
            pegados.append(len(piezas)); piezas += [c, x]
        piezas += [self.ig, self.res]
        self.g = fila(piezas, pegados=pegados)

    def columnas(self, A):
        """Las columnas nacen de las de la matriz A."""
        return [x for c, v in enumerate(self.cols) for x in copia_columna(A, c, v)]

    def coeficientes(self, B, j):
        """Los coeficientes nacen de la columna j (desde 0) de la matriz B, y con ellos llegan los signos."""
        return [TransformFromCopy(B.get_columns()[j][i], x) for i, x in enumerate(self.coefs)] + [
            FadeIn(m) for m in self.mas]

    def resultado(self):
        """El vector nace de las columnas y de sus coeficientes."""
        n = len(self.res.get_entries())
        return [FadeIn(self.ig)] + nace_vector([[c.get_entries()[i] for c in self.cols] + list(self.coefs)
                                                for i in range(n)], self.res)

    def a_columna(self, P, j):
        """El vector viaja a la columna j (desde 0) de la matriz P."""
        return [TransformFromCopy(e, P.get_columns()[j][i]) for i, e in enumerate(self.res.get_entries())]


def apila_y(lineas, x_ig, ys):
    """Coloca una cadena: la primera expresión y «= segunda» en la misma fila (altura ys[0]) y las siguientes debajo, a
    las alturas ys[1:], con los iguales (glifo 0 de cada línea desde la segunda) en la columna x_ig. La primera
    expresión empieza por un paréntesis grande (glifo 0), que se pone a la altura del igual."""
    for l, y in zip(lineas[1:], ys):
        ig = l[0][0]
        l.shift([x_ig - ig.get_x(), y - ig.get_y(), 0])
    L0 = lineas[0]
    L0.next_to(lineas[1], LEFT, buff=0.25)
    L0.shift([0, ys[0] - L0[0][0].get_y(), 0])
    return lineas


def en_linea(lineas, y, buff=0.22):
    """Una cadena en una sola línea, centrada: la primera expresión (que empieza por un paréntesis grande) y las
    siguientes, que empiezan por el igual; los iguales y el paréntesis, a la altura y."""
    for k, l in enumerate(lineas):
        if k:
            l.next_to(lineas[k-1], RIGHT, buff=buff)
        l.shift([0, y - l[0][0].get_y(), 0])
    VGroup(*lineas).set_x(0)
    return lineas


def baja(Lo, Ld, copias=(), viajan=(), aparecen=(), funden=(), arco=0):
    """Un paso de una cadena, de la línea Lo a la línea Ld (L03-V05): el igual (glifo 0 de Ld) aparece con la línea; los
    pares (a, b) de `copias` se copian del glifo a de Lo al b de Ld; los de `viajan`, también (son los que el paso
    mueve: van con arco si se da); los glifos de `aparecen` nacen en Ld. Lo que no se nombra de Lo, no baja.
    `funden`: pares (a, b) en los que el glifo b de Ld ya recibe otra copia (dos letras iguales que se juntan en una):
    una copia del glifo a viaja hasta b y se desvanece allí. No se puede hacer con dos TransformFromCopy al mismo
    destino: la segunda dejaría el glifo de destino en el sitio del origen."""
    return ([FadeIn(Ld[0][0])] + [TransformFromCopy(Lo[0][a], Ld[0][b]) for a, b in copias] +
            [TransformFromCopy(Lo[0][a], Ld[0][b], path_arc=arco) for a, b in viajan] +
            [FadeOut(Lo[0][a].copy(), target_position=Ld[0][b].get_center()) for a, b in funden] +
            [FadeIn(Ld[0][k]) for k in aparecen])


def enunciado(font_size=52):
    """A_tau = A (I_tau), con la transformación de Tipo I: 24 glifos; el lado izquierdo, 0-9; el igual, 10."""
    return colorea(tx(T_E, font_size=font_size), K_E, 24)


def regla_AI(font_size=34):
    """A(I|k) = A|k: una matriz por una columna de la identidad da la columna correspondiente de la matriz (L02-V05)."""
    return colorea(tx(r"\Mat{A}\VectCpE{I}{k}=\VectC{A}{k}", font_size=font_size), {0: COLOR_MA, 7: COLOR_MA}, 10)


def rotulo(es, en, font_size=34, color=GRAY_A):
    return Tex(tr(es, en), tex_template=myTemplate, font_size=font_size).set_color(color)

class L04_V01_MatricesElementalesTipoI(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        l, i, j = OP
        A, T = matriz(A_COLS), matriz(AT_COLS)
        op = tau_su(*OP, font_size=44); p = partes_tau(op)
        ig, flecha = tx("="), tx(r"\longrightarrow")
        A.move_to([0, 1.5, 0]); subindice(A, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(A.get_y())
        T.next_to(ig, RIGHT, buff=0.35).set_y(A.get_y())
        VGroup(A, op, ig, T).set_x(0)
        flecha.move_to(ig)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        # la cuenta de la columna nueva: 2 (columna 1) + (columna 3) = (columna nueva)
        k2, v1, mas, v3, ig2 = coef(l, color=COLOR_ESCALAR), vector_col(A_COLS[i-1]), tx("+"), vector_col(A_COLS[j-1]), tx("=")
        res = vector_col(AT_COLS[j-1])
        fila([k2, v1, mas, v3, ig2, res], pegados=(0,)).move_to([0, -1.1, 0])
        tipo = rotulo("Tipo I: sumar a una columna un múltiplo de otra columna",
                      "Type I: add a multiple of one column to another column", 38, COLOR_TAU).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo empezamos la cuarta lección, con las transformaciones elementales de las columnas de una matriz. Veremos las de Tipo uno, y las matrices elementales que les corresponden.""",
                                    """In this video we start the fourth lecture, with the elementary operations on the columns of a matrix. We will see the operations of Type one, and the elementary matrices that go with them.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz. Vamos a sumar <bookmark mark='p'/> dos veces la primera columna <bookmark mark='t'/> a la tercera columna.""",
                                    """Take this matrix. Let us add <bookmark mark='p'/> twice the first column <bookmark mark='t'/> to the third column.""")) as tracker:
            self.play(FadeIn(A), FadeIn(lA), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(A, i-1, COLOR_ESCALAR)
            self.play(FadeIn(f1), FadeIn(k2), *copia_columna(A, i-1, v1), run_time=0.8)
            self.wait_until_bookmark("t")
            f3 = franja_columna(A, j-1, COLOR_TAU)
            self.play(FadeIn(f3), FadeIn(mas), *copia_columna(A, j-1, v3), run_time=0.8)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La tercera columna pasa a ser <bookmark mark='r'/> dos veces la primera más la tercera. <bookmark mark='n'/> Las otras dos columnas no cambian.""",
                                    """The third column becomes <bookmark mark='r'/> twice the first plus the third. <bookmark mark='n'/> The other two columns do not change.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *nace_vector([[k2, v1.get_entries()[r], v3.get_entries()[r]] for r in range(2)], res), run_time=0.8)
            self.play(FadeIn(flecha), FadeIn(T.get_brackets()),
                      *[TransformFromCopy(e, T.get_columns()[j-1][r]) for r, e in enumerate(res.get_entries())], run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1), FadeOut(f3),
                      *[TransformFromCopy(A.get_columns()[c], T.get_columns()[c]) for c in range(3) if c != j-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta operación es una transformación elemental de Tipo uno: <bookmark mark='d'/> suma a una columna un múltiplo de otra columna.""",
                                    """This is an elementary operation of Type one: <bookmark mark='d'/> it adds a multiple of one column to another column.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(tipo), run_time=0.6)
        self.wait(1.0)
        
        # la notación: tau, subíndice a la derecha de la matriz
        with self.voiceover(text=tr("""Para escribirla usamos la letra griega tau. <bookmark mark='s'/> La ponemos como subíndice a la derecha de la matriz, porque transforma sus columnas.""",
                                    """To write it we use the Greek letter tau. <bookmark mark='s'/> We place it as a subscript on the right of the matrix, because it operates on its columns.""")) as tracker:
            self.play(FadeIn(p["tau"]), run_time=0.6)
            self.wait_until_bookmark("s")
            antes = destaca(self, [p["tau"]], factor=1.6)
            self.wait(1.2)
            recorre(self, [franja_columna(A, c, COLOR_TAU) for c in range(3)])
            suelta(self, [p["tau"]], antes)
        self.wait(0.6)
        
        # los detalles, debajo de tau y entre corchetes: cada pieza, en su palabra
        with self.voiceover(text=tr("""Debajo de tau, entre corchetes, escribimos los detalles. <bookmark mark='c'/> El número dos, entre paréntesis, <bookmark mark='u'/> multiplica a la primera columna, <bookmark mark='t'/> y el resultado se suma a la tercera.""",
                                    """Below tau, in square brackets, we write the details. <bookmark mark='c'/> The number two, in parentheses, <bookmark mark='u'/> multiplies the first column, <bookmark mark='t'/> and the result is added to the third.""")) as tracker:
            self.play(FadeIn(p["corchetes"]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(p["escalar"]), run_time=0.4)
            self.wait_until_bookmark("u")
            f1 = franja_columna(A, i-1, COLOR_ESCALAR)
            self.play(FadeIn(p["i"]), FadeIn(f1), run_time=0.4)
            self.wait_until_bookmark("t")
            f3 = franja_columna(A, j-1, COLOR_TAU)
            self.play(FadeIn(p["mas"]), FadeIn(p["j"]), FadeOut(f1), FadeIn(f3), run_time=0.4)
        self.play(FadeOut(f3), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La única columna que cambia es <bookmark mark='x'/> la del índice que aparece en última posición.""",
                                    """The only column that changes is <bookmark mark='x'/> the one whose index comes last.""")) as tracker:
            self.wait_until_bookmark("x")
            fT = franja_columna(T, j-1, COLOR_TAU)
            antes = destaca(self, [p["j"]], factor=1.6)
            self.play(FadeIn(fT), run_time=0.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
            self.play(FadeOut(fT), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con esta notación, la matriz con su subíndice <bookmark mark='e'/> es igual a la matriz transformada.""",
                                    """With this notation, the matrix with its subscript <bookmark mark='e'/> is equal to the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeOut(flecha), FadeIn(ig), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Transformaciones elementales de Tipo I", "Type I elementary operations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_su(r"\lambda", "i", "j", font_size=110).move_to([-0.9, 1.7, 0]); p = partes_tau(OPG)
        cond = tx(r"j\ne i", font_size=56).next_to(OPG, RIGHT, buff=1.1)
        J = colorea(tx(col_T("A", "j") + r"=\lambda\VectC{A}{i}+\VectC{A}{j}", font_size=50),
                    {**K_C0, 15: COLOR_ESCALAR, 16: COLOR_MA, 20: COLOR_MA}, 23)
        K = colorea(tx(col_T("A", "k") + r"=\VectC{A}{k}\quad (k\ne j)", font_size=50), {**K_C0, 15: COLOR_MA}, 24)
        for m, y in ((J, -0.75), (K, -2.4)):   # los dos iguales (glifo 14), en columna
            m.shift([-0.6 - m[0][14].get_x(), y - m[0][14].get_y(), 0])
        
        with self.voiceover(text=tr("""En una transformación elemental de Tipo uno, <bookmark mark='n'/> el número entre paréntesis multiplica <bookmark mark='i'/> a la columna del primer índice. <bookmark mark='j'/> El resultado se suma a la columna del último índice.""",
                                    """In an elementary operation of Type one, <bookmark mark='n'/> the number in parentheses multiplies <bookmark mark='i'/> the column of the first index. <bookmark mark='j'/> The result is added to the column of the last index.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"]], factor=1.25)
            self.wait_until_bookmark("i")
            suelta(self, [p["escalar"]], antes, run_time=0.2)
            antes = destaca(self, [p["i"]], factor=1.4)
            self.wait_until_bookmark("j")
            suelta(self, [p["i"]], antes, run_time=0.2)
            antes = destaca(self, [p["j"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los dos índices deben ser distintos: <bookmark mark='d'/> la columna que cambia no puede ser la misma que se multiplica.""",
                                    """The two indices must be different: <bookmark mark='d'/> the column that changes cannot be the one that is multiplied.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(cond), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz, <bookmark mark='a'/> solo cambia la columna del último índice: <bookmark mark='c'/> pasa a ser un múltiplo de la otra columna, más ella misma.""",
                                    """When we apply it to a matrix, <bookmark mark='a'/> only the column of the last index changes: <bookmark mark='c'/> it becomes a multiple of the other column, plus itself.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(J[0][:14]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(J[0][14:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='k'/> no cambian.""",
                                    """The other columns <bookmark mark='k'/> do not change.""")) as tracker:
            self.play(FadeIn(K[0][:14]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K[0][14:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices elementales", "Elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l, i, j = OP
        I3, E = matriz(identidad(3)), matriz(E_COLS)
        op = tau_su(*OP, font_size=44); p = partes_tau(op)
        ig = tx("=")
        I3.move_to([0, 1.35, 0]); subindice(I3, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(I3.get_y())
        E.next_to(ig, RIGHT, buff=0.35).set_y(I3.get_y())
        VGroup(I3, op, ig, E).set_x(0)
        lI = tx(r"\Mat{I}", WHITE, 40).next_to(I3, DOWN, buff=0.22)
        lE = colorea(tx(t_Msu(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau(1)}, 10).next_to(E, DOWN, buff=0.2)
        e_ij = E.get_rows()[i-1][j-1]   # la componente que cambia
        defi = rotulo("Matriz elemental:", "Elementary matrix:", 40, COLOR_TAU)
        defi2 = rotulo("una sola transformación elemental de las columnas de una matriz identidad",
                       "a single elementary operation on the columns of an identity matrix", 34)
        VGroup(defi, defi2).arrange(DOWN, buff=0.18).move_to([0, -1.55, 0])
        tipo = rotulo("matriz elemental de Tipo I:", "Type I elementary matrix:", 36)
        sim = colorea(tx(t_Msu(r"\lambda", "i", "j", "I"), font_size=56), {0: COLOR_TAU, **k_tau(1)}, 10)
        fila([tipo, sim], buff=0.4).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Tomemos ahora la matriz identidad de orden tres, <bookmark mark='t'/> y apliquemos la misma transformación a sus columnas.""",
                                    """Now take the identity matrix of order three, <bookmark mark='t'/> and apply the same operation to its columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I3), FadeIn(lI), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(op), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(E.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Su tercera columna pasa a ser <bookmark mark='c'/> dos veces la primera más la tercera, <bookmark mark='n'/> y las otras dos no cambian.""",
                                    """Its third column becomes <bookmark mark='c'/> twice the first plus the third, <bookmark mark='n'/> and the other two do not change.""")) as tracker:
            f3 = franja_columna(I3, j-1, COLOR_TAU)
            self.play(FadeIn(f3), run_time=0.4)
            self.wait_until_bookmark("c")
            f1 = franja_columna(I3, i-1, COLOR_ESCALAR)
            self.play(FadeIn(f1), run_time=0.3)
            self.play(*[TransformFromCopy(VGroup(I3.get_columns()[i-1][r], I3.get_columns()[j-1][r]), E.get_columns()[j-1][r])
                        for r in range(3)], run_time=0.9)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1), FadeOut(f3),
                      *[TransformFromCopy(I3.get_columns()[c], E.get_columns()[c]) for c in range(3) if c != j-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es como la matriz identidad, salvo por una componente: la de <bookmark mark='f'/> la primera fila y <bookmark mark='c'/> la tercera columna, <bookmark mark='d'/> que ahora es un dos.""",
                                    """The result is like the identity matrix, except for one component: the one in <bookmark mark='f'/> the first row and <bookmark mark='c'/> the third column, <bookmark mark='d'/> which is now a two.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = franja_fila(E, i-1, COLOR_TAU)
            self.play(FadeIn(ff), run_time=0.3)
            self.wait_until_bookmark("c")
            fc = franja_columna(E, j-1, COLOR_TAU)
            self.play(FadeIn(fc), run_time=0.3)
            self.wait_until_bookmark("d")
            self.play(e_ij.animate.set_color(COLOR_ESCALAR).scale(1.4), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            self.play(e_ij.animate.scale(1/1.4), FadeOut(ff), FadeOut(fc), run_time=0.4)
        self.wait(0.8)
        
        # los detalles de la transformación describen la matriz elemental
        with self.voiceover(text=tr("""Los detalles de la transformación describen también esta matriz: <bookmark mark='n'/> el número entre paréntesis es esa componente, <bookmark mark='f'/> el primer índice es su fila, <bookmark mark='c'/> y el último, su columna.""",
                                    """The details of the operation also describe this matrix: <bookmark mark='n'/> the number in parentheses is that component, <bookmark mark='f'/> the first index is its row, <bookmark mark='c'/> and the last one, its column.""")) as tracker:
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"], e_ij], factor=1.5)
            self.wait_until_bookmark("f")
            suelta(self, [p["escalar"], e_ij], antes, run_time=0.2)
            ff = franja_fila(E, i-1, COLOR_TAU)
            antes = destaca(self, [p["i"]], factor=1.6)
            self.play(FadeIn(ff), run_time=0.25)
            self.wait_until_bookmark("c")
            suelta(self, [p["i"]], antes, run_time=0.2)
            fc = franja_columna(E, j-1, COLOR_TAU)
            antes = destaca(self, [p["j"]], factor=1.6)
            self.play(FadeOut(ff), FadeIn(fc), run_time=0.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
            self.play(FadeOut(fc), run_time=0.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Una matriz elemental es cualquier matriz que se obtiene al aplicar <bookmark mark='u'/> una sola transformación elemental a las columnas de una matriz identidad.""",
                                    """An elementary matrix is any matrix obtained by applying <bookmark mark='u'/> a single elementary operation to the columns of an identity matrix.""")) as tracker:
            self.play(FadeIn(defi), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(defi2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esta es una matriz elemental de Tipo uno. <bookmark mark='g'/> La escribimos con la letra de la identidad y la transformación como subíndice.""",
                                    """This one is an elementary matrix of Type one. <bookmark mark='g'/> We write it with the letter of the identity and the operation as a subscript.""")) as tracker:
            self.play(FadeIn(tipo), run_time=0.6)
            self.wait_until_bookmark("g")
            self.play(FadeIn(lE), run_time=0.5)
            self.play(FadeIn(sim), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Multiplicar por una matriz elemental", "Multiplying by an elementary matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l, i, j = OP
        A, E, P = matriz(A_COLS), matriz(E_COLS), matriz(producto(A_COLS, E_COLS))
        E.get_rows()[i-1][j-1].set_color(COLOR_ESCALAR)
        ig = tx("=")
        fila([A, E, ig, P], pegados=(0,)).move_to([0, 1.35, 0])
        lE = colorea(tx(t_Msu(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau(1)}, 10).next_to(E, DOWN, buff=0.2)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).move_to([A.get_x(), lE[0][0].get_y(), 0])
        regla = regla_AI(44).move_to([0, -1.6, 0])
        C = CuentaCol(A_COLS, E_COLS[j-1], colores={i-1: COLOR_ESCALAR}); C.g.move_to([0, -1.6, 0])
        EN = colorea(tx(t_Msu(*OP) + r"=\Mat{A}" + t_Msu(*OP, "I", "PE"), font_size=50), K_E, 24).move_to([0, -3.0, 0])
        otras = [c for c in range(3) if c != j-1]
        
        with self.voiceover(text=tr("""Multipliquemos ahora la matriz del principio <bookmark mark='e'/> por esta matriz elemental.""",
                                    """Now let us multiply the matrix from the beginning <bookmark mark='e'/> by this elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(lE), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cada columna del producto <bookmark mark='p'/> es la primera matriz por la columna correspondiente de la segunda.""",
                                    """Each column of the product <bookmark mark='p'/> is the first matrix times the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("p")
            recorre(self, [VGroup(franja_columna(E, c), franja_columna(P, c)) for c in range(3)], pausa=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las dos primeras columnas de la matriz elemental son columnas de la identidad. <bookmark mark='c'/> Y una matriz por una columna de la identidad da la columna correspondiente de la matriz.""",
                                    """The first two columns of the elementary matrix are columns of the identity. <bookmark mark='c'/> And a matrix times a column of the identity gives the corresponding column of the matrix.""")) as tracker:
            fE = VGroup(*[franja_columna(E, c) for c in otras])
            self.play(FadeIn(fE), run_time=0.4)
            self.wait_until_bookmark("c")
            fA = VGroup(*[franja_columna(A, c) for c in otras])
            self.play(FadeIn(regla), run_time=0.5)
            self.play(FadeIn(fA), run_time=0.3)
            self.play(*[TransformFromCopy(A.get_columns()[c], P.get_columns()[c]) for c in otras], run_time=0.9)
        self.play(FadeOut(fE), FadeOut(fA), FadeOut(regla), run_time=0.4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""La tercera columna de la matriz elemental <bookmark mark='t'/> tiene un dos y un uno. <bookmark mark='r'/> Así que la tercera columna del producto es dos veces la primera columna de la matriz, más la tercera.""",
                                    """The third column of the elementary matrix <bookmark mark='t'/> has a two and a one. <bookmark mark='r'/> So the third column of the product is twice the first column of the matrix, plus the third.""")) as tracker:
            fE3 = franja_columna(E, j-1)
            self.play(FadeIn(fE3), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(*C.columnas(A), run_time=0.7)
            self.play(*C.coeficientes(E, j-1), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(*C.resultado(), run_time=0.8)
            self.play(*C.a_columna(P, j-1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos obtenido la misma matriz que al transformar las columnas. <bookmark mark='m'/> Aplicar la transformación a la matriz <bookmark mark='e'/> ha dado lo mismo que multiplicarla por la matriz elemental.""",
                                    """We got the same matrix as when we transformed the columns. <bookmark mark='m'/> Applying the operation to the matrix <bookmark mark='e'/> has given the same as multiplying it by the elementary matrix.""")) as tracker:
            self.play(FadeOut(C.g), FadeOut(fE3), run_time=0.4)
            self.wait_until_bookmark("m")
            self.play(FadeIn(EN[0][:10]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EN[0][10:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Transformar las columnas es multiplicar", "Transforming the columns is multiplying"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EE = enunciado(52).move_to([-0.6, 2.25, 0])
        cond = colorea(tx(r"\Mat{A}\in\R[m\times n],\quad \Mat{I}\in\R[n\times n]", GRAY_A, 32), {0: COLOR_MA}, 13)
        cond.next_to(EE, RIGHT, buff=0.7)
        fs = 50
        C0 = colorea(tx(col_T("A", "j"), font_size=fs), K_C0, 14)
        C1 = colorea(tx(r"=\lambda\VectC{A}{i}+\VectC{A}{j}", font_size=fs), K_C1, 9)
        C2 = colorea(tx(r"=\lambda\Mat{A}\VectCpE{I}{i}+\Mat{A}\VectCpE{I}{j}", font_size=fs), K_C2, 15)
        C3 = colorea(tx(r"=\Mat{A}\big(\lambda\VectC{I}{i}+\VectC{I}{j}\big)", font_size=fs), K_C3, 12)
        C4 = colorea(tx(r"=\Mat{A}" + col_T("I", "j"), font_size=fs), K_C4, 16)
        ys = [0.7, -0.35, -1.3, -2.45]
        apila_y([C0, C1, C2, C3, C4], x_ig=-3.0, ys=ys)
        x_rot = 1.6
        R1 = rotulo("transformación de Tipo I", "Type I operation")
        R2 = regla_AI(34)
        R3 = rotulo("lineal en el vector", "linear in the vector")
        R4 = colorea(tx(col_T("I", "j") + r"=\lambda\VectC{I}{i}+\VectC{I}{j}", font_size=30), {1: COLOR_TAU, **k_tau(2), 15: COLOR_ESCALAR}, 23)
        for R, y in zip((R1, R2, R3, R4), ys):
            R.move_to([x_rot, y, 0], aligned_edge=LEFT)
        R5 = rotulo("definición del producto de matrices", "definition of the product of matrices")
        R5.move_to([C4[0][1].get_left()[0], -3.6, 0], aligned_edge=LEFT)
        # las demás columnas, en una línea
        D0 = colorea(tx(col_T("A", "k"), font_size=fs), K_C0, 14)
        D1 = colorea(tx(r"=\VectC{A}{k}", font_size=fs), {1: COLOR_MA}, 4)
        D2 = colorea(tx(r"=\Mat{A}\VectCpE{I}{k}", font_size=fs), {1: COLOR_MA}, 7)
        D3 = colorea(tx(r"=\Mat{A}" + col_T("I", "k"), font_size=fs), K_C4, 16)
        en_linea([D0, D1, D2, D3], y=0.1)
        S1 = rotulo("no cambia", "unchanged", 30).move_to([D1.get_x() + 0.2, -1.2, 0])
        S2 = regla_AI(30).move_to([D2.get_x() + 0.2, -1.2, 0])
        S3 = rotulo("no cambia", "unchanged", 30).move_to([D3.get_x() + 0.2, -1.2, 0])
        
        with self.voiceover(text=tr("""Aplicar una transformación elemental de Tipo uno a las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='e'/> por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation of Type one to the columns of a matrix <bookmark mark='i'/> gives the same as multiplying the matrix, on the right, <bookmark mark='e'/> by the corresponding elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EE[0][:10]), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EE[0][10:12]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][12:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrarlo, columna a columna. Empezamos por <bookmark mark='a'/> la columna que cambia.""",
                                    """Let us prove it, column by column. We start with <bookmark mark='a'/> the column that changes.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(C0), run_time=0.6)
        self.wait(0.5)
        
        # primer paso: los detalles de la transformación bajan y se convierten en la expresión
        with self.voiceover(text=tr("""La transformación la convierte en <bookmark mark='b'/> un múltiplo de la columna i-ésima, más la columna j-ésima.""",
                                    """The operation turns it into <bookmark mark='b'/> a multiple of the i-th column, plus the j-th column.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*baja(C0, C1, viajan=((5, 1), (1, 2), (12, 3), (7, 4), (8, 5), (1, 6), (12, 7), (9, 8))), run_time=1.3)
        self.wait(0.6)
        
        # segundo paso: cada columna de A es A por una columna de la identidad
        with self.voiceover(text=tr("""Ya vimos que una matriz por una columna de la identidad da la columna correspondiente de la matriz. <bookmark mark='c'/> Así que podemos escribir cada columna como uno de esos productos.""",
                                    """We already saw that a matrix times a column of the identity gives the corresponding column of the matrix. <bookmark mark='c'/> So we can write each column as one of those products.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(C1, C2, copias=((1, 1), (2, 2), (3, 5), (4, 6), (5, 8), (6, 9), (7, 12), (8, 13)),
                            aparecen=(3, 4, 7, 10, 11, 14)), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: las dos A se juntan delante de la combinación lineal
        with self.voiceover(text=tr("""Por la linealidad del producto de una matriz por un vector, <bookmark mark='d'/> esa suma es la matriz por una combinación lineal de dos columnas de la identidad.""",
                                    """By the linearity of the product of a matrix by a vector, <bookmark mark='d'/> that sum is the matrix times a linear combination of two columns of the identity.""")) as tracker:
            self.play(FadeIn(R3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(C2, C3, copias=((4, 4), (5, 5), (6, 6), (8, 7), (11, 8), (12, 9), (13, 10)),
                            viajan=((2, 1), (1, 3), (3, 2), (14, 11)), funden=((9, 1),)), run_time=1.2)
        self.wait(0.6)
        
        # cuarto paso: la combinación lineal es la columna j de la matriz elemental (los detalles se recogen bajo tau)
        with self.voiceover(text=tr("""Y esa combinación lineal <bookmark mark='f'/> es la columna j-ésima de la matriz elemental.""",
                                    """And that linear combination <bookmark mark='f'/> is the j-th column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(R4), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(*baja(C3, C4, copias=((1, 1), (2, 2), (11, 13)),
                            viajan=((4, 3), (3, 7), (6, 9), (7, 10), (10, 11), (9, 14), (10, 15)), funden=((8, 3),),
                            aparecen=(4, 5, 6, 8, 12)), run_time=1.3)
        self.wait(0.6)
        
        # quinto paso, sin línea nueva: A por una columna de la matriz elemental es una columna del producto
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='g'/> una matriz por una columna de otra matriz es la columna correspondiente de su producto.""",
                                    """By the definition of the product of matrices, <bookmark mark='g'/> a matrix times a column of another matrix is the corresponding column of their product.""")) as tracker:
            self.play(FadeIn(R5), run_time=0.5)
            self.wait_until_bookmark("g")
            prod, sel = VGroup(*C4[0][1:14]), VGroup(*C4[0][14:])
            antes = destaca(self, [prod], atenua=[sel], factor=1.12)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [prod, sel], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> la columna que cambia es la misma en las dos matrices.""",
                                    """So <bookmark mark='x'/> the column that changes is the same in both matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [C0, VGroup(*C4[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        # la cadena se va; las demás columnas, como ejercicio
        self.play(*[FadeOut(x) for x in (C0, C1, C2, C3, C4, R1, R2, R3, R4, R5)], run_time=0.6)
        self.pausa_para_pensar(invitacion=tr("Demuestre que las demás columnas también coinciden.",
                                             "Prove that the other columns are also equal."),
                               invitacion_voz=tr("Faltan las demás columnas. Pause el vídeo e intente demostrar que también coinciden.",
                                                 "The other columns are still missing. Pause the video and try to prove that they are also equal."))
        
        with self.voiceover(text=tr("""En las demás columnas, <bookmark mark='a'/> la transformación no cambia nada. <bookmark mark='b'/> Cada una es la matriz por una columna de la identidad, <bookmark mark='c'/> y esa columna de la identidad es también una columna de la matriz elemental.""",
                                    """In the other columns, <bookmark mark='a'/> the operation changes nothing. <bookmark mark='b'/> Each one is the matrix times a column of the identity, <bookmark mark='c'/> and that column of the identity is also a column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(D0), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(*baja(D0, D1, copias=((1, 1), (12, 2), (13, 3))), FadeIn(S1), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(*baja(D1, D2, copias=((1, 1), (2, 4), (3, 5)), aparecen=(2, 3, 6)), FadeIn(S2), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(*baja(D2, D3, copias=((1, 1), (2, 2), (3, 3), (6, 13), (4, 14), (5, 15)), aparecen=(4, 5, 6, 7, 8, 9, 10, 11, 12)),
                      FadeIn(S3), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(Create(marco(EE)), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_su(r"\lambda", "i", "j", font_size=80)
        t1 = rotulo("Tipo I: suma a una columna un múltiplo de otra columna", "Type I: adds a multiple of one column to another column", 36)
        fila([OPG, t1], buff=0.6).move_to([0, 2.0, 0])
        SIM = colorea(tx(t_Msu(r"\lambda", "i", "j", "I"), font_size=64), {0: COLOR_TAU, **k_tau(1)}, 10)
        t2 = rotulo("matriz elemental de Tipo I", "Type I elementary matrix", 36)
        fila([SIM, t2], buff=0.6).move_to([0, 0.15, 0])
        EE = enunciado(60).move_to([0, -2.0, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una transformación elemental de Tipo uno <bookmark mark='t'/> suma a una columna un múltiplo de otra columna.""",
                                    """Let us sum up. An elementary operation of Type one <bookmark mark='t'/> adds a multiple of one column to another column.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz identidad <bookmark mark='m'/> obtenemos una matriz elemental de Tipo uno.""",
                                    """When we apply it to an identity matrix <bookmark mark='m'/> we get an elementary matrix of Type one.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(SIM), FadeIn(t2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y aplicar la transformación a las columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por esa matriz elemental.""",
                                    """And applying the operation to the columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by that elementary matrix.""")) as tracker:
            self.play(FadeIn(EE[0][:10]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][10:]), run_time=0.6)
            self.play(Create(marco(EE)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las transformaciones elementales de Tipo dos.""",
                                    """In the next video we will see the elementary operations of Type two.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V01_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        l, i, j = OP
        A, T = matriz(A_COLS), matriz(AT_COLS)
        op = tau_su(*OP, font_size=44); p = partes_tau(op)
        ig, flecha = tx("="), tx(r"\longrightarrow")
        A.move_to([0, 1.5, 0]); subindice(A, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(A.get_y())
        T.next_to(ig, RIGHT, buff=0.35).set_y(A.get_y())
        VGroup(A, op, ig, T).set_x(0)
        flecha.move_to(ig)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        # la cuenta de la columna nueva: 2 (columna 1) + (columna 3) = (columna nueva)
        k2, v1, mas, v3, ig2 = coef(l, color=COLOR_ESCALAR), vector_col(A_COLS[i-1]), tx("+"), vector_col(A_COLS[j-1]), tx("=")
        res = vector_col(AT_COLS[j-1])
        fila([k2, v1, mas, v3, ig2, res], pegados=(0,)).move_to([0, -1.1, 0])
        tipo = rotulo("Tipo I: sumar a una columna un múltiplo de otra columna",
                      "Type I: add a multiple of one column to another column", 38, COLOR_TAU).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo empezamos la cuarta lección, con las transformaciones elementales de las columnas de una matriz. Veremos las de Tipo uno, y las matrices elementales que les corresponden.""",
                                    """In this video we start the fourth lecture, with the elementary operations on the columns of a matrix. We will see the operations of Type one, and the elementary matrices that go with them.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz. Vamos a sumar <bookmark mark='p'/> dos veces la primera columna <bookmark mark='t'/> a la tercera columna.""",
                                    """Take this matrix. Let us add <bookmark mark='p'/> twice the first column <bookmark mark='t'/> to the third column.""")) as tracker:
            self.play(FadeIn(A), FadeIn(lA), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(A, i-1, COLOR_ESCALAR)
            self.play(FadeIn(f1), FadeIn(k2), *copia_columna(A, i-1, v1), run_time=0.8)
            self.wait_until_bookmark("t")
            f3 = franja_columna(A, j-1, COLOR_TAU)
            self.play(FadeIn(f3), FadeIn(mas), *copia_columna(A, j-1, v3), run_time=0.8)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La tercera columna pasa a ser <bookmark mark='r'/> dos veces la primera más la tercera. <bookmark mark='n'/> Las otras dos columnas no cambian.""",
                                    """The third column becomes <bookmark mark='r'/> twice the first plus the third. <bookmark mark='n'/> The other two columns do not change.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *nace_vector([[k2, v1.get_entries()[r], v3.get_entries()[r]] for r in range(2)], res), run_time=0.8)
            self.play(FadeIn(flecha), FadeIn(T.get_brackets()),
                      *[TransformFromCopy(e, T.get_columns()[j-1][r]) for r, e in enumerate(res.get_entries())], run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1), FadeOut(f3),
                      *[TransformFromCopy(A.get_columns()[c], T.get_columns()[c]) for c in range(3) if c != j-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta operación es una transformación elemental de Tipo uno: <bookmark mark='d'/> suma a una columna un múltiplo de otra columna.""",
                                    """This is an elementary operation of Type one: <bookmark mark='d'/> it adds a multiple of one column to another column.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(tipo), run_time=0.6)
        self.wait(1.0)
        
        # la notación: tau, subíndice a la derecha de la matriz
        with self.voiceover(text=tr("""Para escribirla usamos la letra griega tau. <bookmark mark='s'/> La ponemos como subíndice a la derecha de la matriz, porque transforma sus columnas.""",
                                    """To write it we use the Greek letter tau. <bookmark mark='s'/> We place it as a subscript on the right of the matrix, because it operates on its columns.""")) as tracker:
            self.play(FadeIn(p["tau"]), run_time=0.6)
            self.wait_until_bookmark("s")
            antes = destaca(self, [p["tau"]], factor=1.6)
            self.wait(1.2)
            recorre(self, [franja_columna(A, c, COLOR_TAU) for c in range(3)])
            suelta(self, [p["tau"]], antes)
        self.wait(0.6)
        
        # los detalles, debajo de tau y entre corchetes: cada pieza, en su palabra
        with self.voiceover(text=tr("""Debajo de tau, entre corchetes, escribimos los detalles. <bookmark mark='c'/> El número dos, entre paréntesis, <bookmark mark='u'/> multiplica a la primera columna, <bookmark mark='t'/> y el resultado se suma a la tercera.""",
                                    """Below tau, in square brackets, we write the details. <bookmark mark='c'/> The number two, in parentheses, <bookmark mark='u'/> multiplies the first column, <bookmark mark='t'/> and the result is added to the third.""")) as tracker:
            self.play(FadeIn(p["corchetes"]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(p["escalar"]), run_time=0.4)
            self.wait_until_bookmark("u")
            f1 = franja_columna(A, i-1, COLOR_ESCALAR)
            self.play(FadeIn(p["i"]), FadeIn(f1), run_time=0.4)
            self.wait_until_bookmark("t")
            f3 = franja_columna(A, j-1, COLOR_TAU)
            self.play(FadeIn(p["mas"]), FadeIn(p["j"]), FadeOut(f1), FadeIn(f3), run_time=0.4)
        self.play(FadeOut(f3), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La única columna que cambia es <bookmark mark='x'/> la del índice que aparece en última posición.""",
                                    """The only column that changes is <bookmark mark='x'/> the one whose index comes last.""")) as tracker:
            self.wait_until_bookmark("x")
            fT = franja_columna(T, j-1, COLOR_TAU)
            antes = destaca(self, [p["j"]], factor=1.6)
            self.play(FadeIn(fT), run_time=0.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
            self.play(FadeOut(fT), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con esta notación, la matriz con su subíndice <bookmark mark='e'/> es igual a la matriz transformada.""",
                                    """With this notation, the matrix with its subscript <bookmark mark='e'/> is equal to the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeOut(flecha), FadeIn(ig), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V01_E02_TipoI(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Transformaciones elementales de Tipo I", "Type I elementary operations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_su(r"\lambda", "i", "j", font_size=110).move_to([-0.9, 1.7, 0]); p = partes_tau(OPG)
        cond = tx(r"j\ne i", font_size=56).next_to(OPG, RIGHT, buff=1.1)
        J = colorea(tx(col_T("A", "j") + r"=\lambda\VectC{A}{i}+\VectC{A}{j}", font_size=50),
                    {**K_C0, 15: COLOR_ESCALAR, 16: COLOR_MA, 20: COLOR_MA}, 23)
        K = colorea(tx(col_T("A", "k") + r"=\VectC{A}{k}\quad (k\ne j)", font_size=50), {**K_C0, 15: COLOR_MA}, 24)
        for m, y in ((J, -0.75), (K, -2.4)):   # los dos iguales (glifo 14), en columna
            m.shift([-0.6 - m[0][14].get_x(), y - m[0][14].get_y(), 0])
        
        with self.voiceover(text=tr("""En una transformación elemental de Tipo uno, <bookmark mark='n'/> el número entre paréntesis multiplica <bookmark mark='i'/> a la columna del primer índice. <bookmark mark='j'/> El resultado se suma a la columna del último índice.""",
                                    """In an elementary operation of Type one, <bookmark mark='n'/> the number in parentheses multiplies <bookmark mark='i'/> the column of the first index. <bookmark mark='j'/> The result is added to the column of the last index.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"]], factor=1.25)
            self.wait_until_bookmark("i")
            suelta(self, [p["escalar"]], antes, run_time=0.2)
            antes = destaca(self, [p["i"]], factor=1.4)
            self.wait_until_bookmark("j")
            suelta(self, [p["i"]], antes, run_time=0.2)
            antes = destaca(self, [p["j"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los dos índices deben ser distintos: <bookmark mark='d'/> la columna que cambia no puede ser la misma que se multiplica.""",
                                    """The two indices must be different: <bookmark mark='d'/> the column that changes cannot be the one that is multiplied.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(cond), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz, <bookmark mark='a'/> solo cambia la columna del último índice: <bookmark mark='c'/> pasa a ser un múltiplo de la otra columna, más ella misma.""",
                                    """When we apply it to a matrix, <bookmark mark='a'/> only the column of the last index changes: <bookmark mark='c'/> it becomes a multiple of the other column, plus itself.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(J[0][:14]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(J[0][14:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='k'/> no cambian.""",
                                    """The other columns <bookmark mark='k'/> do not change.""")) as tracker:
            self.play(FadeIn(K[0][:14]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K[0][14:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V01_E03_MatrizElemental(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices elementales", "Elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l, i, j = OP
        I3, E = matriz(identidad(3)), matriz(E_COLS)
        op = tau_su(*OP, font_size=44); p = partes_tau(op)
        ig = tx("=")
        I3.move_to([0, 1.35, 0]); subindice(I3, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(I3.get_y())
        E.next_to(ig, RIGHT, buff=0.35).set_y(I3.get_y())
        VGroup(I3, op, ig, E).set_x(0)
        lI = tx(r"\Mat{I}", WHITE, 40).next_to(I3, DOWN, buff=0.22)
        lE = colorea(tx(t_Msu(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau(1)}, 10).next_to(E, DOWN, buff=0.2)
        e_ij = E.get_rows()[i-1][j-1]   # la componente que cambia
        defi = rotulo("Matriz elemental:", "Elementary matrix:", 40, COLOR_TAU)
        defi2 = rotulo("una sola transformación elemental de las columnas de una matriz identidad",
                       "a single elementary operation on the columns of an identity matrix", 34)
        VGroup(defi, defi2).arrange(DOWN, buff=0.18).move_to([0, -1.55, 0])
        tipo = rotulo("matriz elemental de Tipo I:", "Type I elementary matrix:", 36)
        sim = colorea(tx(t_Msu(r"\lambda", "i", "j", "I"), font_size=56), {0: COLOR_TAU, **k_tau(1)}, 10)
        fila([tipo, sim], buff=0.4).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Tomemos ahora la matriz identidad de orden tres, <bookmark mark='t'/> y apliquemos la misma transformación a sus columnas.""",
                                    """Now take the identity matrix of order three, <bookmark mark='t'/> and apply the same operation to its columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I3), FadeIn(lI), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(op), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(E.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Su tercera columna pasa a ser <bookmark mark='c'/> dos veces la primera más la tercera, <bookmark mark='n'/> y las otras dos no cambian.""",
                                    """Its third column becomes <bookmark mark='c'/> twice the first plus the third, <bookmark mark='n'/> and the other two do not change.""")) as tracker:
            f3 = franja_columna(I3, j-1, COLOR_TAU)
            self.play(FadeIn(f3), run_time=0.4)
            self.wait_until_bookmark("c")
            f1 = franja_columna(I3, i-1, COLOR_ESCALAR)
            self.play(FadeIn(f1), run_time=0.3)
            self.play(*[TransformFromCopy(VGroup(I3.get_columns()[i-1][r], I3.get_columns()[j-1][r]), E.get_columns()[j-1][r])
                        for r in range(3)], run_time=0.9)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1), FadeOut(f3),
                      *[TransformFromCopy(I3.get_columns()[c], E.get_columns()[c]) for c in range(3) if c != j-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es como la matriz identidad, salvo por una componente: la de <bookmark mark='f'/> la primera fila y <bookmark mark='c'/> la tercera columna, <bookmark mark='d'/> que ahora es un dos.""",
                                    """The result is like the identity matrix, except for one component: the one in <bookmark mark='f'/> the first row and <bookmark mark='c'/> the third column, <bookmark mark='d'/> which is now a two.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = franja_fila(E, i-1, COLOR_TAU)
            self.play(FadeIn(ff), run_time=0.3)
            self.wait_until_bookmark("c")
            fc = franja_columna(E, j-1, COLOR_TAU)
            self.play(FadeIn(fc), run_time=0.3)
            self.wait_until_bookmark("d")
            self.play(e_ij.animate.set_color(COLOR_ESCALAR).scale(1.4), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            self.play(e_ij.animate.scale(1/1.4), FadeOut(ff), FadeOut(fc), run_time=0.4)
        self.wait(0.8)
        
        # los detalles de la transformación describen la matriz elemental
        with self.voiceover(text=tr("""Los detalles de la transformación describen también esta matriz: <bookmark mark='n'/> el número entre paréntesis es esa componente, <bookmark mark='f'/> el primer índice es su fila, <bookmark mark='c'/> y el último, su columna.""",
                                    """The details of the operation also describe this matrix: <bookmark mark='n'/> the number in parentheses is that component, <bookmark mark='f'/> the first index is its row, <bookmark mark='c'/> and the last one, its column.""")) as tracker:
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"], e_ij], factor=1.5)
            self.wait_until_bookmark("f")
            suelta(self, [p["escalar"], e_ij], antes, run_time=0.2)
            ff = franja_fila(E, i-1, COLOR_TAU)
            antes = destaca(self, [p["i"]], factor=1.6)
            self.play(FadeIn(ff), run_time=0.25)
            self.wait_until_bookmark("c")
            suelta(self, [p["i"]], antes, run_time=0.2)
            fc = franja_columna(E, j-1, COLOR_TAU)
            antes = destaca(self, [p["j"]], factor=1.6)
            self.play(FadeOut(ff), FadeIn(fc), run_time=0.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
            self.play(FadeOut(fc), run_time=0.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Una matriz elemental es cualquier matriz que se obtiene al aplicar <bookmark mark='u'/> una sola transformación elemental a las columnas de una matriz identidad.""",
                                    """An elementary matrix is any matrix obtained by applying <bookmark mark='u'/> a single elementary operation to the columns of an identity matrix.""")) as tracker:
            self.play(FadeIn(defi), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(defi2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esta es una matriz elemental de Tipo uno. <bookmark mark='g'/> La escribimos con la letra de la identidad y la transformación como subíndice.""",
                                    """This one is an elementary matrix of Type one. <bookmark mark='g'/> We write it with the letter of the identity and the operation as a subscript.""")) as tracker:
            self.play(FadeIn(tipo), run_time=0.6)
            self.wait_until_bookmark("g")
            self.play(FadeIn(lE), run_time=0.5)
            self.play(FadeIn(sim), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V01_E04_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Multiplicar por una matriz elemental", "Multiplying by an elementary matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l, i, j = OP
        A, E, P = matriz(A_COLS), matriz(E_COLS), matriz(producto(A_COLS, E_COLS))
        E.get_rows()[i-1][j-1].set_color(COLOR_ESCALAR)
        ig = tx("=")
        fila([A, E, ig, P], pegados=(0,)).move_to([0, 1.35, 0])
        lE = colorea(tx(t_Msu(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau(1)}, 10).next_to(E, DOWN, buff=0.2)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).move_to([A.get_x(), lE[0][0].get_y(), 0])
        regla = regla_AI(44).move_to([0, -1.6, 0])
        C = CuentaCol(A_COLS, E_COLS[j-1], colores={i-1: COLOR_ESCALAR}); C.g.move_to([0, -1.6, 0])
        EN = colorea(tx(t_Msu(*OP) + r"=\Mat{A}" + t_Msu(*OP, "I", "PE"), font_size=50), K_E, 24).move_to([0, -3.0, 0])
        otras = [c for c in range(3) if c != j-1]
        
        with self.voiceover(text=tr("""Multipliquemos ahora la matriz del principio <bookmark mark='e'/> por esta matriz elemental.""",
                                    """Now let us multiply the matrix from the beginning <bookmark mark='e'/> by this elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), FadeIn(lE), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(P.get_brackets()), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cada columna del producto <bookmark mark='p'/> es la primera matriz por la columna correspondiente de la segunda.""",
                                    """Each column of the product <bookmark mark='p'/> is the first matrix times the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("p")
            recorre(self, [VGroup(franja_columna(E, c), franja_columna(P, c)) for c in range(3)], pausa=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las dos primeras columnas de la matriz elemental son columnas de la identidad. <bookmark mark='c'/> Y una matriz por una columna de la identidad da la columna correspondiente de la matriz.""",
                                    """The first two columns of the elementary matrix are columns of the identity. <bookmark mark='c'/> And a matrix times a column of the identity gives the corresponding column of the matrix.""")) as tracker:
            fE = VGroup(*[franja_columna(E, c) for c in otras])
            self.play(FadeIn(fE), run_time=0.4)
            self.wait_until_bookmark("c")
            fA = VGroup(*[franja_columna(A, c) for c in otras])
            self.play(FadeIn(regla), run_time=0.5)
            self.play(FadeIn(fA), run_time=0.3)
            self.play(*[TransformFromCopy(A.get_columns()[c], P.get_columns()[c]) for c in otras], run_time=0.9)
        self.play(FadeOut(fE), FadeOut(fA), FadeOut(regla), run_time=0.4)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""La tercera columna de la matriz elemental <bookmark mark='t'/> tiene un dos y un uno. <bookmark mark='r'/> Así que la tercera columna del producto es dos veces la primera columna de la matriz, más la tercera.""",
                                    """The third column of the elementary matrix <bookmark mark='t'/> has a two and a one. <bookmark mark='r'/> So the third column of the product is twice the first column of the matrix, plus the third.""")) as tracker:
            fE3 = franja_columna(E, j-1)
            self.play(FadeIn(fE3), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(*C.columnas(A), run_time=0.7)
            self.play(*C.coeficientes(E, j-1), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(*C.resultado(), run_time=0.8)
            self.play(*C.a_columna(P, j-1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos obtenido la misma matriz que al transformar las columnas. <bookmark mark='m'/> Aplicar la transformación a la matriz <bookmark mark='e'/> ha dado lo mismo que multiplicarla por la matriz elemental.""",
                                    """We got the same matrix as when we transformed the columns. <bookmark mark='m'/> Applying the operation to the matrix <bookmark mark='e'/> has given the same as multiplying it by the elementary matrix.""")) as tracker:
            self.play(FadeOut(C.g), FadeOut(fE3), run_time=0.4)
            self.wait_until_bookmark("m")
            self.play(FadeIn(EN[0][:10]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EN[0][10:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V01_E05_Demostracion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Transformar las columnas es multiplicar", "Transforming the columns is multiplying"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EE = enunciado(52).move_to([-0.6, 2.25, 0])
        cond = colorea(tx(r"\Mat{A}\in\R[m\times n],\quad \Mat{I}\in\R[n\times n]", GRAY_A, 32), {0: COLOR_MA}, 13)
        cond.next_to(EE, RIGHT, buff=0.7)
        fs = 50
        C0 = colorea(tx(col_T("A", "j"), font_size=fs), K_C0, 14)
        C1 = colorea(tx(r"=\lambda\VectC{A}{i}+\VectC{A}{j}", font_size=fs), K_C1, 9)
        C2 = colorea(tx(r"=\lambda\Mat{A}\VectCpE{I}{i}+\Mat{A}\VectCpE{I}{j}", font_size=fs), K_C2, 15)
        C3 = colorea(tx(r"=\Mat{A}\big(\lambda\VectC{I}{i}+\VectC{I}{j}\big)", font_size=fs), K_C3, 12)
        C4 = colorea(tx(r"=\Mat{A}" + col_T("I", "j"), font_size=fs), K_C4, 16)
        ys = [0.7, -0.35, -1.3, -2.45]
        apila_y([C0, C1, C2, C3, C4], x_ig=-3.0, ys=ys)
        x_rot = 1.6
        R1 = rotulo("transformación de Tipo I", "Type I operation")
        R2 = regla_AI(34)
        R3 = rotulo("lineal en el vector", "linear in the vector")
        R4 = colorea(tx(col_T("I", "j") + r"=\lambda\VectC{I}{i}+\VectC{I}{j}", font_size=30), {1: COLOR_TAU, **k_tau(2), 15: COLOR_ESCALAR}, 23)
        for R, y in zip((R1, R2, R3, R4), ys):
            R.move_to([x_rot, y, 0], aligned_edge=LEFT)
        R5 = rotulo("definición del producto de matrices", "definition of the product of matrices")
        R5.move_to([C4[0][1].get_left()[0], -3.6, 0], aligned_edge=LEFT)
        # las demás columnas, en una línea
        D0 = colorea(tx(col_T("A", "k"), font_size=fs), K_C0, 14)
        D1 = colorea(tx(r"=\VectC{A}{k}", font_size=fs), {1: COLOR_MA}, 4)
        D2 = colorea(tx(r"=\Mat{A}\VectCpE{I}{k}", font_size=fs), {1: COLOR_MA}, 7)
        D3 = colorea(tx(r"=\Mat{A}" + col_T("I", "k"), font_size=fs), K_C4, 16)
        en_linea([D0, D1, D2, D3], y=0.1)
        S1 = rotulo("no cambia", "unchanged", 30).move_to([D1.get_x() + 0.2, -1.2, 0])
        S2 = regla_AI(30).move_to([D2.get_x() + 0.2, -1.2, 0])
        S3 = rotulo("no cambia", "unchanged", 30).move_to([D3.get_x() + 0.2, -1.2, 0])
        
        with self.voiceover(text=tr("""Aplicar una transformación elemental de Tipo uno a las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='e'/> por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation of Type one to the columns of a matrix <bookmark mark='i'/> gives the same as multiplying the matrix, on the right, <bookmark mark='e'/> by the corresponding elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EE[0][:10]), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EE[0][10:12]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][12:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrarlo, columna a columna. Empezamos por <bookmark mark='a'/> la columna que cambia.""",
                                    """Let us prove it, column by column. We start with <bookmark mark='a'/> the column that changes.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(C0), run_time=0.6)
        self.wait(0.5)
        
        # primer paso: los detalles de la transformación bajan y se convierten en la expresión
        with self.voiceover(text=tr("""La transformación la convierte en <bookmark mark='b'/> un múltiplo de la columna i-ésima, más la columna j-ésima.""",
                                    """The operation turns it into <bookmark mark='b'/> a multiple of the i-th column, plus the j-th column.""")) as tracker:
            self.play(FadeIn(R1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(*baja(C0, C1, viajan=((5, 1), (1, 2), (12, 3), (7, 4), (8, 5), (1, 6), (12, 7), (9, 8))), run_time=1.3)
        self.wait(0.6)
        
        # segundo paso: cada columna de A es A por una columna de la identidad
        with self.voiceover(text=tr("""Ya vimos que una matriz por una columna de la identidad da la columna correspondiente de la matriz. <bookmark mark='c'/> Así que podemos escribir cada columna como uno de esos productos.""",
                                    """We already saw that a matrix times a column of the identity gives the corresponding column of the matrix. <bookmark mark='c'/> So we can write each column as one of those products.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(C1, C2, copias=((1, 1), (2, 2), (3, 5), (4, 6), (5, 8), (6, 9), (7, 12), (8, 13)),
                            aparecen=(3, 4, 7, 10, 11, 14)), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: las dos A se juntan delante de la combinación lineal
        with self.voiceover(text=tr("""Por la linealidad del producto de una matriz por un vector, <bookmark mark='d'/> esa suma es la matriz por una combinación lineal de dos columnas de la identidad.""",
                                    """By the linearity of the product of a matrix by a vector, <bookmark mark='d'/> that sum is the matrix times a linear combination of two columns of the identity.""")) as tracker:
            self.play(FadeIn(R3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(C2, C3, copias=((4, 4), (5, 5), (6, 6), (8, 7), (11, 8), (12, 9), (13, 10)),
                            viajan=((2, 1), (1, 3), (3, 2), (14, 11)), funden=((9, 1),)), run_time=1.2)
        self.wait(0.6)
        
        # cuarto paso: la combinación lineal es la columna j de la matriz elemental (los detalles se recogen bajo tau)
        with self.voiceover(text=tr("""Y esa combinación lineal <bookmark mark='f'/> es la columna j-ésima de la matriz elemental.""",
                                    """And that linear combination <bookmark mark='f'/> is the j-th column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(R4), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(*baja(C3, C4, copias=((1, 1), (2, 2), (11, 13)),
                            viajan=((4, 3), (3, 7), (6, 9), (7, 10), (10, 11), (9, 14), (10, 15)), funden=((8, 3),),
                            aparecen=(4, 5, 6, 8, 12)), run_time=1.3)
        self.wait(0.6)
        
        # quinto paso, sin línea nueva: A por una columna de la matriz elemental es una columna del producto
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='g'/> una matriz por una columna de otra matriz es la columna correspondiente de su producto.""",
                                    """By the definition of the product of matrices, <bookmark mark='g'/> a matrix times a column of another matrix is the corresponding column of their product.""")) as tracker:
            self.play(FadeIn(R5), run_time=0.5)
            self.wait_until_bookmark("g")
            prod, sel = VGroup(*C4[0][1:14]), VGroup(*C4[0][14:])
            antes = destaca(self, [prod], atenua=[sel], factor=1.12)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [prod, sel], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> la columna que cambia es la misma en las dos matrices.""",
                                    """So <bookmark mark='x'/> the column that changes is the same in both matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [C0, VGroup(*C4[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        # la cadena se va; las demás columnas, como ejercicio
        self.play(*[FadeOut(x) for x in (C0, C1, C2, C3, C4, R1, R2, R3, R4, R5)], run_time=0.6)
        self.pausa_para_pensar(invitacion=tr("Demuestre que las demás columnas también coinciden.",
                                             "Prove that the other columns are also equal."),
                               invitacion_voz=tr("Faltan las demás columnas. Pause el vídeo e intente demostrar que también coinciden.",
                                                 "The other columns are still missing. Pause the video and try to prove that they are also equal."))
        
        with self.voiceover(text=tr("""En las demás columnas, <bookmark mark='a'/> la transformación no cambia nada. <bookmark mark='b'/> Cada una es la matriz por una columna de la identidad, <bookmark mark='c'/> y esa columna de la identidad es también una columna de la matriz elemental.""",
                                    """In the other columns, <bookmark mark='a'/> the operation changes nothing. <bookmark mark='b'/> Each one is the matrix times a column of the identity, <bookmark mark='c'/> and that column of the identity is also a column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(D0), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(*baja(D0, D1, copias=((1, 1), (12, 2), (13, 3))), FadeIn(S1), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(*baja(D1, D2, copias=((1, 1), (2, 4), (3, 5)), aparecen=(2, 3, 6)), FadeIn(S2), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(*baja(D2, D3, copias=((1, 1), (2, 2), (3, 3), (6, 13), (4, 14), (5, 15)), aparecen=(4, 5, 6, 7, 8, 9, 10, 11, 12)),
                      FadeIn(S3), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(Create(marco(EE)), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V01_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_su(r"\lambda", "i", "j", font_size=80)
        t1 = rotulo("Tipo I: suma a una columna un múltiplo de otra columna", "Type I: adds a multiple of one column to another column", 36)
        fila([OPG, t1], buff=0.6).move_to([0, 2.0, 0])
        SIM = colorea(tx(t_Msu(r"\lambda", "i", "j", "I"), font_size=64), {0: COLOR_TAU, **k_tau(1)}, 10)
        t2 = rotulo("matriz elemental de Tipo I", "Type I elementary matrix", 36)
        fila([SIM, t2], buff=0.6).move_to([0, 0.15, 0])
        EE = enunciado(60).move_to([0, -2.0, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una transformación elemental de Tipo uno <bookmark mark='t'/> suma a una columna un múltiplo de otra columna.""",
                                    """Let us sum up. An elementary operation of Type one <bookmark mark='t'/> adds a multiple of one column to another column.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz identidad <bookmark mark='m'/> obtenemos una matriz elemental de Tipo uno.""",
                                    """When we apply it to an identity matrix <bookmark mark='m'/> we get an elementary matrix of Type one.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(SIM), FadeIn(t2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y aplicar la transformación a las columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por esa matriz elemental.""",
                                    """And applying the operation to the columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by that elementary matrix.""")) as tracker:
            self.play(FadeIn(EE[0][:10]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][10:]), run_time=0.6)
            self.play(Create(marco(EE)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las transformaciones elementales de Tipo dos.""",
                                    """In the next video we will see the elementary operations of Type two.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
