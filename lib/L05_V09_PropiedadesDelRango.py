from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Propiedades del rango", "Properties of the rank")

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

def traspuesta(cols):
    """Las columnas de la transpuesta de una matriz dada por sus columnas: sus filas."""
    return [list(f) for f in zip(*cols)]


def es_reducida(cols):
    """Escalonada reducida, como la define el libro (por columnas): pre-escalonada, con las columnas nulas al final y
    cada pivote más abajo que el anterior; los pivotes son unos, y en la fila de cada pivote lo demás son ceros."""
    pv = pivotes(cols)
    escalonada = all(any(c) for c in cols[:len(pv)]) and all(a[0] < b[0] for a, b in zip(pv, pv[1:]))
    unos = all(cols[j][i] == 1 for i, j in pv)
    filas = all(cols[k][i] == 0 for i, j in pv for k in range(len(cols)) if k != j)
    return es_preescalonada(cols) and escalonada and unos and filas


def nombre_bajo(m, tex, colores, n, font_size=40, buff=0.22):
    """La letra de una matriz numérica, debajo de ella."""
    return colorea(tx(tex, font_size=font_size), colores, n).next_to(m, DOWN, buff=buff)


def rgx(dentro, n, colores, resto="", nr=0, font_size=48):
    """rg(...) de lo que se le dé (n glifos), con sus colores (índices de los glifos de dentro); `resto`, lo que sigue
    (nr glifos)."""
    m = tx(RG + "(" + dentro + ")" + resto, font_size=font_size)
    assert len(m[0]) == NRG + 2 + n + nr, (m.tex_string, len(m[0]))
    for k, c in colores.items():
        m[0][NRG + 1 + k].set_color(c)
    return m


class Termino:
    """Un término rg(...) de una cadena: su primer glifo, el número de glifos de dentro y el signo que lo precede."""
    def __init__(self, ini, n, op):
        self.ini, self.n, self.op = ini, n, op
        self.fin = ini + NRG + n + 1     # el paréntesis de cierre


def cadena_rg(items, font_size=46, ancho=12.4):
    """Una cadena de rangos. `items` alterna términos, (LaTeX de dentro, número de glifos de dentro, colores de dentro
    [, True si los paréntesis son \\big]), y signos (cadenas: "=" o r"\\le"). Atributos: `t`, los términos (Termino), y
    `ops`, los índices de los signos."""
    tex, k, terminos, ops, colores, op = "", 0, [], [], {}, None
    for it in items:
        if isinstance(it, str):
            tex += it; op = k; ops.append(k); k += 1
        else:
            a, c = (r"\big(", r"\big)") if len(it) > 3 and it[3] else ("(", ")")
            tex += RG + a + it[0] + c
            terminos.append(Termino(k, it[1], op)); op = None
            colores.update({k + NRG + 1 + d: col for d, col in it[2].items()})
            k += NRG + it[1] + 2
    m = colorea(tx(tex, font_size=font_size), colores, k)
    m.scale_to_fit_width(min(m.width, ancho))
    m.t, m.ops = terminos, ops
    return m


def term(m, k):
    """El término k de una cadena de rangos, entero."""
    return VGroup(*m[0][m.t[k].ini:m.t[k].fin + 1])


def dentro(m, k, i):
    """El glifo i de dentro del término k de una cadena de rangos."""
    return m[0][m.t[k].ini + NRG + 1 + i]


def eslabon(escena, mo, ko, md, kd, pares=(), fuera=(), op=True, arco=0, run_time=1.0, extra=()):
    """El término kd de la cadena md nace del término ko de la cadena mo (pueden ser la misma): viajan el nombre y los
    paréntesis, y los glifos de dentro de `pares` (índice de dentro en el origen, índice de dentro en el destino);
    `fuera` trae glifos de otra fórmula (glifo, índice de dentro en el destino); lo demás, y el signo que precede al
    término (si op), surge."""
    go, gd, o, d = mo[0], md[0], mo.t[ko], md.t[kd]
    p = [(o.ini + i, d.ini + i) for i in range(NRG + 1)] + [(o.fin, d.fin)]
    p += [(o.ini + NRG + 1 + i, d.ini + NRG + 1 + j) for i, j in pares]
    llegan = [TransformFromCopy(g, gd[d.ini + NRG + 1 + j], path_arc=arco) for g, j in fuera]
    cubiertos = {j for _, j in p} | {d.ini + NRG + 1 + j for _, j in fuera}
    aparecen = [j for j in range(d.ini, d.fin + 1) if j not in cubiertos]
    if op and d.op is not None:
        aparecen.append(d.op)
    viaja(escena, go, gd, p, aparecen, arco=arco, run_time=run_time, extra=[*llegan, *extra], todos=False)


def motivo(*trozos, y=-1.7, font_size=34):
    """El rótulo que dice por qué vale un paso de una cadena (texto y fórmulas), bajo ella."""
    return Tex(*trozos, tex_template=myTemplate, font_size=font_size).set_color(GRAY_A).move_to([0, y, 0])


def cambia(nuevo, viejo=None):
    """Animaciones que ponen el motivo nuevo y quitan el anterior."""
    return [FadeIn(nuevo)] + ([FadeOut(viejo)] if viejo is not None else [])


# los términos de las cadenas: (LaTeX de dentro, número de glifos, colores de los glifos de dentro)
Q_A = (r"\Mat{A}", 1, {0: COLOR_MA})
Q_B = (r"\Mat{B}", 1, {0: COLOR_MB})
Q_K = (r"\Mat{K}", 1, {})
Q_R = (r"\Mat{R}", 1, {})
Q_AB = (r"\Mat{A}\Mat{B}", 2, {0: COLOR_MA, 1: COLOR_MB})
Q_AE = (r"\Mat{A}\Mat{E}", 2, {0: COLOR_MA, 1: COLOR_TAU})
Q_EA = (r"\Mat{E}\Mat{A}", 2, {0: COLOR_TAU, 1: COLOR_MA})
Q_ABE = (r"\Mat{A}\Mat{B}\Mat{E}", 3, {0: COLOR_MA, 1: COLOR_MB, 2: COLOR_TAU})
Q_AK = (r"\Mat{A}\Mat{K}", 2, {0: COLOR_MA})
Q_EiEA = (r"\InvMat{E}\Mat{E}\Mat{A}", 5, {0: COLOR_TAU, 1: COLOR_TAU, 2: COLOR_TAU, 3: COLOR_TAU, 4: COLOR_MA})
Q_Rt = (r"\MatT{R}", 2, {})
Q_At = (r"\MatT{A}", 2, {0: COLOR_MA, 1: COLOR_MA})
Q_EtAt = (r"\MatT{E}\MatT{A}", 4, {0: COLOR_TAU, 1: COLOR_TAU, 2: COLOR_MA, 3: COLOR_MA})
Q_ABt = (r"\Transp{\MN{A}{B}}", 5, {1: COLOR_MA, 2: COLOR_MB}, True)
Q_BtAt = (r"\MatT{B}\MatT{A}", 4, {0: COLOR_MB, 1: COLOR_MB, 2: COLOR_MA, 3: COLOR_MA})

# escena 3: una matriz de rango dos, su forma pre-escalonada y otra matriz que la multiplica por la izquierda
BB_COLS = [[1, 0, 1], [2, 1, 0], [3, 1, 1]]
BK_COLS = aplica(BB_COLS, [(-2, 1, 2), (-3, 1, 3), (-1, 2, 3)])
PA_COLS = [[1, 2], [0, 1], [1, 0]]              # la matriz de filas (1, 0, 1) y (2, 1, 0)
PK_COLS = producto(PA_COLS, BK_COLS)
assert BK_COLS == [[1, 0, 1], [0, 1, -2], [0, 0, 0]] and es_preescalonada(BK_COLS) and pivotes(BK_COLS) == [(0, 0), (1, 1)]
assert PK_COLS == [[2, 2], [-2, 1], [0, 0]]     # la tercera columna del producto también es nula

# escena 5: la matriz del método de eliminación (L04-V06) y su transpuesta, pre-escalonadas: dos pivotes cada una
AT_COLS = traspuesta(A_COLS)
KT_COLS = aplica(AT_COLS, [(2, 1, 2), (8, 1, 3), (-1, 2, 3)])
assert AT_COLS == [[0, 1, 1], [2, -2, 2], [2, -8, -4]] and KT_COLS == [[0, 1, 1], [2, 0, 4], [0, 0, 0]]
assert es_preescalonada(KT_COLS) and len(pivotes(KT_COLS)) == len(pivotes(KA_COLS)) == 2

# escena 5: una matriz escalonada reducida, su transpuesta y la forma pre-escalonada de la transpuesta
RR_COLS = [[1, 2, 0, 3], [0, 0, 1, -1], [0, 0, 0, 0]]
RT_COLS = traspuesta(RR_COLS)
RT_PASOS = [(-2, 1, 2), (-3, 1, 4), (1, 3, 4)]
RS_COLS = aplica(RT_COLS, RT_PASOS)
assert es_reducida(RR_COLS) and pivotes(RR_COLS) == [(0, 0), (2, 1)]
assert RT_COLS == [[1, 0, 0], [2, 0, 0], [0, 1, 0], [3, -1, 0]] and RS_COLS == [[1, 0, 0], [0, 0, 0], [0, 1, 0], [0, 0, 0]]
assert es_preescalonada(RS_COLS) and len(pivotes(RS_COLS)) == len(pivotes(RR_COLS))
# las columnas de la transpuesta que vienen de las filas de los pivotes tienen un solo uno, en posiciones distintas
assert [RT_COLS[i] for i, j in pivotes(RR_COLS)] == [[1, 0, 0], [0, 1, 0]]

class L05_V09_PropiedadesDelRango(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        a1 = rotulo("Multiplicar por una matriz invertible no cambia el rango",
                    "Multiplying by an invertible matrix does not change the rank", 40, WHITE).move_to([0, 1.3, 0])
        a2 = rotulo("El rango de un producto no supera el de sus factores",
                    "The rank of a product does not exceed that of its factors", 40, WHITE).move_to([0, -0.1, 0])
        a3 = rotulo("Una matriz y su transpuesta tienen el mismo rango",
                    "A matrix and its transpose have the same rank", 40, WHITE).move_to([0, -1.5, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos tres propiedades del rango de una matriz. <bookmark mark='a'/> Multiplicar por una matriz invertible no cambia el rango. <bookmark mark='b'/> El rango de un producto no puede ser mayor que el de sus factores. <bookmark mark='c'/> Y una matriz y su transpuesta tienen el mismo rango.""",
                                    """In this video we will see three properties of the rank of a matrix. <bookmark mark='a'/> Multiplying by an invertible matrix does not change the rank. <bookmark mark='b'/> The rank of a product cannot be greater than that of its factors. <bookmark mark='c'/> And a matrix and its transpose have the same rank.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("a")
            self.play(FadeIn(a1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(a2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(a3), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Por una matriz invertible, por la derecha", "By an invertible matrix, on the right"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        M0, f1, M1, f2, M2 = esquema_eliminacion(1.3)
        nA = nombre_bajo(M0, r"\Mat{A}", {0: COLOR_MA}, 1)
        nAE = nombre_bajo(M1, r"\Mat{A}\Mat{E}", {0: COLOR_MA, 1: COLOR_TAU}, 2)
        nK = nombre_bajo(M2, r"\Mat{K}", {}, 1)
        rA = rango_de("A", "=2", 46).move_to([M0.get_x(), -1.05, 0])
        rAE = rgx(r"\Mat{A}\Mat{E}", 2, {0: COLOR_MA, 1: COLOR_TAU}, "=2", 2, 46).move_to([M1.get_x(), -1.05, 0])
        rE = Tex(r"$\Mat{E}$", tr(": producto de matrices elementales", ": a product of elementary matrices"),
                 tr(" (invertible)", " (invertible)"), tex_template=myTemplate, font_size=34).set_color(GRAY_A).move_to([0, -2.2, 0])
        rE[0].set_color(COLOR_TAU)
        piv = [comp(M2, i, j) for i, j in pivotes(A2_COLS)]
        ejemplo = [M0, f1, M1, f2, M2, nA, nAE, nK, rA, rAE, rE]
        
        with self.voiceover(text=tr("""Tomemos esta matriz y apliquemos el método de eliminación. <bookmark mark='u'/> Con dos transformaciones elementales de sus columnas llegamos a esta otra matriz, <bookmark mark='d'/> y con una más, a una forma pre-escalonada.""",
                                    """Let us take this matrix and apply the elimination method. <bookmark mark='u'/> With two elementary operations on its columns we reach this other matrix, <bookmark mark='d'/> and with one more, a pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("u")
            self.play(FadeIn(f1), run_time=0.5)
            self.play(FadeIn(M1), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(f2), run_time=0.5)
            self.play(FadeIn(M2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El rango de una matriz es el número de pivotes <bookmark mark='p'/> de cualquiera de sus formas pre-escalonadas. <bookmark mark='r'/> El de esta matriz es dos.""",
                                    """The rank of a matrix is the number of pivots <bookmark mark='p'/> of any of its pre-echelon forms. <bookmark mark='r'/> The rank of this matrix is two.""")) as tracker:
            self.wait_until_bookmark("p")
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, piv, antes)
            self.play(FadeIn(nA), FadeIn(nK), FadeIn(rA), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz del medio <bookmark mark='m'/> es la primera multiplicada, por la derecha, por un producto de matrices elementales, <bookmark mark='e'/> que es una matriz invertible.""",
                                    """The matrix in the middle <bookmark mark='m'/> is the first one multiplied, on the right, by a product of elementary matrices, <bookmark mark='e'/> which is an invertible matrix.""")) as tracker:
            fM = franja_fila(M1, 1, COLOR_TAU).stretch_to_fit_height(M1.height + 0.1).move_to(M1)
            self.play(FadeIn(fM), run_time=0.4)
            self.wait_until_bookmark("m")
            antes = destaca(self, [f1], factor=1.15)
            self.play(FadeIn(nAE), FadeIn(rE[:2]), run_time=0.6)
            suelta(self, [f1], antes)
            self.wait_until_bookmark("e")
            self.play(FadeIn(rE[2]), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si seguimos eliminando desde la matriz del medio, <bookmark mark='k'/> llegamos a la misma forma pre-escalonada. <bookmark mark='r'/> Así que su rango también es dos.""",
                                    """If we go on eliminating from the matrix in the middle, <bookmark mark='k'/> we reach the same pre-echelon form. <bookmark mark='r'/> So its rank is also two.""")) as tracker:
            antes = destaca(self, [f2], factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, [f2], antes)
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, piv, antes)
            self.play(FadeIn(rAE), run_time=0.6)
        self.wait(1.2)
        
        # el caso general: una sola igualdad, AEE' = K, leída de dos maneras
        self.play(*[FadeOut(x) for x in (*ejemplo, fM)], run_time=0.6)
        P = colorea(tx(r"\Mat{A}\Mat{E}\Mat{E'}=\Mat{K}", font_size=64), {0: COLOR_MA, 1: COLOR_TAU, 2: COLOR_TAU, 3: COLOR_TAU}, 6).move_to([0, 1.3, 0])
        g = P[0]
        rEE = Tex(r"$\Mat{E}$, $\Mat{E'}$", tr(": productos de matrices elementales (invertibles)", ": products of elementary matrices (invertible)"),
                  tex_template=myTemplate, font_size=32).set_color(GRAY_A).move_to([0, 2.4, 0])
        rEE[0].set_color(COLOR_TAU)
        b1 = Brace(VGroup(g[0], g[1]), DOWN, buff=0.15).set_color(GRAY_A)
        t1 = rotulo("la matriz que pre-escalonamos", "the matrix we reduce", 30).next_to(b1, DOWN, buff=0.12)
        b2 = Brace(VGroup(g[1], g[2], g[3]), DOWN, buff=0.15).set_color(COLOR_TAU)
        b2.shift([0, b1.get_y() - b2.get_y(), 0])
        t2 = rotulo("otro producto de matrices elementales", "another product of elementary matrices", 30, COLOR_TAU).next_to(b2, DOWN, buff=0.12)
        k1 = Tex(r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{A}\Mat{E}$", tex_template=myTemplate, font_size=38).move_to([0, -0.9, 0])
        k2 = Tex(r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{A}$", tex_template=myTemplate, font_size=38).move_to([0, -1.6, 0])
        k1[2][0].set_color(COLOR_MA); k1[2][1].set_color(COLOR_TAU); k2[2].set_color(COLOR_MA)
        CON = cadena_rg([Q_AE, "=", Q_A], 54).move_to([0, -2.8, 0])
        
        with self.voiceover(text=tr("""Esto ocurre con cualquier matriz invertible, porque toda matriz invertible es un producto de matrices elementales. <bookmark mark='e'/> Pre-escalonemos el producto, <bookmark mark='k'/> multiplicándolo por la derecha por otra matriz de ese tipo.""",
                                    """This happens with any invertible matrix, because every invertible matrix is a product of elementary matrices. <bookmark mark='e'/> Let us reduce the product to pre-echelon form, <bookmark mark='k'/> multiplying it on the right by another matrix of that kind.""")) as tracker:
            self.play(FadeIn(g[0]), FadeIn(g[1]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(GrowFromCenter(b1), FadeIn(t1), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(g[k]) for k in range(2, 6)], FadeIn(rEE), run_time=0.7)
            self.play(FadeIn(k1), run_time=0.5)
        entero(self, P)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='p'/> de las dos matrices invertibles es otro producto de matrices elementales. <bookmark mark='f'/> Así que esa misma forma pre-escalonada lo es también de la matriz inicial.""",
                                    """The product <bookmark mark='p'/> of the two invertible matrices is another product of elementary matrices. <bookmark mark='f'/> So that same pre-echelon form is also a pre-echelon form of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(Transform(b1, b2), FadeOut(t1), FadeIn(t2), run_time=0.8)
            self.wait_until_bookmark("f")
            ak = [g[0], g[5]]
            antes = destaca(self, ak, factor=1.3)
            self.play(FadeIn(k2), run_time=0.5)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ak, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos matrices tienen una forma pre-escalonada común <bookmark mark='r'/> y, por tanto, el mismo rango. Multiplicar por la derecha por una matriz invertible no cambia el rango.""",
                                    """The two matrices have a pre-echelon form in common <bookmark mark='r'/> and, therefore, the same rank. Multiplying on the right by an invertible matrix does not change the rank.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(CON), run_time=0.6)
            self.play(Create(marco(CON, buff=0.18)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El rango de un producto", "The rank of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E3 = 0.7
        Bm, flB, Km = matriz(BB_COLS, escala=E3), flecha_sec(font_size=48), pinta_pivotes(matriz(BK_COLS, escala=E3), BK_COLS)
        esquema([Bm, flB, Km], 1.75, buff=0.35, x=-1.2)
        nB = colorea(tx(r"\Mat{B}=", font_size=44), {0: COLOR_MB}, 2).next_to(Bm, LEFT, buff=0.2)
        rB = rango_de("B", "=2", 46, COLOR_MB).move_to([4.7, 1.75, 0])
        Am = matriz(PA_COLS, escala=E3)
        Kc = pinta_pivotes(matriz(BK_COLS, escala=E3), BK_COLS)
        igual = tx("=", font_size=48)
        Rm = matriz(PK_COLS, escala=E3)
        VGroup(Am, Kc, igual, Rm).arrange(RIGHT, buff=0.25).move_to([-1.2, -1.2, 0])
        nA3 = nombre_bajo(Am, r"\Mat{A}", {0: COLOR_MA}, 1)
        nK3 = nombre_bajo(Kc, r"\Mat{K}", {}, 1)
        nAK = nombre_bajo(Rm, r"\Mat{A}\Mat{K}", {0: COLOR_MA}, 2)
        VGroup(nA3, nAK).set_y(nK3.get_y())
        rAK = rgx(r"\Mat{A}\Mat{K}", 2, {0: COLOR_MA}, r"\le 2", 2, 46).move_to([4.7, -1.2, 0])
        pivK = [comp(Km, i, j) for i, j in pivotes(BK_COLS)]
        fz = franja_columna(Km, 2)
        fK, fR = franja_columna(Kc, 2), franja_columna(Rm, 2)
        ejemplo = [Bm, flB, Km, nB, rB, Am, Kc, igual, Rm, nA3, nK3, nAK, rAK, fz, fK, fR]
        
        with self.voiceover(text=tr("""Veamos ahora el rango de un producto de dos matrices, primero en un ejemplo. <bookmark mark='b'/> Esta matriz tiene rango dos: <bookmark mark='k'/> su forma pre-escalonada tiene dos pivotes <bookmark mark='z'/> y una columna nula.""",
                                    """Let us now look at the rank of a product of two matrices, first in an example. <bookmark mark='b'/> This matrix has rank two: <bookmark mark='k'/> its pre-echelon form has two pivots <bookmark mark='z'/> and one zero column.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(Bm), FadeIn(nB), FadeIn(rB), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(FadeIn(flB), FadeIn(Km), run_time=0.6)
            antes = destaca(self, pivK, factor=1.4)
            self.wait_until_bookmark("z")
            suelta(self, pivK, antes)
            self.play(FadeIn(fz), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la forma pre-escalonada, por la izquierda, <bookmark mark='a'/> por otra matriz. <bookmark mark='c'/> Cada columna del producto es esa matriz por una columna de la forma pre-escalonada.""",
                                    """Let us multiply the pre-echelon form, on the left, <bookmark mark='a'/> by another matrix. <bookmark mark='c'/> Each column of the product is that matrix times a column of the pre-echelon form.""")) as tracker:
            self.play(TransformFromCopy(Km, Kc), FadeIn(nK3), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(Am), FadeIn(nA3), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(igual), FadeIn(Rm.get_brackets()), FadeIn(nAK), run_time=0.4)
            for j in range(3):
                fj = franja_columna(Kc, j, COLOR_MA)
                self.play(FadeIn(fj), FadeIn(Rm.get_columns()[j]), run_time=0.45)
                self.play(FadeOut(fj), run_time=0.25)
        self.remove(*Rm.get_brackets(), *Rm.get_columns()); self.add(Rm)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz por un vector nulo da un vector nulo. <bookmark mark='n'/> Por eso la tercera columna del producto también es nula.""",
                                    """A matrix times a zero vector gives a zero vector. <bookmark mark='n'/> That is why the third column of the product is also zero.""")) as tracker:
            self.play(FadeIn(fK), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(fR), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al pre-escalonar el producto, una columna nula no cambia, porque ya tiene ceros a la derecha de cualquier pivote. <bookmark mark='r'/> Así que el rango de este producto es dos como mucho.""",
                                    """When we reduce the product to pre-echelon form, a zero column does not change, because it already has zeros to the right of any pivot. <bookmark mark='r'/> So the rank of this product is at most two.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(rAK), run_time=0.6)
        self.wait(1.2)
        
        # el caso general: la cadena del libro, con una forma pre-escalonada
        self.play(*[FadeOut(x) for x in ejemplo], run_time=0.6)
        ST = cadena_rg([Q_AB, r"\le", Q_B], 54).move_to([0, 2.2, 0])
        BEK = colorea(tx(r"\Mat{B}\Mat{E}=\Mat{K}", font_size=52), {0: COLOR_MB, 1: COLOR_TAU}, 4).move_to([-3.0, 0.8, 0])
        rE3 = Tex(r"$\Mat{E}$", tr(": matriz invertible", ": an invertible matrix"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        rK3 = Tex(r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{B}$", tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        VGroup(rE3, rK3).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([2.2, 0.8, 0])
        rE3[0].set_color(COLOR_TAU); rK3[0].set_color(WHITE); rK3[2].set_color(COLOR_MB)
        C = cadena_rg([Q_AB, "=", Q_ABE, "=", Q_AK, r"\le", Q_K, "=", Q_B], 46).move_to([0, -0.8, 0])
        YM = -2.0
        m1 = motivo(tr("multiplicar por la derecha por una matriz invertible no cambia el rango", "multiplying on the right by an invertible matrix does not change the rank"), y=YM)
        m2 = motivo(r"$\Mat{B}\Mat{E}=\Mat{K}$", y=YM)
        m3 = motivo(tr("las columnas nulas de ", "the zero columns of "), r"$\Mat{K}$", tr(" dan columnas nulas en ", " give zero columns in "), r"$\Mat{A}\Mat{K}$", y=YM)
        m4 = motivo(r"$\Mat{K}$", tr(" es una forma pre-escalonada de ", " is a pre-echelon form of "), r"$\Mat{B}$", y=YM)
        m1.scale_to_fit_width(min(m1.width, 12.4))
        
        with self.voiceover(text=tr("""El argumento general es el mismo. <bookmark mark='s'/> Vamos a demostrar que el rango de un producto no puede ser mayor que el rango de su segundo factor.""",
                                    """The general argument is the same. <bookmark mark='s'/> We are going to prove that the rank of a product cannot be greater than the rank of its second factor.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(ST), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pre-escalonamos el segundo factor, <bookmark mark='e'/> multiplicándolo por la derecha por una matriz invertible.""",
                                    """We reduce the second factor to pre-echelon form, <bookmark mark='e'/> multiplying it on the right by an invertible matrix.""")) as tracker:
            self.play(FadeIn(BEK[0][0]), run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(BEK[0][k]) for k in (1, 2, 3)], FadeIn(rE3), FadeIn(rK3), run_time=0.7)
        entero(self, BEK)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por el rango del producto. <bookmark mark='m'/> Multiplicarlo por la matriz invertible no cambia su rango.""",
                                    """We start with the rank of the product. <bookmark mark='m'/> Multiplying it by the invertible matrix does not change its rank.""")) as tracker:
            self.play(FadeIn(term(C, 0)), run_time=0.6)
            self.wait_until_bookmark("m")
            eslabon(self, C, 0, C, 1, pares=[(0, 0), (1, 1)], fuera=[(BEK[0][1], 2)], extra=cambia(m1))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Dentro aparece el segundo factor por la matriz invertible, <bookmark mark='k'/> que es su forma pre-escalonada.""",
                                    """Inside we find the second factor times the invertible matrix, <bookmark mark='k'/> which is its pre-echelon form.""")) as tracker:
            be = [dentro(C, 1, 1), dentro(C, 1, 2)]
            antes = destaca(self, be, factor=1.3)
            self.wait_until_bookmark("k")
            suelta(self, be, antes)
            eslabon(self, C, 1, C, 2, pares=[(0, 0), (1, 1), (2, 1)], extra=cambia(m2, m1))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como en el ejemplo, este producto tiene al menos tantas columnas nulas como la forma pre-escalonada. <bookmark mark='l'/> Así que su rango no puede ser mayor.""",
                                    """As in the example, this product has at least as many zero columns as the pre-echelon form. <bookmark mark='l'/> So its rank cannot be greater.""")) as tracker:
            self.play(*cambia(m3, m2), run_time=0.5)
            self.wait_until_bookmark("l")
            eslabon(self, C, 2, C, 3, pares=[(1, 0)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la forma pre-escalonada <bookmark mark='b'/> tiene el rango del segundo factor.""",
                                    """And the pre-echelon form <bookmark mark='b'/> has the rank of the second factor.""")) as tracker:
            self.wait_until_bookmark("b")
            eslabon(self, C, 3, C, 4, fuera=[(BEK[0][0], 0)], extra=cambia(m4, m3))
        entero(self, C)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> el rango del producto es menor o igual que el rango de su segundo factor.""",
                                    """So <bookmark mark='x'/> the rank of the product is less than or equal to the rank of its second factor.""")) as tracker:
            self.play(FadeOut(m4), run_time=0.4)
            self.wait_until_bookmark("x")
            ext = [term(C, 0), term(C, 4)]
            antes = destaca(self, ext, factor=1.2)
            self.play(Create(marco(ST, buff=0.18)), run_time=0.7)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, ext, antes)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Por una matriz invertible, por la izquierda", "By an invertible matrix, on the left"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        I1 = cadena_rg([Q_EA, r"\le", Q_A], 52).move_to([0, 1.8, 0])
        I2 = cadena_rg([Q_A, "=", Q_EiEA, r"\le", Q_EA], 52).move_to([0, 0.3, 0])
        rI = Tex(r"$\Mat{E}$", tr(": matriz invertible", ": an invertible matrix"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).move_to([4.6, 1.8, 0])
        rI[0].set_color(COLOR_TAU)
        CON = cadena_rg([Q_EA, "=", Q_A], 54).move_to([0, -1.9, 0])
        
        with self.voiceover(text=tr("""Con este resultado podemos ver lo que ocurre <bookmark mark='p'/> al multiplicar por una matriz invertible por la izquierda. <bookmark mark='a'/> El rango de este producto no puede ser mayor que el de su segundo factor.""",
                                    """With this result we can see what happens <bookmark mark='p'/> when we multiply by an invertible matrix on the left. <bookmark mark='a'/> The rank of this product cannot be greater than that of its second factor.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(term(I1, 0)), FadeIn(rI), run_time=0.6)
            self.wait_until_bookmark("a")
            eslabon(self, I1, 0, I1, 1, pares=[(1, 0)])
        entero(self, I1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si ahora multiplicamos ese producto por la inversa, <bookmark mark='i'/> recuperamos la matriz inicial. <bookmark mark='m'/> Y de nuevo, el rango no puede ser mayor que el del segundo factor.""",
                                    """If we now multiply that product by the inverse, <bookmark mark='i'/> we recover the initial matrix. <bookmark mark='m'/> And again, the rank cannot be greater than that of the second factor.""")) as tracker:
            eslabon(self, I1, 0, I2, 1, pares=[(0, 3), (1, 4)], op=False)
            self.wait_until_bookmark("i")
            self.play(FadeIn(term(I2, 0)), FadeIn(I2[0][I2.t[1].op]), run_time=0.6)
            self.wait_until_bookmark("m")
            eslabon(self, I2, 1, I2, 2, pares=[(3, 0), (4, 1)])
        entero(self, I2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de los dos rangos es menor o igual que el otro, <bookmark mark='r'/> así que son iguales. Multiplicar por la izquierda por una matriz invertible tampoco cambia el rango.""",
                                    """Each of the two ranks is less than or equal to the other, <bookmark mark='r'/> so they are equal. Multiplying on the left by an invertible matrix does not change the rank either.""")) as tracker:
            des = [I1[0][I1.t[1].op], I2[0][I2.t[2].op]]
            antes = senala(self, des, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, des, antes)
            self.play(FadeIn(CON), run_time=0.6)
            self.play(Create(marco(CON, buff=0.18)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El rango de la transpuesta", "The rank of the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E5 = 0.68
        A5, fA5, K5 = matriz(A_COLS, escala=E5), flecha_sec(font_size=48), pinta_pivotes(matriz(KA_COLS, escala=E5), KA_COLS)
        esquema([A5, fA5, K5], 1.5, buff=0.35, x=-0.6)
        At5, fAt5, Kt5 = matriz(AT_COLS, escala=E5), flecha_sec(font_size=48), pinta_pivotes(matriz(KT_COLS, escala=E5), KT_COLS)
        esquema([At5, fAt5, Kt5], -1.4, buff=0.35, x=-0.6)
        nA5 = colorea(tx(r"\Mat{A}=", font_size=44), {0: COLOR_MA}, 2).next_to(A5, LEFT, buff=0.2)
        nAt5 = colorea(tx(r"\MatT{A}=", font_size=44), {0: COLOR_MA, 1: COLOR_MA}, 3).next_to(At5, LEFT, buff=0.2)
        rA5 = rango_de("A", "=2", 46).move_to([4.85, 1.5, 0])
        rAt5 = rgx(r"\MatT{A}", 2, {0: COLOR_MA, 1: COLOR_MA}, "=2", 2, 46).move_to([4.85, -1.4, 0])
        pv5 = [comp(Kt5, i, j) for i, j in pivotes(KT_COLS)]
        ejemplo = [A5, fA5, K5, At5, fAt5, Kt5, nA5, nAt5, rA5, rAt5]
        
        with self.voiceover(text=tr("""Veamos ahora lo que ocurre al transponer. <bookmark mark='a'/> La matriz del principio tiene rango dos. <bookmark mark='t'/> Su transpuesta tiene por columnas las filas de la matriz. <bookmark mark='k'/> Si la pre-escalonamos, también aparecen dos pivotes.""",
                                    """Let us now see what happens when we transpose. <bookmark mark='a'/> The matrix from the beginning has rank two. <bookmark mark='t'/> The columns of its transpose are the rows of the matrix. <bookmark mark='k'/> If we reduce it to pre-echelon form, two pivots appear again.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(*[FadeIn(x) for x in (A5, nA5, fA5, K5, rA5)], run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(FadeIn(nAt5), FadeIn(At5.get_brackets()),
                      *[TransformFromCopy(A5.get_rows()[i], At5.get_columns()[i]) for i in range(3)], run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(FadeIn(fAt5), FadeIn(Kt5), run_time=0.6)
            antes = destaca(self, pv5, factor=1.4)
            self.play(FadeIn(rAt5), run_time=0.5)
            suelta(self, pv5, antes)
        self.remove(*At5.get_brackets(), *At5.get_columns()); self.add(At5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre con cualquier matriz.""",
                                    """We are going to prove that this happens with any matrix.""")) as tracker:
            pass
        self.wait(0.6)
        
        # una matriz escalonada reducida y su transpuesta
        self.play(*[FadeOut(x) for x in ejemplo], run_time=0.6)
        ER, YR = 0.66, 0.75
        Rm = matriz(RR_COLS, escala=ER).move_to([-5.15, YR, 0])
        Rt, St = matriz(RT_COLS, escala=ER), pinta_pivotes(matriz(RS_COLS, escala=ER), RS_COLS)
        flR = flecha_apilada([det_su(*RT_PASOS[0], nl=2), det_su(*RT_PASOS[1], nl=2), det_su(*RT_PASOS[2])], font_size=40)
        flR.bloques[0][2:4].set_color(COLOR_ESCALAR); flR.bloques[1][2:4].set_color(COLOR_ESCALAR)   # los números negativos son dos glifos
        esquema([Rt, flR, St], YR, buff=0.3, x=1.35)
        nR = nombre_bajo(Rm, r"\Mat{R}", {}, 1)
        nRt = nombre_bajo(Rt, r"\MatT{R}", {}, 2).set_y(nR.get_y())
        rRed = rotulo2(["matriz escalonada", "reducida"], ["reduced echelon", "form"], 30).next_to(nR, DOWN, buff=0.2)
        rPre = rotulo2(["forma pre-escalonada", r"de $\MatT{R}$"], ["a pre-echelon form", r"of $\MatT{R}$"], 30).next_to(St, DOWN, buff=0.22)
        pvR = [comp(Rm, i, j) for i, j in pivotes(RR_COLS)]
        pvS = [comp(St, i, j) for i, j in pivotes(RS_COLS)]
        filas_p = [i for i, j in pivotes(RR_COLS)]                       # las filas de los pivotes de R
        otras = [i for i in range(len(RT_COLS)) if i not in filas_p]     # las demás
        ffR = [franja_fila(Rm, i, COLOR_PIVOTE) for i in filas_p]
        fcT = [franja_columna(Rt, i, COLOR_PIVOTE) for i in filas_p]
        fcO = [franja_columna(Rt, i) for i in otras]
        CON5 = cadena_rg([Q_R, "=", Q_Rt], 54).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Empezamos con una matriz escalonada reducida. <bookmark mark='p'/> En ella cada pivote es un uno, <bookmark mark='f'/> y en la fila de cada pivote todo lo demás son ceros.""",
                                    """We start with a matrix in reduced echelon form. <bookmark mark='p'/> In it each pivot is a one, <bookmark mark='f'/> and in the row of each pivot everything else is zero.""")) as tracker:
            self.play(FadeIn(Rm), FadeIn(nR), FadeIn(rRed), run_time=0.7)
            self.wait_until_bookmark("p")
            for e in pvR:
                self.play(e.animate.set_color(COLOR_PIVOTE).scale(1.4), run_time=0.3)
                self.play(e.animate.scale(1/1.4), run_time=0.25)
            self.wait_until_bookmark("f")
            self.play(*[FadeIn(f) for f in ffR], run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al transponerla, <bookmark mark='t'/> las filas pasan a ser columnas. <bookmark mark='c'/> Las filas de los pivotes dan columnas con un solo uno, cada una en una posición distinta.""",
                                    """When we transpose it, <bookmark mark='t'/> the rows become columns. <bookmark mark='c'/> The rows of the pivots give columns with a single one, each in a different position.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(Rt.get_brackets()), FadeIn(nRt),
                      *[TransformFromCopy(Rm.get_rows()[i], Rt.get_columns()[i]) for i in range(len(RT_COLS))], run_time=1.3)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(f) for f in fcT], run_time=0.5)
        self.remove(*Rt.get_brackets(), *Rt.get_columns()); self.add(Rt)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='d'/> solo tienen componentes no nulas en esas mismas posiciones. <bookmark mark='e'/> Restándoles múltiplos de las columnas de los pivotes, se anulan.""",
                                    """The other columns <bookmark mark='d'/> have nonzero components only in those same positions. <bookmark mark='e'/> Subtracting multiples of the pivot columns from them, they become zero.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[FadeIn(f) for f in fcO], run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(flR), run_time=0.6)
            self.play(FadeIn(St), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos llegado a una forma pre-escalonada de la transpuesta, <bookmark mark='n'/> con tantos pivotes como la matriz inicial.""",
                                    """We have reached a pre-echelon form of the transpose, <bookmark mark='n'/> with as many pivots as the initial matrix.""")) as tracker:
            self.play(FadeIn(rPre), *[FadeOut(f) for f in (*fcT, *fcO, *ffR)], run_time=0.6)
            self.wait_until_bookmark("n")
            todos = [*pvS, *pvR]
            antes = destaca(self, todos, factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, todos, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo mismo se puede hacer con cualquier matriz escalonada reducida. <bookmark mark='r'/> Así que una matriz escalonada reducida y su transpuesta tienen el mismo rango.""",
                                    """The same can be done with any matrix in reduced echelon form. <bookmark mark='r'/> So a matrix in reduced echelon form and its transpose have the same rank.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(CON5), run_time=0.6)
            self.play(Create(marco(CON5, buff=0.18)), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El rango de la transpuesta", "The rank of the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ST = cadena_rg([Q_A, "=", Q_At], 54).move_to([0, 2.3, 0])
        AER = colorea(tx(r"\Mat{A}\Mat{E}=\Mat{R}", font_size=52), {0: COLOR_MA, 1: COLOR_TAU}, 4).move_to([-3.2, 1.0, 0])
        rE6 = Tex(r"$\Mat{E}$", tr(": matriz invertible", ": an invertible matrix"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        rR6 = Tex(r"$\Mat{R}$", tr(": matriz escalonada reducida", ": a matrix in reduced echelon form"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        VGroup(rE6, rR6).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([2.2, 1.0, 0])
        rE6[0].set_color(COLOR_TAU); rR6[0].set_color(WHITE)
        C1 = cadena_rg([Q_A, "=", Q_AE, "=", Q_R], 48)
        C2 = cadena_rg(["=", Q_Rt, "=", Q_EtAt, "=", Q_At], 48)
        VGroup(C1, C2).arrange(DOWN, buff=0.45)
        C2.shift([C1[0][C1.ops[0]].get_x() - C2[0][C2.ops[0]].get_x(), 0, 0])
        VGroup(C1, C2).move_to([0, -0.75, 0])
        YM = -2.5
        m1 = motivo(tr("multiplicar por la derecha por una matriz invertible no cambia el rango", "multiplying on the right by an invertible matrix does not change the rank"), y=YM)
        m2 = motivo(r"$\Mat{A}\Mat{E}=\Mat{R}$", y=YM)
        m3 = motivo(tr("una matriz escalonada reducida y su transpuesta tienen el mismo rango", "a matrix in reduced echelon form and its transpose have the same rank"), y=YM)
        m4 = motivo(r"$\MatT{R}=\Transp{\MN{A}{E}}=\MatT{E}\MatT{A}$", y=YM)
        m5 = motivo(r"$\MatT{E}$", tr(" es invertible: multiplicar por la izquierda por ella no cambia el rango", " is invertible: multiplying on the left by it does not change the rank"), y=YM)
        for m in (m1, m3, m5):
            m.scale_to_fit_width(min(m.width, 12.4))
        
        with self.voiceover(text=tr("""Tomemos ahora una matriz cualquiera. <bookmark mark='s'/> Vamos a demostrar que tiene el mismo rango que su transpuesta.""",
                                    """Let us now take any matrix. <bookmark mark='s'/> We are going to prove that it has the same rank as its transpose.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(ST), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la eliminación Gauss-Jordan <bookmark mark='e'/> podemos transformarla en una matriz escalonada reducida, multiplicándola por la derecha por una matriz invertible.""",
                                    """With Gauss-Jordan elimination <bookmark mark='e'/> we can transform it into a matrix in reduced echelon form, multiplying it on the right by an invertible matrix.""")) as tracker:
            self.play(FadeIn(AER[0][0]), run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(AER[0][k]) for k in (1, 2, 3)], run_time=0.6)
            self.play(FadeIn(rR6), run_time=0.4)
            self.play(FadeIn(rE6), run_time=0.4)
        entero(self, AER)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por la derecha por una matriz invertible <bookmark mark='a'/> no cambia el rango. <bookmark mark='r'/> Y ese producto es la matriz escalonada reducida.""",
                                    """Multiplying on the right by an invertible matrix <bookmark mark='a'/> does not change the rank. <bookmark mark='r'/> And that product is the matrix in reduced echelon form.""")) as tracker:
            self.play(FadeIn(term(C1, 0)), run_time=0.6)
            self.wait_until_bookmark("a")
            eslabon(self, C1, 0, C1, 1, pares=[(0, 0)], fuera=[(AER[0][1], 1)], extra=cambia(m1))
            self.wait_until_bookmark("r")
            eslabon(self, C1, 1, C1, 2, pares=[(0, 0), (1, 0)], extra=cambia(m2, m1))
        entero(self, C1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Acabamos de ver <bookmark mark='t'/> que su transpuesta tiene el mismo rango.""",
                                    """We have just seen <bookmark mark='t'/> that its transpose has the same rank.""")) as tracker:
            self.wait_until_bookmark("t")
            eslabon(self, C1, 2, C2, 0, pares=[(0, 0)], extra=cambia(m3, m2))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La transpuesta de un producto <bookmark mark='p'/> es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """The transpose of a product <bookmark mark='p'/> is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(*cambia(m4, m3), run_time=0.5)
            self.wait_until_bookmark("p")
            eslabon(self, C2, 0, C2, 1, pares=[(0, 0), (1, 1), (0, 2), (1, 3)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La transpuesta de una matriz invertible también es invertible. <bookmark mark='i'/> Como ahora multiplica por la izquierda, podemos quitarla sin cambiar el rango.""",
                                    """The transpose of an invertible matrix is also invertible. <bookmark mark='i'/> Since it now multiplies on the left, we can remove it without changing the rank.""")) as tracker:
            et = [dentro(C2, 1, 0), dentro(C2, 1, 1)]
            antes = destaca(self, et, factor=1.3)
            self.play(*cambia(m5, m4), run_time=0.5)
            self.wait_until_bookmark("i")
            suelta(self, et, antes)
            eslabon(self, C2, 1, C2, 2, pares=[(2, 0), (3, 1)])
        entero(self, C2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> una matriz y su transpuesta tienen el mismo rango.""",
                                    """So <bookmark mark='x'/> a matrix and its transpose have the same rank.""")) as tracker:
            self.play(FadeOut(m5), run_time=0.4)
            self.wait_until_bookmark("x")
            ext = [term(C1, 0), term(C2, 2)]
            antes = destaca(self, ext, factor=1.2)
            self.play(Create(marco(ST, buff=0.18)), run_time=0.7)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, ext, antes)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El rango de un producto", "The rank of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S1 = cadena_rg([Q_AB, r"\le", Q_B], 50).move_to([-3.3, 2.1, 0])
        S2 = cadena_rg([Q_AB, r"\le", Q_A], 50).move_to([3.3, 2.1, 0])
        C = cadena_rg([Q_AB, "=", Q_ABt, "=", Q_BtAt, r"\le", Q_At, "=", Q_A], 46).move_to([0, 0.1, 0])
        YM = -1.1
        m1 = motivo(tr("una matriz y su transpuesta tienen el mismo rango", "a matrix and its transpose have the same rank"), y=YM)
        m2 = motivo(r"$\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}$", y=YM)
        m3 = motivo(tr("el rango de un producto no supera el de su segundo factor", "the rank of a product does not exceed that of its second factor"), y=YM)
        m4 = motivo(tr("una matriz y su transpuesta tienen el mismo rango", "a matrix and its transpose have the same rank"), y=YM)
        
        with self.voiceover(text=tr("""Ya hemos demostrado que el rango de un producto <bookmark mark='b'/> no puede ser mayor que el de su segundo factor. <bookmark mark='a'/> Con la transposición podemos demostrar que tampoco puede ser mayor que el del primero.""",
                                    """We have already proved that the rank of a product <bookmark mark='b'/> cannot be greater than that of its second factor. <bookmark mark='a'/> With transposition we can prove that it cannot be greater than that of the first factor either.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr("Pause el vídeo e intente demostrar la segunda desigualdad.",
                                             "Pause the video and try to prove the second inequality."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar esta segunda desigualdad.",
                                                 "Pause the video and try to prove this second inequality."),
                               pista=tr("transponga el producto", "transpose the product"),
                               pista_voz=tr("transponga el producto: el primer factor pasa a ser el segundo.",
                                            "transpose the product: the first factor becomes the second."))
        
        with self.voiceover(text=tr("""Un producto y su transpuesta <bookmark mark='t'/> tienen el mismo rango.""",
                                    """A product and its transpose <bookmark mark='t'/> have the same rank.""")) as tracker:
            self.play(FadeIn(term(C, 0)), run_time=0.6)
            self.wait_until_bookmark("t")
            eslabon(self, C, 0, C, 1, pares=[(0, 1), (1, 2)], extra=cambia(m1))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La transpuesta del producto <bookmark mark='p'/> es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """The transpose of the product <bookmark mark='p'/> is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(*cambia(m2, m1), run_time=0.5)
            self.wait_until_bookmark("p")
            eslabon(self, C, 1, C, 2, pares=[(2, 0), (4, 1), (1, 2), (4, 3)], arco=-PI/2, run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El rango de este producto <bookmark mark='l'/> no puede ser mayor que el de su segundo factor.""",
                                    """The rank of this product <bookmark mark='l'/> cannot be greater than that of its second factor.""")) as tracker:
            self.play(*cambia(m3, m2), run_time=0.5)
            self.wait_until_bookmark("l")
            eslabon(self, C, 2, C, 3, pares=[(2, 0), (3, 1)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y ese factor es una transpuesta, <bookmark mark='q'/> que tiene el mismo rango que la matriz sin transponer.""",
                                    """And that factor is a transpose, <bookmark mark='q'/> which has the same rank as the matrix before transposing.""")) as tracker:
            self.wait_until_bookmark("q")
            eslabon(self, C, 3, C, 4, pares=[(0, 0)], extra=cambia(m4, m3))
        entero(self, C)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> el rango de un producto no puede ser mayor que el rango de ninguno de sus factores.""",
                                    """So <bookmark mark='x'/> the rank of a product cannot be greater than the rank of either of its factors.""")) as tracker:
            self.play(FadeOut(m4), run_time=0.4)
            self.wait_until_bookmark("x")
            ext = [term(C, 0), term(C, 4)]
            antes = destaca(self, ext, factor=1.2)
            self.play(Create(marco(S2, buff=0.18)), run_time=0.6)
            self.play(Create(marco(S1, buff=0.18)), run_time=0.6)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, ext, antes)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Rango completo", "Full rank"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        c0 = rotulo2(["Una matriz cuadrada es invertible si sus formas pre-escalonadas", "no tienen columnas nulas, y solo en ese caso"],
                     ["A square matrix is invertible if its pre-echelon forms", "have no zero columns, and only in that case"], 36, WHITE).move_to([0, 2.15, 0])
        c1 = Tex("$" + RG + r"(\Mat{A})=n$", *tr([r":\quad matriz de ", r"\textbf{rango completo}"], [r":\quad a ", r"\textbf{full-rank}", " matrix"]),
                 tex_template=myTemplate, font_size=44).move_to([0, 0.85, 0])
        assert len(c1[0]) == NRG + 5
        c1[0][NRG + 1].set_color(COLOR_MA); c1[2].set_color(COLOR_ESCALAR)
        c1b = rotulo(r"($\Mat{A}$ de orden $n$)", r"($\Mat{A}$ of order $n$)", 30).next_to(c1, DOWN, buff=0.18)
        c2 = rotulo(r"Matriz cuadrada: invertible $\Longleftrightarrow$ de rango completo",
                    r"Square matrix: invertible $\Longleftrightarrow$ full rank", 42, WHITE).move_to([0, -0.75, 0])
        A8 = matriz(A_COLS, escala=0.5).move_to([-3.4, -2.5, 0])
        e1 = Tex(tr("orden 3,", "order 3,"), r"\quad $" + RG + r"(\Mat{A})=2$", tex_template=myTemplate, font_size=40).next_to(A8, RIGHT, buff=0.5)
        e1[1][NRG + 1].set_color(COLOR_MA)
        e2 = rotulo("singular", "singular", 40, COLOR_ESCALAR).next_to(e1, RIGHT, buff=0.6)
        c3 = rotulo(r"rango $=$ número de columnas: \textbf{rango completo por columnas}",
                    r"rank $=$ number of columns: \textbf{full column rank}", 36, WHITE).move_to([0, -2.1, 0])
        c4 = rotulo(r"rango $=$ número de filas: \textbf{rango completo por filas}",
                    r"rank $=$ number of rows: \textbf{full row rank}", 36, WHITE).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Terminamos con las matrices invertibles. <bookmark mark='c'/> Ya vimos que una matriz cuadrada es invertible si sus formas pre-escalonadas no tienen columnas nulas, y solo en ese caso.""",
                                    """We finish with invertible matrices. <bookmark mark='c'/> We already saw that a square matrix is invertible if its pre-echelon forms have no zero columns, and only in that case.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(c0), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Que no haya columnas nulas significa que todas las columnas tienen pivote. <bookmark mark='n'/> Es decir, que el rango es igual al orden de la matriz. <bookmark mark='r'/> De una matriz así decimos que es de rango completo.""",
                                    """Having no zero columns means that every column has a pivot. <bookmark mark='n'/> That is, the rank equals the order of the matrix. <bookmark mark='r'/> We say that such a matrix has full rank.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(c1[0]), FadeIn(c1b), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(c1[1:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, <bookmark mark='i'/> una matriz cuadrada es invertible si es de rango completo, y solo en ese caso.""",
                                    """Therefore, <bookmark mark='i'/> a square matrix is invertible if it has full rank, and only in that case.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(c2), run_time=0.6)
            self.play(Create(marco(c2, buff=0.18)), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz del principio <bookmark mark='m'/> es de orden tres y tiene rango dos. <bookmark mark='s'/> No es de rango completo, así que es singular.""",
                                    """The matrix from the beginning <bookmark mark='m'/> has order three and rank two. <bookmark mark='s'/> It does not have full rank, so it is singular.""")) as tracker:
            self.play(FadeIn(A8), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(e1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(e2), run_time=0.5)
        self.wait(1.0)
        
        self.play(*[FadeOut(x) for x in (A8, e1, e2)], run_time=0.5)
        with self.voiceover(text=tr("""Para una matriz que no es cuadrada se distinguen dos casos. <bookmark mark='c'/> Es de rango completo por columnas si su rango es su número de columnas. <bookmark mark='f'/> Y es de rango completo por filas si su rango es su número de filas.""",
                                    """For a matrix that is not square there are two cases. <bookmark mark='c'/> It has full column rank if its rank is its number of columns. <bookmark mark='f'/> And it has full row rank if its rank is its number of rows.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(c3), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(c4), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r1f = cadena_rg([Q_AE, "=", Q_A, "=", Q_EA], 48)
        r1n = Tex(r"($\Mat{E}$", tr(" invertible)", " invertible)"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        r1n[0][1].set_color(COLOR_TAU)
        r1 = VGroup(r1f, r1n).arrange(RIGHT, buff=0.5).move_to([0, 2.0, 0])
        r2 = VGroup(cadena_rg([Q_AB, r"\le", Q_A], 48), cadena_rg([Q_AB, r"\le", Q_B], 48)).arrange(RIGHT, buff=1.0).move_to([0, 0.7, 0])
        r3 = cadena_rg([Q_At, "=", Q_A], 48).move_to([0, -0.6, 0])
        r4 = rotulo(r"Matriz cuadrada: invertible $\Longleftrightarrow$ de rango completo",
                    r"Square matrix: invertible $\Longleftrightarrow$ full rank", 40, WHITE).move_to([0, -1.9, 0])
        
        with self.voiceover(text=tr("""Resumamos. Multiplicar por una matriz invertible, <bookmark mark='e'/> por la derecha o por la izquierda, no cambia el rango.""",
                                    """Let us sum up. Multiplying by an invertible matrix, <bookmark mark='e'/> on the right or on the left, does not change the rank.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(r1), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El rango de un producto <bookmark mark='p'/> no puede ser mayor que el de ninguno de sus factores.""",
                                    """The rank of a product <bookmark mark='p'/> cannot be greater than that of either of its factors.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(r2[0]), run_time=0.5)
            self.play(FadeIn(r2[1]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Una matriz y su transpuesta <bookmark mark='t'/> tienen el mismo rango.""",
                                    """A matrix and its transpose <bookmark mark='t'/> have the same rank.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(r3), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y una matriz cuadrada es invertible <bookmark mark='c'/> si es de rango completo, y solo en ese caso.""",
                                    """And a square matrix is invertible <bookmark mark='c'/> if it has full rank, and only in that case.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la lección sobre la matriz inversa y el rango. En el próximo empezaremos una lección nueva, dedicada a los espacios vectoriales.""",
                                    """This video ends the lecture on the inverse matrix and the rank. In the next one we will start a new lecture, on vector spaces.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V09_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V09_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        a1 = rotulo("Multiplicar por una matriz invertible no cambia el rango",
                    "Multiplying by an invertible matrix does not change the rank", 40, WHITE).move_to([0, 1.3, 0])
        a2 = rotulo("El rango de un producto no supera el de sus factores",
                    "The rank of a product does not exceed that of its factors", 40, WHITE).move_to([0, -0.1, 0])
        a3 = rotulo("Una matriz y su transpuesta tienen el mismo rango",
                    "A matrix and its transpose have the same rank", 40, WHITE).move_to([0, -1.5, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos tres propiedades del rango de una matriz. <bookmark mark='a'/> Multiplicar por una matriz invertible no cambia el rango. <bookmark mark='b'/> El rango de un producto no puede ser mayor que el de sus factores. <bookmark mark='c'/> Y una matriz y su transpuesta tienen el mismo rango.""",
                                    """In this video we will see three properties of the rank of a matrix. <bookmark mark='a'/> Multiplying by an invertible matrix does not change the rank. <bookmark mark='b'/> The rank of a product cannot be greater than that of its factors. <bookmark mark='c'/> And a matrix and its transpose have the same rank.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("a")
            self.play(FadeIn(a1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(a2), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(a3), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V09_E02_PorLaDerecha(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Por una matriz invertible, por la derecha", "By an invertible matrix, on the right"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        M0, f1, M1, f2, M2 = esquema_eliminacion(1.3)
        nA = nombre_bajo(M0, r"\Mat{A}", {0: COLOR_MA}, 1)
        nAE = nombre_bajo(M1, r"\Mat{A}\Mat{E}", {0: COLOR_MA, 1: COLOR_TAU}, 2)
        nK = nombre_bajo(M2, r"\Mat{K}", {}, 1)
        rA = rango_de("A", "=2", 46).move_to([M0.get_x(), -1.05, 0])
        rAE = rgx(r"\Mat{A}\Mat{E}", 2, {0: COLOR_MA, 1: COLOR_TAU}, "=2", 2, 46).move_to([M1.get_x(), -1.05, 0])
        rE = Tex(r"$\Mat{E}$", tr(": producto de matrices elementales", ": a product of elementary matrices"),
                 tr(" (invertible)", " (invertible)"), tex_template=myTemplate, font_size=34).set_color(GRAY_A).move_to([0, -2.2, 0])
        rE[0].set_color(COLOR_TAU)
        piv = [comp(M2, i, j) for i, j in pivotes(A2_COLS)]
        ejemplo = [M0, f1, M1, f2, M2, nA, nAE, nK, rA, rAE, rE]
        
        with self.voiceover(text=tr("""Tomemos esta matriz y apliquemos el método de eliminación. <bookmark mark='u'/> Con dos transformaciones elementales de sus columnas llegamos a esta otra matriz, <bookmark mark='d'/> y con una más, a una forma pre-escalonada.""",
                                    """Let us take this matrix and apply the elimination method. <bookmark mark='u'/> With two elementary operations on its columns we reach this other matrix, <bookmark mark='d'/> and with one more, a pre-echelon form.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("u")
            self.play(FadeIn(f1), run_time=0.5)
            self.play(FadeIn(M1), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(f2), run_time=0.5)
            self.play(FadeIn(M2), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El rango de una matriz es el número de pivotes <bookmark mark='p'/> de cualquiera de sus formas pre-escalonadas. <bookmark mark='r'/> El de esta matriz es dos.""",
                                    """The rank of a matrix is the number of pivots <bookmark mark='p'/> of any of its pre-echelon forms. <bookmark mark='r'/> The rank of this matrix is two.""")) as tracker:
            self.wait_until_bookmark("p")
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, piv, antes)
            self.play(FadeIn(nA), FadeIn(nK), FadeIn(rA), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz del medio <bookmark mark='m'/> es la primera multiplicada, por la derecha, por un producto de matrices elementales, <bookmark mark='e'/> que es una matriz invertible.""",
                                    """The matrix in the middle <bookmark mark='m'/> is the first one multiplied, on the right, by a product of elementary matrices, <bookmark mark='e'/> which is an invertible matrix.""")) as tracker:
            fM = franja_fila(M1, 1, COLOR_TAU).stretch_to_fit_height(M1.height + 0.1).move_to(M1)
            self.play(FadeIn(fM), run_time=0.4)
            self.wait_until_bookmark("m")
            antes = destaca(self, [f1], factor=1.15)
            self.play(FadeIn(nAE), FadeIn(rE[:2]), run_time=0.6)
            suelta(self, [f1], antes)
            self.wait_until_bookmark("e")
            self.play(FadeIn(rE[2]), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si seguimos eliminando desde la matriz del medio, <bookmark mark='k'/> llegamos a la misma forma pre-escalonada. <bookmark mark='r'/> Así que su rango también es dos.""",
                                    """If we go on eliminating from the matrix in the middle, <bookmark mark='k'/> we reach the same pre-echelon form. <bookmark mark='r'/> So its rank is also two.""")) as tracker:
            antes = destaca(self, [f2], factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, [f2], antes)
            antes = destaca(self, piv, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, piv, antes)
            self.play(FadeIn(rAE), run_time=0.6)
        self.wait(1.2)
        
        # el caso general: una sola igualdad, AEE' = K, leída de dos maneras
        self.play(*[FadeOut(x) for x in (*ejemplo, fM)], run_time=0.6)
        P = colorea(tx(r"\Mat{A}\Mat{E}\Mat{E'}=\Mat{K}", font_size=64), {0: COLOR_MA, 1: COLOR_TAU, 2: COLOR_TAU, 3: COLOR_TAU}, 6).move_to([0, 1.3, 0])
        g = P[0]
        rEE = Tex(r"$\Mat{E}$, $\Mat{E'}$", tr(": productos de matrices elementales (invertibles)", ": products of elementary matrices (invertible)"),
                  tex_template=myTemplate, font_size=32).set_color(GRAY_A).move_to([0, 2.4, 0])
        rEE[0].set_color(COLOR_TAU)
        b1 = Brace(VGroup(g[0], g[1]), DOWN, buff=0.15).set_color(GRAY_A)
        t1 = rotulo("la matriz que pre-escalonamos", "the matrix we reduce", 30).next_to(b1, DOWN, buff=0.12)
        b2 = Brace(VGroup(g[1], g[2], g[3]), DOWN, buff=0.15).set_color(COLOR_TAU)
        b2.shift([0, b1.get_y() - b2.get_y(), 0])
        t2 = rotulo("otro producto de matrices elementales", "another product of elementary matrices", 30, COLOR_TAU).next_to(b2, DOWN, buff=0.12)
        k1 = Tex(r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{A}\Mat{E}$", tex_template=myTemplate, font_size=38).move_to([0, -0.9, 0])
        k2 = Tex(r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{A}$", tex_template=myTemplate, font_size=38).move_to([0, -1.6, 0])
        k1[2][0].set_color(COLOR_MA); k1[2][1].set_color(COLOR_TAU); k2[2].set_color(COLOR_MA)
        CON = cadena_rg([Q_AE, "=", Q_A], 54).move_to([0, -2.8, 0])
        
        with self.voiceover(text=tr("""Esto ocurre con cualquier matriz invertible, porque toda matriz invertible es un producto de matrices elementales. <bookmark mark='e'/> Pre-escalonemos el producto, <bookmark mark='k'/> multiplicándolo por la derecha por otra matriz de ese tipo.""",
                                    """This happens with any invertible matrix, because every invertible matrix is a product of elementary matrices. <bookmark mark='e'/> Let us reduce the product to pre-echelon form, <bookmark mark='k'/> multiplying it on the right by another matrix of that kind.""")) as tracker:
            self.play(FadeIn(g[0]), FadeIn(g[1]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(GrowFromCenter(b1), FadeIn(t1), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(g[k]) for k in range(2, 6)], FadeIn(rEE), run_time=0.7)
            self.play(FadeIn(k1), run_time=0.5)
        entero(self, P)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto <bookmark mark='p'/> de las dos matrices invertibles es otro producto de matrices elementales. <bookmark mark='f'/> Así que esa misma forma pre-escalonada lo es también de la matriz inicial.""",
                                    """The product <bookmark mark='p'/> of the two invertible matrices is another product of elementary matrices. <bookmark mark='f'/> So that same pre-echelon form is also a pre-echelon form of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(Transform(b1, b2), FadeOut(t1), FadeIn(t2), run_time=0.8)
            self.wait_until_bookmark("f")
            ak = [g[0], g[5]]
            antes = destaca(self, ak, factor=1.3)
            self.play(FadeIn(k2), run_time=0.5)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, ak, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos matrices tienen una forma pre-escalonada común <bookmark mark='r'/> y, por tanto, el mismo rango. Multiplicar por la derecha por una matriz invertible no cambia el rango.""",
                                    """The two matrices have a pre-echelon form in common <bookmark mark='r'/> and, therefore, the same rank. Multiplying on the right by an invertible matrix does not change the rank.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(CON), run_time=0.6)
            self.play(Create(marco(CON, buff=0.18)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V09_E03_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El rango de un producto", "The rank of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E3 = 0.7
        Bm, flB, Km = matriz(BB_COLS, escala=E3), flecha_sec(font_size=48), pinta_pivotes(matriz(BK_COLS, escala=E3), BK_COLS)
        esquema([Bm, flB, Km], 1.75, buff=0.35, x=-1.2)
        nB = colorea(tx(r"\Mat{B}=", font_size=44), {0: COLOR_MB}, 2).next_to(Bm, LEFT, buff=0.2)
        rB = rango_de("B", "=2", 46, COLOR_MB).move_to([4.7, 1.75, 0])
        Am = matriz(PA_COLS, escala=E3)
        Kc = pinta_pivotes(matriz(BK_COLS, escala=E3), BK_COLS)
        igual = tx("=", font_size=48)
        Rm = matriz(PK_COLS, escala=E3)
        VGroup(Am, Kc, igual, Rm).arrange(RIGHT, buff=0.25).move_to([-1.2, -1.2, 0])
        nA3 = nombre_bajo(Am, r"\Mat{A}", {0: COLOR_MA}, 1)
        nK3 = nombre_bajo(Kc, r"\Mat{K}", {}, 1)
        nAK = nombre_bajo(Rm, r"\Mat{A}\Mat{K}", {0: COLOR_MA}, 2)
        VGroup(nA3, nAK).set_y(nK3.get_y())
        rAK = rgx(r"\Mat{A}\Mat{K}", 2, {0: COLOR_MA}, r"\le 2", 2, 46).move_to([4.7, -1.2, 0])
        pivK = [comp(Km, i, j) for i, j in pivotes(BK_COLS)]
        fz = franja_columna(Km, 2)
        fK, fR = franja_columna(Kc, 2), franja_columna(Rm, 2)
        ejemplo = [Bm, flB, Km, nB, rB, Am, Kc, igual, Rm, nA3, nK3, nAK, rAK, fz, fK, fR]
        
        with self.voiceover(text=tr("""Veamos ahora el rango de un producto de dos matrices, primero en un ejemplo. <bookmark mark='b'/> Esta matriz tiene rango dos: <bookmark mark='k'/> su forma pre-escalonada tiene dos pivotes <bookmark mark='z'/> y una columna nula.""",
                                    """Let us now look at the rank of a product of two matrices, first in an example. <bookmark mark='b'/> This matrix has rank two: <bookmark mark='k'/> its pre-echelon form has two pivots <bookmark mark='z'/> and one zero column.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(Bm), FadeIn(nB), FadeIn(rB), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(FadeIn(flB), FadeIn(Km), run_time=0.6)
            antes = destaca(self, pivK, factor=1.4)
            self.wait_until_bookmark("z")
            suelta(self, pivK, antes)
            self.play(FadeIn(fz), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multipliquemos la forma pre-escalonada, por la izquierda, <bookmark mark='a'/> por otra matriz. <bookmark mark='c'/> Cada columna del producto es esa matriz por una columna de la forma pre-escalonada.""",
                                    """Let us multiply the pre-echelon form, on the left, <bookmark mark='a'/> by another matrix. <bookmark mark='c'/> Each column of the product is that matrix times a column of the pre-echelon form.""")) as tracker:
            self.play(TransformFromCopy(Km, Kc), FadeIn(nK3), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(Am), FadeIn(nA3), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(igual), FadeIn(Rm.get_brackets()), FadeIn(nAK), run_time=0.4)
            for j in range(3):
                fj = franja_columna(Kc, j, COLOR_MA)
                self.play(FadeIn(fj), FadeIn(Rm.get_columns()[j]), run_time=0.45)
                self.play(FadeOut(fj), run_time=0.25)
        self.remove(*Rm.get_brackets(), *Rm.get_columns()); self.add(Rm)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz por un vector nulo da un vector nulo. <bookmark mark='n'/> Por eso la tercera columna del producto también es nula.""",
                                    """A matrix times a zero vector gives a zero vector. <bookmark mark='n'/> That is why the third column of the product is also zero.""")) as tracker:
            self.play(FadeIn(fK), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeIn(fR), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al pre-escalonar el producto, una columna nula no cambia, porque ya tiene ceros a la derecha de cualquier pivote. <bookmark mark='r'/> Así que el rango de este producto es dos como mucho.""",
                                    """When we reduce the product to pre-echelon form, a zero column does not change, because it already has zeros to the right of any pivot. <bookmark mark='r'/> So the rank of this product is at most two.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(rAK), run_time=0.6)
        self.wait(1.2)
        
        # el caso general: la cadena del libro, con una forma pre-escalonada
        self.play(*[FadeOut(x) for x in ejemplo], run_time=0.6)
        ST = cadena_rg([Q_AB, r"\le", Q_B], 54).move_to([0, 2.2, 0])
        BEK = colorea(tx(r"\Mat{B}\Mat{E}=\Mat{K}", font_size=52), {0: COLOR_MB, 1: COLOR_TAU}, 4).move_to([-3.0, 0.8, 0])
        rE3 = Tex(r"$\Mat{E}$", tr(": matriz invertible", ": an invertible matrix"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        rK3 = Tex(r"$\Mat{K}$", tr(": forma pre-escalonada de ", ": a pre-echelon form of "), r"$\Mat{B}$", tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        VGroup(rE3, rK3).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([2.2, 0.8, 0])
        rE3[0].set_color(COLOR_TAU); rK3[0].set_color(WHITE); rK3[2].set_color(COLOR_MB)
        C = cadena_rg([Q_AB, "=", Q_ABE, "=", Q_AK, r"\le", Q_K, "=", Q_B], 46).move_to([0, -0.8, 0])
        YM = -2.0
        m1 = motivo(tr("multiplicar por la derecha por una matriz invertible no cambia el rango", "multiplying on the right by an invertible matrix does not change the rank"), y=YM)
        m2 = motivo(r"$\Mat{B}\Mat{E}=\Mat{K}$", y=YM)
        m3 = motivo(tr("las columnas nulas de ", "the zero columns of "), r"$\Mat{K}$", tr(" dan columnas nulas en ", " give zero columns in "), r"$\Mat{A}\Mat{K}$", y=YM)
        m4 = motivo(r"$\Mat{K}$", tr(" es una forma pre-escalonada de ", " is a pre-echelon form of "), r"$\Mat{B}$", y=YM)
        m1.scale_to_fit_width(min(m1.width, 12.4))
        
        with self.voiceover(text=tr("""El argumento general es el mismo. <bookmark mark='s'/> Vamos a demostrar que el rango de un producto no puede ser mayor que el rango de su segundo factor.""",
                                    """The general argument is the same. <bookmark mark='s'/> We are going to prove that the rank of a product cannot be greater than the rank of its second factor.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(ST), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Pre-escalonamos el segundo factor, <bookmark mark='e'/> multiplicándolo por la derecha por una matriz invertible.""",
                                    """We reduce the second factor to pre-echelon form, <bookmark mark='e'/> multiplying it on the right by an invertible matrix.""")) as tracker:
            self.play(FadeIn(BEK[0][0]), run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(BEK[0][k]) for k in (1, 2, 3)], FadeIn(rE3), FadeIn(rK3), run_time=0.7)
        entero(self, BEK)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por el rango del producto. <bookmark mark='m'/> Multiplicarlo por la matriz invertible no cambia su rango.""",
                                    """We start with the rank of the product. <bookmark mark='m'/> Multiplying it by the invertible matrix does not change its rank.""")) as tracker:
            self.play(FadeIn(term(C, 0)), run_time=0.6)
            self.wait_until_bookmark("m")
            eslabon(self, C, 0, C, 1, pares=[(0, 0), (1, 1)], fuera=[(BEK[0][1], 2)], extra=cambia(m1))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Dentro aparece el segundo factor por la matriz invertible, <bookmark mark='k'/> que es su forma pre-escalonada.""",
                                    """Inside we find the second factor times the invertible matrix, <bookmark mark='k'/> which is its pre-echelon form.""")) as tracker:
            be = [dentro(C, 1, 1), dentro(C, 1, 2)]
            antes = destaca(self, be, factor=1.3)
            self.wait_until_bookmark("k")
            suelta(self, be, antes)
            eslabon(self, C, 1, C, 2, pares=[(0, 0), (1, 1), (2, 1)], extra=cambia(m2, m1))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como en el ejemplo, este producto tiene al menos tantas columnas nulas como la forma pre-escalonada. <bookmark mark='l'/> Así que su rango no puede ser mayor.""",
                                    """As in the example, this product has at least as many zero columns as the pre-echelon form. <bookmark mark='l'/> So its rank cannot be greater.""")) as tracker:
            self.play(*cambia(m3, m2), run_time=0.5)
            self.wait_until_bookmark("l")
            eslabon(self, C, 2, C, 3, pares=[(1, 0)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y la forma pre-escalonada <bookmark mark='b'/> tiene el rango del segundo factor.""",
                                    """And the pre-echelon form <bookmark mark='b'/> has the rank of the second factor.""")) as tracker:
            self.wait_until_bookmark("b")
            eslabon(self, C, 3, C, 4, fuera=[(BEK[0][0], 0)], extra=cambia(m4, m3))
        entero(self, C)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> el rango del producto es menor o igual que el rango de su segundo factor.""",
                                    """So <bookmark mark='x'/> the rank of the product is less than or equal to the rank of its second factor.""")) as tracker:
            self.play(FadeOut(m4), run_time=0.4)
            self.wait_until_bookmark("x")
            ext = [term(C, 0), term(C, 4)]
            antes = destaca(self, ext, factor=1.2)
            self.play(Create(marco(ST, buff=0.18)), run_time=0.7)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, ext, antes)
        self.wait(1.5)   # entre escenas

class L05_V09_E04_PorLaIzquierda(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Por una matriz invertible, por la izquierda", "By an invertible matrix, on the left"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        I1 = cadena_rg([Q_EA, r"\le", Q_A], 52).move_to([0, 1.8, 0])
        I2 = cadena_rg([Q_A, "=", Q_EiEA, r"\le", Q_EA], 52).move_to([0, 0.3, 0])
        rI = Tex(r"$\Mat{E}$", tr(": matriz invertible", ": an invertible matrix"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).move_to([4.6, 1.8, 0])
        rI[0].set_color(COLOR_TAU)
        CON = cadena_rg([Q_EA, "=", Q_A], 54).move_to([0, -1.9, 0])
        
        with self.voiceover(text=tr("""Con este resultado podemos ver lo que ocurre <bookmark mark='p'/> al multiplicar por una matriz invertible por la izquierda. <bookmark mark='a'/> El rango de este producto no puede ser mayor que el de su segundo factor.""",
                                    """With this result we can see what happens <bookmark mark='p'/> when we multiply by an invertible matrix on the left. <bookmark mark='a'/> The rank of this product cannot be greater than that of its second factor.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(term(I1, 0)), FadeIn(rI), run_time=0.6)
            self.wait_until_bookmark("a")
            eslabon(self, I1, 0, I1, 1, pares=[(1, 0)])
        entero(self, I1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si ahora multiplicamos ese producto por la inversa, <bookmark mark='i'/> recuperamos la matriz inicial. <bookmark mark='m'/> Y de nuevo, el rango no puede ser mayor que el del segundo factor.""",
                                    """If we now multiply that product by the inverse, <bookmark mark='i'/> we recover the initial matrix. <bookmark mark='m'/> And again, the rank cannot be greater than that of the second factor.""")) as tracker:
            eslabon(self, I1, 0, I2, 1, pares=[(0, 3), (1, 4)], op=False)
            self.wait_until_bookmark("i")
            self.play(FadeIn(term(I2, 0)), FadeIn(I2[0][I2.t[1].op]), run_time=0.6)
            self.wait_until_bookmark("m")
            eslabon(self, I2, 1, I2, 2, pares=[(3, 0), (4, 1)])
        entero(self, I2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de los dos rangos es menor o igual que el otro, <bookmark mark='r'/> así que son iguales. Multiplicar por la izquierda por una matriz invertible tampoco cambia el rango.""",
                                    """Each of the two ranks is less than or equal to the other, <bookmark mark='r'/> so they are equal. Multiplying on the left by an invertible matrix does not change the rank either.""")) as tracker:
            des = [I1[0][I1.t[1].op], I2[0][I2.t[2].op]]
            antes = senala(self, des, factor=1.4)
            self.wait_until_bookmark("r")
            suelta(self, des, antes)
            self.play(FadeIn(CON), run_time=0.6)
            self.play(Create(marco(CON, buff=0.18)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V09_E05_Reducida(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El rango de la transpuesta", "The rank of the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E5 = 0.68
        A5, fA5, K5 = matriz(A_COLS, escala=E5), flecha_sec(font_size=48), pinta_pivotes(matriz(KA_COLS, escala=E5), KA_COLS)
        esquema([A5, fA5, K5], 1.5, buff=0.35, x=-0.6)
        At5, fAt5, Kt5 = matriz(AT_COLS, escala=E5), flecha_sec(font_size=48), pinta_pivotes(matriz(KT_COLS, escala=E5), KT_COLS)
        esquema([At5, fAt5, Kt5], -1.4, buff=0.35, x=-0.6)
        nA5 = colorea(tx(r"\Mat{A}=", font_size=44), {0: COLOR_MA}, 2).next_to(A5, LEFT, buff=0.2)
        nAt5 = colorea(tx(r"\MatT{A}=", font_size=44), {0: COLOR_MA, 1: COLOR_MA}, 3).next_to(At5, LEFT, buff=0.2)
        rA5 = rango_de("A", "=2", 46).move_to([4.85, 1.5, 0])
        rAt5 = rgx(r"\MatT{A}", 2, {0: COLOR_MA, 1: COLOR_MA}, "=2", 2, 46).move_to([4.85, -1.4, 0])
        pv5 = [comp(Kt5, i, j) for i, j in pivotes(KT_COLS)]
        ejemplo = [A5, fA5, K5, At5, fAt5, Kt5, nA5, nAt5, rA5, rAt5]
        
        with self.voiceover(text=tr("""Veamos ahora lo que ocurre al transponer. <bookmark mark='a'/> La matriz del principio tiene rango dos. <bookmark mark='t'/> Su transpuesta tiene por columnas las filas de la matriz. <bookmark mark='k'/> Si la pre-escalonamos, también aparecen dos pivotes.""",
                                    """Let us now see what happens when we transpose. <bookmark mark='a'/> The matrix from the beginning has rank two. <bookmark mark='t'/> The columns of its transpose are the rows of the matrix. <bookmark mark='k'/> If we reduce it to pre-echelon form, two pivots appear again.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(*[FadeIn(x) for x in (A5, nA5, fA5, K5, rA5)], run_time=0.7)
            self.wait_until_bookmark("t")
            self.play(FadeIn(nAt5), FadeIn(At5.get_brackets()),
                      *[TransformFromCopy(A5.get_rows()[i], At5.get_columns()[i]) for i in range(3)], run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(FadeIn(fAt5), FadeIn(Kt5), run_time=0.6)
            antes = destaca(self, pv5, factor=1.4)
            self.play(FadeIn(rAt5), run_time=0.5)
            suelta(self, pv5, antes)
        self.remove(*At5.get_brackets(), *At5.get_columns()); self.add(At5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto ocurre con cualquier matriz.""",
                                    """We are going to prove that this happens with any matrix.""")) as tracker:
            pass
        self.wait(0.6)
        
        # una matriz escalonada reducida y su transpuesta
        self.play(*[FadeOut(x) for x in ejemplo], run_time=0.6)
        ER, YR = 0.66, 0.75
        Rm = matriz(RR_COLS, escala=ER).move_to([-5.15, YR, 0])
        Rt, St = matriz(RT_COLS, escala=ER), pinta_pivotes(matriz(RS_COLS, escala=ER), RS_COLS)
        flR = flecha_apilada([det_su(*RT_PASOS[0], nl=2), det_su(*RT_PASOS[1], nl=2), det_su(*RT_PASOS[2])], font_size=40)
        flR.bloques[0][2:4].set_color(COLOR_ESCALAR); flR.bloques[1][2:4].set_color(COLOR_ESCALAR)   # los números negativos son dos glifos
        esquema([Rt, flR, St], YR, buff=0.3, x=1.35)
        nR = nombre_bajo(Rm, r"\Mat{R}", {}, 1)
        nRt = nombre_bajo(Rt, r"\MatT{R}", {}, 2).set_y(nR.get_y())
        rRed = rotulo2(["matriz escalonada", "reducida"], ["reduced echelon", "form"], 30).next_to(nR, DOWN, buff=0.2)
        rPre = rotulo2(["forma pre-escalonada", r"de $\MatT{R}$"], ["a pre-echelon form", r"of $\MatT{R}$"], 30).next_to(St, DOWN, buff=0.22)
        pvR = [comp(Rm, i, j) for i, j in pivotes(RR_COLS)]
        pvS = [comp(St, i, j) for i, j in pivotes(RS_COLS)]
        filas_p = [i for i, j in pivotes(RR_COLS)]                       # las filas de los pivotes de R
        otras = [i for i in range(len(RT_COLS)) if i not in filas_p]     # las demás
        ffR = [franja_fila(Rm, i, COLOR_PIVOTE) for i in filas_p]
        fcT = [franja_columna(Rt, i, COLOR_PIVOTE) for i in filas_p]
        fcO = [franja_columna(Rt, i) for i in otras]
        CON5 = cadena_rg([Q_R, "=", Q_Rt], 54).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Empezamos con una matriz escalonada reducida. <bookmark mark='p'/> En ella cada pivote es un uno, <bookmark mark='f'/> y en la fila de cada pivote todo lo demás son ceros.""",
                                    """We start with a matrix in reduced echelon form. <bookmark mark='p'/> In it each pivot is a one, <bookmark mark='f'/> and in the row of each pivot everything else is zero.""")) as tracker:
            self.play(FadeIn(Rm), FadeIn(nR), FadeIn(rRed), run_time=0.7)
            self.wait_until_bookmark("p")
            for e in pvR:
                self.play(e.animate.set_color(COLOR_PIVOTE).scale(1.4), run_time=0.3)
                self.play(e.animate.scale(1/1.4), run_time=0.25)
            self.wait_until_bookmark("f")
            self.play(*[FadeIn(f) for f in ffR], run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al transponerla, <bookmark mark='t'/> las filas pasan a ser columnas. <bookmark mark='c'/> Las filas de los pivotes dan columnas con un solo uno, cada una en una posición distinta.""",
                                    """When we transpose it, <bookmark mark='t'/> the rows become columns. <bookmark mark='c'/> The rows of the pivots give columns with a single one, each in a different position.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(Rt.get_brackets()), FadeIn(nRt),
                      *[TransformFromCopy(Rm.get_rows()[i], Rt.get_columns()[i]) for i in range(len(RT_COLS))], run_time=1.3)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(f) for f in fcT], run_time=0.5)
        self.remove(*Rt.get_brackets(), *Rt.get_columns()); self.add(Rt)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las demás columnas <bookmark mark='d'/> solo tienen componentes no nulas en esas mismas posiciones. <bookmark mark='e'/> Restándoles múltiplos de las columnas de los pivotes, se anulan.""",
                                    """The other columns <bookmark mark='d'/> have nonzero components only in those same positions. <bookmark mark='e'/> Subtracting multiples of the pivot columns from them, they become zero.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[FadeIn(f) for f in fcO], run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(flR), run_time=0.6)
            self.play(FadeIn(St), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos llegado a una forma pre-escalonada de la transpuesta, <bookmark mark='n'/> con tantos pivotes como la matriz inicial.""",
                                    """We have reached a pre-echelon form of the transpose, <bookmark mark='n'/> with as many pivots as the initial matrix.""")) as tracker:
            self.play(FadeIn(rPre), *[FadeOut(f) for f in (*fcT, *fcO, *ffR)], run_time=0.6)
            self.wait_until_bookmark("n")
            todos = [*pvS, *pvR]
            antes = destaca(self, todos, factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, todos, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo mismo se puede hacer con cualquier matriz escalonada reducida. <bookmark mark='r'/> Así que una matriz escalonada reducida y su transpuesta tienen el mismo rango.""",
                                    """The same can be done with any matrix in reduced echelon form. <bookmark mark='r'/> So a matrix in reduced echelon form and its transpose have the same rank.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(CON5), run_time=0.6)
            self.play(Create(marco(CON5, buff=0.18)), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L05_V09_E06_Transpuesta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El rango de la transpuesta", "The rank of the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ST = cadena_rg([Q_A, "=", Q_At], 54).move_to([0, 2.3, 0])
        AER = colorea(tx(r"\Mat{A}\Mat{E}=\Mat{R}", font_size=52), {0: COLOR_MA, 1: COLOR_TAU}, 4).move_to([-3.2, 1.0, 0])
        rE6 = Tex(r"$\Mat{E}$", tr(": matriz invertible", ": an invertible matrix"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        rR6 = Tex(r"$\Mat{R}$", tr(": matriz escalonada reducida", ": a matrix in reduced echelon form"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        VGroup(rE6, rR6).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([2.2, 1.0, 0])
        rE6[0].set_color(COLOR_TAU); rR6[0].set_color(WHITE)
        C1 = cadena_rg([Q_A, "=", Q_AE, "=", Q_R], 48)
        C2 = cadena_rg(["=", Q_Rt, "=", Q_EtAt, "=", Q_At], 48)
        VGroup(C1, C2).arrange(DOWN, buff=0.45)
        C2.shift([C1[0][C1.ops[0]].get_x() - C2[0][C2.ops[0]].get_x(), 0, 0])
        VGroup(C1, C2).move_to([0, -0.75, 0])
        YM = -2.5
        m1 = motivo(tr("multiplicar por la derecha por una matriz invertible no cambia el rango", "multiplying on the right by an invertible matrix does not change the rank"), y=YM)
        m2 = motivo(r"$\Mat{A}\Mat{E}=\Mat{R}$", y=YM)
        m3 = motivo(tr("una matriz escalonada reducida y su transpuesta tienen el mismo rango", "a matrix in reduced echelon form and its transpose have the same rank"), y=YM)
        m4 = motivo(r"$\MatT{R}=\Transp{\MN{A}{E}}=\MatT{E}\MatT{A}$", y=YM)
        m5 = motivo(r"$\MatT{E}$", tr(" es invertible: multiplicar por la izquierda por ella no cambia el rango", " is invertible: multiplying on the left by it does not change the rank"), y=YM)
        for m in (m1, m3, m5):
            m.scale_to_fit_width(min(m.width, 12.4))
        
        with self.voiceover(text=tr("""Tomemos ahora una matriz cualquiera. <bookmark mark='s'/> Vamos a demostrar que tiene el mismo rango que su transpuesta.""",
                                    """Let us now take any matrix. <bookmark mark='s'/> We are going to prove that it has the same rank as its transpose.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(ST), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la eliminación Gauss-Jordan <bookmark mark='e'/> podemos transformarla en una matriz escalonada reducida, multiplicándola por la derecha por una matriz invertible.""",
                                    """With Gauss-Jordan elimination <bookmark mark='e'/> we can transform it into a matrix in reduced echelon form, multiplying it on the right by an invertible matrix.""")) as tracker:
            self.play(FadeIn(AER[0][0]), run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(AER[0][k]) for k in (1, 2, 3)], run_time=0.6)
            self.play(FadeIn(rR6), run_time=0.4)
            self.play(FadeIn(rE6), run_time=0.4)
        entero(self, AER)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por la derecha por una matriz invertible <bookmark mark='a'/> no cambia el rango. <bookmark mark='r'/> Y ese producto es la matriz escalonada reducida.""",
                                    """Multiplying on the right by an invertible matrix <bookmark mark='a'/> does not change the rank. <bookmark mark='r'/> And that product is the matrix in reduced echelon form.""")) as tracker:
            self.play(FadeIn(term(C1, 0)), run_time=0.6)
            self.wait_until_bookmark("a")
            eslabon(self, C1, 0, C1, 1, pares=[(0, 0)], fuera=[(AER[0][1], 1)], extra=cambia(m1))
            self.wait_until_bookmark("r")
            eslabon(self, C1, 1, C1, 2, pares=[(0, 0), (1, 0)], extra=cambia(m2, m1))
        entero(self, C1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Acabamos de ver <bookmark mark='t'/> que su transpuesta tiene el mismo rango.""",
                                    """We have just seen <bookmark mark='t'/> that its transpose has the same rank.""")) as tracker:
            self.wait_until_bookmark("t")
            eslabon(self, C1, 2, C2, 0, pares=[(0, 0)], extra=cambia(m3, m2))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La transpuesta de un producto <bookmark mark='p'/> es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """The transpose of a product <bookmark mark='p'/> is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(*cambia(m4, m3), run_time=0.5)
            self.wait_until_bookmark("p")
            eslabon(self, C2, 0, C2, 1, pares=[(0, 0), (1, 1), (0, 2), (1, 3)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La transpuesta de una matriz invertible también es invertible. <bookmark mark='i'/> Como ahora multiplica por la izquierda, podemos quitarla sin cambiar el rango.""",
                                    """The transpose of an invertible matrix is also invertible. <bookmark mark='i'/> Since it now multiplies on the left, we can remove it without changing the rank.""")) as tracker:
            et = [dentro(C2, 1, 0), dentro(C2, 1, 1)]
            antes = destaca(self, et, factor=1.3)
            self.play(*cambia(m5, m4), run_time=0.5)
            self.wait_until_bookmark("i")
            suelta(self, et, antes)
            eslabon(self, C2, 1, C2, 2, pares=[(2, 0), (3, 1)])
        entero(self, C2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> una matriz y su transpuesta tienen el mismo rango.""",
                                    """So <bookmark mark='x'/> a matrix and its transpose have the same rank.""")) as tracker:
            self.play(FadeOut(m5), run_time=0.4)
            self.wait_until_bookmark("x")
            ext = [term(C1, 0), term(C2, 2)]
            antes = destaca(self, ext, factor=1.2)
            self.play(Create(marco(ST, buff=0.18)), run_time=0.7)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, ext, antes)
        self.wait(1.5)   # entre escenas

class L05_V09_E07_PrimerFactor(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El rango de un producto", "The rank of a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S1 = cadena_rg([Q_AB, r"\le", Q_B], 50).move_to([-3.3, 2.1, 0])
        S2 = cadena_rg([Q_AB, r"\le", Q_A], 50).move_to([3.3, 2.1, 0])
        C = cadena_rg([Q_AB, "=", Q_ABt, "=", Q_BtAt, r"\le", Q_At, "=", Q_A], 46).move_to([0, 0.1, 0])
        YM = -1.1
        m1 = motivo(tr("una matriz y su transpuesta tienen el mismo rango", "a matrix and its transpose have the same rank"), y=YM)
        m2 = motivo(r"$\Transp{\MN{A}{B}}=\MatT{B}\MatT{A}$", y=YM)
        m3 = motivo(tr("el rango de un producto no supera el de su segundo factor", "the rank of a product does not exceed that of its second factor"), y=YM)
        m4 = motivo(tr("una matriz y su transpuesta tienen el mismo rango", "a matrix and its transpose have the same rank"), y=YM)
        
        with self.voiceover(text=tr("""Ya hemos demostrado que el rango de un producto <bookmark mark='b'/> no puede ser mayor que el de su segundo factor. <bookmark mark='a'/> Con la transposición podemos demostrar que tampoco puede ser mayor que el del primero.""",
                                    """We have already proved that the rank of a product <bookmark mark='b'/> cannot be greater than that of its second factor. <bookmark mark='a'/> With transposition we can prove that it cannot be greater than that of the first factor either.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(S1), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(S2), run_time=0.6)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr("Pause el vídeo e intente demostrar la segunda desigualdad.",
                                             "Pause the video and try to prove the second inequality."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar esta segunda desigualdad.",
                                                 "Pause the video and try to prove this second inequality."),
                               pista=tr("transponga el producto", "transpose the product"),
                               pista_voz=tr("transponga el producto: el primer factor pasa a ser el segundo.",
                                            "transpose the product: the first factor becomes the second."))
        
        with self.voiceover(text=tr("""Un producto y su transpuesta <bookmark mark='t'/> tienen el mismo rango.""",
                                    """A product and its transpose <bookmark mark='t'/> have the same rank.""")) as tracker:
            self.play(FadeIn(term(C, 0)), run_time=0.6)
            self.wait_until_bookmark("t")
            eslabon(self, C, 0, C, 1, pares=[(0, 1), (1, 2)], extra=cambia(m1))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La transpuesta del producto <bookmark mark='p'/> es el producto de las transpuestas, con los factores en orden inverso.""",
                                    """The transpose of the product <bookmark mark='p'/> is the product of the transposes, with the factors in reverse order.""")) as tracker:
            self.play(*cambia(m2, m1), run_time=0.5)
            self.wait_until_bookmark("p")
            eslabon(self, C, 1, C, 2, pares=[(2, 0), (4, 1), (1, 2), (4, 3)], arco=-PI/2, run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El rango de este producto <bookmark mark='l'/> no puede ser mayor que el de su segundo factor.""",
                                    """The rank of this product <bookmark mark='l'/> cannot be greater than that of its second factor.""")) as tracker:
            self.play(*cambia(m3, m2), run_time=0.5)
            self.wait_until_bookmark("l")
            eslabon(self, C, 2, C, 3, pares=[(2, 0), (3, 1)])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y ese factor es una transpuesta, <bookmark mark='q'/> que tiene el mismo rango que la matriz sin transponer.""",
                                    """And that factor is a transpose, <bookmark mark='q'/> which has the same rank as the matrix before transposing.""")) as tracker:
            self.wait_until_bookmark("q")
            eslabon(self, C, 3, C, 4, pares=[(0, 0)], extra=cambia(m4, m3))
        entero(self, C)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> el rango de un producto no puede ser mayor que el rango de ninguno de sus factores.""",
                                    """So <bookmark mark='x'/> the rank of a product cannot be greater than the rank of either of its factors.""")) as tracker:
            self.play(FadeOut(m4), run_time=0.4)
            self.wait_until_bookmark("x")
            ext = [term(C, 0), term(C, 4)]
            antes = destaca(self, ext, factor=1.2)
            self.play(Create(marco(S2, buff=0.18)), run_time=0.6)
            self.play(Create(marco(S1, buff=0.18)), run_time=0.6)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, ext, antes)
        self.wait(1.5)   # entre escenas

class L05_V09_E08_RangoCompleto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Rango completo", "Full rank"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        c0 = rotulo2(["Una matriz cuadrada es invertible si sus formas pre-escalonadas", "no tienen columnas nulas, y solo en ese caso"],
                     ["A square matrix is invertible if its pre-echelon forms", "have no zero columns, and only in that case"], 36, WHITE).move_to([0, 2.15, 0])
        c1 = Tex("$" + RG + r"(\Mat{A})=n$", *tr([r":\quad matriz de ", r"\textbf{rango completo}"], [r":\quad a ", r"\textbf{full-rank}", " matrix"]),
                 tex_template=myTemplate, font_size=44).move_to([0, 0.85, 0])
        assert len(c1[0]) == NRG + 5
        c1[0][NRG + 1].set_color(COLOR_MA); c1[2].set_color(COLOR_ESCALAR)
        c1b = rotulo(r"($\Mat{A}$ de orden $n$)", r"($\Mat{A}$ of order $n$)", 30).next_to(c1, DOWN, buff=0.18)
        c2 = rotulo(r"Matriz cuadrada: invertible $\Longleftrightarrow$ de rango completo",
                    r"Square matrix: invertible $\Longleftrightarrow$ full rank", 42, WHITE).move_to([0, -0.75, 0])
        A8 = matriz(A_COLS, escala=0.5).move_to([-3.4, -2.5, 0])
        e1 = Tex(tr("orden 3,", "order 3,"), r"\quad $" + RG + r"(\Mat{A})=2$", tex_template=myTemplate, font_size=40).next_to(A8, RIGHT, buff=0.5)
        e1[1][NRG + 1].set_color(COLOR_MA)
        e2 = rotulo("singular", "singular", 40, COLOR_ESCALAR).next_to(e1, RIGHT, buff=0.6)
        c3 = rotulo(r"rango $=$ número de columnas: \textbf{rango completo por columnas}",
                    r"rank $=$ number of columns: \textbf{full column rank}", 36, WHITE).move_to([0, -2.1, 0])
        c4 = rotulo(r"rango $=$ número de filas: \textbf{rango completo por filas}",
                    r"rank $=$ number of rows: \textbf{full row rank}", 36, WHITE).move_to([0, -2.9, 0])
        
        with self.voiceover(text=tr("""Terminamos con las matrices invertibles. <bookmark mark='c'/> Ya vimos que una matriz cuadrada es invertible si sus formas pre-escalonadas no tienen columnas nulas, y solo en ese caso.""",
                                    """We finish with invertible matrices. <bookmark mark='c'/> We already saw that a square matrix is invertible if its pre-echelon forms have no zero columns, and only in that case.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(c0), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Que no haya columnas nulas significa que todas las columnas tienen pivote. <bookmark mark='n'/> Es decir, que el rango es igual al orden de la matriz. <bookmark mark='r'/> De una matriz así decimos que es de rango completo.""",
                                    """Having no zero columns means that every column has a pivot. <bookmark mark='n'/> That is, the rank equals the order of the matrix. <bookmark mark='r'/> We say that such a matrix has full rank.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(c1[0]), FadeIn(c1b), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(c1[1:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, <bookmark mark='i'/> una matriz cuadrada es invertible si es de rango completo, y solo en ese caso.""",
                                    """Therefore, <bookmark mark='i'/> a square matrix is invertible if it has full rank, and only in that case.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(c2), run_time=0.6)
            self.play(Create(marco(c2, buff=0.18)), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz del principio <bookmark mark='m'/> es de orden tres y tiene rango dos. <bookmark mark='s'/> No es de rango completo, así que es singular.""",
                                    """The matrix from the beginning <bookmark mark='m'/> has order three and rank two. <bookmark mark='s'/> It does not have full rank, so it is singular.""")) as tracker:
            self.play(FadeIn(A8), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(e1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(e2), run_time=0.5)
        self.wait(1.0)
        
        self.play(*[FadeOut(x) for x in (A8, e1, e2)], run_time=0.5)
        with self.voiceover(text=tr("""Para una matriz que no es cuadrada se distinguen dos casos. <bookmark mark='c'/> Es de rango completo por columnas si su rango es su número de columnas. <bookmark mark='f'/> Y es de rango completo por filas si su rango es su número de filas.""",
                                    """For a matrix that is not square there are two cases. <bookmark mark='c'/> It has full column rank if its rank is its number of columns. <bookmark mark='f'/> And it has full row rank if its rank is its number of rows.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(c3), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(c4), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V09_E09_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r1f = cadena_rg([Q_AE, "=", Q_A, "=", Q_EA], 48)
        r1n = Tex(r"($\Mat{E}$", tr(" invertible)", " invertible)"), tex_template=myTemplate, font_size=32).set_color(GRAY_A)
        r1n[0][1].set_color(COLOR_TAU)
        r1 = VGroup(r1f, r1n).arrange(RIGHT, buff=0.5).move_to([0, 2.0, 0])
        r2 = VGroup(cadena_rg([Q_AB, r"\le", Q_A], 48), cadena_rg([Q_AB, r"\le", Q_B], 48)).arrange(RIGHT, buff=1.0).move_to([0, 0.7, 0])
        r3 = cadena_rg([Q_At, "=", Q_A], 48).move_to([0, -0.6, 0])
        r4 = rotulo(r"Matriz cuadrada: invertible $\Longleftrightarrow$ de rango completo",
                    r"Square matrix: invertible $\Longleftrightarrow$ full rank", 40, WHITE).move_to([0, -1.9, 0])
        
        with self.voiceover(text=tr("""Resumamos. Multiplicar por una matriz invertible, <bookmark mark='e'/> por la derecha o por la izquierda, no cambia el rango.""",
                                    """Let us sum up. Multiplying by an invertible matrix, <bookmark mark='e'/> on the right or on the left, does not change the rank.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(r1), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El rango de un producto <bookmark mark='p'/> no puede ser mayor que el de ninguno de sus factores.""",
                                    """The rank of a product <bookmark mark='p'/> cannot be greater than that of either of its factors.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(r2[0]), run_time=0.5)
            self.play(FadeIn(r2[1]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Una matriz y su transpuesta <bookmark mark='t'/> tienen el mismo rango.""",
                                    """A matrix and its transpose <bookmark mark='t'/> have the same rank.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(r3), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y una matriz cuadrada es invertible <bookmark mark='c'/> si es de rango completo, y solo en ese caso.""",
                                    """And a square matrix is invertible <bookmark mark='c'/> if it has full rank, and only in that case.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(r4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la lección sobre la matriz inversa y el rango. En el próximo empezaremos una lección nueva, dedicada a los espacios vectoriales.""",
                                    """This video ends the lecture on the inverse matrix and the rank. In the next one we will start a new lecture, on vector spaces.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
