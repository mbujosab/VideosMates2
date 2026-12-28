from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Las matrices elementales y su notación", "Elementary matrices and their notation")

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

def t_pr(a, i):
    r"""LaTeX de una transformación elemental de Tipo II, \OEpr{a}{i}: multiplica por a el vector i (a distinto de 0)."""
    return rf"\OEpr{{{a}}}{{{i}}}"


def t_Mpr(a, i, M="A", par=""):
    r"""LaTeX de la matriz M con la transformación de Tipo II como subíndice a la derecha (sobre las columnas):
    \TEPC{a}{i}{\Mat{M}}. `par`: "" sin paréntesis; "pE" o "PE", toda la expresión entre paréntesis pequeños o grandes."""
    return rf"\TEPC{par}{{{a}}}{{{i}}}{{\Mat{{{M}}}}}"


def k_tau2(k0, nl=1):
    """Colores de los glifos de una transformación de Tipo II cuyo glifo tau es el k0 (tau [ ( a ) i ]: 6 + nl glifos,
    con nl glifos para el número): todo celeste y el número amarillo."""
    k = {k0 + d: COLOR_TAU for d in range(6 + nl)}
    k.update({k0 + 3 + d: COLOR_ESCALAR for d in range(nl)})
    return k


def partes_tau2(m, k0=0, nl=1):
    """Las piezas de una transformación de Tipo II dentro de la fórmula m (su glifo tau es el k0)."""
    g = m[0]
    return {"tau": g[k0], "corchetes": VGroup(g[k0 + 1], g[k0 + 5 + nl]),
            "escalar": VGroup(*g[k0 + 2:k0 + 4 + nl]),   # el número, con sus paréntesis
            "i": g[k0 + 4 + nl]}


def tau_pr(a, i, font_size=44, nl=1):
    """La transformación de Tipo II sola (tau con sus detalles debajo), con sus colores."""
    m = MathTex(t_pr(a, i), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 6 + nl, (m.tex_string, len(m[0]))
    for k, c in k_tau2(0, nl).items():
        m[0][k].set_color(c)
    return m


def multiplica_columna(cols, a, i):
    """Transformación elemental de Tipo II sobre una matriz dada por sus columnas: multiplica por a la columna i
    (índice desde 1, como en el libro; a distinto de cero). Devuelve las columnas nuevas."""
    assert a != 0, "en una transformación de Tipo II el número es distinto de cero"
    nuevas = [list(c) for c in cols]
    nuevas[i-1] = [a*x for x in cols[i-1]]
    return nuevas


# la regla para cualquier transformación elemental (tau sin detalles): A_tau = A (I_tau)
T_G = r"\TEC{\Mat{A}}=\Mat{A}\TECpE{\Mat{I}}"
K_G = {0: COLOR_B, 1: COLOR_TAU, 3: COLOR_B, 5: COLOR_TAU, 6: COLOR_TAU}


def regla_general(font_size=52):
    """A_tau = A (I_tau), con tau sin detalles: 8 glifos; el lado izquierdo, 0-1; el igual, 2."""
    m = MathTex(T_G, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 8, (m.tex_string, len(m[0]))
    for k, c in K_G.items():
        m[0][k].set_color(c)
    return m

def elem_su(l, i, j, font_size=56, nl=1):
    """La matriz elemental de Tipo I con su letra, I con la transformación como subíndice: I 0, tau 1 y los detalles
    hasta el 8 + nl. Todo celeste y el número amarillo."""
    m = MathTex(t_Msu(l, i, j, "I"), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 9 + nl, (m.tex_string, len(m[0]))
    m[0][0].set_color(COLOR_TAU)
    for k, c in k_tau(1, nl).items():
        m[0][k].set_color(c)
    return m


def elem_pr(a, i, font_size=56, nl=1):
    """La matriz elemental de Tipo II con su letra: I 0, tau 1 y los detalles hasta el 6 + nl."""
    m = MathTex(t_Mpr(a, i, "I"), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 7 + nl, (m.tex_string, len(m[0]))
    m[0][0].set_color(COLOR_TAU)
    for k, c in k_tau2(1, nl).items():
        m[0][k].set_color(c)
    return m

COLOR_MA = COLOR_B     # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_MB = PURPLE_A    # la matriz B, morado

OP1 = (-7, 1, 2)       # Tipo I, el ejemplo del libro: suma -7 veces la columna 1 a la columna 2
OP2 = (3, 1)           # Tipo II, el ejemplo del libro: multiplica por 3 la columna 1
EJ1 = (3, 2, 1)        # ejercicio, Tipo I: suma 3 veces la columna 2 a la columna 1 (el número, bajo la diagonal)
EJ2 = (-10, 3)         # ejercicio, Tipo II: multiplica por -10 la columna 3


def transpuesta(cols):
    """Las columnas de la matriz transpuesta (las filas de la matriz dada por sus columnas)."""
    return [list(f) for f in zip(*cols)]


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


def rotulo(es, en, font_size=34, color=GRAY_A):
    return Tex(tr(es, en), tex_template=myTemplate, font_size=font_size).set_color(color)


def rotulo2(es, en, font_size=34, color=GRAY_A, buff=0.14):
    """Un rótulo en dos líneas centradas (cada idioma, un par de líneas): Tex parte por su cuenta una línea larga y
    deja la segunda a la izquierda."""
    return VGroup(*[rotulo(a, b, font_size, color) for a, b in zip(es, en)]).arrange(DOWN, buff=buff)


def en_fila(piezas, y, buffs, x=0):
    """Piezas en fila a la altura y, centradas en x. Cada pieza es un mobject o un par (mobject, referencia): la
    referencia (un glifo: la letra de una matriz con subíndice) es lo que se pone a la altura y; sin ella, el centro.
    `buffs`: la separación entre cada pieza y la siguiente."""
    mobs = []
    for k, pz in enumerate(piezas):
        mob, ref = pz if isinstance(pz, tuple) else (pz, pz)
        if k:
            mob.next_to(mobs[-1], RIGHT, buff=buffs[k-1])
        mob.shift([0, y - ref.get_y(), 0])
        mobs.append(mob)
    VGroup(*mobs).set_x(x)
    return mobs


def transpone(M, Mt, x, y, font_size=40):
    """Coloca «M, símbolo de transposición, igual, Mt» en fila, centrado en x y a la altura y. Devuelve el símbolo de
    transposición (arriba a la derecha del corchete de M) y el igual."""
    ts, ig = tx(r"\intercal", font_size=font_size), tx("=")
    M.move_to([0, y, 0])
    ts.next_to(M.get_corner(UR), RIGHT, buff=0.06).shift(0.12*DOWN)
    ig.next_to(ts, RIGHT, buff=0.3).set_y(y)
    Mt.next_to(ig, RIGHT, buff=0.35).set_y(y)
    VGroup(M, ts, ig, Mt).set_x(x)
    return ts, ig


def lee_componente(escena, tracker, p, M, f, c, comp, marcas, factor=1.5):
    """La voz lee los detalles sobre la matriz numérica M: en la marca marcas[0], el número entre paréntesis (pieza
    p["escalar"]) y la componente comp crecen; en marcas[1], el índice de la fila (pieza p[f[0]]) y una franja en la
    fila f[1] (desde 0); en marcas[2], el índice de la columna (pieza p[c[0]]) y una franja en la columna c[1]. Si
    marcas[2] es None, la fila y la columna se señalan a la vez (Tipo II: un solo índice, una posición de la diagonal)."""
    escena.wait_until_bookmark(marcas[0])
    antes = destaca(escena, [p["escalar"], comp], factor=factor)
    escena.wait_until_bookmark(marcas[1])
    suelta(escena, [p["escalar"], comp], antes, run_time=0.2)
    ff, fc = franja_fila(M, f[1], COLOR_TAU), franja_columna(M, c[1], COLOR_TAU)
    antes = destaca(escena, [p[f[0]]], factor=factor)
    if marcas[2] is None:
        escena.play(FadeIn(ff), FadeIn(fc), run_time=0.25)
        escena.wait(max(0.8, tracker.get_remaining_duration()))
        suelta(escena, [p[f[0]]], antes)
        escena.play(FadeOut(ff), FadeOut(fc), run_time=0.3)
        return
    escena.play(FadeIn(ff), run_time=0.25)
    escena.wait_until_bookmark(marcas[2])
    suelta(escena, [p[f[0]]], antes, run_time=0.2)
    antes = destaca(escena, [p[c[0]]], factor=factor)
    escena.play(FadeOut(ff), FadeIn(fc), run_time=0.25)
    escena.wait(max(0.8, tracker.get_remaining_duration()))
    suelta(escena, [p[c[0]]], antes)
    escena.play(FadeOut(fc), run_time=0.3)

class L04_V03_NotacionDeLasTransformaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        l, i, j = OP1
        S = elem_su(*OP1, font_size=90, nl=2); p = partes_tau(S, 1, 2)
        ig = tx("=", font_size=56)
        Es = [matriz(suma_columna(identidad(n), *OP1), escala=0.62, h_buff=1.0) for n in (2, 3, 4)]
        en_fila([(S, S[0][0]), ig, *Es], 1.0, [0.4, 0.4, 0.7, 0.7])
        comp = [E.get_rows()[i-1][j-1].set_color(COLOR_ESCALAR) for E in Es]   # el número, amarillo en las tres matrices
        ords = [rotulo(f"orden {n}", f"order {n}", 32).next_to(E, DOWN, buff=0.2).set_y(Es[2].get_bottom()[1] - 0.35)
                for n, E in zip((2, 3, 4), Es)]
        AP = colorea(tx(r"\Mat{A}" + t_Msu(*OP1, "I", "PE"), font_size=64), {0: COLOR_MA, 2: COLOR_TAU, **k_tau(3, 2)}, 14)
        orden_A = colorea(tx(r"\Mat{A}\in\R[m\times 4]", font_size=48), {0: COLOR_MA}, 6)
        AP.move_to([-1.9, -2.4, 0]); orden_A.next_to(AP, RIGHT, buff=1.0).set_y(AP[0][0].get_y())
        
        with self.voiceover(text=tr("""En este vídeo aprenderemos a leer la notación de las matrices elementales. Veremos que solo hay dos tipos, y que la transpuesta de una matriz elemental es otra matriz elemental.""",
                                    """In this video we will learn to read the notation of elementary matrices. We will see that there are only two types, and that the transpose of an elementary matrix is another elementary matrix.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz elemental se obtiene al aplicar una sola transformación elemental a las columnas de una matriz identidad. En esta, la transformación suma <bookmark mark='n'/> menos siete veces <bookmark mark='i'/> la primera columna <bookmark mark='j'/> a la segunda.""",
                                    """An elementary matrix is obtained by applying a single elementary operation to the columns of an identity matrix. In this one, the operation adds <bookmark mark='n'/> minus seven times <bookmark mark='i'/> the first column <bookmark mark='j'/> to the second.""")) as tracker:
            self.play(FadeIn(S), run_time=0.8)
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"]], factor=1.3)
            self.wait_until_bookmark("i")
            suelta(self, [p["escalar"]], antes, run_time=0.2)
            antes = destaca(self, [p["i"]], factor=1.3)
            self.wait_until_bookmark("j")
            suelta(self, [p["i"]], antes, run_time=0.2)
            antes = destaca(self, [p["j"]], factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
        self.wait(0.8)
        
        # los detalles describen la matriz: el número es la componente; el primer índice, su fila; el último, su columna
        with self.voiceover(text=tr("""Los detalles de la transformación describen la matriz. <bookmark mark='m'/> Es como la identidad, salvo por una componente: <bookmark mark='n'/> el número entre paréntesis, <bookmark mark='f'/> que está en la fila del primer índice <bookmark mark='c'/> y en la columna del último.""",
                                    """The details of the operation describe the matrix. <bookmark mark='m'/> It is like the identity, except for one component: <bookmark mark='n'/> the number in parentheses, <bookmark mark='f'/> which sits in the row of the first index <bookmark mark='c'/> and in the column of the last one.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig), FadeIn(Es[0]), run_time=0.6)
            lee_componente(self, tracker, p, Es[0], ("i", i-1), ("j", j-1), comp[0], ("n", "f", "c"), factor=1.3)
        self.wait(1.0)
        
        # la notación no dice el orden
        with self.voiceover(text=tr("""La notación no dice el orden de la matriz identidad. <bookmark mark='a'/> Esta es la matriz de orden dos. <bookmark mark='b'/> Pero la misma expresión es también esta matriz de orden tres, <bookmark mark='c'/> y esta de orden cuatro.""",
                                    """The notation does not tell us the order of the identity matrix. <bookmark mark='a'/> This is the matrix of order two. <bookmark mark='b'/> But the same expression is also this matrix of order three, <bookmark mark='c'/> and this one of order four.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ords[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(Es[1]), FadeIn(ords[1]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(Es[2]), FadeIn(ords[2]), run_time=0.6)
        self.wait(1.0)
        
        # el orden lo da el contexto
        with self.voiceover(text=tr("""El orden lo da el contexto. <bookmark mark='p'/> Si la matriz elemental multiplica por la derecha a una matriz <bookmark mark='q'/> con cuatro columnas, <bookmark mark='r'/> tiene que ser la de orden cuatro.""",
                                    """The context gives the order. <bookmark mark='p'/> If the elementary matrix multiplies, on the right, a matrix <bookmark mark='q'/> with four columns, <bookmark mark='r'/> it has to be the one of order four.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(AP), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(orden_A), run_time=0.5)
            antes = destaca(self, [orden_A[0][5]], factor=1.5)
            self.wait_until_bookmark("r")
            suelta(self, [orden_A[0][5]], antes, run_time=0.2)
            self.play(Create(marco(VGroup(Es[2], ords[2]))), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices elementales de Tipo II", "Type II elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP2
        S = elem_pr(*OP2, font_size=90); p = partes_tau2(S, 1)
        ig = tx("=", font_size=56)
        Es = [matriz(multiplica_columna(identidad(n), *OP2), escala=0.62, h_buff=1.0) for n in (3, 2, 1)]
        en_fila([(S, S[0][0]), ig, *Es], 0.8, [0.4, 0.4, 0.8, 0.8])
        comp = [E.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR) for E in Es]
        ords = [rotulo(f"orden {n}", f"order {n}", 32).next_to(E, DOWN, buff=0.2).set_y(Es[0].get_bottom()[1] - 0.35)
                for n, E in zip((3, 2, 1), Es)]
        
        with self.voiceover(text=tr("""Con las matrices elementales de Tipo dos ocurre lo mismo. En esta, la transformación multiplica <bookmark mark='n'/> por tres <bookmark mark='i'/> la primera columna.""",
                                    """The same happens with elementary matrices of Type two. In this one, the operation multiplies <bookmark mark='i'/> the first column <bookmark mark='n'/> by three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            if LANG == "es":   # en inglés las dos piezas se nombran en el otro orden
                self.wait_until_bookmark("n")
                antes = destaca(self, [p["escalar"]], factor=1.3)
                self.wait_until_bookmark("i")
                suelta(self, [p["escalar"]], antes, run_time=0.2)
                ultimo = p["i"]
                antes = destaca(self, [ultimo], factor=1.3)
            else:
                self.wait_until_bookmark("i")
                antes = destaca(self, [p["i"]], factor=1.3)
                self.wait_until_bookmark("n")
                suelta(self, [p["i"]], antes, run_time=0.2)
                ultimo = p["escalar"]
                antes = destaca(self, [ultimo], factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [ultimo], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz <bookmark mark='m'/> es como la identidad, salvo por una componente de la diagonal: <bookmark mark='n'/> el número entre paréntesis, <bookmark mark='d'/> en la posición que dice el índice.""",
                                    """The matrix <bookmark mark='m'/> is like the identity, except for one component of the diagonal: <bookmark mark='n'/> the number in parentheses, <bookmark mark='d'/> in the position given by the index.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig), FadeIn(Es[0]), run_time=0.6)
            lee_componente(self, tracker, p, Es[0], ("i", i-1), ("i", i-1), comp[0], ("n", "d", None), factor=1.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tampoco aquí conocemos el orden. <bookmark mark='a'/> Esta es la matriz de orden tres, <bookmark mark='b'/> esta la de orden dos, <bookmark mark='c'/> y esta la de orden uno, con una sola componente.""",
                                    """Here we do not know the order either. <bookmark mark='a'/> This is the matrix of order three, <bookmark mark='b'/> this is the one of order two, <bookmark mark='c'/> and this is the one of order one, with a single component.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ords[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(Es[1]), FadeIn(ords[1]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(Es[2]), FadeIn(ords[2]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La matriz identidad", "The identity matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L = elem_su(0, 1, 2, font_size=72); pL = partes_tau(L, 1)
        R = elem_pr(1, 2, font_size=72); pR = partes_tau2(R, 1)
        I2 = matriz(identidad(2))
        ig1, ig2 = tx("=", font_size=56), tx("=", font_size=56)
        en_fila([(L, L[0][0]), ig1, I2, ig2, (R, R[0][0])], 1.3, [0.4, 0.4, 0.4, 0.4])
        G = colorea(tx(t_Msu(0, "i", "j", "I") + r"=\Mat{I}=" + t_Mpr(1, "i", "I"), font_size=72),
                    {0: COLOR_TAU, **k_tau(1), 13: COLOR_TAU, **k_tau2(14)}, 21)
        G.shift([-G[0][11].get_x(), -1.7 - G[0][11].get_y(), 0])   # la I del centro, bajo la matriz
        
        with self.voiceover(text=tr("""La matriz identidad también es una matriz elemental, y de los dos tipos.""",
                                    """The identity matrix is also an elementary matrix, and of both types.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I2), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es de Tipo uno, <bookmark mark='a'/> porque sumar a una columna cero veces otra columna no la cambia.""",
                                    """It is of Type one, <bookmark mark='a'/> because adding zero times another column to a column does not change it.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L), FadeIn(ig1), run_time=0.6)
            antes = destaca(self, [pL["escalar"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [pL["escalar"]], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y es de Tipo dos, <bookmark mark='b'/> porque multiplicar una columna por uno tampoco la cambia.""",
                                    """And it is of Type two, <bookmark mark='b'/> because multiplying a column by one does not change it either.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig2), FadeIn(R), run_time=0.6)
            antes = destaca(self, [pR["escalar"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [pR["escalar"]], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='g'/> una matriz elemental de Tipo uno con el número cero, <bookmark mark='h'/> o una de Tipo dos con el número uno, es una matriz identidad.""",
                                    """So <bookmark mark='g'/> an elementary matrix of Type one with the number zero, <bookmark mark='h'/> or one of Type two with the number one, is an identity matrix.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(G[0][:12]), run_time=0.6)
            self.wait_until_bookmark("h")
            self.play(FadeIn(G[0][12:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos matrices elementales de orden 4", "Two elementary matrices of order 4"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S1 = elem_su(*EJ1, font_size=72); p1 = partes_tau(S1, 1)
        S2 = elem_pr(*EJ2, font_size=72, nl=3); p2 = partes_tau2(S2, 1, 3)
        M1 = matriz(suma_columna(identidad(4), *EJ1), escala=0.62, h_buff=1.0)
        M2 = matriz(multiplica_columna(identidad(4), *EJ2), escala=0.62, h_buff=1.0)
        ig1, ig2 = tx("=", font_size=56), tx("=", font_size=56)
        en_fila([(S1, S1[0][0]), ig1, M1], 1.25, [0.35, 0.35], x=-3.5)
        en_fila([(S2, S2[0][0]), ig2, M2], 1.25, [0.35, 0.35], x=3.5)
        c1 = M1.get_rows()[EJ1[1]-1][EJ1[2]-1].set_color(COLOR_ESCALAR)   # fila 2, columna 1
        c2 = M2.get_rows()[EJ2[1]-1][EJ2[1]-1].set_color(COLOR_ESCALAR)   # tercera de la diagonal
        B1 = colorea(tx(r"\elemR{" + t_Msu(*EJ1, "B", "PE") + r"}{1}=3\VectC{B}{2}+\VectC{B}{1}", font_size=44),
                     {1: COLOR_MB, **k_tau(2), 15: COLOR_ESCALAR, 16: COLOR_MB, 20: COLOR_MB}, 23)
        B2 = colorea(tx(r"\elemR{" + t_Mpr(*EJ2, "B", "PE") + r"}{3}=-10\VectC{B}{3}", font_size=44),
                     {1: COLOR_MB, **k_tau2(2, 3), 15: COLOR_ESCALAR, 16: COLOR_ESCALAR, 17: COLOR_ESCALAR, 18: COLOR_MB}, 21)
        B1.move_to([-3.5, -1.9, 0]); B2.move_to([3.5, -1.9, 0])
        B2.shift([0, B1[0][14].get_y() - B2[0][14].get_y(), 0])   # los dos iguales, a la misma altura
        
        with self.voiceover(text=tr("""Aquí tiene dos matrices elementales: <bookmark mark='a'/> una de Tipo uno <bookmark mark='b'/> y otra de Tipo dos.""",
                                    """Here are two elementary matrices: <bookmark mark='a'/> one of Type one <bookmark mark='b'/> and one of Type two.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Escriba las dos matrices, de orden 4.",
                                             "Write down both matrices, of order 4."),
                               invitacion_voz=tr("Pause el vídeo y escriba las dos matrices, de orden cuatro.",
                                                 "Pause the video and write down both matrices, of order four."))
        
        with self.voiceover(text=tr("""En la primera, <bookmark mark='n'/> el tres está <bookmark mark='f'/> en la segunda fila <bookmark mark='c'/> y en la primera columna.""",
                                    """In the first one, <bookmark mark='n'/> the three sits <bookmark mark='f'/> in the second row <bookmark mark='c'/> and in the first column.""")) as tracker:
            self.play(FadeIn(ig1), FadeIn(M1), run_time=0.6)
            lee_componente(self, tracker, p1, M1, ("i", EJ1[1]-1), ("j", EJ1[2]-1), c1, ("n", "f", "c"))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda, <bookmark mark='n'/> el menos diez ocupa <bookmark mark='d'/> la tercera posición de la diagonal.""",
                                    """In the second one, <bookmark mark='n'/> the minus ten takes <bookmark mark='d'/> the third position of the diagonal.""")) as tracker:
            self.play(FadeIn(ig2), FadeIn(M2), run_time=0.6)
            lee_componente(self, tracker, p2, M2, ("i", EJ2[1]-1), ("i", EJ2[1]-1), c2, ("n", "d", None))
        self.wait(1.0)
        
        # lo que hacen al multiplicar por la derecha
        with self.voiceover(text=tr("""Multiplicar una matriz por la derecha por la primera es aplicar la transformación a sus columnas. <bookmark mark='a'/> La primera columna pasa a ser <bookmark mark='b'/> tres veces la segunda, más la primera.""",
                                    """Multiplying a matrix on the right by the first one applies the operation to its columns. <bookmark mark='a'/> The first column becomes <bookmark mark='b'/> three times the second, plus the first.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(B1[0][:14]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(B1[0][14:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y al multiplicarla por la segunda, <bookmark mark='a'/> su tercera columna <bookmark mark='b'/> queda multiplicada por menos diez.""",
                                    """And when we multiply it by the second one, <bookmark mark='a'/> its third column <bookmark mark='b'/> gets multiplied by minus ten.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(B2[0][:14]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(B2[0][14:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La transpuesta de una matriz elemental", "The transpose of an elementary matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l, i, j = OP1
        E_cols = suma_columna(identidad(3), *OP1)
        E, Et = matriz(E_cols, escala=0.62, h_buff=1.0), matriz(transpuesta(E_cols), escala=0.62, h_buff=1.0)
        ts1, ig1 = transpone(E, Et, -3.4, 1.55)
        e, et = E.get_rows()[i-1][j-1].set_color(COLOR_ESCALAR), Et.get_rows()[j-1][i-1].set_color(COLOR_ESCALAR)
        lE = elem_su(l, i, j, font_size=44, nl=2).next_to(E, DOWN, buff=0.2); pE = partes_tau(lE, 1, 2)
        lEt = elem_su(l, j, i, font_size=44, nl=2).next_to(Et, DOWN, buff=0.2); pEt = partes_tau(lEt, 1, 2)
        T1 = colorea(tx(r"\Transp{" + t_Msu(r"\lambda", "i", "j", "I") + "}=" + t_Msu(r"\lambda", "j", "i", "I"), font_size=60),
                     {1: COLOR_TAU, **k_tau(2), 14: COLOR_TAU, **k_tau(15)}, 24)
        T1.move_to([-3.4, -1.75, 0])
        # Tipo II
        D_cols = multiplica_columna(identidad(3), *OP2)
        D, Dt = matriz(D_cols, escala=0.62, h_buff=1.0), matriz(D_cols, escala=0.62, h_buff=1.0)
        ts2, ig2 = transpone(D, Dt, 3.5, 1.55)
        for M in (D, Dt):
            M.get_rows()[OP2[1]-1][OP2[1]-1].set_color(COLOR_ESCALAR)
        lD = elem_pr(*OP2, font_size=44).next_to(D, DOWN, buff=0.2)
        lDt = elem_pr(*OP2, font_size=44).next_to(Dt, DOWN, buff=0.2)
        T2 = colorea(tx(r"\Transp{" + t_Mpr(r"\alpha", "i", "I") + "}=" + t_Mpr(r"\alpha", "i", "I"), font_size=60),
                     {1: COLOR_TAU, **k_tau2(2), 12: COLOR_TAU, **k_tau2(13)}, 20)
        T2.move_to([3.5, -1.75, 0]); T2.shift([0, T1[0][13].get_y() - T2[0][11].get_y(), 0])
        final = rotulo2(("La transpuesta de una matriz elemental", "es otra matriz elemental del mismo tipo"),
                        ("The transpose of an elementary matrix", "is another elementary matrix of the same type"), 36, COLOR_TAU).move_to([0, -3.2, 0])
        diag = lambda M: [M.get_rows()[k][k] for k in range(3)]
        fuera = lambda M, salvo: [M.get_rows()[r][c] for r in range(3) for c in range(3) if r != c and (r, c) != salvo]
        
        with self.voiceover(text=tr("""Tomemos esta matriz elemental de Tipo uno, <bookmark mark='t'/> y transpongámosla.""",
                                    """Take this elementary matrix of Type one, <bookmark mark='t'/> and let us transpose it.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E), FadeIn(lE), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(ts1), run_time=0.4)
            self.play(FadeIn(ig1), FadeIn(Et.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Al transponer, <bookmark mark='d'/> las componentes de la diagonal no cambian de sitio. <bookmark mark='m'/> El menos siete pasa de la primera fila y la segunda columna <bookmark mark='n'/> a la segunda fila y la primera columna.""",
                                    """When we transpose, <bookmark mark='d'/> the components of the diagonal stay in place. <bookmark mark='m'/> The minus seven moves from the first row and second column <bookmark mark='n'/> to the second row and first column.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(a_, b_) for a_, b_ in zip(diag(E), diag(Et))], run_time=0.9)
            self.wait_until_bookmark("m")
            ff, fc = franja_fila(E, i-1, COLOR_TAU), franja_columna(E, j-1, COLOR_TAU)
            self.play(FadeIn(ff), FadeIn(fc), run_time=0.3)
            self.wait_until_bookmark("n")
            gf, gc = franja_fila(Et, j-1, COLOR_TAU), franja_columna(Et, i-1, COLOR_TAU)
            self.play(TransformFromCopy(e, et, path_arc=-PI/3), FadeIn(gf), FadeIn(gc), run_time=0.9)
            self.play(*[FadeIn(x) for x in fuera(Et, (j-1, i-1))], run_time=0.5)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            self.play(*[FadeOut(x) for x in (ff, fc, gf, gc)], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es otra matriz elemental de Tipo uno: <bookmark mark='x'/> la que tiene los dos índices intercambiados.""",
                                    """The result is another elementary matrix of Type one: <bookmark mark='x'/> the one with the two indices swapped.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(lEt), run_time=0.6)
            indices = [pE["i"], pE["j"], pEt["i"], pEt["j"]]
            antes = destaca(self, indices, factor=1.5)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, indices, antes)
        self.wait(1.0)
        
        # el mismo razonamiento, con letras
        with self.voiceover(text=tr("""En cualquier matriz elemental de Tipo uno, el número está en la fila del primer índice y en la columna del último. <bookmark mark='a'/> Al transponerla, la fila y la columna se intercambian. <bookmark mark='b'/> Así pues, su transpuesta es la matriz elemental con los dos índices intercambiados.""",
                                    """In any elementary matrix of Type one, the number sits in the row of the first index and in the column of the last one. <bookmark mark='a'/> When we transpose it, the row and the column are swapped. <bookmark mark='b'/> So its transpose is the elementary matrix with the two indices swapped.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(T1[0][:13]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(T1[0][13]), *[TransformFromCopy(T1[0][a_], T1[0][b_]) for a_, b_ in
                                           ((1, 14), (2, 15), (3, 16), (4, 17), (5, 18), (6, 19), (8, 21), (10, 23))],
                      TransformFromCopy(T1[0][7], T1[0][22], path_arc=PI/2), TransformFromCopy(T1[0][9], T1[0][20], path_arc=PI/2),
                      run_time=1.2)
        self.wait(1.2)
        
        # Tipo II: diagonal y cuadrada, luego simétrica
        with self.voiceover(text=tr("""Una matriz elemental de Tipo dos <bookmark mark='a'/> es diagonal y cuadrada, <bookmark mark='b'/> así que es simétrica: al transponerla no cambia. <bookmark mark='c'/> Su transpuesta es ella misma.""",
                                    """An elementary matrix of Type two <bookmark mark='a'/> is diagonal and square, <bookmark mark='b'/> so it is symmetric: transposing it changes nothing. <bookmark mark='c'/> Its transpose is the matrix itself.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(D), FadeIn(lD), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ts2), FadeIn(ig2), FadeIn(Dt.get_brackets()), run_time=0.5)
            self.play(*[TransformFromCopy(a_, b_) for a_, b_ in zip(diag(D), diag(Dt))],
                      *[FadeIn(x) for x in fuera(Dt, None)], FadeIn(lDt), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(T2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, la transpuesta de una matriz elemental <bookmark mark='r'/> es otra matriz elemental del mismo tipo.""",
                                    """Therefore, the transpose of an elementary matrix <bookmark mark='r'/> is another elementary matrix of the same type.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(final), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t1, t2 = rotulo("Tipo I", "Type I", 44, WHITE), rotulo("Tipo II", "Type II", 44, WHITE)
        O1, O2 = tau_su(r"\lambda", "i", "j", font_size=72), tau_pr(r"\alpha", "i", font_size=72)
        c1, c2 = tx(r"j\ne i", font_size=44), tx(r"\alpha\ne 0", font_size=44)
        M1, M2 = elem_su(r"\lambda", "i", "j", font_size=64), elem_pr(r"\alpha", "i", font_size=64)
        for y, t, O, c, M in ((1.9, t1, O1, c1, M1), (0.25, t2, O2, c2, M2)):
            t.move_to([-5.2, y, 0]); O.move_to([-2.6, y, 0]); c.move_to([-0.1, y, 0])
            M.move_to([3.4, y, 0]); M.shift([0, y - M[0][0].get_y(), 0])
        G = regla_general(font_size=64)   # A 0, tau 1, = 2, A 3, ( 4, I 5, tau 6, ) 7
        G.move_to([0, -1.5, 0])
        final = rotulo2(("La transpuesta de una matriz elemental", "es otra matriz elemental del mismo tipo"),
                        ("The transpose of an elementary matrix", "is another elementary matrix of the same type"), 36, COLOR_TAU).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Resumamos. Solo hay dos tipos de transformaciones elementales. <bookmark mark='a'/> Las de Tipo uno suman a una columna un múltiplo de otra columna. <bookmark mark='b'/> Las de Tipo dos multiplican una columna por un número distinto de cero.""",
                                    """Let us sum up. There are only two types of elementary operations. <bookmark mark='a'/> Those of Type one add a multiple of one column to another column. <bookmark mark='b'/> Those of Type two multiply a column by a number other than zero.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(t1), FadeIn(O1), FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(t2), FadeIn(O2), FadeIn(c2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A cada una le corresponde <bookmark mark='m'/> una matriz elemental. Su notación describe la matriz, salvo el orden.""",
                                    """Each of them has <bookmark mark='m'/> its elementary matrix. The notation describes the matrix, except for its order.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(M1), FadeIn(M2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una transformación elemental a las columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation to the columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by the corresponding elementary matrix.""")) as tracker:
            self.play(FadeIn(G[0][:2]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(G[0][2:]), run_time=0.6)
            self.play(Create(marco(G)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la transpuesta de una matriz elemental <bookmark mark='t'/> es otra matriz elemental del mismo tipo.""",
                                    """And the transpose of an elementary matrix <bookmark mark='t'/> is another elementary matrix of the same type.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(final), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo aplicaremos varias transformaciones elementales, una detrás de otra.""",
                                    """In the next video we will apply several elementary operations, one after another.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V03_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V03_E01_Leer(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        l, i, j = OP1
        S = elem_su(*OP1, font_size=90, nl=2); p = partes_tau(S, 1, 2)
        ig = tx("=", font_size=56)
        Es = [matriz(suma_columna(identidad(n), *OP1), escala=0.62, h_buff=1.0) for n in (2, 3, 4)]
        en_fila([(S, S[0][0]), ig, *Es], 1.0, [0.4, 0.4, 0.7, 0.7])
        comp = [E.get_rows()[i-1][j-1].set_color(COLOR_ESCALAR) for E in Es]   # el número, amarillo en las tres matrices
        ords = [rotulo(f"orden {n}", f"order {n}", 32).next_to(E, DOWN, buff=0.2).set_y(Es[2].get_bottom()[1] - 0.35)
                for n, E in zip((2, 3, 4), Es)]
        AP = colorea(tx(r"\Mat{A}" + t_Msu(*OP1, "I", "PE"), font_size=64), {0: COLOR_MA, 2: COLOR_TAU, **k_tau(3, 2)}, 14)
        orden_A = colorea(tx(r"\Mat{A}\in\R[m\times 4]", font_size=48), {0: COLOR_MA}, 6)
        AP.move_to([-1.9, -2.4, 0]); orden_A.next_to(AP, RIGHT, buff=1.0).set_y(AP[0][0].get_y())
        
        with self.voiceover(text=tr("""En este vídeo aprenderemos a leer la notación de las matrices elementales. Veremos que solo hay dos tipos, y que la transpuesta de una matriz elemental es otra matriz elemental.""",
                                    """In this video we will learn to read the notation of elementary matrices. We will see that there are only two types, and that the transpose of an elementary matrix is another elementary matrix.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz elemental se obtiene al aplicar una sola transformación elemental a las columnas de una matriz identidad. En esta, la transformación suma <bookmark mark='n'/> menos siete veces <bookmark mark='i'/> la primera columna <bookmark mark='j'/> a la segunda.""",
                                    """An elementary matrix is obtained by applying a single elementary operation to the columns of an identity matrix. In this one, the operation adds <bookmark mark='n'/> minus seven times <bookmark mark='i'/> the first column <bookmark mark='j'/> to the second.""")) as tracker:
            self.play(FadeIn(S), run_time=0.8)
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"]], factor=1.3)
            self.wait_until_bookmark("i")
            suelta(self, [p["escalar"]], antes, run_time=0.2)
            antes = destaca(self, [p["i"]], factor=1.3)
            self.wait_until_bookmark("j")
            suelta(self, [p["i"]], antes, run_time=0.2)
            antes = destaca(self, [p["j"]], factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["j"]], antes)
        self.wait(0.8)
        
        # los detalles describen la matriz: el número es la componente; el primer índice, su fila; el último, su columna
        with self.voiceover(text=tr("""Los detalles de la transformación describen la matriz. <bookmark mark='m'/> Es como la identidad, salvo por una componente: <bookmark mark='n'/> el número entre paréntesis, <bookmark mark='f'/> que está en la fila del primer índice <bookmark mark='c'/> y en la columna del último.""",
                                    """The details of the operation describe the matrix. <bookmark mark='m'/> It is like the identity, except for one component: <bookmark mark='n'/> the number in parentheses, <bookmark mark='f'/> which sits in the row of the first index <bookmark mark='c'/> and in the column of the last one.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig), FadeIn(Es[0]), run_time=0.6)
            lee_componente(self, tracker, p, Es[0], ("i", i-1), ("j", j-1), comp[0], ("n", "f", "c"), factor=1.3)
        self.wait(1.0)
        
        # la notación no dice el orden
        with self.voiceover(text=tr("""La notación no dice el orden de la matriz identidad. <bookmark mark='a'/> Esta es la matriz de orden dos. <bookmark mark='b'/> Pero la misma expresión es también esta matriz de orden tres, <bookmark mark='c'/> y esta de orden cuatro.""",
                                    """The notation does not tell us the order of the identity matrix. <bookmark mark='a'/> This is the matrix of order two. <bookmark mark='b'/> But the same expression is also this matrix of order three, <bookmark mark='c'/> and this one of order four.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ords[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(Es[1]), FadeIn(ords[1]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(Es[2]), FadeIn(ords[2]), run_time=0.6)
        self.wait(1.0)
        
        # el orden lo da el contexto
        with self.voiceover(text=tr("""El orden lo da el contexto. <bookmark mark='p'/> Si la matriz elemental multiplica por la derecha a una matriz <bookmark mark='q'/> con cuatro columnas, <bookmark mark='r'/> tiene que ser la de orden cuatro.""",
                                    """The context gives the order. <bookmark mark='p'/> If the elementary matrix multiplies, on the right, a matrix <bookmark mark='q'/> with four columns, <bookmark mark='r'/> it has to be the one of order four.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(AP), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(orden_A), run_time=0.5)
            antes = destaca(self, [orden_A[0][5]], factor=1.5)
            self.wait_until_bookmark("r")
            suelta(self, [orden_A[0][5]], antes, run_time=0.2)
            self.play(Create(marco(VGroup(Es[2], ords[2]))), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V03_E02_TipoII(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices elementales de Tipo II", "Type II elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP2
        S = elem_pr(*OP2, font_size=90); p = partes_tau2(S, 1)
        ig = tx("=", font_size=56)
        Es = [matriz(multiplica_columna(identidad(n), *OP2), escala=0.62, h_buff=1.0) for n in (3, 2, 1)]
        en_fila([(S, S[0][0]), ig, *Es], 0.8, [0.4, 0.4, 0.8, 0.8])
        comp = [E.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR) for E in Es]
        ords = [rotulo(f"orden {n}", f"order {n}", 32).next_to(E, DOWN, buff=0.2).set_y(Es[0].get_bottom()[1] - 0.35)
                for n, E in zip((3, 2, 1), Es)]
        
        with self.voiceover(text=tr("""Con las matrices elementales de Tipo dos ocurre lo mismo. En esta, la transformación multiplica <bookmark mark='n'/> por tres <bookmark mark='i'/> la primera columna.""",
                                    """The same happens with elementary matrices of Type two. In this one, the operation multiplies <bookmark mark='i'/> the first column <bookmark mark='n'/> by three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            if LANG == "es":   # en inglés las dos piezas se nombran en el otro orden
                self.wait_until_bookmark("n")
                antes = destaca(self, [p["escalar"]], factor=1.3)
                self.wait_until_bookmark("i")
                suelta(self, [p["escalar"]], antes, run_time=0.2)
                ultimo = p["i"]
                antes = destaca(self, [ultimo], factor=1.3)
            else:
                self.wait_until_bookmark("i")
                antes = destaca(self, [p["i"]], factor=1.3)
                self.wait_until_bookmark("n")
                suelta(self, [p["i"]], antes, run_time=0.2)
                ultimo = p["escalar"]
                antes = destaca(self, [ultimo], factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [ultimo], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz <bookmark mark='m'/> es como la identidad, salvo por una componente de la diagonal: <bookmark mark='n'/> el número entre paréntesis, <bookmark mark='d'/> en la posición que dice el índice.""",
                                    """The matrix <bookmark mark='m'/> is like the identity, except for one component of the diagonal: <bookmark mark='n'/> the number in parentheses, <bookmark mark='d'/> in the position given by the index.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig), FadeIn(Es[0]), run_time=0.6)
            lee_componente(self, tracker, p, Es[0], ("i", i-1), ("i", i-1), comp[0], ("n", "d", None), factor=1.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Tampoco aquí conocemos el orden. <bookmark mark='a'/> Esta es la matriz de orden tres, <bookmark mark='b'/> esta la de orden dos, <bookmark mark='c'/> y esta la de orden uno, con una sola componente.""",
                                    """Here we do not know the order either. <bookmark mark='a'/> This is the matrix of order three, <bookmark mark='b'/> this is the one of order two, <bookmark mark='c'/> and this is the one of order one, with a single component.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ords[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(Es[1]), FadeIn(ords[1]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(Es[2]), FadeIn(ords[2]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V03_E03_Identidad(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La matriz identidad", "The identity matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L = elem_su(0, 1, 2, font_size=72); pL = partes_tau(L, 1)
        R = elem_pr(1, 2, font_size=72); pR = partes_tau2(R, 1)
        I2 = matriz(identidad(2))
        ig1, ig2 = tx("=", font_size=56), tx("=", font_size=56)
        en_fila([(L, L[0][0]), ig1, I2, ig2, (R, R[0][0])], 1.3, [0.4, 0.4, 0.4, 0.4])
        G = colorea(tx(t_Msu(0, "i", "j", "I") + r"=\Mat{I}=" + t_Mpr(1, "i", "I"), font_size=72),
                    {0: COLOR_TAU, **k_tau(1), 13: COLOR_TAU, **k_tau2(14)}, 21)
        G.shift([-G[0][11].get_x(), -1.7 - G[0][11].get_y(), 0])   # la I del centro, bajo la matriz
        
        with self.voiceover(text=tr("""La matriz identidad también es una matriz elemental, y de los dos tipos.""",
                                    """The identity matrix is also an elementary matrix, and of both types.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I2), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es de Tipo uno, <bookmark mark='a'/> porque sumar a una columna cero veces otra columna no la cambia.""",
                                    """It is of Type one, <bookmark mark='a'/> because adding zero times another column to a column does not change it.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(L), FadeIn(ig1), run_time=0.6)
            antes = destaca(self, [pL["escalar"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [pL["escalar"]], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y es de Tipo dos, <bookmark mark='b'/> porque multiplicar una columna por uno tampoco la cambia.""",
                                    """And it is of Type two, <bookmark mark='b'/> because multiplying a column by one does not change it either.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(ig2), FadeIn(R), run_time=0.6)
            antes = destaca(self, [pR["escalar"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [pR["escalar"]], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='g'/> una matriz elemental de Tipo uno con el número cero, <bookmark mark='h'/> o una de Tipo dos con el número uno, es una matriz identidad.""",
                                    """So <bookmark mark='g'/> an elementary matrix of Type one with the number zero, <bookmark mark='h'/> or one of Type two with the number one, is an identity matrix.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(G[0][:12]), run_time=0.6)
            self.wait_until_bookmark("h")
            self.play(FadeIn(G[0][12:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V03_E04_Ejercicio(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos matrices elementales de orden 4", "Two elementary matrices of order 4"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S1 = elem_su(*EJ1, font_size=72); p1 = partes_tau(S1, 1)
        S2 = elem_pr(*EJ2, font_size=72, nl=3); p2 = partes_tau2(S2, 1, 3)
        M1 = matriz(suma_columna(identidad(4), *EJ1), escala=0.62, h_buff=1.0)
        M2 = matriz(multiplica_columna(identidad(4), *EJ2), escala=0.62, h_buff=1.0)
        ig1, ig2 = tx("=", font_size=56), tx("=", font_size=56)
        en_fila([(S1, S1[0][0]), ig1, M1], 1.25, [0.35, 0.35], x=-3.5)
        en_fila([(S2, S2[0][0]), ig2, M2], 1.25, [0.35, 0.35], x=3.5)
        c1 = M1.get_rows()[EJ1[1]-1][EJ1[2]-1].set_color(COLOR_ESCALAR)   # fila 2, columna 1
        c2 = M2.get_rows()[EJ2[1]-1][EJ2[1]-1].set_color(COLOR_ESCALAR)   # tercera de la diagonal
        B1 = colorea(tx(r"\elemR{" + t_Msu(*EJ1, "B", "PE") + r"}{1}=3\VectC{B}{2}+\VectC{B}{1}", font_size=44),
                     {1: COLOR_MB, **k_tau(2), 15: COLOR_ESCALAR, 16: COLOR_MB, 20: COLOR_MB}, 23)
        B2 = colorea(tx(r"\elemR{" + t_Mpr(*EJ2, "B", "PE") + r"}{3}=-10\VectC{B}{3}", font_size=44),
                     {1: COLOR_MB, **k_tau2(2, 3), 15: COLOR_ESCALAR, 16: COLOR_ESCALAR, 17: COLOR_ESCALAR, 18: COLOR_MB}, 21)
        B1.move_to([-3.5, -1.9, 0]); B2.move_to([3.5, -1.9, 0])
        B2.shift([0, B1[0][14].get_y() - B2[0][14].get_y(), 0])   # los dos iguales, a la misma altura
        
        with self.voiceover(text=tr("""Aquí tiene dos matrices elementales: <bookmark mark='a'/> una de Tipo uno <bookmark mark='b'/> y otra de Tipo dos.""",
                                    """Here are two elementary matrices: <bookmark mark='a'/> one of Type one <bookmark mark='b'/> and one of Type two.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Escriba las dos matrices, de orden 4.",
                                             "Write down both matrices, of order 4."),
                               invitacion_voz=tr("Pause el vídeo y escriba las dos matrices, de orden cuatro.",
                                                 "Pause the video and write down both matrices, of order four."))
        
        with self.voiceover(text=tr("""En la primera, <bookmark mark='n'/> el tres está <bookmark mark='f'/> en la segunda fila <bookmark mark='c'/> y en la primera columna.""",
                                    """In the first one, <bookmark mark='n'/> the three sits <bookmark mark='f'/> in the second row <bookmark mark='c'/> and in the first column.""")) as tracker:
            self.play(FadeIn(ig1), FadeIn(M1), run_time=0.6)
            lee_componente(self, tracker, p1, M1, ("i", EJ1[1]-1), ("j", EJ1[2]-1), c1, ("n", "f", "c"))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda, <bookmark mark='n'/> el menos diez ocupa <bookmark mark='d'/> la tercera posición de la diagonal.""",
                                    """In the second one, <bookmark mark='n'/> the minus ten takes <bookmark mark='d'/> the third position of the diagonal.""")) as tracker:
            self.play(FadeIn(ig2), FadeIn(M2), run_time=0.6)
            lee_componente(self, tracker, p2, M2, ("i", EJ2[1]-1), ("i", EJ2[1]-1), c2, ("n", "d", None))
        self.wait(1.0)
        
        # lo que hacen al multiplicar por la derecha
        with self.voiceover(text=tr("""Multiplicar una matriz por la derecha por la primera es aplicar la transformación a sus columnas. <bookmark mark='a'/> La primera columna pasa a ser <bookmark mark='b'/> tres veces la segunda, más la primera.""",
                                    """Multiplying a matrix on the right by the first one applies the operation to its columns. <bookmark mark='a'/> The first column becomes <bookmark mark='b'/> three times the second, plus the first.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(B1[0][:14]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(B1[0][14:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y al multiplicarla por la segunda, <bookmark mark='a'/> su tercera columna <bookmark mark='b'/> queda multiplicada por menos diez.""",
                                    """And when we multiply it by the second one, <bookmark mark='a'/> its third column <bookmark mark='b'/> gets multiplied by minus ten.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(B2[0][:14]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(B2[0][14:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V03_E05_Transpuesta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La transpuesta de una matriz elemental", "The transpose of an elementary matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        l, i, j = OP1
        E_cols = suma_columna(identidad(3), *OP1)
        E, Et = matriz(E_cols, escala=0.62, h_buff=1.0), matriz(transpuesta(E_cols), escala=0.62, h_buff=1.0)
        ts1, ig1 = transpone(E, Et, -3.4, 1.55)
        e, et = E.get_rows()[i-1][j-1].set_color(COLOR_ESCALAR), Et.get_rows()[j-1][i-1].set_color(COLOR_ESCALAR)
        lE = elem_su(l, i, j, font_size=44, nl=2).next_to(E, DOWN, buff=0.2); pE = partes_tau(lE, 1, 2)
        lEt = elem_su(l, j, i, font_size=44, nl=2).next_to(Et, DOWN, buff=0.2); pEt = partes_tau(lEt, 1, 2)
        T1 = colorea(tx(r"\Transp{" + t_Msu(r"\lambda", "i", "j", "I") + "}=" + t_Msu(r"\lambda", "j", "i", "I"), font_size=60),
                     {1: COLOR_TAU, **k_tau(2), 14: COLOR_TAU, **k_tau(15)}, 24)
        T1.move_to([-3.4, -1.75, 0])
        # Tipo II
        D_cols = multiplica_columna(identidad(3), *OP2)
        D, Dt = matriz(D_cols, escala=0.62, h_buff=1.0), matriz(D_cols, escala=0.62, h_buff=1.0)
        ts2, ig2 = transpone(D, Dt, 3.5, 1.55)
        for M in (D, Dt):
            M.get_rows()[OP2[1]-1][OP2[1]-1].set_color(COLOR_ESCALAR)
        lD = elem_pr(*OP2, font_size=44).next_to(D, DOWN, buff=0.2)
        lDt = elem_pr(*OP2, font_size=44).next_to(Dt, DOWN, buff=0.2)
        T2 = colorea(tx(r"\Transp{" + t_Mpr(r"\alpha", "i", "I") + "}=" + t_Mpr(r"\alpha", "i", "I"), font_size=60),
                     {1: COLOR_TAU, **k_tau2(2), 12: COLOR_TAU, **k_tau2(13)}, 20)
        T2.move_to([3.5, -1.75, 0]); T2.shift([0, T1[0][13].get_y() - T2[0][11].get_y(), 0])
        final = rotulo2(("La transpuesta de una matriz elemental", "es otra matriz elemental del mismo tipo"),
                        ("The transpose of an elementary matrix", "is another elementary matrix of the same type"), 36, COLOR_TAU).move_to([0, -3.2, 0])
        diag = lambda M: [M.get_rows()[k][k] for k in range(3)]
        fuera = lambda M, salvo: [M.get_rows()[r][c] for r in range(3) for c in range(3) if r != c and (r, c) != salvo]
        
        with self.voiceover(text=tr("""Tomemos esta matriz elemental de Tipo uno, <bookmark mark='t'/> y transpongámosla.""",
                                    """Take this elementary matrix of Type one, <bookmark mark='t'/> and let us transpose it.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E), FadeIn(lE), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(ts1), run_time=0.4)
            self.play(FadeIn(ig1), FadeIn(Et.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Al transponer, <bookmark mark='d'/> las componentes de la diagonal no cambian de sitio. <bookmark mark='m'/> El menos siete pasa de la primera fila y la segunda columna <bookmark mark='n'/> a la segunda fila y la primera columna.""",
                                    """When we transpose, <bookmark mark='d'/> the components of the diagonal stay in place. <bookmark mark='m'/> The minus seven moves from the first row and second column <bookmark mark='n'/> to the second row and first column.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(a_, b_) for a_, b_ in zip(diag(E), diag(Et))], run_time=0.9)
            self.wait_until_bookmark("m")
            ff, fc = franja_fila(E, i-1, COLOR_TAU), franja_columna(E, j-1, COLOR_TAU)
            self.play(FadeIn(ff), FadeIn(fc), run_time=0.3)
            self.wait_until_bookmark("n")
            gf, gc = franja_fila(Et, j-1, COLOR_TAU), franja_columna(Et, i-1, COLOR_TAU)
            self.play(TransformFromCopy(e, et, path_arc=-PI/3), FadeIn(gf), FadeIn(gc), run_time=0.9)
            self.play(*[FadeIn(x) for x in fuera(Et, (j-1, i-1))], run_time=0.5)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            self.play(*[FadeOut(x) for x in (ff, fc, gf, gc)], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es otra matriz elemental de Tipo uno: <bookmark mark='x'/> la que tiene los dos índices intercambiados.""",
                                    """The result is another elementary matrix of Type one: <bookmark mark='x'/> the one with the two indices swapped.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(lEt), run_time=0.6)
            indices = [pE["i"], pE["j"], pEt["i"], pEt["j"]]
            antes = destaca(self, indices, factor=1.5)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, indices, antes)
        self.wait(1.0)
        
        # el mismo razonamiento, con letras
        with self.voiceover(text=tr("""En cualquier matriz elemental de Tipo uno, el número está en la fila del primer índice y en la columna del último. <bookmark mark='a'/> Al transponerla, la fila y la columna se intercambian. <bookmark mark='b'/> Así pues, su transpuesta es la matriz elemental con los dos índices intercambiados.""",
                                    """In any elementary matrix of Type one, the number sits in the row of the first index and in the column of the last one. <bookmark mark='a'/> When we transpose it, the row and the column are swapped. <bookmark mark='b'/> So its transpose is the elementary matrix with the two indices swapped.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(T1[0][:13]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(T1[0][13]), *[TransformFromCopy(T1[0][a_], T1[0][b_]) for a_, b_ in
                                           ((1, 14), (2, 15), (3, 16), (4, 17), (5, 18), (6, 19), (8, 21), (10, 23))],
                      TransformFromCopy(T1[0][7], T1[0][22], path_arc=PI/2), TransformFromCopy(T1[0][9], T1[0][20], path_arc=PI/2),
                      run_time=1.2)
        self.wait(1.2)
        
        # Tipo II: diagonal y cuadrada, luego simétrica
        with self.voiceover(text=tr("""Una matriz elemental de Tipo dos <bookmark mark='a'/> es diagonal y cuadrada, <bookmark mark='b'/> así que es simétrica: al transponerla no cambia. <bookmark mark='c'/> Su transpuesta es ella misma.""",
                                    """An elementary matrix of Type two <bookmark mark='a'/> is diagonal and square, <bookmark mark='b'/> so it is symmetric: transposing it changes nothing. <bookmark mark='c'/> Its transpose is the matrix itself.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(D), FadeIn(lD), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ts2), FadeIn(ig2), FadeIn(Dt.get_brackets()), run_time=0.5)
            self.play(*[TransformFromCopy(a_, b_) for a_, b_ in zip(diag(D), diag(Dt))],
                      *[FadeIn(x) for x in fuera(Dt, None)], FadeIn(lDt), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(T2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, la transpuesta de una matriz elemental <bookmark mark='r'/> es otra matriz elemental del mismo tipo.""",
                                    """Therefore, the transpose of an elementary matrix <bookmark mark='r'/> is another elementary matrix of the same type.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(final), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L04_V03_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t1, t2 = rotulo("Tipo I", "Type I", 44, WHITE), rotulo("Tipo II", "Type II", 44, WHITE)
        O1, O2 = tau_su(r"\lambda", "i", "j", font_size=72), tau_pr(r"\alpha", "i", font_size=72)
        c1, c2 = tx(r"j\ne i", font_size=44), tx(r"\alpha\ne 0", font_size=44)
        M1, M2 = elem_su(r"\lambda", "i", "j", font_size=64), elem_pr(r"\alpha", "i", font_size=64)
        for y, t, O, c, M in ((1.9, t1, O1, c1, M1), (0.25, t2, O2, c2, M2)):
            t.move_to([-5.2, y, 0]); O.move_to([-2.6, y, 0]); c.move_to([-0.1, y, 0])
            M.move_to([3.4, y, 0]); M.shift([0, y - M[0][0].get_y(), 0])
        G = regla_general(font_size=64)   # A 0, tau 1, = 2, A 3, ( 4, I 5, tau 6, ) 7
        G.move_to([0, -1.5, 0])
        final = rotulo2(("La transpuesta de una matriz elemental", "es otra matriz elemental del mismo tipo"),
                        ("The transpose of an elementary matrix", "is another elementary matrix of the same type"), 36, COLOR_TAU).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Resumamos. Solo hay dos tipos de transformaciones elementales. <bookmark mark='a'/> Las de Tipo uno suman a una columna un múltiplo de otra columna. <bookmark mark='b'/> Las de Tipo dos multiplican una columna por un número distinto de cero.""",
                                    """Let us sum up. There are only two types of elementary operations. <bookmark mark='a'/> Those of Type one add a multiple of one column to another column. <bookmark mark='b'/> Those of Type two multiply a column by a number other than zero.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(t1), FadeIn(O1), FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(t2), FadeIn(O2), FadeIn(c2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A cada una le corresponde <bookmark mark='m'/> una matriz elemental. Su notación describe la matriz, salvo el orden.""",
                                    """Each of them has <bookmark mark='m'/> its elementary matrix. The notation describes the matrix, except for its order.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(M1), FadeIn(M2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una transformación elemental a las columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation to the columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by the corresponding elementary matrix.""")) as tracker:
            self.play(FadeIn(G[0][:2]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(G[0][2:]), run_time=0.6)
            self.play(Create(marco(G)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la transpuesta de una matriz elemental <bookmark mark='t'/> es otra matriz elemental del mismo tipo.""",
                                    """And the transpose of an elementary matrix <bookmark mark='t'/> is another elementary matrix of the same type.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(final), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo aplicaremos varias transformaciones elementales, una detrás de otra.""",
                                    """In the next video we will apply several elementary operations, one after another.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
