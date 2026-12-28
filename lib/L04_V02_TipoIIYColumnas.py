from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Transformaciones elementales de Tipo II", "Elementary operations of Type II")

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

COLOR_MA = COLOR_B     # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_MB = PURPLE_A    # la matriz B, morado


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


def regla_AI(font_size=34):
    """A(I|k) = A|k: una matriz por una columna de la identidad da la columna correspondiente de la matriz (L02-V05)."""
    return colorea(tx(r"\Mat{A}\VectCpE{I}{k}=\VectC{A}{k}", font_size=font_size), {0: COLOR_MA, 7: COLOR_MA}, 10)


def rotulo(es, en, font_size=34, color=GRAY_A):
    return Tex(tr(es, en), tex_template=myTemplate, font_size=font_size).set_color(color)


def col_T2(M, k, par="PE"):
    r"""LaTeX de la columna k de la matriz M transformada con el Tipo II: \elemR{\TEPCPE{\alpha}{i}{\Mat{M}}}{k}."""
    return rf"\elemR{{{t_Mpr(chr(92) + 'alpha', 'i', M, par)}}}{{{k}}}"


A_COLS = [[1, 2], [0, 1], [1, 1]]               # la matriz del ejemplo, de orden 2 por 3 (la de L04-V01)
OP = (3, 1)                                     # la transformación: multiplica por 3 la columna 1
AT_COLS = multiplica_columna(A_COLS, *OP)       # columnas (3, 6), (0, 1) y (1, 1)
E_COLS = multiplica_columna(identidad(3), *OP)  # la matriz elemental: la identidad con un 3 en la primera componente de la diagonal

# el ejemplo de la escena 7: transformar las columnas de un producto
A2_COLS, B2_COLS = [[1, 0], [2, 1]], [[1, 1], [0, 2]]
P2_COLS = producto(A2_COLS, B2_COLS)                 # columnas (3, 1) y (4, 2)
P2T_COLS = multiplica_columna(P2_COLS, *OP)          # columnas (9, 3) y (4, 2)
B2T_COLS = multiplica_columna(B2_COLS, *OP)          # columnas (3, 3) y (0, 2)
assert producto(A2_COLS, B2T_COLS) == P2T_COLS

# colores de los glifos de las fórmulas (índices de las listas de arriba)
T_E2 = t_Mpr(r"\alpha", "i") + r"=\Mat{A}" + t_Mpr(r"\alpha", "i", "I", "PE")
K_E2 = {0: COLOR_MA, **k_tau2(1), 9: COLOR_MA, 11: COLOR_TAU, **k_tau2(12)}
T_E1 = t_Msu(r"\lambda", "i", "j") + r"=\Mat{A}" + t_Msu(r"\lambda", "i", "j", "I", "PE")
K_E1 = {0: COLOR_MA, **k_tau(1), 11: COLOR_MA, 13: COLOR_TAU, **k_tau(14)}
K_P0 = {1: COLOR_MA, **k_tau2(2)}
K_P1 = {1: COLOR_ESCALAR, 2: COLOR_MA}
K_P2 = {1: COLOR_ESCALAR, 2: COLOR_MA}
K_P3 = {1: COLOR_MA, 3: COLOR_ESCALAR}
K_P4 = {1: COLOR_MA, 3: COLOR_TAU, **k_tau2(4)}
K_G0 = {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_TAU}
K_G1 = {2: COLOR_MA, 3: COLOR_MB, 6: COLOR_TAU, 7: COLOR_TAU}
K_G2 = {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_TAU, 6: COLOR_TAU}
K_G3 = {1: COLOR_MA, 3: COLOR_MB, 4: COLOR_TAU}
K_G4 = {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_TAU}


def enunciado2(font_size=52):
    """A_tau = A (I_tau), con la transformación de Tipo II: 20 glifos; el lado izquierdo, 0-7; el igual, 8."""
    return colorea(tx(T_E2, font_size=font_size), K_E2, 20)


def regla_asociativa(font_size=34):
    """A(λb) = λ(Ab): el producto de una matriz por un vector es asociativo respecto al producto por un escalar
    (L02-V07)."""
    return colorea(tx(r"\Mat{A}(\lambda\Vect{b})=\lambda(\Mat{A}\Vect{b})", font_size=font_size),
                   {0: COLOR_MA, 8: COLOR_MA, 2: COLOR_ESCALAR, 6: COLOR_ESCALAR, 3: COLOR_A, 9: COLOR_A}, 11)


def aspa(punto, lado=0.42):
    """Un aspa roja (lo que no vale) centrada en un punto."""
    return Cross(Square(side_length=lado), stroke_color=RED, stroke_width=6).move_to(punto)

class L04_V02_TipoIIYColumnas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        a, i = OP
        A, T = matriz(A_COLS), matriz(AT_COLS)
        op = tau_pr(*OP, font_size=44); p = partes_tau2(op)
        ig, flecha = tx("="), tx(r"\longrightarrow")
        A.move_to([0, 1.5, 0]); subindice(A, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(A.get_y())
        T.next_to(ig, RIGHT, buff=0.35).set_y(A.get_y())
        VGroup(A, op, ig, T).set_x(0)
        flecha.move_to(ig)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        # la cuenta de la columna nueva: 3 (columna 1) = (columna nueva)
        k3, v1, ig2 = coef(a, color=COLOR_ESCALAR), vector_col(A_COLS[i-1]), tx("=")
        res = vector_col(AT_COLS[i-1])
        fila([k3, v1, ig2, res], pegados=(0,)).move_to([0, -1.1, 0])
        tipo = rotulo("Tipo II: multiplicar una columna por un número distinto de cero",
                      "Type II: multiply a column by a nonzero number", 38, COLOR_TAU).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos las transformaciones elementales de Tipo dos, y sus matrices elementales. Después veremos que aplicar cualquier transformación elemental a las columnas de una matriz da lo mismo que multiplicarla por una matriz elemental.""",
                                    """In this video we will see the elementary operations of Type two, and their elementary matrices. Then we will see that applying any elementary operation to the columns of a matrix gives the same as multiplying it by an elementary matrix.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz. Vamos a multiplicar <bookmark mark='p'/> su primera columna <bookmark mark='t'/> por tres.""",
                                    """Take this matrix. Let us multiply <bookmark mark='p'/> its first column <bookmark mark='t'/> by three.""")) as tracker:
            self.play(FadeIn(A), FadeIn(lA), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(A, i-1, COLOR_TAU)
            self.play(FadeIn(f1), *copia_columna(A, i-1, v1), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(FadeIn(k3), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Cada componente de la primera columna <bookmark mark='r'/> queda multiplicada por tres. <bookmark mark='n'/> Las otras dos columnas no cambian.""",
                                    """Each component of the first column <bookmark mark='r'/> is multiplied by three. <bookmark mark='n'/> The other two columns do not change.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *nace_vector([[k3, v1.get_entries()[r]] for r in range(2)], res), run_time=0.8)
            self.play(FadeIn(flecha), FadeIn(T.get_brackets()),
                      *[TransformFromCopy(e, T.get_columns()[i-1][r]) for r, e in enumerate(res.get_entries())], run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1),
                      *[TransformFromCopy(A.get_columns()[c], T.get_columns()[c]) for c in range(3) if c != i-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta operación es una transformación elemental de Tipo dos: <bookmark mark='d'/> multiplica una columna por un número distinto de cero.""",
                                    """This is an elementary operation of Type two: <bookmark mark='d'/> it multiplies a column by a nonzero number.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(tipo), run_time=0.6)
        self.wait(1.0)
        
        # la notación: tau, subíndice a la derecha de la matriz
        with self.voiceover(text=tr("""La escribimos con la letra griega tau, <bookmark mark='s'/> como subíndice a la derecha de la matriz, porque transforma sus columnas.""",
                                    """We write it with the Greek letter tau, <bookmark mark='s'/> as a subscript on the right of the matrix, because it operates on its columns.""")) as tracker:
            self.play(FadeIn(p["tau"]), run_time=0.6)
            self.wait_until_bookmark("s")
            antes = destaca(self, [p["tau"]], factor=1.6)
            self.wait(0.8)
            recorre(self, [franja_columna(A, c, COLOR_TAU) for c in range(3)])
            suelta(self, [p["tau"]], antes)
        self.wait(0.6)
        
        # los detalles, debajo de tau y entre corchetes: cada pieza, en su palabra
        with self.voiceover(text=tr("""Debajo de tau, entre corchetes, van los detalles: <bookmark mark='c'/> el número tres, entre paréntesis, <bookmark mark='u'/> y a su derecha el índice de la columna que cambia.""",
                                    """Below tau, in square brackets, go the details: <bookmark mark='c'/> the number three, in parentheses, <bookmark mark='u'/> and on its right the index of the column that changes.""")) as tracker:
            self.play(FadeIn(p["corchetes"]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(p["escalar"]), run_time=0.4)
            self.wait_until_bookmark("u")
            f1 = franja_columna(A, i-1, COLOR_TAU)
            self.play(FadeIn(p["i"]), FadeIn(f1), run_time=0.4)
        self.play(FadeOut(f1), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con esta notación, la matriz con su subíndice <bookmark mark='e'/> es igual a la matriz transformada.""",
                                    """With this notation, the matrix with its subscript <bookmark mark='e'/> is equal to the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeOut(flecha), FadeIn(ig), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Transformaciones elementales de Tipo II", "Type II elementary operations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_pr(r"\alpha", "i", font_size=110).move_to([-0.9, 1.7, 0]); p = partes_tau2(OPG)
        cond = colorea(tx(r"\alpha\ne 0", font_size=56), {0: COLOR_ESCALAR}, 4).next_to(OPG, RIGHT, buff=1.1)
        J = colorea(tx(col_T2("A", "i") + r"=\alpha\VectC{A}{i}", font_size=50), {**K_P0, 13: COLOR_ESCALAR, 14: COLOR_MA}, 17)
        K = colorea(tx(col_T2("A", "k") + r"=\VectC{A}{k}\quad (k\ne i)", font_size=50), {**K_P0, 13: COLOR_MA}, 22)
        for m, y in ((J, -0.75), (K, -2.4)):   # los dos iguales (glifo 12), en columna
            m.shift([-0.6 - m[0][12].get_x(), y - m[0][12].get_y(), 0])
        
        with self.voiceover(text=tr("""En una transformación elemental de Tipo dos, <bookmark mark='n'/> el número entre paréntesis multiplica <bookmark mark='i'/> a la columna del índice.""",
                                    """In an elementary operation of Type two, <bookmark mark='n'/> the number in parentheses multiplies <bookmark mark='i'/> the column of the index.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"]], factor=1.25)
            self.wait_until_bookmark("i")
            suelta(self, [p["escalar"]], antes, run_time=0.2)
            antes = destaca(self, [p["i"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["i"]], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El número <bookmark mark='d'/> debe ser distinto de cero.""",
                                    """The number <bookmark mark='d'/> must be different from zero.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(cond), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz, <bookmark mark='a'/> solo cambia esa columna: <bookmark mark='c'/> queda multiplicada por el número.""",
                                    """When we apply it to a matrix, <bookmark mark='a'/> only that column changes: <bookmark mark='c'/> it is multiplied by the number.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(J[0][:12]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(J[0][12:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='k'/> no cambian.""",
                                    """The other columns <bookmark mark='k'/> do not change.""")) as tracker:
            self.play(FadeIn(K[0][:12]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K[0][12:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices elementales de Tipo II", "Type II elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP
        I3, E = matriz(identidad(3)), matriz(E_COLS)
        op = tau_pr(*OP, font_size=44); p = partes_tau2(op)
        ig = tx("=")
        I3.move_to([0, 1.35, 0]); subindice(I3, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(I3.get_y())
        E.next_to(ig, RIGHT, buff=0.35).set_y(I3.get_y())
        VGroup(I3, op, ig, E).set_x(0)
        lI = tx(r"\Mat{I}", WHITE, 40).next_to(I3, DOWN, buff=0.22)
        lE = colorea(tx(t_Mpr(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau2(1)}, 8).next_to(E, DOWN, buff=0.2)
        e_ii = E.get_rows()[i-1][i-1]   # la componente que cambia
        defi = rotulo("Matriz elemental de Tipo II:", "Type II elementary matrix:", 40, COLOR_TAU)
        sim = colorea(tx(t_Mpr(r"\alpha", "i", "I"), font_size=56), {0: COLOR_TAU, **k_tau2(1)}, 8)
        fila([defi, sim], buff=0.5).move_to([0, -1.75, 0])
        defi2 = rotulo("una sola transformación elemental de Tipo II de las columnas de una matriz identidad",
                       "a single Type II elementary operation on the columns of an identity matrix", 34).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Apliquemos ahora la misma transformación <bookmark mark='t'/> a las columnas de la matriz identidad de orden tres.""",
                                    """Now let us apply the same operation <bookmark mark='t'/> to the columns of the identity matrix of order three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I3), FadeIn(lI), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(op), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(E.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Su primera columna <bookmark mark='c'/> queda multiplicada por tres, <bookmark mark='n'/> y las otras dos no cambian.""",
                                    """Its first column <bookmark mark='c'/> is multiplied by three, <bookmark mark='n'/> and the other two do not change.""")) as tracker:
            f1 = franja_columna(I3, i-1, COLOR_TAU)
            self.play(FadeIn(f1), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(I3.get_columns()[i-1][r], E.get_columns()[i-1][r]) for r in range(3)], run_time=0.9)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1),
                      *[TransformFromCopy(I3.get_columns()[c], E.get_columns()[c]) for c in range(3) if c != i-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es como la matriz identidad, salvo por una componente de la diagonal: <bookmark mark='d'/> la primera, que ahora es un tres.""",
                                    """The result is like the identity matrix, except for one component of the diagonal: <bookmark mark='d'/> the first one, which is now a three.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(e_ii.animate.set_color(COLOR_ESCALAR).scale(1.4), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            self.play(e_ii.animate.scale(1/1.4), run_time=0.3)
        self.wait(0.8)
        
        # los detalles de la transformación describen la matriz elemental
        with self.voiceover(text=tr("""Los detalles de la transformación describen también esta matriz: <bookmark mark='n'/> el número entre paréntesis es esa componente, <bookmark mark='f'/> y el índice dice su posición en la diagonal.""",
                                    """The details of the operation also describe this matrix: <bookmark mark='n'/> the number in parentheses is that component, <bookmark mark='f'/> and the index tells its position on the diagonal.""")) as tracker:
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"], e_ii], factor=1.5)
            self.wait_until_bookmark("f")
            suelta(self, [p["escalar"], e_ii], antes, run_time=0.2)
            ff, fc = franja_fila(E, i-1, COLOR_TAU), franja_columna(E, i-1, COLOR_TAU)
            antes = destaca(self, [p["i"]], factor=1.6)
            self.play(FadeIn(ff), FadeIn(fc), run_time=0.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["i"]], antes)
            self.play(FadeOut(ff), FadeOut(fc), run_time=0.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esta es una matriz elemental de Tipo dos: <bookmark mark='u'/> se obtiene al aplicar una sola transformación elemental de Tipo dos a las columnas de una matriz identidad.""",
                                    """This is an elementary matrix of Type two: <bookmark mark='u'/> it is obtained by applying a single elementary operation of Type two to the columns of an identity matrix.""")) as tracker:
            self.play(FadeIn(defi), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(defi2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La escribimos <bookmark mark='g'/> con la letra de la identidad y la transformación como subíndice.""",
                                    """We write it <bookmark mark='g'/> with the letter of the identity and the operation as a subscript.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(lE), run_time=0.5)
            self.play(FadeIn(sim), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Multiplicar por una matriz elemental", "Multiplying by an elementary matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP
        A, E, P = matriz(A_COLS), matriz(E_COLS), matriz(producto(A_COLS, E_COLS))
        E.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR)
        ig = tx("=")
        fila([A, E, ig, P], pegados=(0,)).move_to([0, 1.35, 0])
        lE = colorea(tx(t_Mpr(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau2(1)}, 8).next_to(E, DOWN, buff=0.2)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).move_to([A.get_x(), lE[0][0].get_y(), 0])
        regla = regla_AI(44).move_to([0, -1.6, 0])
        C = CuentaCol(A_COLS, E_COLS[i-1], colores={i-1: COLOR_ESCALAR}); C.g.move_to([0, -1.6, 0])
        EN = colorea(tx(t_Mpr(*OP) + r"=\Mat{A}" + t_Mpr(*OP, "I", "PE"), font_size=50), K_E2, 20).move_to([0, -3.0, 0])
        otras = [c for c in range(3) if c != i-1]
        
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
        
        with self.voiceover(text=tr("""La primera columna de la matriz elemental <bookmark mark='t'/> tiene un tres y dos ceros. <bookmark mark='r'/> Así que la primera columna del producto es tres veces la primera columna de la matriz.""",
                                    """The first column of the elementary matrix <bookmark mark='t'/> has a three and two zeros. <bookmark mark='r'/> So the first column of the product is three times the first column of the matrix.""")) as tracker:
            fE1 = franja_columna(E, i-1)
            self.play(FadeIn(fE1), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(*C.columnas(A), run_time=0.7)
            self.play(*C.coeficientes(E, i-1), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(*C.resultado(), run_time=0.8)
            self.play(*C.a_columna(P, i-1), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(C.g), FadeOut(fE1), run_time=0.4)
        
        with self.voiceover(text=tr("""Las otras dos columnas de la matriz elemental son columnas de la identidad, <bookmark mark='c'/> y dan las columnas correspondientes de la matriz.""",
                                    """The other two columns of the elementary matrix are columns of the identity, <bookmark mark='c'/> and they give the corresponding columns of the matrix.""")) as tracker:
            fE = VGroup(*[franja_columna(E, c) for c in otras])
            self.play(FadeIn(fE), run_time=0.4)
            self.wait_until_bookmark("c")
            fA = VGroup(*[franja_columna(A, c) for c in otras])
            self.play(FadeIn(regla), FadeIn(fA), run_time=0.5)
            self.play(*[TransformFromCopy(A.get_columns()[c], P.get_columns()[c]) for c in otras], run_time=0.9)
        self.wait(0.6)
        self.play(FadeOut(fE), FadeOut(fA), FadeOut(regla), run_time=0.4)
        
        with self.voiceover(text=tr("""Hemos obtenido la misma matriz que al transformar las columnas. <bookmark mark='m'/> Aplicar la transformación a la matriz <bookmark mark='e'/> ha dado lo mismo que multiplicarla por la matriz elemental.""",
                                    """We got the same matrix as when we transformed the columns. <bookmark mark='m'/> Applying the operation to the matrix <bookmark mark='e'/> has given the same as multiplying it by the elementary matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(EN[0][:8]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EN[0][8:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Transformar las columnas es multiplicar", "Transforming the columns is multiplying"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EE = enunciado2(52).move_to([-0.6, 2.25, 0])
        cond = colorea(tx(r"\Mat{A}\in\R[m\times n],\quad \Mat{I}\in\R[n\times n]", GRAY_A, 32), {0: COLOR_MA}, 13)
        cond.next_to(EE, RIGHT, buff=0.7)
        fs = 50
        P0 = colorea(tx(col_T2("A", "i"), font_size=fs), K_P0, 12)
        P1 = colorea(tx(r"=\alpha\VectC{A}{i}", font_size=fs), K_P1, 5)
        P2 = colorea(tx(r"=\alpha\Mat{A}\VectCpE{I}{i}", font_size=fs), K_P2, 8)
        P3 = colorea(tx(r"=\Mat{A}\big(\alpha\VectC{I}{i}\big)", font_size=fs), K_P3, 8)
        P4 = colorea(tx(r"=\Mat{A}" + col_T2("I", "i"), font_size=fs), K_P4, 14)
        ys = [0.7, -0.35, -1.3, -2.45]
        apila_y([P0, P1, P2, P3, P4], x_ig=-2.6, ys=ys)
        x_rot = 1.3
        R1 = rotulo("transformación de Tipo II", "Type II operation")
        R2 = regla_AI(34)
        R3 = regla_asociativa(34)
        R4 = colorea(tx(col_T2("I", "i") + r"=\alpha\VectC{I}{i}", font_size=30), {1: COLOR_TAU, **k_tau2(2), 13: COLOR_ESCALAR}, 17)
        for R, y in zip((R1, R2, R3, R4), ys):
            R.move_to([x_rot, y, 0], aligned_edge=LEFT)
        R5 = rotulo("definición del producto de matrices", "definition of the product of matrices")
        R5.move_to([P4[0][1].get_left()[0], -3.6, 0], aligned_edge=LEFT)
        # las demás columnas, en una línea
        D0 = colorea(tx(col_T2("A", "k"), font_size=fs), K_P0, 12)
        D1 = colorea(tx(r"=\VectC{A}{k}", font_size=fs), {1: COLOR_MA}, 4)
        D2 = colorea(tx(r"=\Mat{A}\VectCpE{I}{k}", font_size=fs), {1: COLOR_MA}, 7)
        D3 = colorea(tx(r"=\Mat{A}" + col_T2("I", "k"), font_size=fs), K_P4, 14)
        en_linea([D0, D1, D2, D3], y=0.1)
        S1 = rotulo("no cambia", "unchanged", 30).move_to([D1.get_x() + 0.2, -1.2, 0])
        S2 = regla_AI(30).move_to([D2.get_x() + 0.2, -1.2, 0])
        S3 = rotulo("no cambia", "unchanged", 30).move_to([D3.get_x() + 0.2, -1.2, 0])
        
        with self.voiceover(text=tr("""Aplicar una transformación elemental de Tipo dos a las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='e'/> por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation of Type two to the columns of a matrix <bookmark mark='i'/> gives the same as multiplying the matrix, on the right, <bookmark mark='e'/> by the corresponding elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EE[0][:8]), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EE[0][8:10]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][10:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        # la demostración, como ejercicio: los pasos son parecidos a los del Tipo I (L04-V01)
        self.pausa_para_pensar(invitacion=tr("Demuéstrelo, columna a columna.", "Prove it, column by column."),
                               invitacion_voz=tr("Los pasos de la demostración son parecidos a los de las transformaciones de Tipo uno. Pause el vídeo e intente demostrarlo, columna a columna.",
                                                 "The steps of the proof are similar to those for the operations of Type one. Pause the video and try to prove it, column by column."))
        
        # primer paso: el número sale de los detalles de la transformación y baja delante de la columna
        with self.voiceover(text=tr("""Empezamos por <bookmark mark='a'/> la columna que cambia. La transformación <bookmark mark='b'/> la multiplica por el número entre paréntesis.""",
                                    """We start with <bookmark mark='a'/> the column that changes. The operation <bookmark mark='b'/> multiplies it by the number in parentheses.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(R1), run_time=0.4)
            self.play(*baja(P0, P1, viajan=((5, 1), (1, 2), (10, 3), (11, 4))), run_time=1.2)
        self.wait(0.6)
        
        # segundo paso: la columna de A es A por una columna de la identidad
        with self.voiceover(text=tr("""Una matriz por una columna de la identidad da la columna correspondiente de la matriz. <bookmark mark='c'/> Así que podemos escribir la columna como uno de esos productos.""",
                                    """A matrix times a column of the identity gives the corresponding column of the matrix. <bookmark mark='c'/> So we can write the column as one of those products.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(P1, P2, copias=((1, 1), (2, 2), (3, 5), (4, 6)), aparecen=(3, 4, 7)), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: el número y los paréntesis se desplazan
        with self.voiceover(text=tr("""El producto de una matriz por un vector es asociativo respecto al producto por un escalar, <bookmark mark='d'/> así que el número puede multiplicar primero a la columna de la identidad.""",
                                    """The product of a matrix by a vector is associative with respect to the product by a scalar, <bookmark mark='d'/> so the number can multiply the column of the identity first.""")) as tracker:
            self.play(FadeIn(R3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(P2, P3, copias=((4, 4), (5, 5), (6, 6), (7, 7)), viajan=((2, 1), (1, 3), (3, 2)), arco=-PI/3), run_time=1.2)
        self.wait(0.6)
        
        # cuarto paso: el múltiplo de la columna de la identidad es la columna i de la matriz elemental
        with self.voiceover(text=tr("""Y ese múltiplo de una columna de la identidad <bookmark mark='f'/> es la columna i-ésima de la matriz elemental.""",
                                    """And that multiple of a column of the identity <bookmark mark='f'/> is the i-th column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(R4), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(*baja(P3, P4, copias=((1, 1), (2, 2), (7, 11)),
                            viajan=((4, 3), (3, 7), (6, 9), (5, 12), (6, 13)), aparecen=(4, 5, 6, 8, 10)), run_time=1.3)
        self.wait(0.6)
        
        # quinto paso, sin línea nueva: A por una columna de la matriz elemental es una columna del producto
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='g'/> una matriz por una columna de otra matriz es la columna correspondiente de su producto.""",
                                    """By the definition of the product of matrices, <bookmark mark='g'/> a matrix times a column of another matrix is the corresponding column of their product.""")) as tracker:
            self.play(FadeIn(R5), run_time=0.5)
            self.wait_until_bookmark("g")
            prod, sel = VGroup(*P4[0][1:12]), VGroup(*P4[0][12:])
            antes = destaca(self, [prod], atenua=[sel], factor=1.12)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [prod, sel], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> la columna que cambia es la misma en las dos matrices.""",
                                    """So <bookmark mark='x'/> the column that changes is the same in both matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [P0, VGroup(*P4[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        # la cadena se va; las demás columnas, en una línea
        self.play(*[FadeOut(x) for x in (P0, P1, P2, P3, P4, R1, R2, R3, R4, R5)], run_time=0.6)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='a'/> no cambian. <bookmark mark='b'/> Cada una es la matriz por una columna de la identidad, <bookmark mark='c'/> que es también una columna de la matriz elemental.""",
                                    """The other columns <bookmark mark='a'/> do not change. <bookmark mark='b'/> Each one is the matrix times a column of the identity, <bookmark mark='c'/> which is also a column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(D0), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(*baja(D0, D1, copias=((1, 1), (10, 2), (11, 3))), FadeIn(S1), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(*baja(D1, D2, copias=((1, 1), (2, 4), (3, 5)), aparecen=(2, 3, 6)), FadeIn(S2), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(*baja(D2, D3, copias=((1, 1), (2, 2), (3, 3), (6, 11), (4, 12), (5, 13)), aparecen=(4, 5, 6, 7, 8, 9, 10)),
                      FadeIn(S3), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(Create(marco(EE)), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cualquier transformación elemental", "Any elementary operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t2 = rotulo("Tipo II", "Type II", 40, COLOR_TAU).move_to([-3.5, 2.4, 0])
        E2 = enunciado2(46).move_to([-3.5, 1.35, 0])
        t1 = rotulo("Tipo I", "Type I", 40, COLOR_TAU).move_to([3.5, 2.4, 0])
        E1 = colorea(tx(T_E1, font_size=46), K_E1, 24).move_to([3.5, 1.35, 0])
        EG = regla_general(84).move_to([0, -1.2, 0])
        pie = rotulo("transformar las columnas es multiplicar, por la derecha, por la matriz elemental",
                     "transforming the columns is multiplying, on the right, by the elementary matrix", 34).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Con las transformaciones elementales de Tipo dos, <bookmark mark='d'/> transformar las columnas es multiplicar por una matriz elemental.""",
                                    """With the elementary operations of Type two, <bookmark mark='d'/> transforming the columns is multiplying by an elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(t2), run_time=1.0)
            self.wait_until_bookmark("d")
            self.play(FadeIn(E2), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las de Tipo uno <bookmark mark='u'/> suman a una columna un múltiplo de otra columna, <bookmark mark='e'/> y con ellas ocurre lo mismo.""",
                                    """The operations of Type one <bookmark mark='u'/> add a multiple of one column to another column, <bookmark mark='e'/> and with them the same thing happens.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(t1), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""No hay más tipos de transformaciones elementales. Así que podemos escribir una sola regla, <bookmark mark='t'/> con la letra tau sin detalles.""",
                                    """There are no other types of elementary operations. So we can write a single rule, <bookmark mark='t'/> with the letter tau without details.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(EG), run_time=0.7)
            taus = [EG[0][1], EG[0][6]]; antes = destaca(self, taus, factor=1.5)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, taus, antes)
        self.wait(0.8)
        
        # la regla, releída pieza a pieza
        with self.voiceover(text=tr("""Aplicar una transformación elemental <bookmark mark='a'/> a las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='e'/> por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation <bookmark mark='a'/> to the columns of a matrix <bookmark mark='i'/> gives the same as multiplying the matrix, on the right, <bookmark mark='e'/> by the corresponding elementary matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            izq = VGroup(*EG[0][:2]); antes = destaca(self, [izq], factor=1.15)
            self.wait_until_bookmark("i")
            suelta(self, [izq], antes, run_time=0.2)
            mA = EG[0][3]; antes = destaca(self, [mA], factor=1.25)
            self.wait_until_bookmark("e")
            suelta(self, [mA], antes, run_time=0.2)
            el = VGroup(*EG[0][4:]); antes = destaca(self, [el], factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [el], antes)
        self.play(Create(marco(EG, buff=0.2)), FadeIn(pie), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Las columnas de un producto", "The columns of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP
        # fila de arriba: A B = AB  ->  (AB) transformada
        A, B, P, PT = matriz(A2_COLS), matriz(B2_COLS), matriz(P2_COLS), matriz(P2T_COLS)
        ig1, flecha = tx("="), tx(r"\longrightarrow")
        fila([A, B, ig1, P, flecha, PT], pegados=(0,), buff=0.3).move_to([0, 1.55, 0])
        lA = tx(r"\Mat{A}", COLOR_MA, 36).next_to(A, DOWN, buff=0.2)
        lB = tx(r"\Mat{B}", COLOR_MB, 36).next_to(B, DOWN, buff=0.2)
        lP = colorea(tx(r"\Mat{A}\Mat{B}", font_size=36), {0: COLOR_MA, 1: COLOR_MB}, 2).next_to(P, DOWN, buff=0.2)
        lPT = colorea(tx(rf"\TEPCp{{{a}}}{{{i}}}{{\Mat{{A}}\Mat{{B}}}}", font_size=36), {1: COLOR_MA, 2: COLOR_MB, **k_tau2(4)}, 11)
        lPT.next_to(PT, DOWN, buff=0.12)
        # fila de abajo: A (B transformada) = lo mismo
        A_, BT, ig2, Q = matriz(A2_COLS), matriz(B2T_COLS), tx("="), matriz(P2T_COLS)
        for m, ref in ((A_, A), (BT, B), (ig2, ig1), (Q, PT)):
            m.move_to([ref.get_x(), -1.45, 0])
        lA_ = tx(r"\Mat{A}", COLOR_MA, 36).next_to(A_, DOWN, buff=0.2)
        lBT = colorea(tx(t_Mpr(a, i, "B"), font_size=36), {0: COLOR_MB, **k_tau2(1)}, 8).next_to(BT, DOWN, buff=0.12)
        # la cadena, en una línea
        fs = 56
        G0 = colorea(tx(r"\TECp{\Mat{A}\Mat{B}}", font_size=fs), K_G0, 5)
        G1 = colorea(tx(r"=\big(\Mat{A}\Mat{B}\big)\TECpE{\Mat{I}}", font_size=fs), K_G1, 9)
        G2 = colorea(tx(r"=\Mat{A}\big(\Mat{B}\TECpE{\Mat{I}}\big)", font_size=fs), K_G2, 9)
        G3 = colorea(tx(r"=\Mat{A}\big(\TrC[\OEg]{\Mat{B}}\big)", font_size=fs), K_G3, 6)
        en_linea([G0, G1, G2, G3], y=1.2, buff=0.3)
        S1 = regla_general(30).move_to([G1.get_x() + 0.2, 0.2, 0])
        S2 = rotulo("producto asociativo", "associative product", 30).move_to([G2.get_x() + 0.2, 0.2, 0])
        S3 = regla_general(30).move_to([G3.get_x() + 0.2, 0.2, 0])
        G4 = colorea(tx(r"\TrC[\OEg]{\Mat{A}\Mat{B}}", font_size=96), K_G4, 3)
        sinp = rotulo("sin paréntesis", "without parentheses", 38)
        fila([G4, sinp], buff=0.6).move_to([0, -1.9, 0])
        
        with self.voiceover(text=tr("""Tomemos este producto de dos matrices.""",
                                    """Take this product of two matrices.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, B, ig1, P, lA, lB, lP)], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si multiplicamos por tres <bookmark mark='p'/> la primera columna del producto, <bookmark mark='r'/> obtenemos esta matriz.""",
                                    """If we multiply by three <bookmark mark='p'/> the first column of the product, <bookmark mark='r'/> we get this matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            fP = franja_columna(P, i-1, COLOR_TAU)
            self.play(FadeIn(fP), run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(flecha), FadeIn(PT.get_brackets()), FadeIn(lPT),
                      *[TransformFromCopy(P.get_columns()[c], PT.get_columns()[c]) for c in range(2)], run_time=0.9)
        self.play(FadeOut(fP), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ahora transformemos <bookmark mark='b'/> la segunda matriz, antes de multiplicar: <bookmark mark='c'/> su primera columna queda multiplicada por tres.""",
                                    """Now let us transform <bookmark mark='b'/> the second matrix, before multiplying: <bookmark mark='c'/> its first column is multiplied by three.""")) as tracker:
            self.wait_until_bookmark("b")
            fB = franja_columna(B, i-1, COLOR_TAU)
            self.play(FadeIn(fB), TransformFromCopy(A, A_), FadeIn(lA_), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(BT.get_brackets()), FadeIn(lBT),
                      *[TransformFromCopy(B.get_columns()[c], BT.get_columns()[c]) for c in range(2)], run_time=0.9)
        self.play(FadeOut(fB), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Al multiplicar, <bookmark mark='m'/> obtenemos la misma matriz.""",
                                    """When we multiply, <bookmark mark='m'/> we get the same matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig2), FadeIn(Q), run_time=0.7)
            self.play(Create(marco(PT)), Create(marco(Q)), run_time=0.7)
        self.wait(1.5)
        
        # el ejemplo se va; la cadena con letras
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not cabecera], run_time=0.6)
        
        with self.voiceover(text=tr("""Veámoslo con letras. Partimos de <bookmark mark='g'/> un producto de dos matrices con sus columnas transformadas.""",
                                    """Let us see it with letters. We start from <bookmark mark='g'/> a product of two matrices with its columns transformed.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(G0), run_time=0.6)
        self.wait(0.6)
        
        # primer paso: la regla, aplicada al producto (tau viaja junto a la identidad)
        with self.voiceover(text=tr("""Transformar las columnas es multiplicar por la matriz elemental, <bookmark mark='h'/> así que podemos escribir este producto.""",
                                    """Transforming the columns is multiplying by the elementary matrix, <bookmark mark='h'/> so we can write this product.""")) as tracker:
            self.play(FadeIn(S1), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(*baja(G0, G1, copias=((0, 1), (1, 2), (2, 3), (3, 4)), viajan=((4, 7),), aparecen=(5, 6, 8)), run_time=1.1)
        self.wait(0.6)
        
        # segundo paso: los paréntesis se desplazan
        with self.voiceover(text=tr("""El producto de matrices es asociativo, <bookmark mark='k'/> así que podemos desplazar los paréntesis.""",
                                    """The product of matrices is associative, <bookmark mark='k'/> so we can move the parentheses.""")) as tracker:
            self.play(FadeIn(S2), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*baja(G1, G2, copias=((2, 1), (3, 3), (5, 4), (6, 5), (7, 6), (8, 7)), viajan=((1, 2), (4, 8)), arco=-PI/3), run_time=1.2)
        self.wait(0.6)
        
        # tercer paso: la regla, leída de derecha a izquierda, aplicada a B (tau vuelve junto a B)
        with self.voiceover(text=tr("""Y multiplicar la segunda matriz por la matriz elemental <bookmark mark='q'/> es transformar sus columnas.""",
                                    """And multiplying the second matrix by the elementary matrix <bookmark mark='q'/> is transforming its columns.""")) as tracker:
            self.play(FadeIn(S3), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(*baja(G2, G3, copias=((1, 1), (2, 2), (3, 3), (8, 5)), viajan=((6, 4),)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> transformar las columnas de un producto da lo mismo que transformar las columnas de la segunda matriz.""",
                                    """So <bookmark mark='x'/> transforming the columns of a product gives the same as transforming the columns of the second matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [G0, VGroup(*G3[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por eso desde ahora <bookmark mark='s'/> escribimos esta expresión sin paréntesis.""",
                                    """That is why from now on <bookmark mark='s'/> we write this expression without parentheses.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[TransformFromCopy(G3[0][o], G4[0][d]) for o, d in ((1, 0), (3, 1), (4, 2))], run_time=1.0)
            self.play(FadeIn(sinp), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Lo que no es una transformación elemental", "What is not an elementary operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS).move_to([-5.2, 0.35, 0])
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        Z1 = matriz([[0, 0], A_COLS[1], A_COLS[2]]).move_to([-0.9, 1.7, 0])
        Z2 = matriz([A_COLS[0], A_COLS[1], [0, 0]]).move_to([-0.9, -1.0, 0])
        fl1 = Arrow(A.get_right() + 0.25*UP, Z1.get_left(), buff=0.2, stroke_width=4, color=GRAY_B)
        fl2 = Arrow(A.get_right() + 0.25*DOWN, Z2.get_left(), buff=0.2, stroke_width=4, color=GRAY_B)
        x1, x2 = aspa(fl1.get_center()), aspa(fl2.get_center())
        n1 = rotulo("multiplicar una columna por cero", "multiplying a column by zero", 34, WHITE)
        n2 = rotulo("restar una columna a sí misma", "subtracting a column from itself", 34, WHITE)
        n1.move_to([0.9, 2.1, 0], aligned_edge=LEFT); n2.move_to([0.9, -0.6, 0], aligned_edge=LEFT)
        c1 = fila([tau_pr(r"\alpha", "i", font_size=56), colorea(tx(r"\alpha\ne 0", font_size=44), {0: COLOR_ESCALAR}, 4)], buff=0.5)
        c2 = fila([tau_su(r"\lambda", "i", "j", font_size=56), tx(r"j\ne i", font_size=44)], buff=0.5)
        c1.move_to([0.9, 1.25, 0], aligned_edge=LEFT); c2.move_to([0.9, -1.45, 0], aligned_edge=LEFT)
        fin = rotulo("Con estas dos condiciones, toda transformación elemental se puede deshacer",
                     "With these two conditions, every elementary operation can be undone", 36, COLOR_TAU).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""Hay dos operaciones parecidas que no son transformaciones elementales.""",
                                    """There are two similar operations that are not elementary operations.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Multiplicar una columna por cero <bookmark mark='z'/> no lo es: la columna se pierde, <bookmark mark='p'/> y no hay manera de recuperarla.""",
                                    """Multiplying a column by zero <bookmark mark='z'/> is not one: the column is lost, <bookmark mark='p'/> and there is no way to get it back.""")) as tracker:
            fA = franja_columna(A, 0, COLOR_TAU)
            self.play(FadeIn(fA), FadeIn(n1), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(GrowArrow(fl1), FadeIn(Z1), run_time=0.7)
            self.play(Create(x1), run_time=0.4)
            self.wait_until_bookmark("p")
            fZ = franja_columna(Z1, 0, COLOR_TAU)
            self.play(FadeIn(fZ), run_time=0.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            self.play(FadeOut(fA), FadeOut(fZ), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Restar una columna a sí misma <bookmark mark='z'/> tampoco lo es, por la misma razón.""",
                                    """Subtracting a column from itself <bookmark mark='z'/> is not one either, for the same reason.""")) as tracker:
            fA = franja_columna(A, 2, COLOR_TAU)
            self.play(FadeIn(fA), FadeIn(n2), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(GrowArrow(fl2), FadeIn(Z2), run_time=0.7)
            self.play(Create(x2), run_time=0.4)
            fZ = franja_columna(Z2, 2, COLOR_TAU)
            self.play(FadeIn(fZ), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            self.play(FadeOut(fA), FadeOut(fZ), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, en las transformaciones de Tipo dos <bookmark mark='a'/> el número debe ser distinto de cero, <bookmark mark='b'/> y en las de Tipo uno los dos índices deben ser distintos.""",
                                    """That is why, in the operations of Type two, <bookmark mark='a'/> the number must be different from zero, <bookmark mark='b'/> and in those of Type one the two indices must be different.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(c2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con estas dos condiciones, <bookmark mark='d'/> toda transformación elemental se puede deshacer.""",
                                    """With these two conditions, <bookmark mark='d'/> every elementary operation can be undone.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_pr(r"\alpha", "i", font_size=72)
        t1 = rotulo("Tipo II: multiplica una columna por un número distinto de cero", "Type II: multiplies a column by a nonzero number", 34)
        fila([OPG, t1], buff=0.6).move_to([0, 2.25, 0])
        SIM = colorea(tx(t_Mpr(r"\alpha", "i", "I"), font_size=60), {0: COLOR_TAU, **k_tau2(1)}, 8)
        t2 = rotulo("matriz elemental de Tipo II", "Type II elementary matrix", 34)
        fila([SIM, t2], buff=0.6).move_to([0, 0.85, 0])
        EG = regla_general(64)
        t3 = rotulo("cualquier transformación elemental", "any elementary operation", 34)
        fila([EG, t3], buff=0.8).move_to([0, -0.75, 0])
        RR = colorea(tx(r"\TECp{\Mat{A}\Mat{B}}=\Mat{A}\big(\TrC[\OEg]{\Mat{B}}\big)", font_size=56),
                     {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_TAU, 6: COLOR_MA, 8: COLOR_MB, 9: COLOR_TAU}, 11)
        G4 = colorea(tx(r"\TrC[\OEg]{\Mat{A}\Mat{B}}", font_size=64), K_G4, 3)
        sinp = rotulo("sin paréntesis:", "without parentheses:", 34)
        fila([RR, sinp, G4], buff=0.7).move_to([0, -2.55, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una transformación elemental de Tipo dos <bookmark mark='t'/> multiplica una columna por un número distinto de cero.""",
                                    """Let us sum up. An elementary operation of Type two <bookmark mark='t'/> multiplies a column by a nonzero number.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz identidad <bookmark mark='m'/> obtenemos una matriz elemental de Tipo dos.""",
                                    """When we apply it to an identity matrix <bookmark mark='m'/> we get an elementary matrix of Type two.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(SIM), FadeIn(t2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar cualquier transformación elemental a las columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por la matriz elemental correspondiente.""",
                                    """Applying any elementary operation to the columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by the corresponding elementary matrix.""")) as tracker:
            self.play(FadeIn(EG[0][:2]), FadeIn(t3), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EG[0][2:]), run_time=0.6)
            self.play(Create(marco(EG, buff=0.15)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y transformar las columnas de un producto <bookmark mark='r'/> es transformar las columnas de la segunda matriz. <bookmark mark='s'/> Lo escribimos sin paréntesis.""",
                                    """And transforming the columns of a product <bookmark mark='r'/> is transforming the columns of the second matrix. <bookmark mark='s'/> We write it without parentheses.""")) as tracker:
            self.play(FadeIn(RR[0][:5]), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(RR[0][5:]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sinp), FadeIn(G4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos con más detalle las matrices elementales y su notación.""",
                                    """In the next video we will look more closely at the elementary matrices and their notation.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V02_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V02_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        a, i = OP
        A, T = matriz(A_COLS), matriz(AT_COLS)
        op = tau_pr(*OP, font_size=44); p = partes_tau2(op)
        ig, flecha = tx("="), tx(r"\longrightarrow")
        A.move_to([0, 1.5, 0]); subindice(A, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(A.get_y())
        T.next_to(ig, RIGHT, buff=0.35).set_y(A.get_y())
        VGroup(A, op, ig, T).set_x(0)
        flecha.move_to(ig)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        # la cuenta de la columna nueva: 3 (columna 1) = (columna nueva)
        k3, v1, ig2 = coef(a, color=COLOR_ESCALAR), vector_col(A_COLS[i-1]), tx("=")
        res = vector_col(AT_COLS[i-1])
        fila([k3, v1, ig2, res], pegados=(0,)).move_to([0, -1.1, 0])
        tipo = rotulo("Tipo II: multiplicar una columna por un número distinto de cero",
                      "Type II: multiply a column by a nonzero number", 38, COLOR_TAU).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos las transformaciones elementales de Tipo dos, y sus matrices elementales. Después veremos que aplicar cualquier transformación elemental a las columnas de una matriz da lo mismo que multiplicarla por una matriz elemental.""",
                                    """In this video we will see the elementary operations of Type two, and their elementary matrices. Then we will see that applying any elementary operation to the columns of a matrix gives the same as multiplying it by an elementary matrix.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz. Vamos a multiplicar <bookmark mark='p'/> su primera columna <bookmark mark='t'/> por tres.""",
                                    """Take this matrix. Let us multiply <bookmark mark='p'/> its first column <bookmark mark='t'/> by three.""")) as tracker:
            self.play(FadeIn(A), FadeIn(lA), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(A, i-1, COLOR_TAU)
            self.play(FadeIn(f1), *copia_columna(A, i-1, v1), run_time=0.8)
            self.wait_until_bookmark("t")
            self.play(FadeIn(k3), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Cada componente de la primera columna <bookmark mark='r'/> queda multiplicada por tres. <bookmark mark='n'/> Las otras dos columnas no cambian.""",
                                    """Each component of the first column <bookmark mark='r'/> is multiplied by three. <bookmark mark='n'/> The other two columns do not change.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig2), *nace_vector([[k3, v1.get_entries()[r]] for r in range(2)], res), run_time=0.8)
            self.play(FadeIn(flecha), FadeIn(T.get_brackets()),
                      *[TransformFromCopy(e, T.get_columns()[i-1][r]) for r, e in enumerate(res.get_entries())], run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1),
                      *[TransformFromCopy(A.get_columns()[c], T.get_columns()[c]) for c in range(3) if c != i-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta operación es una transformación elemental de Tipo dos: <bookmark mark='d'/> multiplica una columna por un número distinto de cero.""",
                                    """This is an elementary operation of Type two: <bookmark mark='d'/> it multiplies a column by a nonzero number.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(tipo), run_time=0.6)
        self.wait(1.0)
        
        # la notación: tau, subíndice a la derecha de la matriz
        with self.voiceover(text=tr("""La escribimos con la letra griega tau, <bookmark mark='s'/> como subíndice a la derecha de la matriz, porque transforma sus columnas.""",
                                    """We write it with the Greek letter tau, <bookmark mark='s'/> as a subscript on the right of the matrix, because it operates on its columns.""")) as tracker:
            self.play(FadeIn(p["tau"]), run_time=0.6)
            self.wait_until_bookmark("s")
            antes = destaca(self, [p["tau"]], factor=1.6)
            self.wait(0.8)
            recorre(self, [franja_columna(A, c, COLOR_TAU) for c in range(3)])
            suelta(self, [p["tau"]], antes)
        self.wait(0.6)
        
        # los detalles, debajo de tau y entre corchetes: cada pieza, en su palabra
        with self.voiceover(text=tr("""Debajo de tau, entre corchetes, van los detalles: <bookmark mark='c'/> el número tres, entre paréntesis, <bookmark mark='u'/> y a su derecha el índice de la columna que cambia.""",
                                    """Below tau, in square brackets, go the details: <bookmark mark='c'/> the number three, in parentheses, <bookmark mark='u'/> and on its right the index of the column that changes.""")) as tracker:
            self.play(FadeIn(p["corchetes"]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(p["escalar"]), run_time=0.4)
            self.wait_until_bookmark("u")
            f1 = franja_columna(A, i-1, COLOR_TAU)
            self.play(FadeIn(p["i"]), FadeIn(f1), run_time=0.4)
        self.play(FadeOut(f1), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Con esta notación, la matriz con su subíndice <bookmark mark='e'/> es igual a la matriz transformada.""",
                                    """With this notation, the matrix with its subscript <bookmark mark='e'/> is equal to the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeOut(flecha), FadeIn(ig), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E02_TipoII(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Transformaciones elementales de Tipo II", "Type II elementary operations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_pr(r"\alpha", "i", font_size=110).move_to([-0.9, 1.7, 0]); p = partes_tau2(OPG)
        cond = colorea(tx(r"\alpha\ne 0", font_size=56), {0: COLOR_ESCALAR}, 4).next_to(OPG, RIGHT, buff=1.1)
        J = colorea(tx(col_T2("A", "i") + r"=\alpha\VectC{A}{i}", font_size=50), {**K_P0, 13: COLOR_ESCALAR, 14: COLOR_MA}, 17)
        K = colorea(tx(col_T2("A", "k") + r"=\VectC{A}{k}\quad (k\ne i)", font_size=50), {**K_P0, 13: COLOR_MA}, 22)
        for m, y in ((J, -0.75), (K, -2.4)):   # los dos iguales (glifo 12), en columna
            m.shift([-0.6 - m[0][12].get_x(), y - m[0][12].get_y(), 0])
        
        with self.voiceover(text=tr("""En una transformación elemental de Tipo dos, <bookmark mark='n'/> el número entre paréntesis multiplica <bookmark mark='i'/> a la columna del índice.""",
                                    """In an elementary operation of Type two, <bookmark mark='n'/> the number in parentheses multiplies <bookmark mark='i'/> the column of the index.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"]], factor=1.25)
            self.wait_until_bookmark("i")
            suelta(self, [p["escalar"]], antes, run_time=0.2)
            antes = destaca(self, [p["i"]], factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["i"]], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El número <bookmark mark='d'/> debe ser distinto de cero.""",
                                    """The number <bookmark mark='d'/> must be different from zero.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(cond), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz, <bookmark mark='a'/> solo cambia esa columna: <bookmark mark='c'/> queda multiplicada por el número.""",
                                    """When we apply it to a matrix, <bookmark mark='a'/> only that column changes: <bookmark mark='c'/> it is multiplied by the number.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(J[0][:12]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(J[0][12:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='k'/> no cambian.""",
                                    """The other columns <bookmark mark='k'/> do not change.""")) as tracker:
            self.play(FadeIn(K[0][:12]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K[0][12:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E03_MatrizElemental(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices elementales de Tipo II", "Type II elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP
        I3, E = matriz(identidad(3)), matriz(E_COLS)
        op = tau_pr(*OP, font_size=44); p = partes_tau2(op)
        ig = tx("=")
        I3.move_to([0, 1.35, 0]); subindice(I3, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(I3.get_y())
        E.next_to(ig, RIGHT, buff=0.35).set_y(I3.get_y())
        VGroup(I3, op, ig, E).set_x(0)
        lI = tx(r"\Mat{I}", WHITE, 40).next_to(I3, DOWN, buff=0.22)
        lE = colorea(tx(t_Mpr(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau2(1)}, 8).next_to(E, DOWN, buff=0.2)
        e_ii = E.get_rows()[i-1][i-1]   # la componente que cambia
        defi = rotulo("Matriz elemental de Tipo II:", "Type II elementary matrix:", 40, COLOR_TAU)
        sim = colorea(tx(t_Mpr(r"\alpha", "i", "I"), font_size=56), {0: COLOR_TAU, **k_tau2(1)}, 8)
        fila([defi, sim], buff=0.5).move_to([0, -1.75, 0])
        defi2 = rotulo("una sola transformación elemental de Tipo II de las columnas de una matriz identidad",
                       "a single Type II elementary operation on the columns of an identity matrix", 34).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Apliquemos ahora la misma transformación <bookmark mark='t'/> a las columnas de la matriz identidad de orden tres.""",
                                    """Now let us apply the same operation <bookmark mark='t'/> to the columns of the identity matrix of order three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I3), FadeIn(lI), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(op), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(E.get_brackets()), run_time=0.5)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Su primera columna <bookmark mark='c'/> queda multiplicada por tres, <bookmark mark='n'/> y las otras dos no cambian.""",
                                    """Its first column <bookmark mark='c'/> is multiplied by three, <bookmark mark='n'/> and the other two do not change.""")) as tracker:
            f1 = franja_columna(I3, i-1, COLOR_TAU)
            self.play(FadeIn(f1), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(I3.get_columns()[i-1][r], E.get_columns()[i-1][r]) for r in range(3)], run_time=0.9)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1),
                      *[TransformFromCopy(I3.get_columns()[c], E.get_columns()[c]) for c in range(3) if c != i-1], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es como la matriz identidad, salvo por una componente de la diagonal: <bookmark mark='d'/> la primera, que ahora es un tres.""",
                                    """The result is like the identity matrix, except for one component of the diagonal: <bookmark mark='d'/> the first one, which is now a three.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(e_ii.animate.set_color(COLOR_ESCALAR).scale(1.4), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            self.play(e_ii.animate.scale(1/1.4), run_time=0.3)
        self.wait(0.8)
        
        # los detalles de la transformación describen la matriz elemental
        with self.voiceover(text=tr("""Los detalles de la transformación describen también esta matriz: <bookmark mark='n'/> el número entre paréntesis es esa componente, <bookmark mark='f'/> y el índice dice su posición en la diagonal.""",
                                    """The details of the operation also describe this matrix: <bookmark mark='n'/> the number in parentheses is that component, <bookmark mark='f'/> and the index tells its position on the diagonal.""")) as tracker:
            self.wait_until_bookmark("n")
            antes = destaca(self, [p["escalar"], e_ii], factor=1.5)
            self.wait_until_bookmark("f")
            suelta(self, [p["escalar"], e_ii], antes, run_time=0.2)
            ff, fc = franja_fila(E, i-1, COLOR_TAU), franja_columna(E, i-1, COLOR_TAU)
            antes = destaca(self, [p["i"]], factor=1.6)
            self.play(FadeIn(ff), FadeIn(fc), run_time=0.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [p["i"]], antes)
            self.play(FadeOut(ff), FadeOut(fc), run_time=0.3)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Esta es una matriz elemental de Tipo dos: <bookmark mark='u'/> se obtiene al aplicar una sola transformación elemental de Tipo dos a las columnas de una matriz identidad.""",
                                    """This is an elementary matrix of Type two: <bookmark mark='u'/> it is obtained by applying a single elementary operation of Type two to the columns of an identity matrix.""")) as tracker:
            self.play(FadeIn(defi), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(defi2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La escribimos <bookmark mark='g'/> con la letra de la identidad y la transformación como subíndice.""",
                                    """We write it <bookmark mark='g'/> with the letter of the identity and the operation as a subscript.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(lE), run_time=0.5)
            self.play(FadeIn(sim), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E04_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Multiplicar por una matriz elemental", "Multiplying by an elementary matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP
        A, E, P = matriz(A_COLS), matriz(E_COLS), matriz(producto(A_COLS, E_COLS))
        E.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR)
        ig = tx("=")
        fila([A, E, ig, P], pegados=(0,)).move_to([0, 1.35, 0])
        lE = colorea(tx(t_Mpr(*OP, "I"), font_size=40), {0: COLOR_TAU, **k_tau2(1)}, 8).next_to(E, DOWN, buff=0.2)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).move_to([A.get_x(), lE[0][0].get_y(), 0])
        regla = regla_AI(44).move_to([0, -1.6, 0])
        C = CuentaCol(A_COLS, E_COLS[i-1], colores={i-1: COLOR_ESCALAR}); C.g.move_to([0, -1.6, 0])
        EN = colorea(tx(t_Mpr(*OP) + r"=\Mat{A}" + t_Mpr(*OP, "I", "PE"), font_size=50), K_E2, 20).move_to([0, -3.0, 0])
        otras = [c for c in range(3) if c != i-1]
        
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
        
        with self.voiceover(text=tr("""La primera columna de la matriz elemental <bookmark mark='t'/> tiene un tres y dos ceros. <bookmark mark='r'/> Así que la primera columna del producto es tres veces la primera columna de la matriz.""",
                                    """The first column of the elementary matrix <bookmark mark='t'/> has a three and two zeros. <bookmark mark='r'/> So the first column of the product is three times the first column of the matrix.""")) as tracker:
            fE1 = franja_columna(E, i-1)
            self.play(FadeIn(fE1), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(*C.columnas(A), run_time=0.7)
            self.play(*C.coeficientes(E, i-1), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(*C.resultado(), run_time=0.8)
            self.play(*C.a_columna(P, i-1), run_time=0.8)
        self.wait(0.8)
        self.play(FadeOut(C.g), FadeOut(fE1), run_time=0.4)
        
        with self.voiceover(text=tr("""Las otras dos columnas de la matriz elemental son columnas de la identidad, <bookmark mark='c'/> y dan las columnas correspondientes de la matriz.""",
                                    """The other two columns of the elementary matrix are columns of the identity, <bookmark mark='c'/> and they give the corresponding columns of the matrix.""")) as tracker:
            fE = VGroup(*[franja_columna(E, c) for c in otras])
            self.play(FadeIn(fE), run_time=0.4)
            self.wait_until_bookmark("c")
            fA = VGroup(*[franja_columna(A, c) for c in otras])
            self.play(FadeIn(regla), FadeIn(fA), run_time=0.5)
            self.play(*[TransformFromCopy(A.get_columns()[c], P.get_columns()[c]) for c in otras], run_time=0.9)
        self.wait(0.6)
        self.play(FadeOut(fE), FadeOut(fA), FadeOut(regla), run_time=0.4)
        
        with self.voiceover(text=tr("""Hemos obtenido la misma matriz que al transformar las columnas. <bookmark mark='m'/> Aplicar la transformación a la matriz <bookmark mark='e'/> ha dado lo mismo que multiplicarla por la matriz elemental.""",
                                    """We got the same matrix as when we transformed the columns. <bookmark mark='m'/> Applying the operation to the matrix <bookmark mark='e'/> has given the same as multiplying it by the elementary matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(EN[0][:8]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EN[0][8:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E05_Demostracion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Transformar las columnas es multiplicar", "Transforming the columns is multiplying"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EE = enunciado2(52).move_to([-0.6, 2.25, 0])
        cond = colorea(tx(r"\Mat{A}\in\R[m\times n],\quad \Mat{I}\in\R[n\times n]", GRAY_A, 32), {0: COLOR_MA}, 13)
        cond.next_to(EE, RIGHT, buff=0.7)
        fs = 50
        P0 = colorea(tx(col_T2("A", "i"), font_size=fs), K_P0, 12)
        P1 = colorea(tx(r"=\alpha\VectC{A}{i}", font_size=fs), K_P1, 5)
        P2 = colorea(tx(r"=\alpha\Mat{A}\VectCpE{I}{i}", font_size=fs), K_P2, 8)
        P3 = colorea(tx(r"=\Mat{A}\big(\alpha\VectC{I}{i}\big)", font_size=fs), K_P3, 8)
        P4 = colorea(tx(r"=\Mat{A}" + col_T2("I", "i"), font_size=fs), K_P4, 14)
        ys = [0.7, -0.35, -1.3, -2.45]
        apila_y([P0, P1, P2, P3, P4], x_ig=-2.6, ys=ys)
        x_rot = 1.3
        R1 = rotulo("transformación de Tipo II", "Type II operation")
        R2 = regla_AI(34)
        R3 = regla_asociativa(34)
        R4 = colorea(tx(col_T2("I", "i") + r"=\alpha\VectC{I}{i}", font_size=30), {1: COLOR_TAU, **k_tau2(2), 13: COLOR_ESCALAR}, 17)
        for R, y in zip((R1, R2, R3, R4), ys):
            R.move_to([x_rot, y, 0], aligned_edge=LEFT)
        R5 = rotulo("definición del producto de matrices", "definition of the product of matrices")
        R5.move_to([P4[0][1].get_left()[0], -3.6, 0], aligned_edge=LEFT)
        # las demás columnas, en una línea
        D0 = colorea(tx(col_T2("A", "k"), font_size=fs), K_P0, 12)
        D1 = colorea(tx(r"=\VectC{A}{k}", font_size=fs), {1: COLOR_MA}, 4)
        D2 = colorea(tx(r"=\Mat{A}\VectCpE{I}{k}", font_size=fs), {1: COLOR_MA}, 7)
        D3 = colorea(tx(r"=\Mat{A}" + col_T2("I", "k"), font_size=fs), K_P4, 14)
        en_linea([D0, D1, D2, D3], y=0.1)
        S1 = rotulo("no cambia", "unchanged", 30).move_to([D1.get_x() + 0.2, -1.2, 0])
        S2 = regla_AI(30).move_to([D2.get_x() + 0.2, -1.2, 0])
        S3 = rotulo("no cambia", "unchanged", 30).move_to([D3.get_x() + 0.2, -1.2, 0])
        
        with self.voiceover(text=tr("""Aplicar una transformación elemental de Tipo dos a las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='e'/> por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation of Type two to the columns of a matrix <bookmark mark='i'/> gives the same as multiplying the matrix, on the right, <bookmark mark='e'/> by the corresponding elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EE[0][:8]), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EE[0][8:10]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][10:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        # la demostración, como ejercicio: los pasos son parecidos a los del Tipo I (L04-V01)
        self.pausa_para_pensar(invitacion=tr("Demuéstrelo, columna a columna.", "Prove it, column by column."),
                               invitacion_voz=tr("Los pasos de la demostración son parecidos a los de las transformaciones de Tipo uno. Pause el vídeo e intente demostrarlo, columna a columna.",
                                                 "The steps of the proof are similar to those for the operations of Type one. Pause the video and try to prove it, column by column."))
        
        # primer paso: el número sale de los detalles de la transformación y baja delante de la columna
        with self.voiceover(text=tr("""Empezamos por <bookmark mark='a'/> la columna que cambia. La transformación <bookmark mark='b'/> la multiplica por el número entre paréntesis.""",
                                    """We start with <bookmark mark='a'/> the column that changes. The operation <bookmark mark='b'/> multiplies it by the number in parentheses.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(R1), run_time=0.4)
            self.play(*baja(P0, P1, viajan=((5, 1), (1, 2), (10, 3), (11, 4))), run_time=1.2)
        self.wait(0.6)
        
        # segundo paso: la columna de A es A por una columna de la identidad
        with self.voiceover(text=tr("""Una matriz por una columna de la identidad da la columna correspondiente de la matriz. <bookmark mark='c'/> Así que podemos escribir la columna como uno de esos productos.""",
                                    """A matrix times a column of the identity gives the corresponding column of the matrix. <bookmark mark='c'/> So we can write the column as one of those products.""")) as tracker:
            self.play(FadeIn(R2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(P1, P2, copias=((1, 1), (2, 2), (3, 5), (4, 6)), aparecen=(3, 4, 7)), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: el número y los paréntesis se desplazan
        with self.voiceover(text=tr("""El producto de una matriz por un vector es asociativo respecto al producto por un escalar, <bookmark mark='d'/> así que el número puede multiplicar primero a la columna de la identidad.""",
                                    """The product of a matrix by a vector is associative with respect to the product by a scalar, <bookmark mark='d'/> so the number can multiply the column of the identity first.""")) as tracker:
            self.play(FadeIn(R3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(P2, P3, copias=((4, 4), (5, 5), (6, 6), (7, 7)), viajan=((2, 1), (1, 3), (3, 2)), arco=-PI/3), run_time=1.2)
        self.wait(0.6)
        
        # cuarto paso: el múltiplo de la columna de la identidad es la columna i de la matriz elemental
        with self.voiceover(text=tr("""Y ese múltiplo de una columna de la identidad <bookmark mark='f'/> es la columna i-ésima de la matriz elemental.""",
                                    """And that multiple of a column of the identity <bookmark mark='f'/> is the i-th column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(R4), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(*baja(P3, P4, copias=((1, 1), (2, 2), (7, 11)),
                            viajan=((4, 3), (3, 7), (6, 9), (5, 12), (6, 13)), aparecen=(4, 5, 6, 8, 10)), run_time=1.3)
        self.wait(0.6)
        
        # quinto paso, sin línea nueva: A por una columna de la matriz elemental es una columna del producto
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='g'/> una matriz por una columna de otra matriz es la columna correspondiente de su producto.""",
                                    """By the definition of the product of matrices, <bookmark mark='g'/> a matrix times a column of another matrix is the corresponding column of their product.""")) as tracker:
            self.play(FadeIn(R5), run_time=0.5)
            self.wait_until_bookmark("g")
            prod, sel = VGroup(*P4[0][1:12]), VGroup(*P4[0][12:])
            antes = destaca(self, [prod], atenua=[sel], factor=1.12)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [prod, sel], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> la columna que cambia es la misma en las dos matrices.""",
                                    """So <bookmark mark='x'/> the column that changes is the same in both matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [P0, VGroup(*P4[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        # la cadena se va; las demás columnas, en una línea
        self.play(*[FadeOut(x) for x in (P0, P1, P2, P3, P4, R1, R2, R3, R4, R5)], run_time=0.6)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='a'/> no cambian. <bookmark mark='b'/> Cada una es la matriz por una columna de la identidad, <bookmark mark='c'/> que es también una columna de la matriz elemental.""",
                                    """The other columns <bookmark mark='a'/> do not change. <bookmark mark='b'/> Each one is the matrix times a column of the identity, <bookmark mark='c'/> which is also a column of the elementary matrix.""")) as tracker:
            self.play(FadeIn(D0), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(*baja(D0, D1, copias=((1, 1), (10, 2), (11, 3))), FadeIn(S1), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(*baja(D1, D2, copias=((1, 1), (2, 4), (3, 5)), aparecen=(2, 3, 6)), FadeIn(S2), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(*baja(D2, D3, copias=((1, 1), (2, 2), (3, 3), (6, 11), (4, 12), (5, 13)), aparecen=(4, 5, 6, 7, 8, 9, 10)),
                      FadeIn(S3), run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> las dos matrices son iguales columna a columna.""",
                                    """So <bookmark mark='x'/> the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(Create(marco(EE)), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E06_ReglaGeneral(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cualquier transformación elemental", "Any elementary operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        t2 = rotulo("Tipo II", "Type II", 40, COLOR_TAU).move_to([-3.5, 2.4, 0])
        E2 = enunciado2(46).move_to([-3.5, 1.35, 0])
        t1 = rotulo("Tipo I", "Type I", 40, COLOR_TAU).move_to([3.5, 2.4, 0])
        E1 = colorea(tx(T_E1, font_size=46), K_E1, 24).move_to([3.5, 1.35, 0])
        EG = regla_general(84).move_to([0, -1.2, 0])
        pie = rotulo("transformar las columnas es multiplicar, por la derecha, por la matriz elemental",
                     "transforming the columns is multiplying, on the right, by the elementary matrix", 34).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Con las transformaciones elementales de Tipo dos, <bookmark mark='d'/> transformar las columnas es multiplicar por una matriz elemental.""",
                                    """With the elementary operations of Type two, <bookmark mark='d'/> transforming the columns is multiplying by an elementary matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(t2), run_time=1.0)
            self.wait_until_bookmark("d")
            self.play(FadeIn(E2), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las de Tipo uno <bookmark mark='u'/> suman a una columna un múltiplo de otra columna, <bookmark mark='e'/> y con ellas ocurre lo mismo.""",
                                    """The operations of Type one <bookmark mark='u'/> add a multiple of one column to another column, <bookmark mark='e'/> and with them the same thing happens.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(t1), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""No hay más tipos de transformaciones elementales. Así que podemos escribir una sola regla, <bookmark mark='t'/> con la letra tau sin detalles.""",
                                    """There are no other types of elementary operations. So we can write a single rule, <bookmark mark='t'/> with the letter tau without details.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(EG), run_time=0.7)
            taus = [EG[0][1], EG[0][6]]; antes = destaca(self, taus, factor=1.5)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, taus, antes)
        self.wait(0.8)
        
        # la regla, releída pieza a pieza
        with self.voiceover(text=tr("""Aplicar una transformación elemental <bookmark mark='a'/> a las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='e'/> por la matriz elemental correspondiente.""",
                                    """Applying an elementary operation <bookmark mark='a'/> to the columns of a matrix <bookmark mark='i'/> gives the same as multiplying the matrix, on the right, <bookmark mark='e'/> by the corresponding elementary matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            izq = VGroup(*EG[0][:2]); antes = destaca(self, [izq], factor=1.15)
            self.wait_until_bookmark("i")
            suelta(self, [izq], antes, run_time=0.2)
            mA = EG[0][3]; antes = destaca(self, [mA], factor=1.25)
            self.wait_until_bookmark("e")
            suelta(self, [mA], antes, run_time=0.2)
            el = VGroup(*EG[0][4:]); antes = destaca(self, [el], factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [el], antes)
        self.play(Create(marco(EG, buff=0.2)), FadeIn(pie), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E07_Reescritura(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Las columnas de un producto", "The columns of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        a, i = OP
        # fila de arriba: A B = AB  ->  (AB) transformada
        A, B, P, PT = matriz(A2_COLS), matriz(B2_COLS), matriz(P2_COLS), matriz(P2T_COLS)
        ig1, flecha = tx("="), tx(r"\longrightarrow")
        fila([A, B, ig1, P, flecha, PT], pegados=(0,), buff=0.3).move_to([0, 1.55, 0])
        lA = tx(r"\Mat{A}", COLOR_MA, 36).next_to(A, DOWN, buff=0.2)
        lB = tx(r"\Mat{B}", COLOR_MB, 36).next_to(B, DOWN, buff=0.2)
        lP = colorea(tx(r"\Mat{A}\Mat{B}", font_size=36), {0: COLOR_MA, 1: COLOR_MB}, 2).next_to(P, DOWN, buff=0.2)
        lPT = colorea(tx(rf"\TEPCp{{{a}}}{{{i}}}{{\Mat{{A}}\Mat{{B}}}}", font_size=36), {1: COLOR_MA, 2: COLOR_MB, **k_tau2(4)}, 11)
        lPT.next_to(PT, DOWN, buff=0.12)
        # fila de abajo: A (B transformada) = lo mismo
        A_, BT, ig2, Q = matriz(A2_COLS), matriz(B2T_COLS), tx("="), matriz(P2T_COLS)
        for m, ref in ((A_, A), (BT, B), (ig2, ig1), (Q, PT)):
            m.move_to([ref.get_x(), -1.45, 0])
        lA_ = tx(r"\Mat{A}", COLOR_MA, 36).next_to(A_, DOWN, buff=0.2)
        lBT = colorea(tx(t_Mpr(a, i, "B"), font_size=36), {0: COLOR_MB, **k_tau2(1)}, 8).next_to(BT, DOWN, buff=0.12)
        # la cadena, en una línea
        fs = 56
        G0 = colorea(tx(r"\TECp{\Mat{A}\Mat{B}}", font_size=fs), K_G0, 5)
        G1 = colorea(tx(r"=\big(\Mat{A}\Mat{B}\big)\TECpE{\Mat{I}}", font_size=fs), K_G1, 9)
        G2 = colorea(tx(r"=\Mat{A}\big(\Mat{B}\TECpE{\Mat{I}}\big)", font_size=fs), K_G2, 9)
        G3 = colorea(tx(r"=\Mat{A}\big(\TrC[\OEg]{\Mat{B}}\big)", font_size=fs), K_G3, 6)
        en_linea([G0, G1, G2, G3], y=1.2, buff=0.3)
        S1 = regla_general(30).move_to([G1.get_x() + 0.2, 0.2, 0])
        S2 = rotulo("producto asociativo", "associative product", 30).move_to([G2.get_x() + 0.2, 0.2, 0])
        S3 = regla_general(30).move_to([G3.get_x() + 0.2, 0.2, 0])
        G4 = colorea(tx(r"\TrC[\OEg]{\Mat{A}\Mat{B}}", font_size=96), K_G4, 3)
        sinp = rotulo("sin paréntesis", "without parentheses", 38)
        fila([G4, sinp], buff=0.6).move_to([0, -1.9, 0])
        
        with self.voiceover(text=tr("""Tomemos este producto de dos matrices.""",
                                    """Take this product of two matrices.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, B, ig1, P, lA, lB, lP)], run_time=1.0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si multiplicamos por tres <bookmark mark='p'/> la primera columna del producto, <bookmark mark='r'/> obtenemos esta matriz.""",
                                    """If we multiply by three <bookmark mark='p'/> the first column of the product, <bookmark mark='r'/> we get this matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            fP = franja_columna(P, i-1, COLOR_TAU)
            self.play(FadeIn(fP), run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(flecha), FadeIn(PT.get_brackets()), FadeIn(lPT),
                      *[TransformFromCopy(P.get_columns()[c], PT.get_columns()[c]) for c in range(2)], run_time=0.9)
        self.play(FadeOut(fP), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ahora transformemos <bookmark mark='b'/> la segunda matriz, antes de multiplicar: <bookmark mark='c'/> su primera columna queda multiplicada por tres.""",
                                    """Now let us transform <bookmark mark='b'/> the second matrix, before multiplying: <bookmark mark='c'/> its first column is multiplied by three.""")) as tracker:
            self.wait_until_bookmark("b")
            fB = franja_columna(B, i-1, COLOR_TAU)
            self.play(FadeIn(fB), TransformFromCopy(A, A_), FadeIn(lA_), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(BT.get_brackets()), FadeIn(lBT),
                      *[TransformFromCopy(B.get_columns()[c], BT.get_columns()[c]) for c in range(2)], run_time=0.9)
        self.play(FadeOut(fB), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Al multiplicar, <bookmark mark='m'/> obtenemos la misma matriz.""",
                                    """When we multiply, <bookmark mark='m'/> we get the same matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(ig2), FadeIn(Q), run_time=0.7)
            self.play(Create(marco(PT)), Create(marco(Q)), run_time=0.7)
        self.wait(1.5)
        
        # el ejemplo se va; la cadena con letras
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not cabecera], run_time=0.6)
        
        with self.voiceover(text=tr("""Veámoslo con letras. Partimos de <bookmark mark='g'/> un producto de dos matrices con sus columnas transformadas.""",
                                    """Let us see it with letters. We start from <bookmark mark='g'/> a product of two matrices with its columns transformed.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(G0), run_time=0.6)
        self.wait(0.6)
        
        # primer paso: la regla, aplicada al producto (tau viaja junto a la identidad)
        with self.voiceover(text=tr("""Transformar las columnas es multiplicar por la matriz elemental, <bookmark mark='h'/> así que podemos escribir este producto.""",
                                    """Transforming the columns is multiplying by the elementary matrix, <bookmark mark='h'/> so we can write this product.""")) as tracker:
            self.play(FadeIn(S1), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(*baja(G0, G1, copias=((0, 1), (1, 2), (2, 3), (3, 4)), viajan=((4, 7),), aparecen=(5, 6, 8)), run_time=1.1)
        self.wait(0.6)
        
        # segundo paso: los paréntesis se desplazan
        with self.voiceover(text=tr("""El producto de matrices es asociativo, <bookmark mark='k'/> así que podemos desplazar los paréntesis.""",
                                    """The product of matrices is associative, <bookmark mark='k'/> so we can move the parentheses.""")) as tracker:
            self.play(FadeIn(S2), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*baja(G1, G2, copias=((2, 1), (3, 3), (5, 4), (6, 5), (7, 6), (8, 7)), viajan=((1, 2), (4, 8)), arco=-PI/3), run_time=1.2)
        self.wait(0.6)
        
        # tercer paso: la regla, leída de derecha a izquierda, aplicada a B (tau vuelve junto a B)
        with self.voiceover(text=tr("""Y multiplicar la segunda matriz por la matriz elemental <bookmark mark='q'/> es transformar sus columnas.""",
                                    """And multiplying the second matrix by the elementary matrix <bookmark mark='q'/> is transforming its columns.""")) as tracker:
            self.play(FadeIn(S3), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(*baja(G2, G3, copias=((1, 1), (2, 2), (3, 3), (8, 5)), viajan=((6, 4),)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> transformar las columnas de un producto da lo mismo que transformar las columnas de la segunda matriz.""",
                                    """So <bookmark mark='x'/> transforming the columns of a product gives the same as transforming the columns of the second matrix.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [G0, VGroup(*G3[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por eso desde ahora <bookmark mark='s'/> escribimos esta expresión sin paréntesis.""",
                                    """That is why from now on <bookmark mark='s'/> we write this expression without parentheses.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[TransformFromCopy(G3[0][o], G4[0][d]) for o, d in ((1, 0), (3, 1), (4, 2))], run_time=1.0)
            self.play(FadeIn(sinp), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E08_NoElementales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Lo que no es una transformación elemental", "What is not an elementary operation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS).move_to([-5.2, 0.35, 0])
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        Z1 = matriz([[0, 0], A_COLS[1], A_COLS[2]]).move_to([-0.9, 1.7, 0])
        Z2 = matriz([A_COLS[0], A_COLS[1], [0, 0]]).move_to([-0.9, -1.0, 0])
        fl1 = Arrow(A.get_right() + 0.25*UP, Z1.get_left(), buff=0.2, stroke_width=4, color=GRAY_B)
        fl2 = Arrow(A.get_right() + 0.25*DOWN, Z2.get_left(), buff=0.2, stroke_width=4, color=GRAY_B)
        x1, x2 = aspa(fl1.get_center()), aspa(fl2.get_center())
        n1 = rotulo("multiplicar una columna por cero", "multiplying a column by zero", 34, WHITE)
        n2 = rotulo("restar una columna a sí misma", "subtracting a column from itself", 34, WHITE)
        n1.move_to([0.9, 2.1, 0], aligned_edge=LEFT); n2.move_to([0.9, -0.6, 0], aligned_edge=LEFT)
        c1 = fila([tau_pr(r"\alpha", "i", font_size=56), colorea(tx(r"\alpha\ne 0", font_size=44), {0: COLOR_ESCALAR}, 4)], buff=0.5)
        c2 = fila([tau_su(r"\lambda", "i", "j", font_size=56), tx(r"j\ne i", font_size=44)], buff=0.5)
        c1.move_to([0.9, 1.25, 0], aligned_edge=LEFT); c2.move_to([0.9, -1.45, 0], aligned_edge=LEFT)
        fin = rotulo("Con estas dos condiciones, toda transformación elemental se puede deshacer",
                     "With these two conditions, every elementary operation can be undone", 36, COLOR_TAU).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""Hay dos operaciones parecidas que no son transformaciones elementales.""",
                                    """There are two similar operations that are not elementary operations.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Multiplicar una columna por cero <bookmark mark='z'/> no lo es: la columna se pierde, <bookmark mark='p'/> y no hay manera de recuperarla.""",
                                    """Multiplying a column by zero <bookmark mark='z'/> is not one: the column is lost, <bookmark mark='p'/> and there is no way to get it back.""")) as tracker:
            fA = franja_columna(A, 0, COLOR_TAU)
            self.play(FadeIn(fA), FadeIn(n1), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(GrowArrow(fl1), FadeIn(Z1), run_time=0.7)
            self.play(Create(x1), run_time=0.4)
            self.wait_until_bookmark("p")
            fZ = franja_columna(Z1, 0, COLOR_TAU)
            self.play(FadeIn(fZ), run_time=0.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            self.play(FadeOut(fA), FadeOut(fZ), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Restar una columna a sí misma <bookmark mark='z'/> tampoco lo es, por la misma razón.""",
                                    """Subtracting a column from itself <bookmark mark='z'/> is not one either, for the same reason.""")) as tracker:
            fA = franja_columna(A, 2, COLOR_TAU)
            self.play(FadeIn(fA), FadeIn(n2), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(GrowArrow(fl2), FadeIn(Z2), run_time=0.7)
            self.play(Create(x2), run_time=0.4)
            fZ = franja_columna(Z2, 2, COLOR_TAU)
            self.play(FadeIn(fZ), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            self.play(FadeOut(fA), FadeOut(fZ), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, en las transformaciones de Tipo dos <bookmark mark='a'/> el número debe ser distinto de cero, <bookmark mark='b'/> y en las de Tipo uno los dos índices deben ser distintos.""",
                                    """That is why, in the operations of Type two, <bookmark mark='a'/> the number must be different from zero, <bookmark mark='b'/> and in those of Type one the two indices must be different.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(c1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(c2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con estas dos condiciones, <bookmark mark='d'/> toda transformación elemental se puede deshacer.""",
                                    """With these two conditions, <bookmark mark='d'/> every elementary operation can be undone.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V02_E09_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPG = tau_pr(r"\alpha", "i", font_size=72)
        t1 = rotulo("Tipo II: multiplica una columna por un número distinto de cero", "Type II: multiplies a column by a nonzero number", 34)
        fila([OPG, t1], buff=0.6).move_to([0, 2.25, 0])
        SIM = colorea(tx(t_Mpr(r"\alpha", "i", "I"), font_size=60), {0: COLOR_TAU, **k_tau2(1)}, 8)
        t2 = rotulo("matriz elemental de Tipo II", "Type II elementary matrix", 34)
        fila([SIM, t2], buff=0.6).move_to([0, 0.85, 0])
        EG = regla_general(64)
        t3 = rotulo("cualquier transformación elemental", "any elementary operation", 34)
        fila([EG, t3], buff=0.8).move_to([0, -0.75, 0])
        RR = colorea(tx(r"\TECp{\Mat{A}\Mat{B}}=\Mat{A}\big(\TrC[\OEg]{\Mat{B}}\big)", font_size=56),
                     {1: COLOR_MA, 2: COLOR_MB, 4: COLOR_TAU, 6: COLOR_MA, 8: COLOR_MB, 9: COLOR_TAU}, 11)
        G4 = colorea(tx(r"\TrC[\OEg]{\Mat{A}\Mat{B}}", font_size=64), K_G4, 3)
        sinp = rotulo("sin paréntesis:", "without parentheses:", 34)
        fila([RR, sinp, G4], buff=0.7).move_to([0, -2.55, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una transformación elemental de Tipo dos <bookmark mark='t'/> multiplica una columna por un número distinto de cero.""",
                                    """Let us sum up. An elementary operation of Type two <bookmark mark='t'/> multiplies a column by a nonzero number.""")) as tracker:
            self.play(Write(cabecera), FadeIn(OPG), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarla a una matriz identidad <bookmark mark='m'/> obtenemos una matriz elemental de Tipo dos.""",
                                    """When we apply it to an identity matrix <bookmark mark='m'/> we get an elementary matrix of Type two.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(SIM), FadeIn(t2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar cualquier transformación elemental a las columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por la matriz elemental correspondiente.""",
                                    """Applying any elementary operation to the columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by the corresponding elementary matrix.""")) as tracker:
            self.play(FadeIn(EG[0][:2]), FadeIn(t3), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EG[0][2:]), run_time=0.6)
            self.play(Create(marco(EG, buff=0.15)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y transformar las columnas de un producto <bookmark mark='r'/> es transformar las columnas de la segunda matriz. <bookmark mark='s'/> Lo escribimos sin paréntesis.""",
                                    """And transforming the columns of a product <bookmark mark='r'/> is transforming the columns of the second matrix. <bookmark mark='s'/> We write it without parentheses.""")) as tracker:
            self.play(FadeIn(RR[0][:5]), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(RR[0][5:]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sinp), FadeIn(G4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos con más detalle las matrices elementales y su notación.""",
                                    """In the next video we will look more closely at the elementary matrices and their notation.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
