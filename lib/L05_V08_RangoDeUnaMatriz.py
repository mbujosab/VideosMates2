from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Rango de una matriz", "Rank of a matrix")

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

def k_sec(k0):
    r"""Colores de los siete glifos de la secuencia \OEg[1]\cdots\OEg[k] cuyo primer glifo es el k0: celestes."""
    return {k0 + d: COLOR_TAU for d in range(7)}


def flecha_tau(op_tex, colores, n_op, font_size=60):
    """Un paso del esquema: una flecha con la transformación encima. Los n_op primeros glifos son la transformación
    (atributo `op`); el último, la punta de la flecha (atributo `punta`)."""
    m = MathTex(r"\xrightarrow{" + op_tex + "}", tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) >= n_op + 2, (m.tex_string, len(m[0]))
    for k, c in colores.items():
        m[0][k].set_color(c)
    m.op, m.punta = VGroup(*m[0][:n_op]), m[0][-1]
    return m


def flecha_pr(a, i, font_size=60, nl=1):
    """El paso de una transformación de Tipo II."""
    return flecha_tau(t_pr(a, i), k_tau2(0, nl), 6 + nl, font_size)


def flecha_su(l, i, j, font_size=60, nl=1):
    """El paso de una transformación de Tipo I."""
    return flecha_tau(t_su(l, i, j), k_tau(0, nl), 8 + nl, font_size)


def det_pr(a, i, nl=1):
    """Detalles de una transformación de Tipo II, como los escribe el libro en una flecha que agrupa varios pasos, y
    su número de glifos."""
    return rf"\left[\left({a}\right)\mathbf{{{i}}}\right]", 5 + nl


def det_su(l, i, j, nl=1):
    """Detalles de una transformación de Tipo I, y su número de glifos."""
    return rf"\left[\left({l}\right)\mathbf{{{i}}}+\mathbf{{{j}}}\right]", 7 + nl


def flecha_apilada(detalles, font_size=52):
    """La flecha que agrupa varios pasos (libro, Sección 4.1): bajo la letra tau, los detalles de cada transformación,
    apilados en el orden en que se aplican. `detalles`: lista de pares (LaTeX, número de glifos), de det_pr y det_su.
    Atributos: `tau`, `bloques` (los glifos de cada transformación), `asta` (la flecha entera) y `punta`."""
    cuerpo = r"\\".join(t for t, _ in detalles)
    m = MathTex(r"\xrightarrow{\underset{\begin{subarray}{c}" + cuerpo + r"\end{subarray}}{\OEg}}",
                tex_template=myTemplate, font_size=font_size)
    n_op = 1 + sum(n for _, n in detalles)
    assert len(m[0]) >= n_op + 2, (m.tex_string, len(m[0]))
    m[0][:n_op].set_color(COLOR_TAU)
    m.tau, m.bloques, k = m[0][0], [], 1
    for _, n in detalles:
        m.bloques.append(VGroup(*m[0][k:k + n]))
        m[0][k + 2].set_color(COLOR_ESCALAR)   # el número: tras el corchete y el paréntesis (un glifo)
        k += n
    m.asta, m.punta = VGroup(*m[0][n_op:]), m[0][-1]
    return m


def esquema(piezas, y, buff=0.3, x=0):
    """Coloca en fila, centradas en x, las piezas de un esquema: matrices (su centro, a la altura y) y flechas de
    flecha_tau o flecha_apilada (su punta, a la altura y)."""
    for k, pz in enumerate(piezas):
        if k:
            pz.next_to(piezas[k-1], RIGHT, buff=buff)
        ref = getattr(pz, "punta", pz)
        pz.shift([0, y - ref.get_y(), 0])
    VGroup(*piezas).set_x(x)
    return piezas


def subindices(m, ops, buff=0.1):
    """Coloca las transformaciones ops (MathTex con la tau en el glifo 0) una tras otra como subíndice a la derecha de
    la matriz numérica m, que ya debe estar en su sitio: a la izquierda, la que se aplica primero."""
    subindice(m, ops[0])
    for a, b in zip(ops, ops[1:]):
        b.next_to(a, RIGHT, buff=buff)
        b.shift([0, a[0][0].get_y() - b[0][0].get_y(), 0])
    return ops


# la regla de las secuencias: A con la secuencia = A por la identidad transformada con la secuencia
T_R = r"\SITEC{1}{k}{\Mat{A}}=\Mat{A}\SITECpE{1}{k}{\Mat{I}}"


def regla_secuencia(font_size=52):
    """20 glifos: A 0, la secuencia 1-7, = 8, A 9, ( 10, I 11, la secuencia 12-18, ) 19."""
    m = MathTex(T_R, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 20, (m.tex_string, len(m[0]))
    for k, c in {0: COLOR_B, **k_sec(1), 9: COLOR_B, 11: COLOR_TAU, **k_sec(12)}.items():
        m[0][k].set_color(c)
    return m

COLOR_MA = COLOR_B                      # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_PIVOTE = ManimColor("#57E05A")    # los pivotes: verde vivo
COLOR_NO = RED_C                        # componentes no nulas a la derecha de un pivote (contraejemplo)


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


def senala(escena, mobs, color=COLOR_ESCALAR, factor=1.35, run_time=0.25):
    """Indicación habitual de algo blanco que la voz nombra: crece y pasa a amarillo. Se deshace con
    suelta(escena, mobs, antes)."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.scale(factor).set_color(color) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09)."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_derecha(m, i, j, color=COLOR_PIVOTE):
    """Franja translúcida sobre las componentes que hay a la derecha de la componente (i, j) (desde 0) de la matriz m,
    en su misma fila, hasta el corchete: las que la eliminación anula cuando (i, j) es un pivote."""
    cols, filas = m.get_columns(), m.get_rows()
    assert j < len(cols) - 1, "a la derecha de la última columna no hay componentes"
    paso = cols[1].get_x() - cols[0].get_x()
    x0, x1 = cols[j].get_x() + paso/2, cols[-1].get_x() + paso/2
    alto = 0.8*abs(filas[0].get_y() - filas[1].get_y())
    return Rectangle(width=x1 - x0, height=alto, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([(x0 + x1)/2, filas[i].get_y(), 0])


def rotulo(es, en, font_size=34, color=GRAY_A):
    return Tex(tr(es, en), tex_template=myTemplate, font_size=font_size).set_color(color)


def rotulo2(es, en, font_size=34, color=GRAY_A, buff=0.14):
    """Un rótulo en dos líneas centradas (cada idioma, un par de líneas): Tex parte por su cuenta una línea larga y
    deja la segunda a la izquierda."""
    return VGroup(*[rotulo(a, b, font_size, color) for a, b in zip(es, en)]).arrange(DOWN, buff=buff)


def pivotes(cols):
    """Los pivotes de una matriz dada por sus columnas: pares (fila, columna), desde 0, de la primera componente no
    nula de cada columna no nula."""
    return [(next(i for i, x in enumerate(c) if x != 0), j) for j, c in enumerate(cols) if any(c)]


def es_preescalonada(cols):
    """Las componentes a la derecha de cada pivote son nulas."""
    return all(cols[k][i] == 0 for i, j in pivotes(cols) for k in range(j + 1, len(cols)))


def aplica(cols, pasos):
    """Aplica a las columnas una lista de transformaciones de Tipo I, (l, i, j): suma l veces la columna i a la j."""
    for l, i, j in pasos:
        cols = suma_columna(cols, l, i, j)
    return cols


def comp(m, i, j):
    """La componente de la fila i y la columna j (desde 0) de una matriz numérica."""
    return m.get_rows()[i][j]


def pinta_pivotes(m, cols):
    for i, j in pivotes(cols):
        comp(m, i, j).set_color(COLOR_PIVOTE)
    return m


def nombra_pivote(escena, e, factor=1.4, run_time=0.3):
    """El pivote pasa a verde (y se queda así) y crece un instante, cuando la voz lo nombra."""
    escena.play(e.animate.set_color(COLOR_PIVOTE).scale(factor), run_time=run_time)
    escena.play(e.animate.scale(1/factor), run_time=run_time)


def esq_matriz(filas, escala=0.85, h_buff=0.9, v_buff=0.7):
    """El esquema de una matriz cualquiera: sus componentes son fórmulas (asteriscos, ceros, un cuadrado)."""
    m = Matrix(filas, left_bracket="[", right_bracket="]", h_buff=h_buff, v_buff=v_buff,
               element_to_mobject_config={"tex_template": myTemplate})
    return m.scale(escala)


# el ejemplo de matriz pre-escalonada del libro (Sección 4.2): pivotes 3, 1 y 7; la segunda columna es nula
K_COLS = [[0, 0, 0, 3, 6], [0, 0, 0, 0, 0], [0, 0, 0, 0, 1], [0, 7, 6, 0, 0]]
assert pivotes(K_COLS) == [(3, 0), (4, 2), (1, 3)] and es_preescalonada(K_COLS)

# el ejemplo del método de eliminación del libro (Sección 4.2.1): tres transformaciones de Tipo I en dos pasos
A_COLS = [[0, 2, 2], [1, -2, -8], [1, 2, -4]]
PASO_1 = [(1, 1, 2), (-1, 1, 3)]      # con el pivote de la primera columna: suma la 1 a la 2 y resta la 1 de la 3
PASO_2 = [(-1, 2, 3)]                 # con el pivote de la segunda columna: resta la 2 de la 3
A1_COLS = aplica(A_COLS, PASO_1)
A2_COLS = aplica(A1_COLS, PASO_2)
assert A1_COLS == [[0, 2, 2], [1, 0, -6], [1, 0, -6]] and A2_COLS == [[0, 2, 2], [1, 0, -6], [0, 0, 0]]   # los del libro
assert not es_preescalonada(A_COLS) and not es_preescalonada(A1_COLS) and es_preescalonada(A2_COLS)
assert pivotes(A_COLS)[0] == (1, 0) and pivotes(A1_COLS)[:2] == [(1, 0), (0, 1)] and pivotes(A2_COLS) == [(1, 0), (0, 1)]
# cada número es el de la demostración: menos la componente que se anula, dividida por el pivote
assert all(l*A_COLS[0][1] == -A_COLS[j-1][1] for l, i, j in PASO_1) and PASO_2[0][0]*A1_COLS[1][0] == -A1_COLS[2][0]

# la transformación del paso de inducción (Teorema 4.2.1), con la fracción grande
T_IND = r"\OEsu{-\dfrac{\eleMM{A}{r}{j}}{\eleMM{A}{r}{q}}}{q}{j}"


def tau_induccion(font_size=60):
    """16 glifos: tau 0, [ 1, ( 2, - 3, a 4, r 5, j 6, raya 7, a 8, r 9, q 10, ) 11, q 12, + 13, j 14, ] 15. Todo
    celeste, la fracción amarilla (es el número de la transformación) y su denominador, el pivote, verde."""
    m = MathTex(T_IND, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 16, (m.tex_string, len(m[0]))
    m[0].set_color(COLOR_TAU)
    m[0][3:8].set_color(COLOR_ESCALAR)
    m[0][8:11].set_color(COLOR_PIVOTE)
    m.fraccion, m.pivote = VGroup(*m[0][3:11]), VGroup(*m[0][8:11])
    return m


def esquema_eliminacion(y, escala=0.7, font_size=52, x=0, buff=0.3):
    """El ejemplo del libro entero: la matriz, la flecha del primer paso (dos transformaciones, con los detalles
    apilados), la matriz que resulta, la flecha del segundo paso y la matriz pre-escalonada. Los pivotes de la segunda
    y la tercera matriz, ya en verde; los de la primera se pintan cuando la voz los nombra (o con pinta_pivotes)."""
    M0, M1, M2 = [matriz(c, escala=escala) for c in (A_COLS, A1_COLS, A2_COLS)]
    comp(M1, 1, 0).set_color(COLOR_PIVOTE)
    pinta_pivotes(M2, A2_COLS)
    f1 = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2)], font_size=font_size)
    f1.bloques[1][2:4].set_color(COLOR_ESCALAR)   # el número -1 son dos glifos
    f2 = flecha_su(*PASO_2[0], font_size=font_size, nl=2)
    esquema([M0, f1, M1, f2, M2], y, buff=buff, x=x)
    return M0, f1, M1, f2, M2

COLOR_MB = PURPLE_A     # la matriz B, morado (colores de la tanda de las lecciones 3 a 5)
COLOR_K = WHITE         # las formas pre-escalonadas K y K': blancas (resultado de la eliminación)
RG = tr(r"\operatorname{rg}", r"\operatorname{rank}")   # el nombre del rango, como cada edición del libro
NRG = len(tr("rg", "rank"))                             # y su número de glifos


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas (L05-V03)."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


def producto(A_cols, B_cols):
    """Las columnas del producto: la primera matriz por cada columna de la segunda (L05-V03)."""
    return [por(A_cols, b) for b in B_cols]


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def viaja(escena, go, gd, pares, aparecen=(), arco=0, run_time=1.0, extra=(), todos=True):
    """Una fórmula nace de otra, glifo a glifo (L05-V03): pares = [(glifo de origen, glifo de destino)] (índices de go y
    gd); los glifos de `aparecen` surgen. Si dos glifos de origen van al mismo destino, el segundo viaja como copia y se
    retira. Con todos=True comprueba que cada glifo del destino tiene origen o aparece."""
    cubiertos = sorted({j for _, j in pares} | set(aparecen))
    assert not todos or cubiertos == list(range(len(gd))), (cubiertos, len(gd))
    vistos, sobran, anims = set(), [], []
    for i, j in pares:
        if j in vistos:
            viajero = go[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, gd[j].copy(), path_arc=arco))
        else:
            vistos.add(j); anims.append(TransformFromCopy(go[i], gd[j], path_arc=arco))
    escena.play(*anims, *[FadeIn(gd[j]) for j in aparecen], *extra, run_time=run_time)
    escena.remove(*sobran)


def entero(escena, m):
    """Tras nacer glifo a glifo, la fórmula m (una MathTex) vuelve a estar en la escena como un solo objeto (L05-V03)."""
    escena.remove(*m[0]); escena.add(m)


def intercambia(cols, i, j):
    """Intercambia las columnas i y j (índices desde 1, como en el libro). Devuelve las columnas nuevas."""
    nuevas = [list(c) for c in cols]
    nuevas[i-1], nuevas[j-1] = nuevas[j-1], nuevas[i-1]
    return nuevas


def flecha_sec(prima=False, font_size=60):
    """La flecha de un esquema con una secuencia genérica encima: tau_1 ... tau_k (7 glifos) o, con primas,
    tau'_1 ... tau'_p (9 glifos). Atributos `op` y `punta`, como flecha_tau."""
    if prima:
        return flecha_tau(r"\OEg[1][']\cdots\OEg[p][']", {k: COLOR_TAU for k in range(9)}, 9, font_size)
    return flecha_tau(r"\OEg[1]\cdots\OEg[k]", {k: COLOR_TAU for k in range(7)}, 7, font_size)


def franja_tramo(izq, der, y, alto, color=COLOR_PIVOTE, margen=0.1):
    """Franja translúcida horizontal a la altura y, del borde izquierdo de `izq` al derecho de `der`: una fila a
    través de varios objetos (los sumandos de una combinación lineal)."""
    x0, x1 = izq.get_left()[0] - margen, der.get_right()[0] + margen
    return Rectangle(width=x1 - x0, height=alto, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([(x0 + x1)/2, y, 0])


def esq_vector(comps, escala=0.85, v_buff=0.7):
    """El esquema de un vector columna cualquiera, entre paréntesis: sus componentes son fórmulas."""
    m = Matrix([[c] for c in comps], left_bracket="(", right_bracket=")", v_buff=v_buff,
               element_to_mobject_config={"tex_template": myTemplate})
    return m.scale(escala)


# escena 2: dos formas pre-escalonadas de la matriz del método de eliminación de L04-V06
KA_COLS = A2_COLS                                                        # la que se obtuvo en L04-V06
KB_COLS = aplica(intercambia(A_COLS, 1, 2), [(-1, 1, 3), (-2, 2, 3)])    # intercambiando antes las columnas 1 y 2
assert KA_COLS == [[0, 2, 2], [1, 0, -6], [0, 0, 0]] and KB_COLS == [[1, -2, -8], [0, 2, 2], [0, 0, 0]]
assert es_preescalonada(KA_COLS) and es_preescalonada(KB_COLS) and KA_COLS != KB_COLS
assert pivotes(KA_COLS) == [(1, 0), (0, 1)] and pivotes(KB_COLS) == [(0, 0), (1, 1)]   # mismas filas, otras columnas

# escena 3: una matriz pre-escalonada (no escalonada) por un vector
K3_COLS = [[0, 2, 1, 3], [1, 0, 4, 2], [0, 0, 5, 1]]
B3 = [2, 0, 1]
R3 = por(K3_COLS, B3)
assert es_preescalonada(K3_COLS) and pivotes(K3_COLS) == [(1, 0), (0, 1), (2, 2)] and R3 == [0, 4, 7, 7]
assert pivotes([R3]) == [(1, 0)] and R3[1] == B3[0]*K3_COLS[0][1]   # el pivote del resultado: fila 2, dos por el pivote

# escena 4: el esquema de una matriz pre-escalonada cualquiera (P pivote, X un número cualquiera) y los coeficientes
_P, _X, _S = r"\blacksquare", r"\ast", r"\star"
ESQ_K = [["0", _P, "0", "0"],
         ["0", _X, "0", _P],
         [_P, "0", "0", "0"],
         [_X, _X, _P, "0"],
         [_X, _X, _X, _X]]
ESQ_B = [_S, "0", _S, "0"]                         # coeficientes: no nulos el primero y el tercero
ESQ_R = ["0", "0", r"\star\,\blacksquare", _X, _X]   # el resultado: su pivote, en la fila del pivote de la primera columna
_num = [[0 if x == "0" else 1 for x in col] for col in zip(*ESQ_K)]    # un ejemplo numérico con esa forma
assert es_preescalonada(_num) and pivotes(_num) == [(2, 0), (0, 1), (3, 2), (1, 3)]

# escena 5: la cadena de la Proposición 5.2.2 (glifos contados con tmp/glifos_L05-V08/glifos.py)
P1 = r"\MN{A}{E}=\Mat{K}"                       # 4
P2 = r"\MN{A}{E'}=\Mat{K'}"                     # 6
P3 = r"\Mat{A}=\Mat{K}\InvMat{E}"               # 6
P4 = r"\Mat{K'}=\Mat{K}\InvMat{E}\Mat{E'}"      # 9
P5 = r"\Mat{K}=\Mat{K'}\InvMat{E'}\Mat{E}"      # 9
K_P1 = {0: COLOR_MA, 1: COLOR_TAU}
K_P2 = {0: COLOR_MA, 1: COLOR_TAU, 2: COLOR_TAU}
K_P3 = {0: COLOR_MA, 3: COLOR_TAU, 4: COLOR_TAU, 5: COLOR_TAU}
K_P4 = {k: COLOR_TAU for k in range(4, 9)}
K_P5 = {k: COLOR_TAU for k in range(4, 9)}


def rango_de(letra="A", resto="", font_size=56, color=COLOR_MA):
    """rg(A) (o rank(A)), con la letra en su color; `resto` es lo que sigue (por ejemplo «=2»)."""
    m = tx(RG + rf"(\Mat{{{letra}}})" + resto, font_size=font_size)
    m[0][NRG + 1].set_color(color)
    return m

class L05_V08_RangoDeUnaMatriz(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        d_rg = rotulo2([r"\textbf{Rango}: número de pivotes", "de las formas pre-escalonadas de la matriz"],
                       [r"\textbf{Rank}: number of pivots", "of the pre-echelon forms of the matrix"], 44, WHITE).move_to([0, 0.6, 0])
        d_q = rotulo("¿Tienen todas el mismo número de pivotes?", "Do they all have the same number of pivots?", 44,
                     COLOR_ESCALAR).move_to([0, -1.6, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos el rango de una matriz: <bookmark mark='r'/> el número de pivotes de sus formas pre-escalonadas. <bookmark mark='p'/> Una matriz tiene muchas formas pre-escalonadas, así que antes demostraremos que todas tienen el mismo número de pivotes.""",
                                    """In this video we will define the rank of a matrix: <bookmark mark='r'/> the number of pivots of its pre-echelon forms. <bookmark mark='p'/> A matrix has many pre-echelon forms, so first we will prove that they all have the same number of pivots.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_rg), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(d_q), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos formas pre-escalonadas", "Two pre-echelon forms"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E2 = 0.7
        A1, f1, KA = matriz(A_COLS, escala=E2), flecha_sec(), matriz(KA_COLS, escala=E2)
        A2, f2, KB = matriz(A_COLS, escala=E2), flecha_sec(prima=True), pinta_pivotes(matriz(KB_COLS, escala=E2), KB_COLS)
        esquema([A1, f1, KA], 1.2, buff=0.35, x=-2.2)
        esquema([A2, f2, KB], -1.8, buff=0.35, x=-2.2)
        A2.set_x(A1.get_x()); f2.set_x(f1.get_x()); KB.align_to(KA, LEFT)   # las dos filas, alineadas
        pA, pB = [comp(KA, i, j) for i, j in pivotes(KA_COLS)], [comp(KB, i, j) for i, j in pivotes(KB_COLS)]
        n1 = rotulo2(["2 pivotes", "en las filas 1 y 2"], ["2 pivots", "in rows 1 and 2"], 38, WHITE).move_to([4.5, 1.2, 0])
        n2 = rotulo2(["2 pivotes", "en las filas 1 y 2"], ["2 pivots", "in rows 1 and 2"], 38, WHITE).move_to([4.5, -1.8, 0])
        
        with self.voiceover(text=tr("""Tomemos esta matriz. Con el método de eliminación, <bookmark mark='f'/> aplicando transformaciones elementales a sus columnas, <bookmark mark='k'/> llegamos a esta forma pre-escalonada.""",
                                    """Take this matrix. With the elimination method, <bookmark mark='f'/> applying elementary operations to its columns, <bookmark mark='k'/> we reach this pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A1), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f1), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(FadeIn(KA), run_time=0.6)
        self.wait(0.6)
        
        # recuerdo de L04-V06: pivote y matriz pre-escalonada
        with self.voiceover(text=tr("""Recuerde que el pivote de una columna <bookmark mark='p'/> es su primera componente no nula. Una matriz es pre-escalonada <bookmark mark='d'/> si a la derecha de cada pivote solo hay ceros. <bookmark mark='n'/> Esta tiene dos pivotes.""",
                                    """Recall that the pivot of a column <bookmark mark='p'/> is its first nonzero component. A matrix is pre-echelon <bookmark mark='d'/> if there are only zeros to the right of each pivot. <bookmark mark='n'/> This one has two pivots.""")) as tracker:
            self.wait_until_bookmark("p")
            for e in pA:
                nombra_pivote(self, e)
            self.wait_until_bookmark("d")
            fr = [franja_derecha(KA, i, j) for i, j in pivotes(KA_COLS)]
            self.play(*[FadeIn(f) for f in fr], run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(*[FadeOut(f) for f in fr], FadeIn(n1[0]), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pero el resultado depende de las transformaciones elegidas. Si antes de eliminar <bookmark mark='i'/> intercambiamos las dos primeras columnas, <bookmark mark='k'/> llegamos a otra forma pre-escalonada.""",
                                    """But the result depends on the operations we choose. If before eliminating <bookmark mark='i'/> we interchange the first two columns, <bookmark mark='k'/> we reach another pre-echelon form.""")) as tracker:
            self.play(FadeIn(A2), run_time=0.6)
            self.wait_until_bookmark("i")
            fi = [franja_columna(A2, 0), franja_columna(A2, 1)]
            self.play(*[FadeIn(f) for f in fi], FadeIn(f2), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*[FadeOut(f) for f in fi], FadeIn(KB), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos matrices son distintas, <bookmark mark='n'/> pero las dos tienen dos pivotes. <bookmark mark='f'/> Y en las dos, los pivotes están en las mismas filas: la primera y la segunda.""",
                                    """The two matrices are different, <bookmark mark='n'/> but both have two pivots. <bookmark mark='f'/> And in both, the pivots are in the same rows: the first and the second.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(n2[0]), run_time=0.4)
            antes = destaca(self, [*pA, *pB], factor=1.4)
            self.wait(0.8)
            suelta(self, [*pA, *pB], antes)
            self.wait_until_bookmark("f")
            ff = [franja_fila(M, i, COLOR_PIVOTE) for M in (KA, KB) for i in (0, 1)]
            self.play(*[FadeIn(f) for f in ff], FadeIn(n1[1]), FadeIn(n2[1]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre con las formas pre-escalonadas de cualquier matriz.""",
                                    """We are going to prove that this happens with the pre-echelon forms of any matrix.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una matriz pre-escalonada por un vector", "A pre-echelon matrix times a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E3 = 0.8
        K = pinta_pivotes(matriz(K3_COLS, escala=E3, h_buff=0.85), K3_COLS)
        b = vector_col(B3, COLOR_ESCALAR, E3)
        ig1, ig2 = tx("=", font_size=44), tx("=", font_size=44)
        coef = [tx(str(x), COLOR_ESCALAR, 44) for x in B3]
        cols = [vector_col(c, WHITE, E3) for c in K3_COLS]
        for (i, j), v in zip(pivotes(K3_COLS), cols):
            v.get_entries()[i].set_color(COLOR_PIVOTE)
        mas = [tx("+", font_size=44), tx("+", font_size=44)]
        res = vector_col(R3, WHITE, E3)
        res.get_entries()[1].set_color(COLOR_PIVOTE)
        sumandos = [VGroup(c, v).arrange(RIGHT, buff=0.1) for c, v in zip(coef, cols)]
        fila = VGroup(VGroup(K, b).arrange(RIGHT, buff=0.15), ig1, sumandos[0], mas[0], sumandos[1], mas[1], sumandos[2], ig2,
                      res).arrange(RIGHT, buff=0.25)
        fila.scale_to_fit_width(min(fila.width, 13.0)).move_to([0, 0.35, 0])
        alto = 0.8*abs(K.get_rows()[0].get_y() - K.get_rows()[1].get_y())
        y2 = K.get_rows()[1].get_y()   # la segunda fila
        d_fin = rotulo("El pivote del resultado está en la misma fila que un pivote de la matriz",
                       "The pivot of the result is in the same row as a pivot of the matrix", 36, WHITE).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Para demostrarlo necesitamos un resultado sobre las matrices pre-escalonadas. Veámoslo primero en un ejemplo. <bookmark mark='k'/> Esta matriz es pre-escalonada, <bookmark mark='f'/> y cada uno de sus pivotes está en una fila distinta.""",
                                    """To prove it we need a result about pre-echelon matrices. Let us see it first in an example. <bookmark mark='k'/> This matrix is pre-echelon, <bookmark mark='f'/> and each of its pivots is in a different row.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K), run_time=0.6)
            self.wait_until_bookmark("f")
            ff = [franja_fila(K, i, COLOR_PIVOTE) for i, j in pivotes(K3_COLS)]
            for f in ff:
                self.play(FadeIn(f), run_time=0.35)
            self.wait(max(0.4, tracker.get_remaining_duration()))
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Multipliquémosla <bookmark mark='b'/> por este vector. El producto es una combinación lineal de las columnas de la matriz: <bookmark mark='u'/> dos veces la primera, <bookmark mark='d'/> cero veces la segunda <bookmark mark='t'/> y una vez la tercera.""",
                                    """Let us multiply it <bookmark mark='b'/> by this vector. The product is a linear combination of the columns of the matrix: <bookmark mark='u'/> two times the first, <bookmark mark='d'/> zero times the second, <bookmark mark='t'/> and one time the third.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(b), run_time=0.5)
            for n, marca in enumerate("udt"):
                self.wait_until_bookmark(marca)
                self.play(*([FadeIn(ig1)] if n == 0 else [FadeIn(mas[n-1])]),
                          TransformFromCopy(b.get_entries()[n], coef[n]), FadeIn(cols[n].get_brackets()),
                          TransformFromCopy(K.get_columns()[n], cols[n].get_entries()), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda columna está multiplicada por cero, <bookmark mark='z'/> así que no cuenta.""",
                                    """The second column is multiplied by zero, <bookmark mark='z'/> so it does not count.""")) as tracker:
            antes = destaca(self, [coef[1]], factor=1.5)
            self.wait_until_bookmark("z")
            suelta(self, [coef[1]], antes)
            self.play(sumandos[1].animate.set_opacity(0.3), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""De las otras dos, la primera <bookmark mark='p'/> tiene el pivote más arriba: en la segunda fila.""",
                                    """Of the other two, the first <bookmark mark='p'/> has the highest pivot: in the second row.""")) as tracker:
            self.wait_until_bookmark("p")
            piv = [cols[0].get_entries()[1]]
            ft = franja_tramo(cols[0], cols[2], y2, alto)
            self.play(FadeIn(ft), run_time=0.4)
            antes = destaca(self, piv, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, piv, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por encima de esa fila, <bookmark mark='c'/> las dos columnas tienen ceros. <bookmark mark='r'/> Y en esa fila, solo la primera tiene un número distinto de cero: su pivote.""",
                                    """Above that row, <bookmark mark='c'/> both columns have zeros. <bookmark mark='r'/> And in that row, only the first has a nonzero number: its pivot.""")) as tracker:
            self.wait_until_bookmark("c")
            arriba = [cols[0].get_entries()[0], cols[2].get_entries()[0]]
            antes = senala(self, arriba)
            self.wait_until_bookmark("r")
            suelta(self, arriba, antes)
            cero = [cols[2].get_entries()[1]]
            antes_p, antes_c = destaca(self, piv, factor=1.4), senala(self, cero)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [*piv, *cero], [*antes_p, *antes_c])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por eso el resultado <bookmark mark='a'/> empieza con un cero, <bookmark mark='b'/> y su primera componente no nula está en la segunda fila: es dos por el pivote.""",
                                    """That is why the result <bookmark mark='a'/> starts with a zero, <bookmark mark='b'/> and its first nonzero component is in the second row: it is two times the pivot.""")) as tracker:
            self.play(FadeIn(ig2), FadeIn(res.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(res.get_entries()[0]), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(TransformFromCopy(VGroup(coef[0], cols[0].get_entries()[1]), res.get_entries()[1]), run_time=0.7)
            self.play(FadeIn(res.get_entries()[2]), FadeIn(res.get_entries()[3]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El pivote del resultado <bookmark mark='f'/> está en la misma fila que un pivote de la matriz.""",
                                    """The pivot of the result <bookmark mark='f'/> is in the same row as a pivot of the matrix.""")) as tracker:
            antes = destaca(self, [res.get_entries()[1]], factor=1.4)
            self.wait_until_bookmark("f")
            suelta(self, [res.get_entries()[1]], antes)
            fk, fres = franja_fila(K, 1, COLOR_PIVOTE), franja_tramo(res, res, y2, alto, margen=0.0)
            self.play(FadeOut(ft), FadeIn(fk), FadeIn(fres), FadeIn(d_fin), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El caso general", "The general case"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # el enunciado, en dos líneas cortas (un Tex de más de unos 80 caracteres se parte solo y deja la segunda línea a la izquierda)
        L1 = Tex(tr("Si ", "If "), r"$\Mat{A}=\MN{K}{B}$", tr(" y ", " and "), r"$\Mat{K}$", tr(" es pre-escalonada,", " is pre-echelon,"),
                 tr(" el pivote de cada columna no nula de ", " the pivot of each nonzero column of "), r"$\Mat{A}$",
                 tex_template=myTemplate, font_size=36)
        L2 = Tex(tr("está en la misma fila que un pivote de ", "is in the same row as a pivot of "), r"$\Mat{K}$",
                 tex_template=myTemplate, font_size=36)
        assert len(L1[1]) == 4 and len(L1[3]) == 1 and len(L1[6]) == 1 and len(L2[1]) == 1
        L1[1][0].set_color(COLOR_MA); L1[1][3].set_color(COLOR_MB); L1[6].set_color(COLOR_MA)
        enun = VGroup(L1, L2).arrange(DOWN, buff=0.2).move_to([0, 2.2, 0])
        assert L1.height < 0.6 and enun.width < 12.8, (L1.height, enun.width)   # ninguna línea se ha partido
        si, entonces = VGroup(*L1[:5]), VGroup(*L1[5:], L2)   # la hipótesis y la conclusión
        ESC = 0.8
        S, V, R = esq_matriz(ESQ_K, ESC, h_buff=0.85), esq_vector(ESQ_B, ESC), esq_vector(ESQ_R, ESC)
        ig = tx("=", font_size=44)
        VGroup(VGroup(S, V).arrange(RIGHT, buff=0.15), ig, R).arrange(RIGHT, buff=0.3).move_to([-3.2, -0.6, 0])
        NF, NC = len(ESQ_K), len(ESQ_K[0])
        cel = {(i, j): S.get_rows()[i][j] for i in range(NF) for j in range(NC)}
        for (i, j), c in cel.items():
            c.set_color(COLOR_PIVOTE if ESQ_K[i][j] == _P else GRAY_B if ESQ_K[i][j] == _X else WHITE)
        cv, cr = V.get_entries(), R.get_entries()
        for k, x in enumerate(ESQ_B):
            cv[k].set_color(COLOR_ESCALAR if x == _S else WHITE)
        assert len(cr[2][0]) == 2
        cr[2][0][0].set_color(COLOR_ESCALAR); cr[2][0][1].set_color(COLOR_PIVOTE); cr[3].set_color(GRAY_B); cr[4].set_color(GRAY_B)
        lK = tx(r"\Mat{K}", COLOR_K, 40).next_to(S, DOWN, buff=0.25)
        lB = colorea(tx(r"\VectC{B}{j}", font_size=40), {0: COLOR_MB}, 3).next_to(V, DOWN, buff=0.25).set_y(lK.get_y())
        lA = colorea(tx(r"\VectC{A}{j}", font_size=40), {0: COLOR_MA}, 3).next_to(R, DOWN, buff=0.25).set_y(lK.get_y())
        QUEDAN, FUERA, Q, FP = [0, 2], [1, 3], 0, 2    # columnas con coeficiente no nulo, las demás, la elegida y la fila de su pivote
        assert all((ESQ_B[j] == _S) == (j in QUEDAN) for j in range(NC)) and ESQ_K[FP][Q] == _P
        assert all(ESQ_K[i][j] == "0" for i in range(FP) for j in QUEDAN) and ESQ_K[FP][2] == "0"   # lo que dice el argumento
        XD = 3.5   # centro de la mitad derecha (la marca de autoría ocupa el borde, desde x = 6,75)
        pasos = [rotulo(r"combinación lineal de las columnas de $\Mat{K}$", r"linear combination of the columns of $\Mat{K}$", 32),
                 rotulo("las multiplicadas por 0 no cuentan", "those multiplied by 0 do not count", 32),
                 rotulo("de las demás, la del pivote más arriba", "of the others: the highest pivot", 32),
                 rotulo("por encima de esa fila: ceros", "above that row: zeros", 32),
                 rotulo("en esa fila: solo su pivote", "in that row: only its pivot", 32)]
        for k, p in enumerate(pasos):
            p.move_to([XD, 0.9 - 0.75*k, 0])
            assert p.width < 6.0, (k, p.width)
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        ancho_col, alto_fila = 0.8*(xs[1] - xs[0]), 0.8*(ys[0] - ys[1])
        
        with self.voiceover(text=tr("""Veamos ahora que esto ocurre siempre. <bookmark mark='e'/> Tomemos una matriz que es el producto de una matriz pre-escalonada por otra. <bookmark mark='p'/> El pivote de cada una de sus columnas no nulas está en la misma fila que un pivote de la matriz pre-escalonada.""",
                                    """Let us now see that this always happens. <bookmark mark='e'/> Take a matrix that is the product of a pre-echelon matrix by another matrix. <bookmark mark='p'/> The pivot of each of its nonzero columns is in the same row as a pivot of the pre-echelon matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(si), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(entonces), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cada columna del producto <bookmark mark='c'/> es la matriz pre-escalonada por una columna de la segunda matriz. <bookmark mark='l'/> Es, por tanto, una combinación lineal de las columnas de la matriz pre-escalonada.""",
                                    """Each column of the product <bookmark mark='c'/> is the pre-echelon matrix times a column of the second matrix. <bookmark mark='l'/> So it is a linear combination of the columns of the pre-echelon matrix.""")) as tracker:
            self.play(FadeIn(R.get_brackets()), FadeIn(lA), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(ig), FadeIn(S), FadeIn(lK), FadeIn(V), FadeIn(lB), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(FadeIn(pasos[0]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En este esquema, <bookmark mark='p'/> los cuadrados son los pivotes, <bookmark mark='e'/> las estrellas son números distintos de cero, <bookmark mark='a'/> y los asteriscos, números cualesquiera.""",
                                    """In this diagram, <bookmark mark='p'/> the squares are the pivots, <bookmark mark='e'/> the stars are nonzero numbers, <bookmark mark='a'/> and the asterisks are any numbers.""")) as tracker:
            grupos = {"p": [c for (i, j), c in cel.items() if ESQ_K[i][j] == _P],
                      "e": [cv[k] for k, x in enumerate(ESQ_B) if x == _S],
                      "a": [c for (i, j), c in cel.items() if ESQ_K[i][j] == _X]}
            for marca, g in grupos.items():
                self.wait_until_bookmark(marca)
                antes = destaca(self, g, factor=1.4)
                self.wait(0.6)
                suelta(self, g, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las columnas multiplicadas por cero <bookmark mark='z'/> no cuentan, y si la matriz tuviera columnas nulas, tampoco contarían.""",
                                    """The columns multiplied by zero <bookmark mark='z'/> do not count, and if the matrix had zero columns, they would not count either.""")) as tracker:
            ceros_b = [cv[j] for j in FUERA]
            antes = senala(self, ceros_b)
            self.wait_until_bookmark("z")
            suelta(self, ceros_b, antes)
            self.play(*[cel[(i, j)].animate.set_opacity(0.25) for i in range(NF) for j in FUERA],
                      *[cv[j].animate.set_opacity(0.25) for j in FUERA], FadeIn(pasos[1]), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""De las que quedan, elegimos <bookmark mark='p'/> la que tiene el pivote más arriba. Solo hay una, porque en una matriz pre-escalonada cada pivote está en una fila distinta.""",
                                    """Of the remaining ones, we choose <bookmark mark='p'/> the one with the highest pivot. There is only one, because in a pre-echelon matrix each pivot is in a different row.""")) as tracker:
            self.wait_until_bookmark("p")
            fq = Rectangle(width=ancho_col, height=S.get_brackets()[0].height, stroke_width=0, fill_color=GRAY_B,
                           fill_opacity=0.25).move_to([xs[Q], S.get_y(), 0])
            self.play(FadeIn(fq), FadeIn(pasos[2]), run_time=0.5)
            antes = destaca(self, [cel[(FP, Q)]], factor=1.4)
            self.wait(0.6)
            suelta(self, [cel[(FP, Q)]], antes)
            ffila = Rectangle(width=S.get_brackets()[1].get_x() - S.get_brackets()[0].get_x(), height=alto_fila, stroke_width=0,
                              fill_color=COLOR_PIVOTE, fill_opacity=0.25).move_to([S.get_x(), ys[FP], 0])
            self.play(FadeOut(fq), FadeIn(ffila), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por encima de esa fila, <bookmark mark='c'/> las columnas que quedan solo tienen ceros, porque sus pivotes están más abajo. <bookmark mark='r'/> Así que la combinación lineal también tiene ceros.""",
                                    """Above that row, <bookmark mark='c'/> the remaining columns have only zeros, because their pivots are further down. <bookmark mark='r'/> So the linear combination has zeros there too.""")) as tracker:
            self.wait_until_bookmark("c")
            arriba = [cel[(i, j)] for i in range(FP) for j in QUEDAN]
            self.play(FadeIn(pasos[3]), run_time=0.4)
            antes = senala(self, arriba)
            self.wait_until_bookmark("r")
            suelta(self, arriba, antes)
            self.play(*[FadeIn(cr[i]) for i in range(FP)], run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En esa fila, <bookmark mark='o'/> las demás columnas tienen un cero, <bookmark mark='p'/> y la elegida tiene su pivote. <bookmark mark='r'/> Ahí la combinación lineal vale el pivote por un número distinto de cero.""",
                                    """In that row, <bookmark mark='o'/> the other columns have a zero, <bookmark mark='p'/> and the chosen one has its pivot. <bookmark mark='r'/> There the linear combination is the pivot times a nonzero number.""")) as tracker:
            self.wait_until_bookmark("o")
            otros = [cel[(FP, j)] for j in QUEDAN if j != Q]
            antes = senala(self, otros)
            self.wait_until_bookmark("p")
            suelta(self, otros, antes)
            antes = destaca(self, [cel[(FP, Q)]], factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, [cel[(FP, Q)]], antes)
            self.play(TransformFromCopy(cv[Q], cr[FP][0][0]), TransformFromCopy(cel[(FP, Q)], cr[FP][0][1]), FadeIn(pasos[4]), run_time=0.8)
            self.remove(cr[FP][0][0], cr[FP][0][1]); self.add(cr[FP])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esa es la primera componente no nula de la columna del producto, <bookmark mark='f'/> es decir, su pivote. Y está en la misma fila que un pivote de la matriz pre-escalonada.""",
                                    """That is the first nonzero component of the column of the product, <bookmark mark='f'/> that is, its pivot. And it is in the same row as a pivot of the pre-echelon matrix.""")) as tracker:
            self.play(*[FadeIn(cr[i]) for i in range(FP + 1, NF)], run_time=0.5)
            self.wait_until_bookmark("f")
            fres = franja_tramo(R, R, ys[FP], alto_fila, margen=0.0)
            self.play(FadeIn(fres), run_time=0.4)
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El mismo número de pivotes", "The same number of pivots"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XI, XD, FS = -3.4, 3.4, 50
        p1 = colorea(tx(P1, font_size=FS), K_P1, 4).move_to([XI, 2.2, 0])
        p2 = colorea(tx(P2, font_size=FS), K_P2, 6).move_to([XD, 2.2, 0])
        p3 = colorea(tx(P3, font_size=FS), K_P3, 6).move_to([XI, 0.25, 0])
        p4 = colorea(tx(P4, font_size=FS), K_P4, 9).move_to([XD, 0.25, 0])
        p5 = colorea(tx(P5, font_size=FS), K_P5, 9).move_to([0, -1.55, 0])
        rE1 = Tex(r"$\Mat{E}$", tr(": producto de matrices elementales", ": a product of elementary matrices"),
                  tex_template=myTemplate, font_size=28).set_color(GRAY_A).move_to([XI, 1.5, 0])
        rE2 = Tex(r"$\Mat{E'}$", tr(": producto de matrices elementales", ": a product of elementary matrices"),
                  tex_template=myTemplate, font_size=28).set_color(GRAY_A).move_to([XD, 1.5, 0])
        rE1[0].set_color(COLOR_TAU); rE2[0].set_color(COLOR_TAU)
        rInv = rotulo("(invertible)", "(invertible)", 28).move_to([XI, 1.08, 0])
        rInv2 = rotulo("(invertible)", "(invertible)", 28).move_to([XD, 1.08, 0])
        R1 = Tex(tr("cada pivote de ", "each pivot of "), r"$\Mat{K'}$", tr(" está en la misma fila que un pivote de ", " is in the same row as a pivot of "),
                 r"$\Mat{K}$", tex_template=myTemplate, font_size=34).set_color(GRAY_A).move_to([0, -0.7, 0])
        R2 = Tex(tr("cada pivote de ", "each pivot of "), r"$\Mat{K}$", tr(" está en la misma fila que un pivote de ", " is in the same row as a pivot of "),
                 r"$\Mat{K'}$", tex_template=myTemplate, font_size=34).set_color(GRAY_A).move_to([0, -2.3, 0])
        FIN = rotulo("Las formas pre-escalonadas de una matriz tienen el mismo número de pivotes",
                     "The pre-echelon forms of a matrix have the same number of pivots", 36, WHITE).move_to([0, -3.2, 0])
        FIN.scale_to_fit_width(min(FIN.width, 12.6))
        
        with self.voiceover(text=tr("""Volvamos a las formas pre-escalonadas de una matriz. Pre-escalonarla es aplicarle una secuencia de transformaciones elementales. <bookmark mark='e'/> Eso equivale a multiplicarla por la derecha por un producto de matrices elementales, <bookmark mark='i'/> que es una matriz invertible.""",
                                    """Let us go back to the pre-echelon forms of a matrix. Reducing it to pre-echelon form means applying a sequence of elementary operations. <bookmark mark='e'/> That amounts to multiplying it on the right by a product of elementary matrices, <bookmark mark='i'/> which is an invertible matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(p1), run_time=0.6)
            antes = destaca(self, [p1[0][1]], factor=1.35)
            self.play(FadeIn(rE1), run_time=0.5)
            suelta(self, [p1[0][1]], antes)
            self.wait_until_bookmark("i")
            self.play(FadeIn(rInv), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con otra secuencia <bookmark mark='o'/> se obtiene otra matriz invertible y otra forma pre-escalonada.""",
                                    """With another sequence <bookmark mark='o'/> we get another invertible matrix and another pre-echelon form.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(p2), FadeIn(rE2), FadeIn(rInv2), run_time=0.7)
        self.wait(0.8)
        
        # de AE = K, multiplicando por la inversa de E por la derecha: A = K E^-1
        with self.voiceover(text=tr("""De la primera igualdad, multiplicando por la inversa, <bookmark mark='d'/> despejamos la matriz inicial.""",
                                    """From the first equality, multiplying by the inverse, <bookmark mark='d'/> we solve for the initial matrix.""")) as tracker:
            antes = destaca(self, [p1], factor=1.15)
            self.wait_until_bookmark("d")
            suelta(self, [p1], antes)
            viaja(self, p1[0], p3[0], [(0, 0), (2, 1), (3, 2), (1, 3)], [4, 5], arco=-PI/2, run_time=1.2)
        entero(self, p3)
        self.wait(0.8)
        
        # se sustituye en K' = A E': K' = K E^-1 E'
        with self.voiceover(text=tr("""Y al sustituirla <bookmark mark='s'/> en la segunda igualdad, <bookmark mark='q'/> la segunda forma pre-escalonada queda escrita como la primera, multiplicada por otra matriz.""",
                                    """And substituting it <bookmark mark='s'/> into the second equality, <bookmark mark='q'/> the second pre-echelon form is written as the first one, multiplied by another matrix.""")) as tracker:
            antes = destaca(self, [p3[0][0]], factor=1.35)
            self.wait_until_bookmark("s")
            suelta(self, [p3[0][0]], antes)
            antes = destaca(self, [p2[0][0]], factor=1.35)
            viaja(self, p2[0], p4[0], [(4, 0), (5, 1), (3, 2), (1, 7), (2, 8)], arco=-PI/3, run_time=1.0, todos=False)
            suelta(self, [p2[0][0]], antes)
            self.wait_until_bookmark("q")
            viaja(self, p3[0], p4[0], [(2, 3), (3, 4), (4, 5), (5, 6)], run_time=1.1, todos=False)
        entero(self, p4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por el resultado anterior, <bookmark mark='r'/> cada pivote de la segunda forma está en la misma fila que un pivote de la primera.""",
                                    """By the previous result, <bookmark mark='r'/> each pivot of the second form is in the same row as a pivot of the first.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(R1), run_time=0.5)
            ks = [VGroup(p4[0][0], p4[0][1]), p4[0][3]]
            antes = destaca(self, ks, factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ks, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cambiando los papeles de las dos formas, <bookmark mark='c'/> el mismo argumento dice que cada pivote de la primera está en la misma fila que un pivote de la segunda.""",
                                    """Swapping the roles of the two forms, <bookmark mark='c'/> the same argument says that each pivot of the first is in the same row as a pivot of the second.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(p5), run_time=0.7)
            self.play(FadeIn(R2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, las dos formas tienen sus pivotes en las mismas filas. <bookmark mark='n'/> Y como en cada una los pivotes están en filas distintas, las dos tienen el mismo número de pivotes.""",
                                    """So the two forms have their pivots in the same rows. <bookmark mark='n'/> And since in each one the pivots are in different rows, both have the same number of pivots.""")) as tracker:
            rs = [R1, R2]
            self.play(*[r.animate.set_color(WHITE) for r in rs], run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(FIN), run_time=0.6)
            self.play(Create(marco(FIN, buff=0.15)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El rango de una matriz", "The rank of a matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        d_rg = rotulo2([r"\textbf{Rango} de una matriz: número de pivotes", "de cualquiera de sus formas pre-escalonadas"],
                       [r"\textbf{Rank} of a matrix: the number of pivots", "of any of its pre-echelon forms"], 38, WHITE).move_to([-1.6, 2.2, 0])
        d_rg[0].set_color(COLOR_ESCALAR)
        f_rg = rango_de("A", "", 60).move_to([5.0, 2.2, 0])
        E6 = 0.7
        A, fl, K = matriz(A_COLS, escala=E6), flecha_sec(), pinta_pivotes(matriz(KA_COLS, escala=E6), KA_COLS)
        esquema([A, fl, K], -0.2, buff=0.35, x=-2.6)
        f_2 = rango_de("A", "=2", 56).move_to([4.3, -0.2, 0])
        piv = [comp(K, i, j) for i, j in pivotes(KA_COLS)]
        d_col = rotulo("Rango: número de columnas no nulas de cualquier forma pre-escalonada",
                       "Rank: the number of nonzero columns of any pre-echelon form", 34).move_to([0, -2.1, 0])
        MENOR = RG + r"(\Mat{A})\le"
        c1 = Tex("$" + MENOR + "$", tr(" número de columnas de ", " number of columns of "), r"$\Mat{A}$", tex_template=myTemplate, font_size=42).move_to([0, 0.6, 0])
        c2 = Tex("$" + MENOR + "$", tr(" número de filas de ", " number of rows of "), r"$\Mat{A}$", tex_template=myTemplate, font_size=42).move_to([0, -0.5, 0])
        for c in (c1, c2):
            assert len(c[0]) == NRG + 4 and len(c[2]) == 1
            c[0][NRG + 1].set_color(COLOR_MA); c[2].set_color(COLOR_MA)
        c3 = rango_de("0", "=0", 50, WHITE).move_to([0, -1.6, 0])
        
        with self.voiceover(text=tr("""Todas las formas pre-escalonadas de una matriz tienen el mismo número de pivotes. <bookmark mark='d'/> A ese número lo llamamos rango de la matriz. <bookmark mark='n'/> Lo escribimos así.""",
                                    """All the pre-echelon forms of a matrix have the same number of pivots. <bookmark mark='d'/> That number is called the rank of the matrix. <bookmark mark='n'/> We write it like this.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("d")
            self.play(FadeIn(d_rg), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(f_rg), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La matriz del principio <bookmark mark='m'/> tiene rango dos, <bookmark mark='p'/> porque sus formas pre-escalonadas tienen dos pivotes.""",
                                    """The matrix from the beginning <bookmark mark='m'/> has rank two, <bookmark mark='p'/> because its pre-echelon forms have two pivots.""")) as tracker:
            self.play(FadeIn(A), FadeIn(fl), FadeIn(K), run_time=0.7)
            self.wait_until_bookmark("m")
            self.play(FadeIn(f_2), run_time=0.5)
            self.wait_until_bookmark("p")
            antes = destaca(self, piv, factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, piv, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna no nula tiene un pivote. <bookmark mark='c'/> Así que el rango es también el número de columnas no nulas de cualquier forma pre-escalonada.""",
                                    """Each nonzero column has one pivot. <bookmark mark='c'/> So the rank is also the number of nonzero columns of any pre-echelon form.""")) as tracker:
            fc = [franja_columna(K, j, COLOR_PIVOTE) for i, j in pivotes(KA_COLS)]
            for f in fc:
                self.play(FadeIn(f), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(FadeIn(d_col), run_time=0.6)
        self.wait(1.0)
        
        # tres consecuencias de la definición
        self.play(*[FadeOut(x) for x in (A, fl, K, f_2, d_col, *fc)], run_time=0.6)
        with self.voiceover(text=tr("""El rango no puede ser mayor que el número de columnas de la matriz, <bookmark mark='c'/> porque sus formas pre-escalonadas tienen tantas columnas como ella.""",
                                    """The rank cannot be greater than the number of columns of the matrix, <bookmark mark='c'/> because its pre-echelon forms have as many columns as the matrix.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(c1), run_time=0.6)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr("¿Puede el rango ser mayor que el número de filas?",
                                             "Can the rank be greater than the number of rows?"),
                               invitacion_voz=tr("Pause el vídeo y piense si el rango puede ser mayor que el número de filas de la matriz.",
                                                 "Pause the video and think whether the rank can be greater than the number of rows of the matrix."))
        
        with self.voiceover(text=tr("""El rango tampoco puede ser mayor que el número de filas, <bookmark mark='f'/> porque en una matriz pre-escalonada cada pivote está en una fila distinta.""",
                                    """The rank cannot be greater than the number of rows either, <bookmark mark='f'/> because in a pre-echelon matrix each pivot is in a different row.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(c2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el rango de una matriz nula <bookmark mark='z'/> es cero: una matriz nula ya es pre-escalonada y no tiene pivotes.""",
                                    """And the rank of a zero matrix <bookmark mark='z'/> is zero: a zero matrix is already pre-echelon and has no pivots.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(c3), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r1 = rotulo2(["Todas las formas pre-escalonadas de una matriz tienen", "el mismo número de pivotes, y en las mismas filas"],
                     ["All the pre-echelon forms of a matrix have", "the same number of pivots, in the same rows"], 38, WHITE).move_to([0, 1.9, 0])
        r2 = VGroup(rotulo(r"\textbf{Rango} de la matriz: ese número de pivotes", r"\textbf{Rank} of the matrix: that number of pivots", 40, COLOR_ESCALAR),
                    rango_de("A", "", 52)).arrange(RIGHT, buff=0.6).move_to([0, 0.3, 0])
        MENOR = RG + r"(\Mat{A})\le"
        r3 = Tex("$" + MENOR + "$", tr(" número de filas", " number of rows"), tex_template=myTemplate, font_size=42).move_to([0, -1.2, 0])
        r4 = Tex("$" + MENOR + "$", tr(" número de columnas", " number of columns"), tex_template=myTemplate, font_size=42).move_to([0, -2.1, 0])
        for r in (r3, r4):
            assert len(r[0]) == NRG + 4
            r[0][NRG + 1].set_color(COLOR_MA)
        
        with self.voiceover(text=tr("""Resumamos. Todas las formas pre-escalonadas de una matriz <bookmark mark='a'/> tienen el mismo número de pivotes, y en las mismas filas.""",
                                    """Let us sum up. All the pre-echelon forms of a matrix <bookmark mark='a'/> have the same number of pivots, in the same rows.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(r1), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ese número <bookmark mark='r'/> es el rango de la matriz.""",
                                    """That number <bookmark mark='r'/> is the rank of the matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r2), run_time=0.6)
            self.play(Create(marco(r2, buff=0.18)), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El rango no puede ser mayor <bookmark mark='f'/> que el número de filas <bookmark mark='c'/> ni que el número de columnas.""",
                                    """The rank cannot be greater <bookmark mark='f'/> than the number of rows <bookmark mark='c'/> or than the number of columns.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(r3), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r4), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos algunas propiedades del rango: entre ellas, que una matriz y su transpuesta tienen el mismo rango.""",
                                    """In the next video we will see some properties of the rank: among them, that a matrix and its transpose have the same rank.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V08_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V08_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        d_rg = rotulo2([r"\textbf{Rango}: número de pivotes", "de las formas pre-escalonadas de la matriz"],
                       [r"\textbf{Rank}: number of pivots", "of the pre-echelon forms of the matrix"], 44, WHITE).move_to([0, 0.6, 0])
        d_q = rotulo("¿Tienen todas el mismo número de pivotes?", "Do they all have the same number of pivots?", 44,
                     COLOR_ESCALAR).move_to([0, -1.6, 0])
        
        with self.voiceover(text=tr("""En este vídeo definiremos el rango de una matriz: <bookmark mark='r'/> el número de pivotes de sus formas pre-escalonadas. <bookmark mark='p'/> Una matriz tiene muchas formas pre-escalonadas, así que antes demostraremos que todas tienen el mismo número de pivotes.""",
                                    """In this video we will define the rank of a matrix: <bookmark mark='r'/> the number of pivots of its pre-echelon forms. <bookmark mark='p'/> A matrix has many pre-echelon forms, so first we will prove that they all have the same number of pivots.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_rg), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(d_q), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V08_E02_DosFormas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos formas pre-escalonadas", "Two pre-echelon forms"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E2 = 0.7
        A1, f1, KA = matriz(A_COLS, escala=E2), flecha_sec(), matriz(KA_COLS, escala=E2)
        A2, f2, KB = matriz(A_COLS, escala=E2), flecha_sec(prima=True), pinta_pivotes(matriz(KB_COLS, escala=E2), KB_COLS)
        esquema([A1, f1, KA], 1.2, buff=0.35, x=-2.2)
        esquema([A2, f2, KB], -1.8, buff=0.35, x=-2.2)
        A2.set_x(A1.get_x()); f2.set_x(f1.get_x()); KB.align_to(KA, LEFT)   # las dos filas, alineadas
        pA, pB = [comp(KA, i, j) for i, j in pivotes(KA_COLS)], [comp(KB, i, j) for i, j in pivotes(KB_COLS)]
        n1 = rotulo2(["2 pivotes", "en las filas 1 y 2"], ["2 pivots", "in rows 1 and 2"], 38, WHITE).move_to([4.5, 1.2, 0])
        n2 = rotulo2(["2 pivotes", "en las filas 1 y 2"], ["2 pivots", "in rows 1 and 2"], 38, WHITE).move_to([4.5, -1.8, 0])
        
        with self.voiceover(text=tr("""Tomemos esta matriz. Con el método de eliminación, <bookmark mark='f'/> aplicando transformaciones elementales a sus columnas, <bookmark mark='k'/> llegamos a esta forma pre-escalonada.""",
                                    """Take this matrix. With the elimination method, <bookmark mark='f'/> applying elementary operations to its columns, <bookmark mark='k'/> we reach this pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A1), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f1), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(FadeIn(KA), run_time=0.6)
        self.wait(0.6)
        
        # recuerdo de L04-V06: pivote y matriz pre-escalonada
        with self.voiceover(text=tr("""Recuerde que el pivote de una columna <bookmark mark='p'/> es su primera componente no nula. Una matriz es pre-escalonada <bookmark mark='d'/> si a la derecha de cada pivote solo hay ceros. <bookmark mark='n'/> Esta tiene dos pivotes.""",
                                    """Recall that the pivot of a column <bookmark mark='p'/> is its first nonzero component. A matrix is pre-echelon <bookmark mark='d'/> if there are only zeros to the right of each pivot. <bookmark mark='n'/> This one has two pivots.""")) as tracker:
            self.wait_until_bookmark("p")
            for e in pA:
                nombra_pivote(self, e)
            self.wait_until_bookmark("d")
            fr = [franja_derecha(KA, i, j) for i, j in pivotes(KA_COLS)]
            self.play(*[FadeIn(f) for f in fr], run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(*[FadeOut(f) for f in fr], FadeIn(n1[0]), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pero el resultado depende de las transformaciones elegidas. Si antes de eliminar <bookmark mark='i'/> intercambiamos las dos primeras columnas, <bookmark mark='k'/> llegamos a otra forma pre-escalonada.""",
                                    """But the result depends on the operations we choose. If before eliminating <bookmark mark='i'/> we interchange the first two columns, <bookmark mark='k'/> we reach another pre-echelon form.""")) as tracker:
            self.play(FadeIn(A2), run_time=0.6)
            self.wait_until_bookmark("i")
            fi = [franja_columna(A2, 0), franja_columna(A2, 1)]
            self.play(*[FadeIn(f) for f in fi], FadeIn(f2), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*[FadeOut(f) for f in fi], FadeIn(KB), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos matrices son distintas, <bookmark mark='n'/> pero las dos tienen dos pivotes. <bookmark mark='f'/> Y en las dos, los pivotes están en las mismas filas: la primera y la segunda.""",
                                    """The two matrices are different, <bookmark mark='n'/> but both have two pivots. <bookmark mark='f'/> And in both, the pivots are in the same rows: the first and the second.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(n2[0]), run_time=0.4)
            antes = destaca(self, [*pA, *pB], factor=1.4)
            self.wait(0.8)
            suelta(self, [*pA, *pB], antes)
            self.wait_until_bookmark("f")
            ff = [franja_fila(M, i, COLOR_PIVOTE) for M in (KA, KB) for i in (0, 1)]
            self.play(*[FadeIn(f) for f in ff], FadeIn(n1[1]), FadeIn(n2[1]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre con las formas pre-escalonadas de cualquier matriz.""",
                                    """We are going to prove that this happens with the pre-echelon forms of any matrix.""")) as tracker:
            pass
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V08_E03_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una matriz pre-escalonada por un vector", "A pre-echelon matrix times a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E3 = 0.8
        K = pinta_pivotes(matriz(K3_COLS, escala=E3, h_buff=0.85), K3_COLS)
        b = vector_col(B3, COLOR_ESCALAR, E3)
        ig1, ig2 = tx("=", font_size=44), tx("=", font_size=44)
        coef = [tx(str(x), COLOR_ESCALAR, 44) for x in B3]
        cols = [vector_col(c, WHITE, E3) for c in K3_COLS]
        for (i, j), v in zip(pivotes(K3_COLS), cols):
            v.get_entries()[i].set_color(COLOR_PIVOTE)
        mas = [tx("+", font_size=44), tx("+", font_size=44)]
        res = vector_col(R3, WHITE, E3)
        res.get_entries()[1].set_color(COLOR_PIVOTE)
        sumandos = [VGroup(c, v).arrange(RIGHT, buff=0.1) for c, v in zip(coef, cols)]
        fila = VGroup(VGroup(K, b).arrange(RIGHT, buff=0.15), ig1, sumandos[0], mas[0], sumandos[1], mas[1], sumandos[2], ig2,
                      res).arrange(RIGHT, buff=0.25)
        fila.scale_to_fit_width(min(fila.width, 13.0)).move_to([0, 0.35, 0])
        alto = 0.8*abs(K.get_rows()[0].get_y() - K.get_rows()[1].get_y())
        y2 = K.get_rows()[1].get_y()   # la segunda fila
        d_fin = rotulo("El pivote del resultado está en la misma fila que un pivote de la matriz",
                       "The pivot of the result is in the same row as a pivot of the matrix", 36, WHITE).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Para demostrarlo necesitamos un resultado sobre las matrices pre-escalonadas. Veámoslo primero en un ejemplo. <bookmark mark='k'/> Esta matriz es pre-escalonada, <bookmark mark='f'/> y cada uno de sus pivotes está en una fila distinta.""",
                                    """To prove it we need a result about pre-echelon matrices. Let us see it first in an example. <bookmark mark='k'/> This matrix is pre-echelon, <bookmark mark='f'/> and each of its pivots is in a different row.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K), run_time=0.6)
            self.wait_until_bookmark("f")
            ff = [franja_fila(K, i, COLOR_PIVOTE) for i, j in pivotes(K3_COLS)]
            for f in ff:
                self.play(FadeIn(f), run_time=0.35)
            self.wait(max(0.4, tracker.get_remaining_duration()))
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Multipliquémosla <bookmark mark='b'/> por este vector. El producto es una combinación lineal de las columnas de la matriz: <bookmark mark='u'/> dos veces la primera, <bookmark mark='d'/> cero veces la segunda <bookmark mark='t'/> y una vez la tercera.""",
                                    """Let us multiply it <bookmark mark='b'/> by this vector. The product is a linear combination of the columns of the matrix: <bookmark mark='u'/> two times the first, <bookmark mark='d'/> zero times the second, <bookmark mark='t'/> and one time the third.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(b), run_time=0.5)
            for n, marca in enumerate("udt"):
                self.wait_until_bookmark(marca)
                self.play(*([FadeIn(ig1)] if n == 0 else [FadeIn(mas[n-1])]),
                          TransformFromCopy(b.get_entries()[n], coef[n]), FadeIn(cols[n].get_brackets()),
                          TransformFromCopy(K.get_columns()[n], cols[n].get_entries()), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda columna está multiplicada por cero, <bookmark mark='z'/> así que no cuenta.""",
                                    """The second column is multiplied by zero, <bookmark mark='z'/> so it does not count.""")) as tracker:
            antes = destaca(self, [coef[1]], factor=1.5)
            self.wait_until_bookmark("z")
            suelta(self, [coef[1]], antes)
            self.play(sumandos[1].animate.set_opacity(0.3), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""De las otras dos, la primera <bookmark mark='p'/> tiene el pivote más arriba: en la segunda fila.""",
                                    """Of the other two, the first <bookmark mark='p'/> has the highest pivot: in the second row.""")) as tracker:
            self.wait_until_bookmark("p")
            piv = [cols[0].get_entries()[1]]
            ft = franja_tramo(cols[0], cols[2], y2, alto)
            self.play(FadeIn(ft), run_time=0.4)
            antes = destaca(self, piv, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, piv, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por encima de esa fila, <bookmark mark='c'/> las dos columnas tienen ceros. <bookmark mark='r'/> Y en esa fila, solo la primera tiene un número distinto de cero: su pivote.""",
                                    """Above that row, <bookmark mark='c'/> both columns have zeros. <bookmark mark='r'/> And in that row, only the first has a nonzero number: its pivot.""")) as tracker:
            self.wait_until_bookmark("c")
            arriba = [cols[0].get_entries()[0], cols[2].get_entries()[0]]
            antes = senala(self, arriba)
            self.wait_until_bookmark("r")
            suelta(self, arriba, antes)
            cero = [cols[2].get_entries()[1]]
            antes_p, antes_c = destaca(self, piv, factor=1.4), senala(self, cero)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [*piv, *cero], [*antes_p, *antes_c])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por eso el resultado <bookmark mark='a'/> empieza con un cero, <bookmark mark='b'/> y su primera componente no nula está en la segunda fila: es dos por el pivote.""",
                                    """That is why the result <bookmark mark='a'/> starts with a zero, <bookmark mark='b'/> and its first nonzero component is in the second row: it is two times the pivot.""")) as tracker:
            self.play(FadeIn(ig2), FadeIn(res.get_brackets()), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(res.get_entries()[0]), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(TransformFromCopy(VGroup(coef[0], cols[0].get_entries()[1]), res.get_entries()[1]), run_time=0.7)
            self.play(FadeIn(res.get_entries()[2]), FadeIn(res.get_entries()[3]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El pivote del resultado <bookmark mark='f'/> está en la misma fila que un pivote de la matriz.""",
                                    """The pivot of the result <bookmark mark='f'/> is in the same row as a pivot of the matrix.""")) as tracker:
            antes = destaca(self, [res.get_entries()[1]], factor=1.4)
            self.wait_until_bookmark("f")
            suelta(self, [res.get_entries()[1]], antes)
            fk, fres = franja_fila(K, 1, COLOR_PIVOTE), franja_tramo(res, res, y2, alto, margen=0.0)
            self.play(FadeOut(ft), FadeIn(fk), FadeIn(fres), FadeIn(d_fin), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V08_E04_Lema(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El caso general", "The general case"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # el enunciado, en dos líneas cortas (un Tex de más de unos 80 caracteres se parte solo y deja la segunda línea a la izquierda)
        L1 = Tex(tr("Si ", "If "), r"$\Mat{A}=\MN{K}{B}$", tr(" y ", " and "), r"$\Mat{K}$", tr(" es pre-escalonada,", " is pre-echelon,"),
                 tr(" el pivote de cada columna no nula de ", " the pivot of each nonzero column of "), r"$\Mat{A}$",
                 tex_template=myTemplate, font_size=36)
        L2 = Tex(tr("está en la misma fila que un pivote de ", "is in the same row as a pivot of "), r"$\Mat{K}$",
                 tex_template=myTemplate, font_size=36)
        assert len(L1[1]) == 4 and len(L1[3]) == 1 and len(L1[6]) == 1 and len(L2[1]) == 1
        L1[1][0].set_color(COLOR_MA); L1[1][3].set_color(COLOR_MB); L1[6].set_color(COLOR_MA)
        enun = VGroup(L1, L2).arrange(DOWN, buff=0.2).move_to([0, 2.2, 0])
        assert L1.height < 0.6 and enun.width < 12.8, (L1.height, enun.width)   # ninguna línea se ha partido
        si, entonces = VGroup(*L1[:5]), VGroup(*L1[5:], L2)   # la hipótesis y la conclusión
        ESC = 0.8
        S, V, R = esq_matriz(ESQ_K, ESC, h_buff=0.85), esq_vector(ESQ_B, ESC), esq_vector(ESQ_R, ESC)
        ig = tx("=", font_size=44)
        VGroup(VGroup(S, V).arrange(RIGHT, buff=0.15), ig, R).arrange(RIGHT, buff=0.3).move_to([-3.2, -0.6, 0])
        NF, NC = len(ESQ_K), len(ESQ_K[0])
        cel = {(i, j): S.get_rows()[i][j] for i in range(NF) for j in range(NC)}
        for (i, j), c in cel.items():
            c.set_color(COLOR_PIVOTE if ESQ_K[i][j] == _P else GRAY_B if ESQ_K[i][j] == _X else WHITE)
        cv, cr = V.get_entries(), R.get_entries()
        for k, x in enumerate(ESQ_B):
            cv[k].set_color(COLOR_ESCALAR if x == _S else WHITE)
        assert len(cr[2][0]) == 2
        cr[2][0][0].set_color(COLOR_ESCALAR); cr[2][0][1].set_color(COLOR_PIVOTE); cr[3].set_color(GRAY_B); cr[4].set_color(GRAY_B)
        lK = tx(r"\Mat{K}", COLOR_K, 40).next_to(S, DOWN, buff=0.25)
        lB = colorea(tx(r"\VectC{B}{j}", font_size=40), {0: COLOR_MB}, 3).next_to(V, DOWN, buff=0.25).set_y(lK.get_y())
        lA = colorea(tx(r"\VectC{A}{j}", font_size=40), {0: COLOR_MA}, 3).next_to(R, DOWN, buff=0.25).set_y(lK.get_y())
        QUEDAN, FUERA, Q, FP = [0, 2], [1, 3], 0, 2    # columnas con coeficiente no nulo, las demás, la elegida y la fila de su pivote
        assert all((ESQ_B[j] == _S) == (j in QUEDAN) for j in range(NC)) and ESQ_K[FP][Q] == _P
        assert all(ESQ_K[i][j] == "0" for i in range(FP) for j in QUEDAN) and ESQ_K[FP][2] == "0"   # lo que dice el argumento
        XD = 3.5   # centro de la mitad derecha (la marca de autoría ocupa el borde, desde x = 6,75)
        pasos = [rotulo(r"combinación lineal de las columnas de $\Mat{K}$", r"linear combination of the columns of $\Mat{K}$", 32),
                 rotulo("las multiplicadas por 0 no cuentan", "those multiplied by 0 do not count", 32),
                 rotulo("de las demás, la del pivote más arriba", "of the others: the highest pivot", 32),
                 rotulo("por encima de esa fila: ceros", "above that row: zeros", 32),
                 rotulo("en esa fila: solo su pivote", "in that row: only its pivot", 32)]
        for k, p in enumerate(pasos):
            p.move_to([XD, 0.9 - 0.75*k, 0])
            assert p.width < 6.0, (k, p.width)
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        ancho_col, alto_fila = 0.8*(xs[1] - xs[0]), 0.8*(ys[0] - ys[1])
        
        with self.voiceover(text=tr("""Veamos ahora que esto ocurre siempre. <bookmark mark='e'/> Tomemos una matriz que es el producto de una matriz pre-escalonada por otra. <bookmark mark='p'/> El pivote de cada una de sus columnas no nulas está en la misma fila que un pivote de la matriz pre-escalonada.""",
                                    """Let us now see that this always happens. <bookmark mark='e'/> Take a matrix that is the product of a pre-echelon matrix by another matrix. <bookmark mark='p'/> The pivot of each of its nonzero columns is in the same row as a pivot of the pre-echelon matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(si), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(entonces), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cada columna del producto <bookmark mark='c'/> es la matriz pre-escalonada por una columna de la segunda matriz. <bookmark mark='l'/> Es, por tanto, una combinación lineal de las columnas de la matriz pre-escalonada.""",
                                    """Each column of the product <bookmark mark='c'/> is the pre-echelon matrix times a column of the second matrix. <bookmark mark='l'/> So it is a linear combination of the columns of the pre-echelon matrix.""")) as tracker:
            self.play(FadeIn(R.get_brackets()), FadeIn(lA), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(ig), FadeIn(S), FadeIn(lK), FadeIn(V), FadeIn(lB), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(FadeIn(pasos[0]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En este esquema, <bookmark mark='p'/> los cuadrados son los pivotes, <bookmark mark='e'/> las estrellas son números distintos de cero, <bookmark mark='a'/> y los asteriscos, números cualesquiera.""",
                                    """In this diagram, <bookmark mark='p'/> the squares are the pivots, <bookmark mark='e'/> the stars are nonzero numbers, <bookmark mark='a'/> and the asterisks are any numbers.""")) as tracker:
            grupos = {"p": [c for (i, j), c in cel.items() if ESQ_K[i][j] == _P],
                      "e": [cv[k] for k, x in enumerate(ESQ_B) if x == _S],
                      "a": [c for (i, j), c in cel.items() if ESQ_K[i][j] == _X]}
            for marca, g in grupos.items():
                self.wait_until_bookmark(marca)
                antes = destaca(self, g, factor=1.4)
                self.wait(0.6)
                suelta(self, g, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las columnas multiplicadas por cero <bookmark mark='z'/> no cuentan, y si la matriz tuviera columnas nulas, tampoco contarían.""",
                                    """The columns multiplied by zero <bookmark mark='z'/> do not count, and if the matrix had zero columns, they would not count either.""")) as tracker:
            ceros_b = [cv[j] for j in FUERA]
            antes = senala(self, ceros_b)
            self.wait_until_bookmark("z")
            suelta(self, ceros_b, antes)
            self.play(*[cel[(i, j)].animate.set_opacity(0.25) for i in range(NF) for j in FUERA],
                      *[cv[j].animate.set_opacity(0.25) for j in FUERA], FadeIn(pasos[1]), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""De las que quedan, elegimos <bookmark mark='p'/> la que tiene el pivote más arriba. Solo hay una, porque en una matriz pre-escalonada cada pivote está en una fila distinta.""",
                                    """Of the remaining ones, we choose <bookmark mark='p'/> the one with the highest pivot. There is only one, because in a pre-echelon matrix each pivot is in a different row.""")) as tracker:
            self.wait_until_bookmark("p")
            fq = Rectangle(width=ancho_col, height=S.get_brackets()[0].height, stroke_width=0, fill_color=GRAY_B,
                           fill_opacity=0.25).move_to([xs[Q], S.get_y(), 0])
            self.play(FadeIn(fq), FadeIn(pasos[2]), run_time=0.5)
            antes = destaca(self, [cel[(FP, Q)]], factor=1.4)
            self.wait(0.6)
            suelta(self, [cel[(FP, Q)]], antes)
            ffila = Rectangle(width=S.get_brackets()[1].get_x() - S.get_brackets()[0].get_x(), height=alto_fila, stroke_width=0,
                              fill_color=COLOR_PIVOTE, fill_opacity=0.25).move_to([S.get_x(), ys[FP], 0])
            self.play(FadeOut(fq), FadeIn(ffila), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por encima de esa fila, <bookmark mark='c'/> las columnas que quedan solo tienen ceros, porque sus pivotes están más abajo. <bookmark mark='r'/> Así que la combinación lineal también tiene ceros.""",
                                    """Above that row, <bookmark mark='c'/> the remaining columns have only zeros, because their pivots are further down. <bookmark mark='r'/> So the linear combination has zeros there too.""")) as tracker:
            self.wait_until_bookmark("c")
            arriba = [cel[(i, j)] for i in range(FP) for j in QUEDAN]
            self.play(FadeIn(pasos[3]), run_time=0.4)
            antes = senala(self, arriba)
            self.wait_until_bookmark("r")
            suelta(self, arriba, antes)
            self.play(*[FadeIn(cr[i]) for i in range(FP)], run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En esa fila, <bookmark mark='o'/> las demás columnas tienen un cero, <bookmark mark='p'/> y la elegida tiene su pivote. <bookmark mark='r'/> Ahí la combinación lineal vale el pivote por un número distinto de cero.""",
                                    """In that row, <bookmark mark='o'/> the other columns have a zero, <bookmark mark='p'/> and the chosen one has its pivot. <bookmark mark='r'/> There the linear combination is the pivot times a nonzero number.""")) as tracker:
            self.wait_until_bookmark("o")
            otros = [cel[(FP, j)] for j in QUEDAN if j != Q]
            antes = senala(self, otros)
            self.wait_until_bookmark("p")
            suelta(self, otros, antes)
            antes = destaca(self, [cel[(FP, Q)]], factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, [cel[(FP, Q)]], antes)
            self.play(TransformFromCopy(cv[Q], cr[FP][0][0]), TransformFromCopy(cel[(FP, Q)], cr[FP][0][1]), FadeIn(pasos[4]), run_time=0.8)
            self.remove(cr[FP][0][0], cr[FP][0][1]); self.add(cr[FP])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esa es la primera componente no nula de la columna del producto, <bookmark mark='f'/> es decir, su pivote. Y está en la misma fila que un pivote de la matriz pre-escalonada.""",
                                    """That is the first nonzero component of the column of the product, <bookmark mark='f'/> that is, its pivot. And it is in the same row as a pivot of the pre-echelon matrix.""")) as tracker:
            self.play(*[FadeIn(cr[i]) for i in range(FP + 1, NF)], run_time=0.5)
            self.wait_until_bookmark("f")
            fres = franja_tramo(R, R, ys[FP], alto_fila, margen=0.0)
            self.play(FadeIn(fres), run_time=0.4)
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
        self.wait(1.5)   # entre escenas

class L05_V08_E05_MismosPivotes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El mismo número de pivotes", "The same number of pivots"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XI, XD, FS = -3.4, 3.4, 50
        p1 = colorea(tx(P1, font_size=FS), K_P1, 4).move_to([XI, 2.2, 0])
        p2 = colorea(tx(P2, font_size=FS), K_P2, 6).move_to([XD, 2.2, 0])
        p3 = colorea(tx(P3, font_size=FS), K_P3, 6).move_to([XI, 0.25, 0])
        p4 = colorea(tx(P4, font_size=FS), K_P4, 9).move_to([XD, 0.25, 0])
        p5 = colorea(tx(P5, font_size=FS), K_P5, 9).move_to([0, -1.55, 0])
        rE1 = Tex(r"$\Mat{E}$", tr(": producto de matrices elementales", ": a product of elementary matrices"),
                  tex_template=myTemplate, font_size=28).set_color(GRAY_A).move_to([XI, 1.5, 0])
        rE2 = Tex(r"$\Mat{E'}$", tr(": producto de matrices elementales", ": a product of elementary matrices"),
                  tex_template=myTemplate, font_size=28).set_color(GRAY_A).move_to([XD, 1.5, 0])
        rE1[0].set_color(COLOR_TAU); rE2[0].set_color(COLOR_TAU)
        rInv = rotulo("(invertible)", "(invertible)", 28).move_to([XI, 1.08, 0])
        rInv2 = rotulo("(invertible)", "(invertible)", 28).move_to([XD, 1.08, 0])
        R1 = Tex(tr("cada pivote de ", "each pivot of "), r"$\Mat{K'}$", tr(" está en la misma fila que un pivote de ", " is in the same row as a pivot of "),
                 r"$\Mat{K}$", tex_template=myTemplate, font_size=34).set_color(GRAY_A).move_to([0, -0.7, 0])
        R2 = Tex(tr("cada pivote de ", "each pivot of "), r"$\Mat{K}$", tr(" está en la misma fila que un pivote de ", " is in the same row as a pivot of "),
                 r"$\Mat{K'}$", tex_template=myTemplate, font_size=34).set_color(GRAY_A).move_to([0, -2.3, 0])
        FIN = rotulo("Las formas pre-escalonadas de una matriz tienen el mismo número de pivotes",
                     "The pre-echelon forms of a matrix have the same number of pivots", 36, WHITE).move_to([0, -3.2, 0])
        FIN.scale_to_fit_width(min(FIN.width, 12.6))
        
        with self.voiceover(text=tr("""Volvamos a las formas pre-escalonadas de una matriz. Pre-escalonarla es aplicarle una secuencia de transformaciones elementales. <bookmark mark='e'/> Eso equivale a multiplicarla por la derecha por un producto de matrices elementales, <bookmark mark='i'/> que es una matriz invertible.""",
                                    """Let us go back to the pre-echelon forms of a matrix. Reducing it to pre-echelon form means applying a sequence of elementary operations. <bookmark mark='e'/> That amounts to multiplying it on the right by a product of elementary matrices, <bookmark mark='i'/> which is an invertible matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(p1), run_time=0.6)
            antes = destaca(self, [p1[0][1]], factor=1.35)
            self.play(FadeIn(rE1), run_time=0.5)
            suelta(self, [p1[0][1]], antes)
            self.wait_until_bookmark("i")
            self.play(FadeIn(rInv), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con otra secuencia <bookmark mark='o'/> se obtiene otra matriz invertible y otra forma pre-escalonada.""",
                                    """With another sequence <bookmark mark='o'/> we get another invertible matrix and another pre-echelon form.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(p2), FadeIn(rE2), FadeIn(rInv2), run_time=0.7)
        self.wait(0.8)
        
        # de AE = K, multiplicando por la inversa de E por la derecha: A = K E^-1
        with self.voiceover(text=tr("""De la primera igualdad, multiplicando por la inversa, <bookmark mark='d'/> despejamos la matriz inicial.""",
                                    """From the first equality, multiplying by the inverse, <bookmark mark='d'/> we solve for the initial matrix.""")) as tracker:
            antes = destaca(self, [p1], factor=1.15)
            self.wait_until_bookmark("d")
            suelta(self, [p1], antes)
            viaja(self, p1[0], p3[0], [(0, 0), (2, 1), (3, 2), (1, 3)], [4, 5], arco=-PI/2, run_time=1.2)
        entero(self, p3)
        self.wait(0.8)
        
        # se sustituye en K' = A E': K' = K E^-1 E'
        with self.voiceover(text=tr("""Y al sustituirla <bookmark mark='s'/> en la segunda igualdad, <bookmark mark='q'/> la segunda forma pre-escalonada queda escrita como la primera, multiplicada por otra matriz.""",
                                    """And substituting it <bookmark mark='s'/> into the second equality, <bookmark mark='q'/> the second pre-echelon form is written as the first one, multiplied by another matrix.""")) as tracker:
            antes = destaca(self, [p3[0][0]], factor=1.35)
            self.wait_until_bookmark("s")
            suelta(self, [p3[0][0]], antes)
            antes = destaca(self, [p2[0][0]], factor=1.35)
            viaja(self, p2[0], p4[0], [(4, 0), (5, 1), (3, 2), (1, 7), (2, 8)], arco=-PI/3, run_time=1.0, todos=False)
            suelta(self, [p2[0][0]], antes)
            self.wait_until_bookmark("q")
            viaja(self, p3[0], p4[0], [(2, 3), (3, 4), (4, 5), (5, 6)], run_time=1.1, todos=False)
        entero(self, p4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por el resultado anterior, <bookmark mark='r'/> cada pivote de la segunda forma está en la misma fila que un pivote de la primera.""",
                                    """By the previous result, <bookmark mark='r'/> each pivot of the second form is in the same row as a pivot of the first.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(R1), run_time=0.5)
            ks = [VGroup(p4[0][0], p4[0][1]), p4[0][3]]
            antes = destaca(self, ks, factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ks, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cambiando los papeles de las dos formas, <bookmark mark='c'/> el mismo argumento dice que cada pivote de la primera está en la misma fila que un pivote de la segunda.""",
                                    """Swapping the roles of the two forms, <bookmark mark='c'/> the same argument says that each pivot of the first is in the same row as a pivot of the second.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(p5), run_time=0.7)
            self.play(FadeIn(R2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, las dos formas tienen sus pivotes en las mismas filas. <bookmark mark='n'/> Y como en cada una los pivotes están en filas distintas, las dos tienen el mismo número de pivotes.""",
                                    """So the two forms have their pivots in the same rows. <bookmark mark='n'/> And since in each one the pivots are in different rows, both have the same number of pivots.""")) as tracker:
            rs = [R1, R2]
            self.play(*[r.animate.set_color(WHITE) for r in rs], run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(FIN), run_time=0.6)
            self.play(Create(marco(FIN, buff=0.15)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V08_E06_Rango(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El rango de una matriz", "The rank of a matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        d_rg = rotulo2([r"\textbf{Rango} de una matriz: número de pivotes", "de cualquiera de sus formas pre-escalonadas"],
                       [r"\textbf{Rank} of a matrix: the number of pivots", "of any of its pre-echelon forms"], 38, WHITE).move_to([-1.6, 2.2, 0])
        d_rg[0].set_color(COLOR_ESCALAR)
        f_rg = rango_de("A", "", 60).move_to([5.0, 2.2, 0])
        E6 = 0.7
        A, fl, K = matriz(A_COLS, escala=E6), flecha_sec(), pinta_pivotes(matriz(KA_COLS, escala=E6), KA_COLS)
        esquema([A, fl, K], -0.2, buff=0.35, x=-2.6)
        f_2 = rango_de("A", "=2", 56).move_to([4.3, -0.2, 0])
        piv = [comp(K, i, j) for i, j in pivotes(KA_COLS)]
        d_col = rotulo("Rango: número de columnas no nulas de cualquier forma pre-escalonada",
                       "Rank: the number of nonzero columns of any pre-echelon form", 34).move_to([0, -2.1, 0])
        MENOR = RG + r"(\Mat{A})\le"
        c1 = Tex("$" + MENOR + "$", tr(" número de columnas de ", " number of columns of "), r"$\Mat{A}$", tex_template=myTemplate, font_size=42).move_to([0, 0.6, 0])
        c2 = Tex("$" + MENOR + "$", tr(" número de filas de ", " number of rows of "), r"$\Mat{A}$", tex_template=myTemplate, font_size=42).move_to([0, -0.5, 0])
        for c in (c1, c2):
            assert len(c[0]) == NRG + 4 and len(c[2]) == 1
            c[0][NRG + 1].set_color(COLOR_MA); c[2].set_color(COLOR_MA)
        c3 = rango_de("0", "=0", 50, WHITE).move_to([0, -1.6, 0])
        
        with self.voiceover(text=tr("""Todas las formas pre-escalonadas de una matriz tienen el mismo número de pivotes. <bookmark mark='d'/> A ese número lo llamamos rango de la matriz. <bookmark mark='n'/> Lo escribimos así.""",
                                    """All the pre-echelon forms of a matrix have the same number of pivots. <bookmark mark='d'/> That number is called the rank of the matrix. <bookmark mark='n'/> We write it like this.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("d")
            self.play(FadeIn(d_rg), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(f_rg), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La matriz del principio <bookmark mark='m'/> tiene rango dos, <bookmark mark='p'/> porque sus formas pre-escalonadas tienen dos pivotes.""",
                                    """The matrix from the beginning <bookmark mark='m'/> has rank two, <bookmark mark='p'/> because its pre-echelon forms have two pivots.""")) as tracker:
            self.play(FadeIn(A), FadeIn(fl), FadeIn(K), run_time=0.7)
            self.wait_until_bookmark("m")
            self.play(FadeIn(f_2), run_time=0.5)
            self.wait_until_bookmark("p")
            antes = destaca(self, piv, factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, piv, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna no nula tiene un pivote. <bookmark mark='c'/> Así que el rango es también el número de columnas no nulas de cualquier forma pre-escalonada.""",
                                    """Each nonzero column has one pivot. <bookmark mark='c'/> So the rank is also the number of nonzero columns of any pre-echelon form.""")) as tracker:
            fc = [franja_columna(K, j, COLOR_PIVOTE) for i, j in pivotes(KA_COLS)]
            for f in fc:
                self.play(FadeIn(f), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(FadeIn(d_col), run_time=0.6)
        self.wait(1.0)
        
        # tres consecuencias de la definición
        self.play(*[FadeOut(x) for x in (A, fl, K, f_2, d_col, *fc)], run_time=0.6)
        with self.voiceover(text=tr("""El rango no puede ser mayor que el número de columnas de la matriz, <bookmark mark='c'/> porque sus formas pre-escalonadas tienen tantas columnas como ella.""",
                                    """The rank cannot be greater than the number of columns of the matrix, <bookmark mark='c'/> because its pre-echelon forms have as many columns as the matrix.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(c1), run_time=0.6)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr("¿Puede el rango ser mayor que el número de filas?",
                                             "Can the rank be greater than the number of rows?"),
                               invitacion_voz=tr("Pause el vídeo y piense si el rango puede ser mayor que el número de filas de la matriz.",
                                                 "Pause the video and think whether the rank can be greater than the number of rows of the matrix."))
        
        with self.voiceover(text=tr("""El rango tampoco puede ser mayor que el número de filas, <bookmark mark='f'/> porque en una matriz pre-escalonada cada pivote está en una fila distinta.""",
                                    """The rank cannot be greater than the number of rows either, <bookmark mark='f'/> because in a pre-echelon matrix each pivot is in a different row.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(c2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y el rango de una matriz nula <bookmark mark='z'/> es cero: una matriz nula ya es pre-escalonada y no tiene pivotes.""",
                                    """And the rank of a zero matrix <bookmark mark='z'/> is zero: a zero matrix is already pre-echelon and has no pivots.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(c3), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V08_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r1 = rotulo2(["Todas las formas pre-escalonadas de una matriz tienen", "el mismo número de pivotes, y en las mismas filas"],
                     ["All the pre-echelon forms of a matrix have", "the same number of pivots, in the same rows"], 38, WHITE).move_to([0, 1.9, 0])
        r2 = VGroup(rotulo(r"\textbf{Rango} de la matriz: ese número de pivotes", r"\textbf{Rank} of the matrix: that number of pivots", 40, COLOR_ESCALAR),
                    rango_de("A", "", 52)).arrange(RIGHT, buff=0.6).move_to([0, 0.3, 0])
        MENOR = RG + r"(\Mat{A})\le"
        r3 = Tex("$" + MENOR + "$", tr(" número de filas", " number of rows"), tex_template=myTemplate, font_size=42).move_to([0, -1.2, 0])
        r4 = Tex("$" + MENOR + "$", tr(" número de columnas", " number of columns"), tex_template=myTemplate, font_size=42).move_to([0, -2.1, 0])
        for r in (r3, r4):
            assert len(r[0]) == NRG + 4
            r[0][NRG + 1].set_color(COLOR_MA)
        
        with self.voiceover(text=tr("""Resumamos. Todas las formas pre-escalonadas de una matriz <bookmark mark='a'/> tienen el mismo número de pivotes, y en las mismas filas.""",
                                    """Let us sum up. All the pre-echelon forms of a matrix <bookmark mark='a'/> have the same number of pivots, in the same rows.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(r1), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ese número <bookmark mark='r'/> es el rango de la matriz.""",
                                    """That number <bookmark mark='r'/> is the rank of the matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r2), run_time=0.6)
            self.play(Create(marco(r2, buff=0.18)), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El rango no puede ser mayor <bookmark mark='f'/> que el número de filas <bookmark mark='c'/> ni que el número de columnas.""",
                                    """The rank cannot be greater <bookmark mark='f'/> than the number of rows <bookmark mark='c'/> or than the number of columns.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(r3), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(r4), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos algunas propiedades del rango: entre ellas, que una matriz y su transpuesta tienen el mismo rango.""",
                                    """In the next video we will see some properties of the rank: among them, that a matrix and its transpose have the same rank.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
