from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Eliminación Gauss-Jordan", "Gauss-Jordan elimination")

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

def t_in(i, j):
    r"""LaTeX de un intercambio, \OEin{i}{j}: intercambia los vectores i y j."""
    return rf"\OEin{{{i}}}{{{j}}}"


def t_Min(i, j, M="A", par=""):
    r"""LaTeX de la matriz M con el intercambio como subíndice a la derecha (sobre las columnas):
    \TEIC{i}{j}{\Mat{M}}. `par`: "" sin paréntesis; "pE" o "PE", toda la expresión entre paréntesis pequeños o grandes."""
    return rf"\TEIC{par}{{{i}}}{{{j}}}{{\Mat{{{M}}}}}"


def k_tau3(k0):
    """Colores de los glifos de un intercambio cuyo glifo tau es el k0 (tau [ i <=> j ]: 6 glifos): todo celeste."""
    return {k0 + d: COLOR_TAU for d in range(6)}


def partes_tau3(m, k0=0):
    """Las piezas de un intercambio dentro de la fórmula m (su glifo tau es el k0)."""
    g = m[0]
    return {"tau": g[k0], "corchetes": VGroup(g[k0 + 1], g[k0 + 5]), "i": g[k0 + 2], "flechas": g[k0 + 3], "j": g[k0 + 4]}


def tau_in(i, j, font_size=44):
    """El intercambio solo (tau con sus detalles debajo), con sus colores."""
    m = MathTex(t_in(i, j), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 6, (m.tex_string, len(m[0]))
    return m.set_color(COLOR_TAU)


def elem_in(i, j, font_size=56):
    """La matriz de intercambio con su letra, I con el intercambio como subíndice: I 0, tau 1 y los detalles hasta el 6."""
    m = MathTex(t_Min(i, j, "I"), tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 7, (m.tex_string, len(m[0]))
    return m.set_color(COLOR_TAU)


def elem_per(font_size=56):
    r"""La matriz de permutación con su letra, \MP: I 0, tau 1, [ 2, la letra de la permutación 3, ] 4."""
    m = MathTex(r"\MP", tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == 5, (m.tex_string, len(m[0]))
    return m.set_color(COLOR_TAU)


def intercambia(cols, i, j):
    """Intercambio de las columnas i y j de una matriz dada por sus columnas (índices desde 1, como en el libro).
    Devuelve las columnas nuevas."""
    nuevas = [list(c) for c in cols]
    nuevas[i-1], nuevas[j-1] = list(cols[j-1]), list(cols[i-1])
    return nuevas


def pasos_intercambio(i, j):
    """Las cuatro transformaciones elementales que intercambian los vectores i y j (ejercicio del libro): tres de
    Tipo I (número, índice que se multiplica, índice que cambia) y una de Tipo II (número, índice)."""
    return [(1, i, j), (-1, j, i), (1, i, j), (-1, i)]


def aplica(cols, paso):
    """Aplica una transformación elemental (una tupla de pasos_intercambio) a una matriz dada por sus columnas."""
    return suma_columna(cols, *paso) if len(paso) == 3 else multiplica_columna(cols, *paso)


def tau_paso(paso, font_size=40):
    """La transformación elemental de una tupla de pasos_intercambio, escrita y coloreada."""
    nl = len(str(paso[0]))
    return tau_su(*paso, font_size=font_size, nl=nl) if len(paso) == 3 else tau_pr(*paso, font_size=font_size, nl=nl)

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

def es_escalonada(cols):
    """Matriz escalonada (dada por sus columnas): toda columna que precede a una no nula es no nula y tiene su pivote
    en una fila anterior. Es decir, las no nulas van primero y sus pivotes están cada vez más abajo."""
    piv = pivotes(cols)
    return [j for i, j in piv] == list(range(len(piv))) and all(a[0] < b[0] for a, b in zip(piv, piv[1:]))


def intercambios_para_escalonar(cols):
    """Los intercambios que escalonan una matriz pre-escalonada (demostración del corolario de la eliminación
    gaussiana): se intercambia la primera columna con la que debe ir primera, después la segunda con la que debe ir
    segunda... Devuelve los pares de índices (desde 1) y las columnas de la matriz escalonada."""
    assert es_preescalonada(cols)
    piv = pivotes(cols)
    assert len({i for i, j in piv}) == len(piv), "en una matriz pre-escalonada cada pivote está en una fila distinta"
    destino = [list(cols[j]) for i, j in sorted(piv)]      # las no nulas, ordenadas por la fila de su pivote
    cur, pasos = [list(c) for c in cols], []
    for p, c in enumerate(destino):
        q = next(k for k in range(p, len(cur)) if cur[k] == c)
        if q != p:
            pasos.append((p + 1, q + 1))
            cur = intercambia(cur, p + 1, q + 1)
    assert es_escalonada(cur)
    return pasos, cur


def escalera_xy(xs, ys, filas, y_abajo, color=COLOR_PIVOTE):
    """La escalera descendente de una matriz escalonada: xs e ys son las posiciones de sus columnas y de sus filas;
    `filas`, la fila (desde 0) del pivote de cada columna no nula; y_abajo, el borde inferior. La línea pasa por
    encima de cada pivote y baja, a su derecha, hasta la altura del siguiente (tras el último, hasta abajo)."""
    px, py = xs[1] - xs[0], ys[0] - ys[1]
    pts = [[xs[0] - px/2, ys[filas[0]] + py/2, 0]]
    for k, f in enumerate(filas):
        pts.append([xs[k] + px/2, ys[f] + py/2, 0])
        pts.append([xs[k] + px/2, ys[filas[k + 1]] + py/2 if k + 1 < len(filas) else y_abajo, 0])
    e = VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(pts)
    e.es_trazo = True      # para el ensayo: una línea sobre la matriz, no un objeto que la pisa
    return e


def escalera(m, cols):
    """La escalera descendente de la matriz numérica m, de columnas cols, que debe ser escalonada."""
    assert es_escalonada(cols)
    xs, ys = [c.get_x() for c in m.get_columns()], [f.get_y() for f in m.get_rows()]
    return escalera_xy(xs, ys, [i for i, j in pivotes(cols)], ys[-1] - (ys[0] - ys[1])/2)


def flecha_in(i, j, font_size=60):
    """El paso de un intercambio: la flecha con la transformación encima (glifos 0 a 5)."""
    return flecha_tau(t_in(i, j), k_tau3(0), 6, font_size)


def viaja_columna(M, c, N, d, arco=0):
    """La columna c (desde 0) de la matriz M viaja, copiada, a la columna d de la matriz N (en arco si se da). De L04-V05."""
    return [TransformFromCopy(a, b, path_arc=arco) for a, b in zip(M.get_columns()[c], N.get_columns()[d])]


def viajan_in(Mo, Md, i, j, arco=-PI/3):
    """Las columnas de Mo viajan, copiadas, a la matriz Md, que es Mo con las columnas i y j (desde 1) intercambiadas:
    esas dos, en arco; las demás, en línea recta."""
    dest = {i - 1: j - 1, j - 1: i - 1}
    return [x for c in range(len(Mo.get_columns())) for x in viaja_columna(Mo, c, Md, dest.get(c, c), arco if c in dest else 0)]


def filas_de_pivote(m, cols, font_size=34, buff=0.3):
    """Sobre cada columna no nula de la matriz numérica m, el número de la fila de su pivote (desde 1), en verde.
    Devuelve una lista de pares (columna desde 0, número)."""
    y = m.get_brackets()[0].get_top()[1] + buff
    return [(j, tx(str(i + 1), COLOR_PIVOTE, font_size).move_to([m.get_columns()[j].get_x(), y, 0])) for i, j in pivotes(cols)]


# la matriz escalonada del libro (Sección 4.2.2): es la matriz K con las columnas reordenadas
L_COLS = [[0, 7, 6, 0, 0], [0, 0, 0, 3, 6], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]
assert es_escalonada(L_COLS) and es_preescalonada(L_COLS) and pivotes(L_COLS) == [(1, 0), (3, 1), (4, 2)]
assert es_preescalonada(K_COLS) and not es_escalonada(K_COLS)
IN_K, _fin = intercambios_para_escalonar(K_COLS)
assert IN_K == [(1, 4), (2, 4)] and _fin == L_COLS      # dos intercambios llevan K a L
K1_COLS = intercambia(K_COLS, *IN_K[0])
assert intercambia(K1_COLS, *IN_K[1]) == L_COLS

# la matriz del método de eliminación del libro, escalonada: la eliminación (tres transformaciones) y un intercambio
IN_A, G_COLS = intercambios_para_escalonar(A2_COLS)
assert IN_A == [(1, 2)] and G_COLS == [[1, 0, -6], [0, 2, 2], [0, 0, 0]] and not es_escalonada(A2_COLS)

from fractions import Fraction


def q_tex(q, frac=r"\frac"):
    """LaTeX de un número racional: el entero, o la fracción con el signo delante."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return ("-" if q < 0 else "") + rf"{frac}{{{abs(q.numerator)}}}{{{q.denominator}}}"


def matriz_q(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica con fracciones, dada por sus columnas, con las medidas de `matriz`. Sus componentes son
    fórmulas; las fracciones, pequeñas (tfrac), para que quepan en una fila."""
    return esq_matriz([[q_tex(x, r"\tfrac") for x in fila] for fila in zip(*columnas)], escala, h_buff, v_buff)


def es_reducida(cols):
    """Matriz escalonada reducida (dada por sus columnas): es escalonada, todos sus pivotes son unos y en la fila de
    cada pivote las demás componentes son ceros."""
    return es_escalonada(cols) and all(cols[j][i] == 1 and all(cols[k][i] == 0 for k in range(len(cols)) if k != j)
                                       for i, j in pivotes(cols))


def pasos_gauss_jordan(cols):
    """Los pasos de la demostración del corolario de la eliminación Gauss-Jordan para una matriz escalonada: con cada
    pivote, de izquierda a derecha, se anulan las componentes de su izquierda (transformaciones de Tipo I, una lista
    de tuplas (l, i, j) por pivote); después se divide cada columna no nula por su pivote (Tipo II, tuplas (a, i);
    solo las de los pivotes distintos de uno). Devuelve las dos listas, las columnas tras las transformaciones de
    Tipo I y las columnas de la matriz escalonada reducida."""
    assert es_escalonada(cols)
    cur, tipo1 = [[Fraction(x) for x in c] for c in cols], []
    for i, j in pivotes(cols):
        grupo = []
        for k in range(j):
            if cur[k][i] != 0:
                l = -cur[k][i]/cur[j][i]
                grupo.append((l, j + 1, k + 1))
                cur = suma_columna(cur, l, j + 1, k + 1)
        tipo1.append(grupo)
        assert pivotes(cur) == pivotes(cols) and es_escalonada(cur)   # no se deshace la forma escalonada
    medio, tipo2 = cur, []
    for i, j in pivotes(cur):
        if cur[j][i] != 1:
            tipo2.append((1/cur[j][i], j + 1))
            cur = multiplica_columna(cur, 1/cur[j][i], j + 1)
    assert es_reducida(cur)
    return tipo1, tipo2, medio, cur


def franja_izquierda(m, i, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre las componentes que hay a la izquierda de la componente (i, j) (desde 0) de la matriz
    m, en su misma fila, desde el corchete: las que la eliminación Gauss-Jordan anula cuando (i, j) es un pivote."""
    cols, filas = m.get_columns(), m.get_rows()
    assert j > 0, "a la izquierda de la primera columna no hay componentes"
    paso = cols[1].get_x() - cols[0].get_x()
    x0, x1 = cols[0].get_x() - paso/2, cols[j].get_x() - paso/2
    alto = 0.8*abs(filas[0].get_y() - filas[1].get_y())
    return Rectangle(width=x1 - x0, height=alto, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([(x0 + x1)/2, filas[i].get_y(), 0])


def det_in(i, j):
    """Detalles de un intercambio, como los escribe el libro en una flecha que agrupa varios pasos, y su número de
    glifos (para flecha_apilada, que pinta de amarillo el tercero: devolverle el celeste)."""
    return rf"\left[\mathbf{{{i}}}\rightleftharpoons\mathbf{{{j}}}\right]", 5


# la matriz escalonada reducida del libro (Sección 4.2.3): sale de la matriz escalonada L con tres transformaciones
T1_L, T2_L, LM_COLS, R_COLS = pasos_gauss_jordan(L_COLS)
assert T1_L == [[], [], [(-6, 3, 2)]] and T2_L == [(Fraction(1, 7), 1), (Fraction(1, 3), 2)]
assert LM_COLS == [[0, 7, 6, 0, 0], [0, 0, 0, 3, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]
assert R_COLS == [[0, 1, Fraction(6, 7), 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]   # la R del libro
assert es_reducida(R_COLS) and not es_reducida(L_COLS) and es_reducida(identidad(3))

# la matriz del método de eliminación del libro: su forma escalonada (L04-V07) solo necesita una transformación de Tipo II
T1_G, T2_G, _medio, GR_COLS = pasos_gauss_jordan(G_COLS)
assert T1_G == [[], []] and T2_G == [(Fraction(1, 2), 2)] and _medio == G_COLS
assert GR_COLS == [[1, 0, -6], [0, 1, 1], [0, 0, 0]]      # la de ElimGJ del libro: filas (1,0,0), (0,1,0), (-6,1,0)

class L04_V08_GaussJordan(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        
        with self.voiceover(text=tr("""En este vídeo veremos las matrices escalonadas reducidas y el método de eliminación Gauss-Jordan. Demostraremos que toda matriz se puede transformar en una matriz escalonada reducida con transformaciones elementales de sus columnas.""",
                                    """In this video we will see matrices in reduced echelon form and the method of Gauss-Jordan elimination. We will prove that every matrix can be brought to reduced echelon form with elementary operations on its columns.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices escalonadas reducidas", "Reduced echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = matriz_q(R_COLS, escala=0.75).move_to([-3.2, -0.4, 0])
        piv = pivotes(R_COLS)   # (1, 0), (3, 1), (4, 2)
        r_piv = rotulo2([r"\textbf{Pivote} de una columna no nula:", "su primera componente no nula"],
                        [r"\textbf{Pivot} of a nonzero column:", "its first nonzero component"], 32).move_to([3.3, 2.3, 0])
        d_tit = rotulo(r"Matriz \textbf{escalonada reducida}:", r"\textbf{Reduced echelon form}:", 38, COLOR_ESCALAR)
        d_1 = rotulo("1. es escalonada", "1. it is an echelon matrix", 36, WHITE)
        d_2 = rotulo("2. todos sus pivotes son unos", "2. all its pivots are ones", 36, WHITE)
        d_3 = rotulo2(["3. en la fila de cada pivote,", "las demás componentes son ceros"],
                      ["3. in each pivot's row,", "the other components are zeros"], 36, WHITE)
        VGroup(d_tit, d_1, d_2, d_3).arrange(DOWN, buff=0.3).move_to([3.3, 0.2, 0])
        esc = escalera(R, R_COLS)
        I3 = pinta_pivotes(matriz_q(identidad(3), escala=0.5), identidad(3)).move_to([3.3, -2.5, 0])
        escI = escalera(I3, identidad(3))
        
        with self.voiceover(text=tr("""Tomemos esta matriz. <bookmark mark='p'/> El pivote de una columna es su primera componente no nula. <bookmark mark='a'/> Aquí los tres pivotes son unos.""",
                                    """Take this matrix. <bookmark mark='p'/> The pivot of a column is its first nonzero component. <bookmark mark='a'/> Here the three pivots are ones.""")) as tracker:
            self.play(Write(cabecera), FadeIn(R), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_piv), run_time=0.5)
            self.wait_until_bookmark("a")
            pv = [comp(R, i, j) for i, j in piv]
            self.play(*[e.animate.set_color(COLOR_PIVOTE).scale(1.4) for e in pv], run_time=0.3)
            self.wait(0.5)
            self.play(*[e.animate.scale(1/1.4) for e in pv], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es una matriz escalonada: <bookmark mark='e'/> cada pivote está más abajo que los de su izquierda, <bookmark mark='n'/> y la columna nula está a la derecha de las demás.""",
                                    """It is an echelon matrix: <bookmark mark='e'/> each pivot is lower than the pivots to its left, <bookmark mark='n'/> and the zero column is to the right of all the others.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(Create(esc), run_time=1.2)
            self.wait_until_bookmark("n")
            fn = franja_columna(R, 3, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.6)
        
        # la fila de cada pivote: el resto son ceros
        ff = [franja_fila(R, i, COLOR_PIVOTE) for i, j in piv]
        ceros = [comp(R, i, k) for i, j in piv for k in range(len(R_COLS)) if k != j]
        with self.voiceover(text=tr("""Observe ahora la fila de cada pivote. <bookmark mark='f'/> Las demás componentes de esas filas son todas ceros.""",
                                    """Now look at the row of each pivot. <bookmark mark='f'/> The other components of those rows are all zeros.""")) as tracker:
            for f in ff:
                self.play(FadeIn(f), run_time=0.35)
            self.wait_until_bookmark("f")
            antes = senala(self, ceros, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.8)
        
        # la definición, con sus tres condiciones
        with self.voiceover(text=tr("""Decimos que una matriz es escalonada reducida <bookmark mark='r'/> si cumple estas tres condiciones. <bookmark mark='a'/> Es escalonada. <bookmark mark='b'/> Todos sus pivotes son unos. <bookmark mark='c'/> Y en la fila de cada pivote, las demás componentes son ceros.""",
                                    """We say that a matrix is in reduced echelon form <bookmark mark='r'/> if it satisfies these three conditions. <bookmark mark='a'/> It is an echelon matrix. <bookmark mark='b'/> All its pivots are ones. <bookmark mark='c'/> And in each pivot's row, the other components are zeros.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_tit), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(d_1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(d_3), run_time=0.5)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.8)
        
        # una fila sin pivote: puede tener otros números
        with self.voiceover(text=tr("""En las filas sin pivote <bookmark mark='s'/> puede haber otros números, como este seis séptimos.""",
                                    """In the rows without a pivot <bookmark mark='s'/> there can be other numbers, like this six sevenths.""")) as tracker:
            self.wait_until_bookmark("s")
            fs = franja_fila(R, 2, GRAY_B)
            self.play(FadeIn(fs), run_time=0.3)
            otro = [comp(R, 2, 0)]; antes = senala(self, otro, factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, otro, antes)
        self.play(FadeOut(fs), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='i'/> las matrices identidad son escalonadas reducidas.""",
                                    """For example, <bookmark mark='i'/> identity matrices are in reduced echelon form.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.6)
            self.play(Create(escI), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("De escalonada a escalonada reducida", "From echelon to reduced echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        M0, M1, M2 = [pinta_pivotes(matriz_q(c, escala=0.76, h_buff=0.8), c) for c in (L_COLS, LM_COLS, R_COLS)]
        (l, pi, pj), = T1_L[2]                         # (-6, 3, 2): resta de la segunda columna seis veces la tercera
        f1 = flecha_su(l, pi, pj, font_size=46, nl=2)
        f2 = flecha_apilada([det_pr(q_tex(a), i, nl=3) for a, i in T2_L], font_size=46)
        for b in f2.bloques:
            b[2:5].set_color(COLOR_ESCALAR)            # la fracción son tres glifos
        esquema([M0, f1, M1, f2, M2], -0.3, buff=0.25)
        e_0 = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(M0, DOWN, buff=0.3)
        e_2 = rotulo("escalonada reducida", "reduced echelon form", 34, COLOR_PIVOTE).next_to(M2, DOWN, buff=0.3)
        piv = pivotes(L_COLS)   # (1, 0), (3, 1), (4, 2)
        esc0, esc2 = escalera(M0, L_COLS), escalera(M2, R_COLS)
        
        with self.voiceover(text=tr("""Una matriz escalonada se puede convertir en una escalonada reducida con transformaciones elementales. <bookmark mark='k'/> Veámoslo primero en este ejemplo.""",
                                    """An echelon matrix can be brought to reduced echelon form with elementary operations. <bookmark mark='k'/> Let us see it first in this example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("k")
            self.play(FadeIn(M0), FadeIn(e_0), run_time=0.6)
            self.play(Create(esc0), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En una matriz escalonada, a la derecha de cada pivote <bookmark mark='d'/> solo hay ceros. <bookmark mark='z'/> Nos falta anular las componentes que hay a su izquierda, <bookmark mark='u'/> y convertir los pivotes en unos.""",
                                    """In an echelon matrix, to the right of each pivot <bookmark mark='d'/> there are only zeros. <bookmark mark='z'/> We still have to eliminate the components to its left, <bookmark mark='u'/> and turn the pivots into ones.""")) as tracker:
            self.wait_until_bookmark("d")
            frd = [franja_derecha(M0, i, j) for i, j in piv]
            self.play(*[FadeIn(f) for f in frd], run_time=0.4)
            self.wait_until_bookmark("z")
            fri = [franja_izquierda(M0, i, j) for i, j in piv if j > 0]
            self.play(*[FadeOut(f) for f in frd], *[FadeIn(f) for f in fri], run_time=0.4)
            self.wait_until_bookmark("u")
            self.play(*[FadeOut(f) for f in fri], run_time=0.3)
            pv = [comp(M0, i, j) for i, j in piv]; antes = destaca(self, pv, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, pv, antes)
        self.wait(0.6)
        
        # los dos primeros pivotes no tienen nada que anular a su izquierda
        with self.voiceover(text=tr("""Recorremos los pivotes de izquierda a derecha. <bookmark mark='s'/> El siete no tiene ninguna columna a su izquierda, <bookmark mark='t'/> y a la izquierda del tres ya hay un cero.""",
                                    """We go through the pivots from left to right. <bookmark mark='s'/> The seven has no column to its left, <bookmark mark='t'/> and to the left of the three there is already a zero.""")) as tracker:
            self.wait_until_bookmark("s")
            siete = [comp(M0, *piv[0])]; antes = destaca(self, siete, factor=1.4)
            self.wait_until_bookmark("t")
            suelta(self, siete, antes)
            fz = franja_izquierda(M0, *piv[1])
            tres = [comp(M0, *piv[1])]; antes = destaca(self, tres, factor=1.4)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, tres, antes)
        self.play(FadeOut(fz), run_time=0.3)
        self.wait(0.5)
        
        # el tercer pivote: a su izquierda hay un seis, que se anula con una transformación de Tipo I
        with self.voiceover(text=tr("""A la izquierda del uno, en cambio, <bookmark mark='a'/> hay un seis. Para anularlo, <bookmark mark='i'/> restamos de la segunda columna seis veces la tercera.""",
                                    """To the left of the one, however, <bookmark mark='a'/> there is a six. To eliminate it, <bookmark mark='i'/> we subtract six times the third column from the second.""")) as tracker:
            self.wait_until_bookmark("a")
            fz = franja_izquierda(M0, *piv[2])
            self.play(FadeIn(fz), run_time=0.3)
            seis = [comp(M0, piv[2][0], 1)]; antes = senala(self, seis)
            self.wait_until_bookmark("i")
            suelta(self, seis, antes)
            fa, fb = franja_columna(M0, pi - 1), franja_columna(M0, pj - 1, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fa), FadeIn(fb), FadeIn(f1), FadeIn(M1.get_brackets()), run_time=0.5)
            self.play(*[x for c in range(len(L_COLS)) for x in viaja_columna(M0, c, M1, c)], run_time=1.2)
            cero = [comp(M1, piv[2][0], 1)]; antes = senala(self, cero)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, cero, antes)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        # por último, cada columna se divide por su pivote (Tipo II)
        with self.voiceover(text=tr("""Por último dividimos cada columna por su pivote: <bookmark mark='m'/> multiplicamos la primera por un séptimo <bookmark mark='n'/> y la segunda por un tercio. <bookmark mark='q'/> El pivote de la tercera ya es un uno.""",
                                    """Finally we divide each column by its pivot: <bookmark mark='m'/> we multiply the first by one seventh <bookmark mark='n'/> and the second by one third. <bookmark mark='q'/> The pivot of the third is already a one.""")) as tracker:
            fc = None
            for marca, (a, i), bloque in zip("mn", T2_L, f2.bloques):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(M1, i - 1, COLOR_TAU)
                self.play(*([FadeOut(fc)] if fc is not None else [FadeIn(f2.asta), FadeIn(f2.tau)]), FadeIn(nueva), FadeIn(bloque), run_time=0.5)
                fc = nueva
            self.wait_until_bookmark("q")
            self.play(FadeOut(fc), run_time=0.3)
            uno = [comp(M1, *piv[2])]; antes = destaca(self, uno, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, uno, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La matriz que resulta <bookmark mark='e'/> es escalonada reducida.""",
                                    """The resulting matrix <bookmark mark='e'/> is in reduced echelon form.""")) as tracker:
            self.play(FadeIn(M2), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(Create(esc2), run_time=1.0)
            self.play(FadeIn(e_2), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Toda matriz se puede escalonar y reducir", "Every matrix has a reduced echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E1 = Tex(tr("Para toda matriz ", "For every matrix "), r"$\Mat{A}$", tr(" existe una secuencia ", " there is a sequence "),
                 r"$\OEg[1]\cdots\OEg[k]$", tex_template=myTemplate, font_size=40)
        E2 = Tex(tr("tal que ", "such that "), r"$\SITEC{1}{k}{\Mat{A}}$", tr(" es escalonada reducida", " is in reduced echelon form"),
                 tex_template=myTemplate, font_size=40)
        assert len(E1[1]) == 1 and len(E1[3]) == 7 and len(E2[1]) == 8
        E1[1].set_color(COLOR_MA); E1[3].set_color(COLOR_TAU); E2[1][0].set_color(COLOR_MA); E2[1][1:].set_color(COLOR_TAU)
        enun = VGroup(E1, E2).arrange(DOWN, buff=0.25).move_to([0, 2.2, 0])
        
        NF, NC, ESC = 5, 4, 0.8
        ECH = [["P", "*", "*", "*", "*"], ["0", "P", "*", "*", "*"], ["0", "0", "0", "P", "*"], ["0"]*5]   # las columnas, escalonadas
        _n = [[{"0": 0, "P": 2, "*": 5}[x] for x in c] for c in ECH]
        assert es_escalonada(_n) and not es_reducida(_n)
        _t1, _t2, _medio, _red = pasos_gauss_jordan(_n)
        assert [[(i, j) for l, i, j in g] for g in _t1] == [[], [(2, 1)], [(3, 1), (3, 2)]] and [i for a, i in _t2] == [1, 2, 3]
        PIV = pivotes(_n)                                       # (0, 0), (1, 1), (3, 2)
        S = esq_matriz([[r"\ast"]*NC for _ in range(NF)], ESC).move_to([-3.6, -0.85, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NF) for j in range(NC)}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        px, py = xs[1] - xs[0], ys[0] - ys[1]
        
        def cambia(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESC).set_color(color).move_to([xs[j], ys[i], 0])
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        def zona(i0, i1, j0, j1, color=COLOR_ESCALAR):
            """Franja translúcida sobre las componentes de las filas i0 a i1 y las columnas j0 a j1 del esquema (desde 0)."""
            return Rectangle(width=(j1 - j0)*px + 0.8*px, height=(i1 - i0)*py + 0.8*py, stroke_width=0, fill_color=color,
                             fill_opacity=0.25).move_to([(xs[j0] + xs[j1])/2, (ys[i0] + ys[i1])/2, 0])
        
        nomA = tx(r"\Mat{A}", COLOR_MA, 52).next_to(S, LEFT, buff=0.4)
        XD = 3.3   # centro de la mitad derecha
        p1 = rotulo2(["1. Escalonar la matriz", "(eliminación gaussiana)"],
                     ["1. Reduce it to echelon form", "(Gaussian elimination)"], 32, WHITE).move_to([XD, 0.7, 0])
        p2 = rotulo2(["2. Con cada pivote, de izquierda a derecha,", "anular las componentes de su izquierda"],
                     ["2. With each pivot, from left to right,", "eliminate the components to its left"], 32, WHITE).move_to([XD, -0.5, 0])
        p3 = rotulo2(["3. Dividir cada columna no nula", "por su pivote"],
                     ["3. Divide each nonzero column", "by its pivot"], 32, WHITE).move_to([XD, -1.7, 0])
        r_met = rotulo("Método de eliminación Gauss-Jordan", "Gauss-Jordan elimination", 40, COLOR_ESCALAR).move_to([XD, -3.0, 0])
        e_S = rotulo("escalonada reducida", "reduced echelon form", 34, COLOR_PIVOTE).next_to(S, DOWN, buff=0.3)
        esc = escalera_xy(xs, ys, [i for i, j in PIV], ys[-1] - py/2)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto se puede hacer con cualquier matriz. <bookmark mark='t'/> Para toda matriz existe una secuencia de transformaciones elementales que la convierte en una matriz escalonada reducida.""",
                                    """We are going to prove that this can be done with any matrix. <bookmark mark='t'/> For every matrix there is a sequence of elementary operations that brings it to reduced echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(enun), run_time=0.8)
        self.wait(0.8)
        
        # primer paso: escalonar (corolario de la eliminación gaussiana, L04-V07)
        with self.voiceover(text=tr("""Tomemos una matriz cualquiera. <bookmark mark='p'/> Ya demostramos que la eliminación gaussiana la convierte en una matriz escalonada con transformaciones elementales.""",
                                    """Take any matrix. <bookmark mark='p'/> We already proved that Gaussian elimination turns it into an echelon matrix with elementary operations.""")) as tracker:
            self.play(FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], FadeIn(nomA), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(p1), FadeOut(nomA), run_time=0.5)
            self.play(*[a for j, col in enumerate(ECH) for i, t in enumerate(col) if t != "*"
                        for a in cambia(i, j, r"\blacksquare" if t == "P" else "0", COLOR_PIVOTE if t == "P" else WHITE)], run_time=0.9)
            self.play(Create(esc), run_time=1.0)
        self.wait(0.8)
        
        # segundo paso: con cada pivote, anular las componentes de su izquierda. El segundo pivote
        (i2, j2), (i3, j3) = PIV[1], PIV[2]
        with self.voiceover(text=tr("""Después recorremos los pivotes de izquierda a derecha, <bookmark mark='o'/> y con cada uno anulamos las componentes de su izquierda. <bookmark mark='s'/> Con el segundo pivote, <bookmark mark='c'/> restamos de la primera columna el múltiplo de la segunda que anula esta componente.""",
                                    """Then we go through the pivots from left to right, <bookmark mark='o'/> and with each one we eliminate the components to its left. <bookmark mark='s'/> With the second pivot, <bookmark mark='c'/> we subtract from the first column the multiple of the second that makes this component zero.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(p2), run_time=0.5)
            self.wait_until_bookmark("s")
            pv = [cel[(i2, j2)]]; antes_pv = destaca(self, pv, factor=1.4)
            fz = zona(i2, i2, 0, j2 - 1)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait_until_bookmark("c")
            fa, fb = zona(0, NF - 1, j2, j2), zona(0, NF - 1, 0, 0, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fa), FadeIn(fb), run_time=0.4)
            self.wait(max(0.3, tracker.get_remaining_duration() - 1.2))
            self.play(*cambia(i2, 0, "0"), run_time=0.6)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            suelta(self, pv, antes_pv)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        # por qué no se deshace la forma escalonada
        with self.voiceover(text=tr("""Esta transformación no deshace la forma escalonada. La columna del pivote <bookmark mark='z'/> tiene ceros por encima de él, <bookmark mark='f'/> así que la primera columna solo cambia de la fila del pivote hacia abajo. <bookmark mark='p'/> Y el pivote de la primera columna está más arriba, porque la matriz es escalonada.""",
                                    """This operation does not undo the echelon form. The pivot's column <bookmark mark='z'/> has zeros above the pivot, <bookmark mark='f'/> so the first column only changes from the pivot's row downwards. <bookmark mark='p'/> And the pivot of the first column is higher up, because the matrix is an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("z")
            encima = [cel[(i, j2)] for i in range(i2)]; antes = senala(self, encima)
            self.wait_until_bookmark("f")
            suelta(self, encima, antes)
            fb = zona(i2, NF - 1, 0, 0, COLOR_TAU)
            self.play(FadeIn(fb), run_time=0.4)
            self.wait_until_bookmark("p")
            pv = [cel[PIV[0]]]; antes = destaca(self, pv, factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, pv, antes)
        self.play(FadeOut(fb), run_time=0.3)
        self.wait(0.8)
        
        # el tercer pivote
        with self.voiceover(text=tr("""Con el tercer pivote <bookmark mark='t'/> hacemos lo mismo: <bookmark mark='c'/> anulamos las dos componentes de su izquierda. <bookmark mark='f'/> Las columnas de la izquierda solo cambian de la fila de este pivote hacia abajo. <bookmark mark='k'/> Por tanto, conservan sus pivotes y el cero que ya habíamos logrado.""",
                                    """With the third pivot <bookmark mark='t'/> we do the same: <bookmark mark='c'/> we eliminate the two components to its left. <bookmark mark='f'/> The columns on the left only change from this pivot's row downwards. <bookmark mark='k'/> So they keep their pivots and the zero we had already obtained.""")) as tracker:
            self.wait_until_bookmark("t")
            pv = [cel[(i3, j3)]]; antes_pv = destaca(self, pv, factor=1.4)
            fz = zona(i3, i3, 0, j3 - 1)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(*[a for j in range(j3) for a in cambia(i3, j, "0")], run_time=0.6)
            self.wait_until_bookmark("f")
            suelta(self, pv, antes_pv)
            fb = zona(i3, NF - 1, 0, j3 - 1, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fb), run_time=0.4)
            self.wait_until_bookmark("k")
            pvs, logrado = [cel[PIV[0]], cel[PIV[1]]], [cel[(i2, 0)]]
            antes_p = destaca(self, pvs, factor=1.4); antes_c = senala(self, logrado)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, pvs + logrado, antes_p + antes_c)
        self.play(FadeOut(fb), run_time=0.3)
        self.wait(0.8)
        
        # tercer paso: dividir cada columna no nula por su pivote
        with self.voiceover(text=tr("""Por último <bookmark mark='d'/> dividimos cada columna no nula por su pivote. <bookmark mark='u'/> Los pivotes pasan a ser unos, y los ceros no cambian.""",
                                    """Finally <bookmark mark='d'/> we divide each nonzero column by its pivot. <bookmark mark='u'/> The pivots become ones, and the zeros do not change.""")) as tracker:
            self.wait_until_bookmark("d")
            fc = [zona(0, NF - 1, j, j, COLOR_TAU) for i, j in PIV]
            self.play(FadeIn(p3), *[FadeIn(f) for f in fc], run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(*[a for i, j in PIV for a in cambia(i, j, "1", COLOR_PIVOTE)], run_time=0.7)
        self.play(*[FadeOut(f) for f in fc], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz que resulta <bookmark mark='e'/> es escalonada reducida, y hemos llegado a ella con una secuencia de transformaciones elementales, <bookmark mark='c'/> como queríamos demostrar. <bookmark mark='g'/> Este procedimiento es el método de eliminación Gauss-Jordan.""",
                                    """The resulting matrix <bookmark mark='e'/> is in reduced echelon form, and we have reached it with a sequence of elementary operations, <bookmark mark='c'/> which is what we wanted to prove. <bookmark mark='g'/> This procedure is the method of Gauss-Jordan elimination.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(e_S), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
            self.wait_until_bookmark("g")
            self.play(FadeIn(r_met), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El método de eliminación Gauss-Jordan", "Gauss-Jordan elimination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz_q(A_COLS, escala=0.8)
        G = pinta_pivotes(matriz_q(G_COLS, escala=0.8), G_COLS)
        R = pinta_pivotes(matriz_q(GR_COLS, escala=0.8), GR_COLS)
        fe = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2), det_su(*PASO_2[0], nl=2), det_in(*IN_A[0])], font_size=46)
        fe.bloques[1][2:4].set_color(COLOR_ESCALAR); fe.bloques[2][2:4].set_color(COLOR_ESCALAR)   # los números -1 son dos glifos
        fe.bloques[3].set_color(COLOR_TAU)                                                         # el intercambio no tiene número
        (a2, c2), = T2_G                               # (1/2, 2): multiplica la segunda columna por un medio
        fr = flecha_pr(q_tex(a2), c2, font_size=52, nl=3)
        esquema([A, fe, G, fr, R], 0.3, buff=0.3)
        l_el = rotulo2(["eliminación", "gaussiana"], ["Gaussian", "elimination"], 28, COLOR_TAU).next_to(fe.asta, DOWN, buff=0.2)
        e_G = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(G, DOWN, buff=0.75)
        e_R = rotulo2(["escalonada", "reducida"], ["reduced", "echelon form"], 34, COLOR_PIVOTE).next_to(R, DOWN, buff=0.55)
        pivG = pivotes(G_COLS)   # (0, 0), (1, 1)
        escG, escR = escalera(G, G_COLS), escalera(R, GR_COLS)
        
        with self.voiceover(text=tr("""Apliquemos el método de eliminación Gauss-Jordan <bookmark mark='a'/> a esta matriz.""",
                                    """Let us apply Gauss-Jordan elimination <bookmark mark='a'/> to this matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), run_time=0.6)
        self.wait(0.6)
        
        # primero, la eliminación gaussiana (los pasos son los de L04-V06 y V07: aquí, en una sola flecha)
        with self.voiceover(text=tr("""Primero la escalonamos con la eliminación gaussiana. <bookmark mark='p'/> Aquí hacen falta tres transformaciones de Tipo uno y un intercambio, <bookmark mark='k'/> y llegamos a esta matriz escalonada.""",
                                    """First we reduce it to echelon form with Gaussian elimination. <bookmark mark='p'/> Here it takes three Type one operations and an interchange, <bookmark mark='k'/> and we reach this echelon matrix.""")) as tracker:
            self.play(FadeIn(l_el), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeIn(fe.asta), FadeIn(fe.tau), *[FadeIn(b) for b in fe.bloques], run_time=0.6)
            antes = destaca(self, fe.bloques, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, fe.bloques, antes)
            self.play(FadeIn(G), FadeIn(e_G), run_time=0.6)
            self.play(Create(escG), run_time=0.8)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Transforme esta matriz en una matriz escalonada reducida.",
                                             "Bring this matrix to reduced echelon form."),
                               invitacion_voz=tr("Pause el vídeo e intente transformar esta matriz escalonada en una matriz escalonada reducida.",
                                                 "Pause the video and try to bring this echelon matrix to reduced echelon form."))
        
        with self.voiceover(text=tr("""A la izquierda del primer pivote no hay ninguna columna, <bookmark mark='z'/> y a la izquierda del segundo ya hay un cero. Así que no hay nada que anular.""",
                                    """To the left of the first pivot there is no column, <bookmark mark='z'/> and to the left of the second there is already a zero. So there is nothing to eliminate.""")) as tracker:
            uno = [comp(G, *pivG[0])]; antes = destaca(self, uno, factor=1.4)
            self.wait_until_bookmark("z")
            suelta(self, uno, antes)
            fz = franja_izquierda(G, *pivG[1])
            dos = [comp(G, *pivG[1])]; antes = destaca(self, dos, factor=1.4)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, dos, antes)
        self.play(FadeOut(fz), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Solo falta <bookmark mark='i'/> dividir la segunda columna por su pivote, que es un dos: <bookmark mark='m'/> la multiplicamos por un medio.""",
                                    """All that is left <bookmark mark='i'/> is to divide the second column by its pivot, which is a two: <bookmark mark='m'/> we multiply it by one half.""")) as tracker:
            self.wait_until_bookmark("i")
            fc = franja_columna(G, c2 - 1, COLOR_TAU)
            self.play(FadeIn(fc), run_time=0.3)
            dos = [comp(G, *pivG[1])]; antes = destaca(self, dos, factor=1.4)
            self.wait_until_bookmark("m")
            suelta(self, dos, antes)
            self.play(FadeIn(fr), FadeIn(R.get_brackets()), run_time=0.5)
            self.play(*[x for c in range(len(G_COLS)) for x in viaja_columna(G, c, R, c)], run_time=1.0)
        self.play(FadeOut(fc), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los dos pivotes son unos, <bookmark mark='f'/> y en sus filas las demás componentes son ceros. <bookmark mark='e'/> La matriz es escalonada reducida.""",
                                    """Both pivots are ones, <bookmark mark='f'/> and in their rows the other components are zeros. <bookmark mark='e'/> The matrix is in reduced echelon form.""")) as tracker:
            pr = [comp(R, i, j) for i, j in pivotes(GR_COLS)]; antes = destaca(self, pr, factor=1.4)
            self.wait_until_bookmark("f")
            suelta(self, pr, antes)
            ff = [franja_fila(R, i, COLOR_PIVOTE) for i, j in pivotes(GR_COLS)]
            self.play(*[FadeIn(f) for f in ff], run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(*[FadeOut(f) for f in ff], Create(escR), run_time=0.8)
            self.play(FadeIn(e_R), run_time=0.4)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XS = [-4.5, 0, 4.5]
        P, G, R = [pinta_pivotes(matriz_q(c, escala=0.55), c).move_to([x, 1.85, 0]) for c, x in zip((A2_COLS, G_COLS, GR_COLS), XS)]
        nombres = [rotulo(es, en, 34, COLOR_PIVOTE).move_to([x, 0.75, 0])
                   for (es, en), x in zip([("pre-escalonada", "pre-echelon"), ("escalonada", "echelon"), ("escalonada reducida", "reduced echelon form")], XS)]
        cond = [rotulo2(es, en, 28, WHITE).move_to([x, 0.0, 0])
                for (es, en), x in zip([(["a la derecha de cada pivote,", "solo hay ceros"], ["to the right of each pivot,", "only zeros"]),
                                        (["además, cada pivote más abajo", "y las columnas nulas, a la derecha"], ["also, each pivot lower down", "and the zero columns on the right"]),
                                        (["además, cada pivote es un 1", "y el resto de su fila, ceros"], ["also, each pivot is a 1", "and the rest of its row, zeros"])], XS)]
        metodos = [rotulo(es, en, 28, COLOR_TAU).move_to([x, -0.8, 0])
                   for (es, en), x in zip([("método de eliminación", "elimination method"), ("eliminación gaussiana", "Gaussian elimination"),
                                           ("eliminación Gauss-Jordan", "Gauss-Jordan elimination")], XS)]
        r_teo = rotulo2(["Cualquier matriz se puede pre-escalonar, escalonar, o escalonar y reducir", "con una secuencia de transformaciones elementales"],
                        ["Every matrix has a pre-echelon, an echelon and a reduced echelon form,", "each reached with a sequence of elementary operations"], 34, COLOR_ESCALAR).move_to([0, -1.85, 0])
        r_for = rotulo2([r"\textbf{Forma escalonada reducida}:", "la matriz que resulta de la eliminación Gauss-Jordan"],
                        [r"\textbf{Reduced echelon form}:", "the matrix that results from Gauss-Jordan elimination"], 30).move_to([0, -3.1, 0])
        escG, escR = escalera(G, G_COLS), escalera(R, GR_COLS)
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> Una matriz es pre-escalonada si las componentes a la derecha de cada pivote son nulas.""",
                                    """Let us sum up. <bookmark mark='a'/> A matrix is in pre-echelon form if the components to the right of each pivot are zero.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(P), FadeIn(nombres[0]), FadeIn(cond[0]), run_time=0.6)
            fd = [franja_derecha(P, i, j) for i, j in pivotes(A2_COLS)]
            self.play(*[FadeIn(f) for f in fd], run_time=0.4)
        self.play(*[FadeOut(f) for f in fd], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Es escalonada <bookmark mark='b'/> si, además, cada pivote está más abajo que los de su izquierda, y las columnas nulas están a la derecha.""",
                                    """It is an echelon matrix <bookmark mark='b'/> if, in addition, each pivot is lower than the pivots to its left, and the zero columns are on the right.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(G), FadeIn(nombres[1]), FadeIn(cond[1]), run_time=0.6)
            self.play(Create(escG), run_time=0.8)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y es escalonada reducida <bookmark mark='c'/> si, además, cada pivote es un uno, y las demás componentes de su fila son ceros.""",
                                    """And it is in reduced echelon form <bookmark mark='c'/> if, in addition, each pivot is a one, and the other components of its row are zeros.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(R), FadeIn(nombres[2]), FadeIn(cond[2]), run_time=0.6)
            self.play(Create(escR), run_time=0.8)
            ff = [franja_fila(R, i, COLOR_PIVOTE) for i, j in pivotes(GR_COLS)]
            self.play(*[FadeIn(f) for f in ff], run_time=0.4)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cualquier matriz se puede pre-escalonar, escalonar, o escalonar y reducir, <bookmark mark='t'/> con una secuencia de transformaciones elementales. Para ello tenemos <bookmark mark='x'/> el método de eliminación, <bookmark mark='y'/> la eliminación gaussiana <bookmark mark='z'/> y la eliminación Gauss-Jordan.""",
                                    """Every matrix can be reduced to pre-echelon form, to echelon form, or to reduced echelon form, <bookmark mark='t'/> with a sequence of elementary operations. For that we have <bookmark mark='x'/> the elimination method, <bookmark mark='y'/> Gaussian elimination, <bookmark mark='z'/> and Gauss-Jordan elimination.""")) as tracker:
            self.play(FadeIn(r_teo[0]), run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_teo[1]), run_time=0.5)
            self.play(Create(marco(r_teo, buff=0.18)), run_time=0.6)
            for marca, m in zip("xyz", metodos):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(m), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la matriz que resulta de la eliminación Gauss-Jordan <bookmark mark='f'/> la llamamos una forma escalonada reducida de la matriz inicial.""",
                                    """The matrix that results from Gauss-Jordan elimination <bookmark mark='f'/> is called a reduced echelon form of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(Create(marco(R, COLOR_PIVOTE, buff=0.1)), FadeIn(r_for), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la cuarta lección. En el próximo vídeo empezaremos la quinta lección, con la inversa de una matriz.""",
                                    """This video is the last one of the fourth lecture. In the next video we will start the fifth lecture, with the inverse of a matrix.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V08_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V08_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        
        with self.voiceover(text=tr("""En este vídeo veremos las matrices escalonadas reducidas y el método de eliminación Gauss-Jordan. Demostraremos que toda matriz se puede transformar en una matriz escalonada reducida con transformaciones elementales de sus columnas.""",
                                    """In this video we will see matrices in reduced echelon form and the method of Gauss-Jordan elimination. We will prove that every matrix can be brought to reduced echelon form with elementary operations on its columns.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V08_E02_Reducida(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices escalonadas reducidas", "Reduced echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = matriz_q(R_COLS, escala=0.75).move_to([-3.2, -0.4, 0])
        piv = pivotes(R_COLS)   # (1, 0), (3, 1), (4, 2)
        r_piv = rotulo2([r"\textbf{Pivote} de una columna no nula:", "su primera componente no nula"],
                        [r"\textbf{Pivot} of a nonzero column:", "its first nonzero component"], 32).move_to([3.3, 2.3, 0])
        d_tit = rotulo(r"Matriz \textbf{escalonada reducida}:", r"\textbf{Reduced echelon form}:", 38, COLOR_ESCALAR)
        d_1 = rotulo("1. es escalonada", "1. it is an echelon matrix", 36, WHITE)
        d_2 = rotulo("2. todos sus pivotes son unos", "2. all its pivots are ones", 36, WHITE)
        d_3 = rotulo2(["3. en la fila de cada pivote,", "las demás componentes son ceros"],
                      ["3. in each pivot's row,", "the other components are zeros"], 36, WHITE)
        VGroup(d_tit, d_1, d_2, d_3).arrange(DOWN, buff=0.3).move_to([3.3, 0.2, 0])
        esc = escalera(R, R_COLS)
        I3 = pinta_pivotes(matriz_q(identidad(3), escala=0.5), identidad(3)).move_to([3.3, -2.5, 0])
        escI = escalera(I3, identidad(3))
        
        with self.voiceover(text=tr("""Tomemos esta matriz. <bookmark mark='p'/> El pivote de una columna es su primera componente no nula. <bookmark mark='a'/> Aquí los tres pivotes son unos.""",
                                    """Take this matrix. <bookmark mark='p'/> The pivot of a column is its first nonzero component. <bookmark mark='a'/> Here the three pivots are ones.""")) as tracker:
            self.play(Write(cabecera), FadeIn(R), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_piv), run_time=0.5)
            self.wait_until_bookmark("a")
            pv = [comp(R, i, j) for i, j in piv]
            self.play(*[e.animate.set_color(COLOR_PIVOTE).scale(1.4) for e in pv], run_time=0.3)
            self.wait(0.5)
            self.play(*[e.animate.scale(1/1.4) for e in pv], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es una matriz escalonada: <bookmark mark='e'/> cada pivote está más abajo que los de su izquierda, <bookmark mark='n'/> y la columna nula está a la derecha de las demás.""",
                                    """It is an echelon matrix: <bookmark mark='e'/> each pivot is lower than the pivots to its left, <bookmark mark='n'/> and the zero column is to the right of all the others.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(Create(esc), run_time=1.2)
            self.wait_until_bookmark("n")
            fn = franja_columna(R, 3, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.6)
        
        # la fila de cada pivote: el resto son ceros
        ff = [franja_fila(R, i, COLOR_PIVOTE) for i, j in piv]
        ceros = [comp(R, i, k) for i, j in piv for k in range(len(R_COLS)) if k != j]
        with self.voiceover(text=tr("""Observe ahora la fila de cada pivote. <bookmark mark='f'/> Las demás componentes de esas filas son todas ceros.""",
                                    """Now look at the row of each pivot. <bookmark mark='f'/> The other components of those rows are all zeros.""")) as tracker:
            for f in ff:
                self.play(FadeIn(f), run_time=0.35)
            self.wait_until_bookmark("f")
            antes = senala(self, ceros, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.8)
        
        # la definición, con sus tres condiciones
        with self.voiceover(text=tr("""Decimos que una matriz es escalonada reducida <bookmark mark='r'/> si cumple estas tres condiciones. <bookmark mark='a'/> Es escalonada. <bookmark mark='b'/> Todos sus pivotes son unos. <bookmark mark='c'/> Y en la fila de cada pivote, las demás componentes son ceros.""",
                                    """We say that a matrix is in reduced echelon form <bookmark mark='r'/> if it satisfies these three conditions. <bookmark mark='a'/> It is an echelon matrix. <bookmark mark='b'/> All its pivots are ones. <bookmark mark='c'/> And in each pivot's row, the other components are zeros.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_tit), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(d_1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(d_3), run_time=0.5)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.8)
        
        # una fila sin pivote: puede tener otros números
        with self.voiceover(text=tr("""En las filas sin pivote <bookmark mark='s'/> puede haber otros números, como este seis séptimos.""",
                                    """In the rows without a pivot <bookmark mark='s'/> there can be other numbers, like this six sevenths.""")) as tracker:
            self.wait_until_bookmark("s")
            fs = franja_fila(R, 2, GRAY_B)
            self.play(FadeIn(fs), run_time=0.3)
            otro = [comp(R, 2, 0)]; antes = senala(self, otro, factor=1.3)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, otro, antes)
        self.play(FadeOut(fs), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='i'/> las matrices identidad son escalonadas reducidas.""",
                                    """For example, <bookmark mark='i'/> identity matrices are in reduced echelon form.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.6)
            self.play(Create(escI), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V08_E03_Reducir(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("De escalonada a escalonada reducida", "From echelon to reduced echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        M0, M1, M2 = [pinta_pivotes(matriz_q(c, escala=0.76, h_buff=0.8), c) for c in (L_COLS, LM_COLS, R_COLS)]
        (l, pi, pj), = T1_L[2]                         # (-6, 3, 2): resta de la segunda columna seis veces la tercera
        f1 = flecha_su(l, pi, pj, font_size=46, nl=2)
        f2 = flecha_apilada([det_pr(q_tex(a), i, nl=3) for a, i in T2_L], font_size=46)
        for b in f2.bloques:
            b[2:5].set_color(COLOR_ESCALAR)            # la fracción son tres glifos
        esquema([M0, f1, M1, f2, M2], -0.3, buff=0.25)
        e_0 = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(M0, DOWN, buff=0.3)
        e_2 = rotulo("escalonada reducida", "reduced echelon form", 34, COLOR_PIVOTE).next_to(M2, DOWN, buff=0.3)
        piv = pivotes(L_COLS)   # (1, 0), (3, 1), (4, 2)
        esc0, esc2 = escalera(M0, L_COLS), escalera(M2, R_COLS)
        
        with self.voiceover(text=tr("""Una matriz escalonada se puede convertir en una escalonada reducida con transformaciones elementales. <bookmark mark='k'/> Veámoslo primero en este ejemplo.""",
                                    """An echelon matrix can be brought to reduced echelon form with elementary operations. <bookmark mark='k'/> Let us see it first in this example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("k")
            self.play(FadeIn(M0), FadeIn(e_0), run_time=0.6)
            self.play(Create(esc0), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En una matriz escalonada, a la derecha de cada pivote <bookmark mark='d'/> solo hay ceros. <bookmark mark='z'/> Nos falta anular las componentes que hay a su izquierda, <bookmark mark='u'/> y convertir los pivotes en unos.""",
                                    """In an echelon matrix, to the right of each pivot <bookmark mark='d'/> there are only zeros. <bookmark mark='z'/> We still have to eliminate the components to its left, <bookmark mark='u'/> and turn the pivots into ones.""")) as tracker:
            self.wait_until_bookmark("d")
            frd = [franja_derecha(M0, i, j) for i, j in piv]
            self.play(*[FadeIn(f) for f in frd], run_time=0.4)
            self.wait_until_bookmark("z")
            fri = [franja_izquierda(M0, i, j) for i, j in piv if j > 0]
            self.play(*[FadeOut(f) for f in frd], *[FadeIn(f) for f in fri], run_time=0.4)
            self.wait_until_bookmark("u")
            self.play(*[FadeOut(f) for f in fri], run_time=0.3)
            pv = [comp(M0, i, j) for i, j in piv]; antes = destaca(self, pv, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, pv, antes)
        self.wait(0.6)
        
        # los dos primeros pivotes no tienen nada que anular a su izquierda
        with self.voiceover(text=tr("""Recorremos los pivotes de izquierda a derecha. <bookmark mark='s'/> El siete no tiene ninguna columna a su izquierda, <bookmark mark='t'/> y a la izquierda del tres ya hay un cero.""",
                                    """We go through the pivots from left to right. <bookmark mark='s'/> The seven has no column to its left, <bookmark mark='t'/> and to the left of the three there is already a zero.""")) as tracker:
            self.wait_until_bookmark("s")
            siete = [comp(M0, *piv[0])]; antes = destaca(self, siete, factor=1.4)
            self.wait_until_bookmark("t")
            suelta(self, siete, antes)
            fz = franja_izquierda(M0, *piv[1])
            tres = [comp(M0, *piv[1])]; antes = destaca(self, tres, factor=1.4)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, tres, antes)
        self.play(FadeOut(fz), run_time=0.3)
        self.wait(0.5)
        
        # el tercer pivote: a su izquierda hay un seis, que se anula con una transformación de Tipo I
        with self.voiceover(text=tr("""A la izquierda del uno, en cambio, <bookmark mark='a'/> hay un seis. Para anularlo, <bookmark mark='i'/> restamos de la segunda columna seis veces la tercera.""",
                                    """To the left of the one, however, <bookmark mark='a'/> there is a six. To eliminate it, <bookmark mark='i'/> we subtract six times the third column from the second.""")) as tracker:
            self.wait_until_bookmark("a")
            fz = franja_izquierda(M0, *piv[2])
            self.play(FadeIn(fz), run_time=0.3)
            seis = [comp(M0, piv[2][0], 1)]; antes = senala(self, seis)
            self.wait_until_bookmark("i")
            suelta(self, seis, antes)
            fa, fb = franja_columna(M0, pi - 1), franja_columna(M0, pj - 1, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fa), FadeIn(fb), FadeIn(f1), FadeIn(M1.get_brackets()), run_time=0.5)
            self.play(*[x for c in range(len(L_COLS)) for x in viaja_columna(M0, c, M1, c)], run_time=1.2)
            cero = [comp(M1, piv[2][0], 1)]; antes = senala(self, cero)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, cero, antes)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        # por último, cada columna se divide por su pivote (Tipo II)
        with self.voiceover(text=tr("""Por último dividimos cada columna por su pivote: <bookmark mark='m'/> multiplicamos la primera por un séptimo <bookmark mark='n'/> y la segunda por un tercio. <bookmark mark='q'/> El pivote de la tercera ya es un uno.""",
                                    """Finally we divide each column by its pivot: <bookmark mark='m'/> we multiply the first by one seventh <bookmark mark='n'/> and the second by one third. <bookmark mark='q'/> The pivot of the third is already a one.""")) as tracker:
            fc = None
            for marca, (a, i), bloque in zip("mn", T2_L, f2.bloques):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(M1, i - 1, COLOR_TAU)
                self.play(*([FadeOut(fc)] if fc is not None else [FadeIn(f2.asta), FadeIn(f2.tau)]), FadeIn(nueva), FadeIn(bloque), run_time=0.5)
                fc = nueva
            self.wait_until_bookmark("q")
            self.play(FadeOut(fc), run_time=0.3)
            uno = [comp(M1, *piv[2])]; antes = destaca(self, uno, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, uno, antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La matriz que resulta <bookmark mark='e'/> es escalonada reducida.""",
                                    """The resulting matrix <bookmark mark='e'/> is in reduced echelon form.""")) as tracker:
            self.play(FadeIn(M2), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(Create(esc2), run_time=1.0)
            self.play(FadeIn(e_2), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V08_E04_Corolario(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Toda matriz se puede escalonar y reducir", "Every matrix has a reduced echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E1 = Tex(tr("Para toda matriz ", "For every matrix "), r"$\Mat{A}$", tr(" existe una secuencia ", " there is a sequence "),
                 r"$\OEg[1]\cdots\OEg[k]$", tex_template=myTemplate, font_size=40)
        E2 = Tex(tr("tal que ", "such that "), r"$\SITEC{1}{k}{\Mat{A}}$", tr(" es escalonada reducida", " is in reduced echelon form"),
                 tex_template=myTemplate, font_size=40)
        assert len(E1[1]) == 1 and len(E1[3]) == 7 and len(E2[1]) == 8
        E1[1].set_color(COLOR_MA); E1[3].set_color(COLOR_TAU); E2[1][0].set_color(COLOR_MA); E2[1][1:].set_color(COLOR_TAU)
        enun = VGroup(E1, E2).arrange(DOWN, buff=0.25).move_to([0, 2.2, 0])
        
        NF, NC, ESC = 5, 4, 0.8
        ECH = [["P", "*", "*", "*", "*"], ["0", "P", "*", "*", "*"], ["0", "0", "0", "P", "*"], ["0"]*5]   # las columnas, escalonadas
        _n = [[{"0": 0, "P": 2, "*": 5}[x] for x in c] for c in ECH]
        assert es_escalonada(_n) and not es_reducida(_n)
        _t1, _t2, _medio, _red = pasos_gauss_jordan(_n)
        assert [[(i, j) for l, i, j in g] for g in _t1] == [[], [(2, 1)], [(3, 1), (3, 2)]] and [i for a, i in _t2] == [1, 2, 3]
        PIV = pivotes(_n)                                       # (0, 0), (1, 1), (3, 2)
        S = esq_matriz([[r"\ast"]*NC for _ in range(NF)], ESC).move_to([-3.6, -0.85, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NF) for j in range(NC)}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        px, py = xs[1] - xs[0], ys[0] - ys[1]
        
        def cambia(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESC).set_color(color).move_to([xs[j], ys[i], 0])
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        def zona(i0, i1, j0, j1, color=COLOR_ESCALAR):
            """Franja translúcida sobre las componentes de las filas i0 a i1 y las columnas j0 a j1 del esquema (desde 0)."""
            return Rectangle(width=(j1 - j0)*px + 0.8*px, height=(i1 - i0)*py + 0.8*py, stroke_width=0, fill_color=color,
                             fill_opacity=0.25).move_to([(xs[j0] + xs[j1])/2, (ys[i0] + ys[i1])/2, 0])
        
        nomA = tx(r"\Mat{A}", COLOR_MA, 52).next_to(S, LEFT, buff=0.4)
        XD = 3.3   # centro de la mitad derecha
        p1 = rotulo2(["1. Escalonar la matriz", "(eliminación gaussiana)"],
                     ["1. Reduce it to echelon form", "(Gaussian elimination)"], 32, WHITE).move_to([XD, 0.7, 0])
        p2 = rotulo2(["2. Con cada pivote, de izquierda a derecha,", "anular las componentes de su izquierda"],
                     ["2. With each pivot, from left to right,", "eliminate the components to its left"], 32, WHITE).move_to([XD, -0.5, 0])
        p3 = rotulo2(["3. Dividir cada columna no nula", "por su pivote"],
                     ["3. Divide each nonzero column", "by its pivot"], 32, WHITE).move_to([XD, -1.7, 0])
        r_met = rotulo("Método de eliminación Gauss-Jordan", "Gauss-Jordan elimination", 40, COLOR_ESCALAR).move_to([XD, -3.0, 0])
        e_S = rotulo("escalonada reducida", "reduced echelon form", 34, COLOR_PIVOTE).next_to(S, DOWN, buff=0.3)
        esc = escalera_xy(xs, ys, [i for i, j in PIV], ys[-1] - py/2)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto se puede hacer con cualquier matriz. <bookmark mark='t'/> Para toda matriz existe una secuencia de transformaciones elementales que la convierte en una matriz escalonada reducida.""",
                                    """We are going to prove that this can be done with any matrix. <bookmark mark='t'/> For every matrix there is a sequence of elementary operations that brings it to reduced echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(enun), run_time=0.8)
        self.wait(0.8)
        
        # primer paso: escalonar (corolario de la eliminación gaussiana, L04-V07)
        with self.voiceover(text=tr("""Tomemos una matriz cualquiera. <bookmark mark='p'/> Ya demostramos que la eliminación gaussiana la convierte en una matriz escalonada con transformaciones elementales.""",
                                    """Take any matrix. <bookmark mark='p'/> We already proved that Gaussian elimination turns it into an echelon matrix with elementary operations.""")) as tracker:
            self.play(FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], FadeIn(nomA), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(p1), FadeOut(nomA), run_time=0.5)
            self.play(*[a for j, col in enumerate(ECH) for i, t in enumerate(col) if t != "*"
                        for a in cambia(i, j, r"\blacksquare" if t == "P" else "0", COLOR_PIVOTE if t == "P" else WHITE)], run_time=0.9)
            self.play(Create(esc), run_time=1.0)
        self.wait(0.8)
        
        # segundo paso: con cada pivote, anular las componentes de su izquierda. El segundo pivote
        (i2, j2), (i3, j3) = PIV[1], PIV[2]
        with self.voiceover(text=tr("""Después recorremos los pivotes de izquierda a derecha, <bookmark mark='o'/> y con cada uno anulamos las componentes de su izquierda. <bookmark mark='s'/> Con el segundo pivote, <bookmark mark='c'/> restamos de la primera columna el múltiplo de la segunda que anula esta componente.""",
                                    """Then we go through the pivots from left to right, <bookmark mark='o'/> and with each one we eliminate the components to its left. <bookmark mark='s'/> With the second pivot, <bookmark mark='c'/> we subtract from the first column the multiple of the second that makes this component zero.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(p2), run_time=0.5)
            self.wait_until_bookmark("s")
            pv = [cel[(i2, j2)]]; antes_pv = destaca(self, pv, factor=1.4)
            fz = zona(i2, i2, 0, j2 - 1)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait_until_bookmark("c")
            fa, fb = zona(0, NF - 1, j2, j2), zona(0, NF - 1, 0, 0, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fa), FadeIn(fb), run_time=0.4)
            self.wait(max(0.3, tracker.get_remaining_duration() - 1.2))
            self.play(*cambia(i2, 0, "0"), run_time=0.6)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            suelta(self, pv, antes_pv)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        # por qué no se deshace la forma escalonada
        with self.voiceover(text=tr("""Esta transformación no deshace la forma escalonada. La columna del pivote <bookmark mark='z'/> tiene ceros por encima de él, <bookmark mark='f'/> así que la primera columna solo cambia de la fila del pivote hacia abajo. <bookmark mark='p'/> Y el pivote de la primera columna está más arriba, porque la matriz es escalonada.""",
                                    """This operation does not undo the echelon form. The pivot's column <bookmark mark='z'/> has zeros above the pivot, <bookmark mark='f'/> so the first column only changes from the pivot's row downwards. <bookmark mark='p'/> And the pivot of the first column is higher up, because the matrix is an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("z")
            encima = [cel[(i, j2)] for i in range(i2)]; antes = senala(self, encima)
            self.wait_until_bookmark("f")
            suelta(self, encima, antes)
            fb = zona(i2, NF - 1, 0, 0, COLOR_TAU)
            self.play(FadeIn(fb), run_time=0.4)
            self.wait_until_bookmark("p")
            pv = [cel[PIV[0]]]; antes = destaca(self, pv, factor=1.4)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, pv, antes)
        self.play(FadeOut(fb), run_time=0.3)
        self.wait(0.8)
        
        # el tercer pivote
        with self.voiceover(text=tr("""Con el tercer pivote <bookmark mark='t'/> hacemos lo mismo: <bookmark mark='c'/> anulamos las dos componentes de su izquierda. <bookmark mark='f'/> Las columnas de la izquierda solo cambian de la fila de este pivote hacia abajo. <bookmark mark='k'/> Por tanto, conservan sus pivotes y el cero que ya habíamos logrado.""",
                                    """With the third pivot <bookmark mark='t'/> we do the same: <bookmark mark='c'/> we eliminate the two components to its left. <bookmark mark='f'/> The columns on the left only change from this pivot's row downwards. <bookmark mark='k'/> So they keep their pivots and the zero we had already obtained.""")) as tracker:
            self.wait_until_bookmark("t")
            pv = [cel[(i3, j3)]]; antes_pv = destaca(self, pv, factor=1.4)
            fz = zona(i3, i3, 0, j3 - 1)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait_until_bookmark("c")
            self.play(*[a for j in range(j3) for a in cambia(i3, j, "0")], run_time=0.6)
            self.wait_until_bookmark("f")
            suelta(self, pv, antes_pv)
            fb = zona(i3, NF - 1, 0, j3 - 1, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fb), run_time=0.4)
            self.wait_until_bookmark("k")
            pvs, logrado = [cel[PIV[0]], cel[PIV[1]]], [cel[(i2, 0)]]
            antes_p = destaca(self, pvs, factor=1.4); antes_c = senala(self, logrado)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, pvs + logrado, antes_p + antes_c)
        self.play(FadeOut(fb), run_time=0.3)
        self.wait(0.8)
        
        # tercer paso: dividir cada columna no nula por su pivote
        with self.voiceover(text=tr("""Por último <bookmark mark='d'/> dividimos cada columna no nula por su pivote. <bookmark mark='u'/> Los pivotes pasan a ser unos, y los ceros no cambian.""",
                                    """Finally <bookmark mark='d'/> we divide each nonzero column by its pivot. <bookmark mark='u'/> The pivots become ones, and the zeros do not change.""")) as tracker:
            self.wait_until_bookmark("d")
            fc = [zona(0, NF - 1, j, j, COLOR_TAU) for i, j in PIV]
            self.play(FadeIn(p3), *[FadeIn(f) for f in fc], run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(*[a for i, j in PIV for a in cambia(i, j, "1", COLOR_PIVOTE)], run_time=0.7)
        self.play(*[FadeOut(f) for f in fc], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz que resulta <bookmark mark='e'/> es escalonada reducida, y hemos llegado a ella con una secuencia de transformaciones elementales, <bookmark mark='c'/> como queríamos demostrar. <bookmark mark='g'/> Este procedimiento es el método de eliminación Gauss-Jordan.""",
                                    """The resulting matrix <bookmark mark='e'/> is in reduced echelon form, and we have reached it with a sequence of elementary operations, <bookmark mark='c'/> which is what we wanted to prove. <bookmark mark='g'/> This procedure is the method of Gauss-Jordan elimination.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(e_S), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
            self.wait_until_bookmark("g")
            self.play(FadeIn(r_met), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L04_V08_E05_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El método de eliminación Gauss-Jordan", "Gauss-Jordan elimination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz_q(A_COLS, escala=0.8)
        G = pinta_pivotes(matriz_q(G_COLS, escala=0.8), G_COLS)
        R = pinta_pivotes(matriz_q(GR_COLS, escala=0.8), GR_COLS)
        fe = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2), det_su(*PASO_2[0], nl=2), det_in(*IN_A[0])], font_size=46)
        fe.bloques[1][2:4].set_color(COLOR_ESCALAR); fe.bloques[2][2:4].set_color(COLOR_ESCALAR)   # los números -1 son dos glifos
        fe.bloques[3].set_color(COLOR_TAU)                                                         # el intercambio no tiene número
        (a2, c2), = T2_G                               # (1/2, 2): multiplica la segunda columna por un medio
        fr = flecha_pr(q_tex(a2), c2, font_size=52, nl=3)
        esquema([A, fe, G, fr, R], 0.3, buff=0.3)
        l_el = rotulo2(["eliminación", "gaussiana"], ["Gaussian", "elimination"], 28, COLOR_TAU).next_to(fe.asta, DOWN, buff=0.2)
        e_G = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(G, DOWN, buff=0.75)
        e_R = rotulo2(["escalonada", "reducida"], ["reduced", "echelon form"], 34, COLOR_PIVOTE).next_to(R, DOWN, buff=0.55)
        pivG = pivotes(G_COLS)   # (0, 0), (1, 1)
        escG, escR = escalera(G, G_COLS), escalera(R, GR_COLS)
        
        with self.voiceover(text=tr("""Apliquemos el método de eliminación Gauss-Jordan <bookmark mark='a'/> a esta matriz.""",
                                    """Let us apply Gauss-Jordan elimination <bookmark mark='a'/> to this matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), run_time=0.6)
        self.wait(0.6)
        
        # primero, la eliminación gaussiana (los pasos son los de L04-V06 y V07: aquí, en una sola flecha)
        with self.voiceover(text=tr("""Primero la escalonamos con la eliminación gaussiana. <bookmark mark='p'/> Aquí hacen falta tres transformaciones de Tipo uno y un intercambio, <bookmark mark='k'/> y llegamos a esta matriz escalonada.""",
                                    """First we reduce it to echelon form with Gaussian elimination. <bookmark mark='p'/> Here it takes three Type one operations and an interchange, <bookmark mark='k'/> and we reach this echelon matrix.""")) as tracker:
            self.play(FadeIn(l_el), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeIn(fe.asta), FadeIn(fe.tau), *[FadeIn(b) for b in fe.bloques], run_time=0.6)
            antes = destaca(self, fe.bloques, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, fe.bloques, antes)
            self.play(FadeIn(G), FadeIn(e_G), run_time=0.6)
            self.play(Create(escG), run_time=0.8)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Transforme esta matriz en una matriz escalonada reducida.",
                                             "Bring this matrix to reduced echelon form."),
                               invitacion_voz=tr("Pause el vídeo e intente transformar esta matriz escalonada en una matriz escalonada reducida.",
                                                 "Pause the video and try to bring this echelon matrix to reduced echelon form."))
        
        with self.voiceover(text=tr("""A la izquierda del primer pivote no hay ninguna columna, <bookmark mark='z'/> y a la izquierda del segundo ya hay un cero. Así que no hay nada que anular.""",
                                    """To the left of the first pivot there is no column, <bookmark mark='z'/> and to the left of the second there is already a zero. So there is nothing to eliminate.""")) as tracker:
            uno = [comp(G, *pivG[0])]; antes = destaca(self, uno, factor=1.4)
            self.wait_until_bookmark("z")
            suelta(self, uno, antes)
            fz = franja_izquierda(G, *pivG[1])
            dos = [comp(G, *pivG[1])]; antes = destaca(self, dos, factor=1.4)
            self.play(FadeIn(fz), run_time=0.3)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, dos, antes)
        self.play(FadeOut(fz), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Solo falta <bookmark mark='i'/> dividir la segunda columna por su pivote, que es un dos: <bookmark mark='m'/> la multiplicamos por un medio.""",
                                    """All that is left <bookmark mark='i'/> is to divide the second column by its pivot, which is a two: <bookmark mark='m'/> we multiply it by one half.""")) as tracker:
            self.wait_until_bookmark("i")
            fc = franja_columna(G, c2 - 1, COLOR_TAU)
            self.play(FadeIn(fc), run_time=0.3)
            dos = [comp(G, *pivG[1])]; antes = destaca(self, dos, factor=1.4)
            self.wait_until_bookmark("m")
            suelta(self, dos, antes)
            self.play(FadeIn(fr), FadeIn(R.get_brackets()), run_time=0.5)
            self.play(*[x for c in range(len(G_COLS)) for x in viaja_columna(G, c, R, c)], run_time=1.0)
        self.play(FadeOut(fc), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los dos pivotes son unos, <bookmark mark='f'/> y en sus filas las demás componentes son ceros. <bookmark mark='e'/> La matriz es escalonada reducida.""",
                                    """Both pivots are ones, <bookmark mark='f'/> and in their rows the other components are zeros. <bookmark mark='e'/> The matrix is in reduced echelon form.""")) as tracker:
            pr = [comp(R, i, j) for i, j in pivotes(GR_COLS)]; antes = destaca(self, pr, factor=1.4)
            self.wait_until_bookmark("f")
            suelta(self, pr, antes)
            ff = [franja_fila(R, i, COLOR_PIVOTE) for i, j in pivotes(GR_COLS)]
            self.play(*[FadeIn(f) for f in ff], run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(*[FadeOut(f) for f in ff], Create(escR), run_time=0.8)
            self.play(FadeIn(e_R), run_time=0.4)
        self.wait(1.5)   # entre escenas

class L04_V08_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XS = [-4.5, 0, 4.5]
        P, G, R = [pinta_pivotes(matriz_q(c, escala=0.55), c).move_to([x, 1.85, 0]) for c, x in zip((A2_COLS, G_COLS, GR_COLS), XS)]
        nombres = [rotulo(es, en, 34, COLOR_PIVOTE).move_to([x, 0.75, 0])
                   for (es, en), x in zip([("pre-escalonada", "pre-echelon"), ("escalonada", "echelon"), ("escalonada reducida", "reduced echelon form")], XS)]
        cond = [rotulo2(es, en, 28, WHITE).move_to([x, 0.0, 0])
                for (es, en), x in zip([(["a la derecha de cada pivote,", "solo hay ceros"], ["to the right of each pivot,", "only zeros"]),
                                        (["además, cada pivote más abajo", "y las columnas nulas, a la derecha"], ["also, each pivot lower down", "and the zero columns on the right"]),
                                        (["además, cada pivote es un 1", "y el resto de su fila, ceros"], ["also, each pivot is a 1", "and the rest of its row, zeros"])], XS)]
        metodos = [rotulo(es, en, 28, COLOR_TAU).move_to([x, -0.8, 0])
                   for (es, en), x in zip([("método de eliminación", "elimination method"), ("eliminación gaussiana", "Gaussian elimination"),
                                           ("eliminación Gauss-Jordan", "Gauss-Jordan elimination")], XS)]
        r_teo = rotulo2(["Cualquier matriz se puede pre-escalonar, escalonar, o escalonar y reducir", "con una secuencia de transformaciones elementales"],
                        ["Every matrix has a pre-echelon, an echelon and a reduced echelon form,", "each reached with a sequence of elementary operations"], 34, COLOR_ESCALAR).move_to([0, -1.85, 0])
        r_for = rotulo2([r"\textbf{Forma escalonada reducida}:", "la matriz que resulta de la eliminación Gauss-Jordan"],
                        [r"\textbf{Reduced echelon form}:", "the matrix that results from Gauss-Jordan elimination"], 30).move_to([0, -3.1, 0])
        escG, escR = escalera(G, G_COLS), escalera(R, GR_COLS)
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> Una matriz es pre-escalonada si las componentes a la derecha de cada pivote son nulas.""",
                                    """Let us sum up. <bookmark mark='a'/> A matrix is in pre-echelon form if the components to the right of each pivot are zero.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(P), FadeIn(nombres[0]), FadeIn(cond[0]), run_time=0.6)
            fd = [franja_derecha(P, i, j) for i, j in pivotes(A2_COLS)]
            self.play(*[FadeIn(f) for f in fd], run_time=0.4)
        self.play(*[FadeOut(f) for f in fd], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Es escalonada <bookmark mark='b'/> si, además, cada pivote está más abajo que los de su izquierda, y las columnas nulas están a la derecha.""",
                                    """It is an echelon matrix <bookmark mark='b'/> if, in addition, each pivot is lower than the pivots to its left, and the zero columns are on the right.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(G), FadeIn(nombres[1]), FadeIn(cond[1]), run_time=0.6)
            self.play(Create(escG), run_time=0.8)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y es escalonada reducida <bookmark mark='c'/> si, además, cada pivote es un uno, y las demás componentes de su fila son ceros.""",
                                    """And it is in reduced echelon form <bookmark mark='c'/> if, in addition, each pivot is a one, and the other components of its row are zeros.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(R), FadeIn(nombres[2]), FadeIn(cond[2]), run_time=0.6)
            self.play(Create(escR), run_time=0.8)
            ff = [franja_fila(R, i, COLOR_PIVOTE) for i, j in pivotes(GR_COLS)]
            self.play(*[FadeIn(f) for f in ff], run_time=0.4)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cualquier matriz se puede pre-escalonar, escalonar, o escalonar y reducir, <bookmark mark='t'/> con una secuencia de transformaciones elementales. Para ello tenemos <bookmark mark='x'/> el método de eliminación, <bookmark mark='y'/> la eliminación gaussiana <bookmark mark='z'/> y la eliminación Gauss-Jordan.""",
                                    """Every matrix can be reduced to pre-echelon form, to echelon form, or to reduced echelon form, <bookmark mark='t'/> with a sequence of elementary operations. For that we have <bookmark mark='x'/> the elimination method, <bookmark mark='y'/> Gaussian elimination, <bookmark mark='z'/> and Gauss-Jordan elimination.""")) as tracker:
            self.play(FadeIn(r_teo[0]), run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_teo[1]), run_time=0.5)
            self.play(Create(marco(r_teo, buff=0.18)), run_time=0.6)
            for marca, m in zip("xyz", metodos):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(m), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la matriz que resulta de la eliminación Gauss-Jordan <bookmark mark='f'/> la llamamos una forma escalonada reducida de la matriz inicial.""",
                                    """The matrix that results from Gauss-Jordan elimination <bookmark mark='f'/> is called a reduced echelon form of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(Create(marco(R, COLOR_PIVOTE, buff=0.1)), FadeIn(r_for), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la cuarta lección. En el próximo vídeo empezaremos la quinta lección, con la inversa de una matriz.""",
                                    """This video is the last one of the fourth lecture. In the next video we will start the fifth lecture, with the inverse of a matrix.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
