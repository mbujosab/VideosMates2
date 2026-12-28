from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Eliminación gaussiana", "Gaussian elimination")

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

class L04_V07_EliminacionGaussiana(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        
        with self.voiceover(text=tr("""En este vídeo veremos las matrices escalonadas y el método de eliminación gaussiana. Demostraremos que toda matriz se puede escalonar con transformaciones elementales de sus columnas.""",
                                    """In this video we will see echelon matrices and the method of Gaussian elimination. We will prove that every matrix can be reduced to echelon form with elementary operations on its columns.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices escalonadas", "Echelon matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L = matriz(L_COLS, escala=0.75).move_to([-3.2, -0.4, 0])
        piv = pivotes(L_COLS)   # (1, 0), (3, 1), (4, 2)
        r_piv = rotulo2([r"\textbf{Pivote} de una columna no nula:", "su primera componente no nula"],
                        [r"\textbf{Pivot} of a nonzero column:", "its first nonzero component"], 32).move_to([3.3, 2.25, 0])
        d_tit = rotulo(r"Matriz \textbf{escalonada}:", r"\textbf{Echelon} matrix:", 38, COLOR_ESCALAR)
        d_1 = rotulo2(["1. cada pivote está más abajo", "que los pivotes de su izquierda"],
                      ["1. each pivot is lower", "than the pivots to its left"], 36, WHITE)
        d_2 = rotulo2(["2. las columnas nulas están", "a la derecha de las demás"],
                      ["2. the zero columns are", "to the right of all the others"], 36, WHITE)
        VGroup(d_tit, d_1, d_2).arrange(DOWN, buff=0.32).move_to([3.3, -0.05, 0])
        r_esc = rotulo("escalera descendente", "descending staircase", 36, COLOR_PIVOTE).move_to([3.3, -2.5, 0])
        num = [tx(str(i + 1), COLOR_PIVOTE, 40).next_to(L.get_brackets()[0], LEFT, buff=0.3).set_y(L.get_rows()[i].get_y())
               for i, j in piv]
        esc = escalera(L, L_COLS)
        
        with self.voiceover(text=tr("""Tomemos esta matriz. <bookmark mark='p'/> El pivote de una columna es su primera componente no nula: <bookmark mark='a'/> este siete, <bookmark mark='b'/> este tres <bookmark mark='c'/> y este uno.""",
                                    """Take this matrix. <bookmark mark='p'/> The pivot of a column is its first nonzero component: <bookmark mark='a'/> this seven, <bookmark mark='b'/> this three, <bookmark mark='c'/> and the one at the bottom.""")) as tracker:
            self.play(Write(cabecera), FadeIn(L), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_piv), run_time=0.5)
            for marca, (i, j) in zip("abc", piv):
                self.wait_until_bookmark(marca)
                nombra_pivote(self, comp(L, i, j), run_time=0.25)
        self.wait(0.8)
        
        # la fila de cada pivote: las franjas se quedan, para que se vea que bajan
        ff = [franja_fila(L, i, COLOR_PIVOTE) for i, j in piv]
        with self.voiceover(text=tr("""Observe ahora la fila de cada pivote. <bookmark mark='a'/> El primero está en la segunda fila, <bookmark mark='b'/> el siguiente en la cuarta <bookmark mark='c'/> y el último en la quinta.""",
                                    """Now look at the row of each pivot. <bookmark mark='a'/> The first one is in the second row, <bookmark mark='b'/> the next one in the fourth, <bookmark mark='c'/> and the last one in the fifth.""")) as tracker:
            for marca, f, n in zip("abc", ff, num):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(f), FadeIn(n), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Conforme nos movemos de izquierda a derecha, <bookmark mark='d'/> cada pivote está más abajo que los anteriores.""",
                                    """As we move from left to right, <bookmark mark='d'/> each pivot is lower than the previous ones.""")) as tracker:
            self.wait_until_bookmark("d")
            pn = [comp(L, i, j) for i, j in piv] + num
            antes = destaca(self, pn, factor=1.35)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, pn, antes)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y la columna nula <bookmark mark='n'/> está a la derecha de todas las demás.""",
                                    """And the zero column <bookmark mark='n'/> is to the right of all the others.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_columna(L, 3, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
        self.wait(0.8)
        
        # la definición, con sus dos condiciones
        with self.voiceover(text=tr("""Decimos que una matriz es escalonada <bookmark mark='r'/> si cumple esas dos condiciones. <bookmark mark='a'/> Cada pivote está más abajo que los pivotes de su izquierda. <bookmark mark='b'/> Y las columnas nulas, si las hay, están a la derecha de las demás.""",
                                    """We say that a matrix is an echelon matrix <bookmark mark='r'/> if it satisfies those two conditions. <bookmark mark='a'/> Each pivot is lower than the pivots to its left. <bookmark mark='b'/> And the zero columns, if there are any, are to the right of all the others.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_tit), FadeOut(fn), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(d_1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_2), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Los pivotes describen <bookmark mark='e'/> una escalera descendente, <bookmark mark='r'/> y de ahí viene el nombre de matriz escalonada.""",
                                    """The pivots trace <bookmark mark='e'/> a descending staircase, <bookmark mark='r'/> and that is where the name echelon matrix comes from.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(Create(esc), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_esc), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Escalonada y pre-escalonada", "Echelon and pre-echelon"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L = pinta_pivotes(matriz(L_COLS, escala=0.75), L_COLS).move_to([-3.2, -0.6, 0])
        e_L = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(L, DOWN, buff=0.3)
        piv = pivotes(L_COLS)   # (1, 0), (3, 1), (4, 2)
        fr = [franja_derecha(L, i, j) for i, j in piv]
        ceros = [comp(L, i, k) for i, j in piv for k in range(j + 1, len(L_COLS))]
        d_pre = rotulo2([r"Matriz \textbf{pre-escalonada}:", "las componentes a la derecha", "de cada pivote son nulas"],
                        [r"\textbf{Pre-echelon} matrix:", "the components to the right", "of each pivot are zero"], 36, WHITE).move_to([3.3, -0.4, 0])
        d_pre[0].set_color(COLOR_ESCALAR)
        r_con = rotulo("Toda matriz escalonada es pre-escalonada", "Every echelon matrix is a pre-echelon matrix", 38, COLOR_ESCALAR).move_to([0, 2.3, 0])
        K = pinta_pivotes(matriz(K_COLS, escala=0.75), K_COLS).move_to([3.3, -0.6, 0])
        e_K = Tex(tr("pre-escalonada,", "pre-echelon,"), tr(" pero no escalonada", " but not echelon"), tex_template=myTemplate, font_size=34).set_color(GRAY_A)
        e_K.next_to(K, DOWN, buff=0.3)
        pivK = pivotes(K_COLS)   # (3, 0), (4, 2), (1, 3)
        
        with self.voiceover(text=tr("""Observe ahora, en esta matriz escalonada, las componentes que hay <bookmark mark='d'/> a la derecha de cada pivote, en su misma fila. <bookmark mark='z'/> Todas son ceros.""",
                                    """Now look, in this echelon matrix, at the components <bookmark mark='d'/> to the right of each pivot, in its own row. <bookmark mark='z'/> They are all zeros.""")) as tracker:
            self.play(Write(cabecera), FadeIn(L), FadeIn(e_L), run_time=1.0)
            self.wait_until_bookmark("d")
            for f in fr:
                self.play(FadeIn(f), run_time=0.4)
            self.wait_until_bookmark("z")
            antes = senala(self, ceros)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        # el argumento, con el pivote 7: una columna a su derecha, o es nula, o tiene su pivote más abajo
        with self.voiceover(text=tr("""No es una casualidad. Una columna situada a la derecha de un pivote, <bookmark mark='n'/> o bien es nula, <bookmark mark='p'/> o bien tiene su pivote más abajo. <bookmark mark='s'/> Y por encima de un pivote solo hay ceros. <bookmark mark='z'/> En los dos casos, su componente en la fila del pivote es cero.""",
                                    """This is no coincidence. A column to the right of a pivot <bookmark mark='n'/> is either a zero column, <bookmark mark='p'/> or has its pivot lower down. <bookmark mark='s'/> And above a pivot there are only zeros. <bookmark mark='z'/> In both cases, its component in the pivot's row is zero.""")) as tracker:
            siete = [comp(L, *piv[0])]
            self.play(FadeOut(fr[1]), FadeOut(fr[2]), run_time=0.4)
            antes7 = destaca(self, siete, factor=1.35)
            self.wait_until_bookmark("n")
            fn = franja_columna(L, 3, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("p")
            fc = franja_columna(L, 1, GRAY_B)
            self.play(FadeOut(fn), FadeIn(fc), run_time=0.3)
            tres = [comp(L, *piv[1])]; antes3 = destaca(self, tres, factor=1.35)
            self.wait_until_bookmark("s")
            encima = [comp(L, i, 1) for i in range(piv[1][0])]; antes = senala(self, encima)
            self.wait_until_bookmark("z")
            suelta(self, encima + tres, antes + antes3)
            fila7 = [comp(L, piv[0][0], k) for k in range(1, len(L_COLS))]
            self.play(FadeOut(fc), run_time=0.3)
            antes = senala(self, fila7)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, fila7 + siete, antes + antes7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Lo mismo ocurre con cualquier pivote de una matriz escalonada. <bookmark mark='r'/> Y una matriz es pre-escalonada si las componentes a la derecha de cada pivote son nulas. <bookmark mark='t'/> Así pues, toda matriz escalonada es pre-escalonada.""",
                                    """The same happens with any pivot of an echelon matrix. <bookmark mark='r'/> And a matrix is pre-echelon if the components to the right of each pivot are zero. <bookmark mark='t'/> So every echelon matrix is a pre-echelon matrix.""")) as tracker:
            self.play(FadeIn(fr[1]), FadeIn(fr[2]), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pre), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_con), run_time=0.5)
            self.play(Create(marco(r_con, buff=0.18)), run_time=0.6)
        self.wait(1.0)
        
        # al revés no: la matriz K del libro es pre-escalonada y no es escalonada
        self.play(FadeOut(d_pre), *[FadeOut(f) for f in fr], run_time=0.5)
        with self.voiceover(text=tr("""Al revés no es cierto. <bookmark mark='k'/> Esta otra matriz es pre-escalonada, <bookmark mark='f'/> pero sus pivotes no bajan de izquierda a derecha: <bookmark mark='u'/> el de la última columna está más arriba que los otros dos. <bookmark mark='n'/> Además, tiene una columna nula a la izquierda de dos columnas que no lo son.""",
                                    """The converse is not true. <bookmark mark='k'/> This other matrix is pre-echelon, <bookmark mark='f'/> but its pivots do not go down from left to right: <bookmark mark='u'/> the pivot of the last column is higher than the other two. <bookmark mark='n'/> Besides, it has a zero column to the left of two columns that are not zero.""")) as tracker:
            self.wait_until_bookmark("k")
            frK = [franja_derecha(K, i, j) for i, j in pivK if j < len(K_COLS) - 1]
            self.play(FadeIn(K), FadeIn(e_K[0]), run_time=0.6)
            self.play(*[FadeIn(f) for f in frK], run_time=0.4)
            self.wait_until_bookmark("f")
            self.play(*[FadeOut(f) for f in frK], FadeIn(e_K[1]), run_time=0.4)
            self.wait_until_bookmark("u")
            fu = franja_fila(K, pivK[2][0], COLOR_ESCALAR)
            self.play(FadeIn(fu), run_time=0.3)
            ult = [comp(K, *pivK[2])]; antes = destaca(self, ult, factor=1.35)
            self.wait_until_bookmark("n")
            suelta(self, ult, antes)
            fn = franja_columna(K, 1, GRAY_B)
            self.play(FadeOut(fu), FadeIn(fn), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Reordenar las columnas", "Reordering the columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        K0, K1, K2 = [pinta_pivotes(matriz(c, escala=0.76, h_buff=0.85), c) for c in (K_COLS, K1_COLS, L_COLS)]
        f1, f2 = flecha_in(*IN_K[0], font_size=50), flecha_in(*IN_K[1], font_size=50)
        esquema([K0, f1, K1, f2, K2], -0.2, buff=0.3)
        nf = dict(filas_de_pivote(K0, K_COLS))     # columna -> número de la fila de su pivote
        e_K = rotulo("pre-escalonada", "pre-echelon", 34).next_to(K0, DOWN, buff=0.3)
        e_L = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(K2, DOWN, buff=0.3)
        esc = escalera(K2, L_COLS)
        
        with self.voiceover(text=tr("""Una matriz pre-escalonada se puede convertir en una matriz escalonada reordenando sus columnas. <bookmark mark='k'/> Veámoslo primero en este ejemplo.""",
                                    """A pre-echelon matrix can be turned into an echelon matrix by reordering its columns. <bookmark mark='k'/> Let us see it first in this example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K0), FadeIn(e_K), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los pivotes de esta matriz <bookmark mark='a'/> están en las filas cuarta, <bookmark mark='b'/> quinta <bookmark mark='c'/> y segunda.""",
                                    """The pivots of this matrix <bookmark mark='a'/> are in the fourth row, <bookmark mark='b'/> the fifth <bookmark mark='c'/> and the second.""")) as tracker:
            for marca, (i, j) in zip("abc", pivotes(K_COLS)):
                self.wait_until_bookmark(marca)
                ff = franja_fila(K0, i, COLOR_PIVOTE)
                self.play(FadeIn(ff), FadeIn(nf[j]), run_time=0.3)
                self.play(FadeOut(ff), run_time=0.25)
        self.wait(0.6)
        
        # primer intercambio: la columna del pivote más alto, al primer lugar
        with self.voiceover(text=tr("""La columna que debe ir primera es la del pivote más alto, <bookmark mark='u'/> que ahora está en el cuarto lugar. <bookmark mark='i'/> Así que intercambiamos la primera columna y la cuarta.""",
                                    """The column that must go first is the one with the highest pivot, <bookmark mark='u'/> which is now in fourth place. <bookmark mark='i'/> So we interchange the first column and the fourth.""")) as tracker:
            self.wait_until_bookmark("u")
            fa = franja_columna(K0, 3)
            self.play(FadeIn(fa), run_time=0.3)
            alto = [nf[3]]; antes = destaca(self, alto, factor=1.4)
            self.wait_until_bookmark("i")
            suelta(self, alto, antes)
            fb = franja_columna(K0, 0)
            self.play(FadeIn(fb), FadeIn(f1), FadeIn(K1.get_brackets()), run_time=0.5)
            self.play(*viajan_in(K0, K1, *IN_K[0]), run_time=1.2)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        # segundo intercambio: la columna del pivote siguiente, al segundo lugar
        with self.voiceover(text=tr("""En el segundo lugar debe ir la columna del pivote siguiente, <bookmark mark='u'/> que ha quedado en el cuarto lugar. <bookmark mark='i'/> Intercambiamos la segunda columna y la cuarta.""",
                                    """The second place is for the column with the next pivot, <bookmark mark='u'/> which is now in fourth place. <bookmark mark='i'/> We interchange the second column and the fourth.""")) as tracker:
            self.wait_until_bookmark("u")
            fa = franja_columna(K1, 3)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("i")
            fb = franja_columna(K1, 1)
            self.play(FadeIn(fb), FadeIn(f2), FadeIn(K2.get_brackets()), run_time=0.5)
            self.play(*viajan_in(K1, K2, *IN_K[1]), run_time=1.2)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La tercera columna <bookmark mark='t'/> ya está en su sitio, <bookmark mark='n'/> y la columna nula ha quedado a la derecha. <bookmark mark='e'/> La matriz que resulta es escalonada.""",
                                    """The third column <bookmark mark='t'/> is already in its place, <bookmark mark='n'/> and the zero column has ended up on the right. <bookmark mark='e'/> The resulting matrix is an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("t")
            ft = franja_columna(K2, 2, COLOR_PIVOTE)
            self.play(FadeIn(ft), run_time=0.3)
            self.wait_until_bookmark("n")
            fn = franja_columna(K2, 3, GRAY_B)
            self.play(FadeOut(ft), FadeIn(fn), run_time=0.3)
            self.wait_until_bookmark("e")
            self.play(FadeOut(fn), Create(esc), run_time=1.0)
            self.play(FadeIn(e_L), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Toda matriz se puede escalonar", "Every matrix has an echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E1 = Tex(tr("Para toda matriz ", "For every matrix "), r"$\Mat{A}$", tr(" existe una secuencia ", " there is a sequence "),
                 r"$\OEg[1]\cdots\OEg[k]$", tex_template=myTemplate, font_size=40)
        E2 = Tex(tr("tal que ", "such that "), r"$\SITEC{1}{k}{\Mat{A}}$", tr(" es escalonada", " is an echelon matrix"),
                 tex_template=myTemplate, font_size=40)
        assert len(E1[1]) == 1 and len(E1[3]) == 7 and len(E2[1]) == 8
        E1[1].set_color(COLOR_MA); E1[3].set_color(COLOR_TAU); E2[1][0].set_color(COLOR_MA); E2[1][1:].set_color(COLOR_TAU)
        enun = VGroup(E1, E2).arrange(DOWN, buff=0.25).move_to([0, 2.2, 0])
        
        NF, NC, ESC = 4, 5, 0.8
        PRE = [["0", "P", "*", "*"], ["0"]*4, ["P", "0", "*", "*"], ["0", "0", "0", "P"], ["0"]*4]   # las columnas, pre-escalonadas
        ORDEN = [2, 0, 3, 1, 4]                                  # la columna de PRE que va a cada lugar al reordenar
        _n = [[{"0": 0, "P": 1, "*": 5}[x] for x in c] for c in PRE]
        assert es_preescalonada(_n) and not es_escalonada(_n) and intercambios_para_escalonar(_n)[1] == [_n[k] for k in ORDEN]
        filas_piv = [i for i, j in pivotes([_n[k] for k in ORDEN])]     # tras reordenar: 0, 1 y 3
        S = esq_matriz([[r"\ast"]*NC for _ in range(NF)], ESC).move_to([-3.4, -1.0, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NF) for j in range(NC)}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        px, py = xs[1] - xs[0], ys[0] - ys[1]
        
        def cambia(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESC).set_color(color).move_to([xs[j], ys[i], 0])
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        def franja_col(j, color=GRAY_B):
            return Rectangle(width=px*0.8, height=S.get_brackets()[0].height, stroke_width=0, fill_color=color,
                             fill_opacity=0.25).move_to([xs[j], S.get_y(), 0])
        
        nomA = tx(r"\Mat{A}", COLOR_MA, 52).next_to(S, LEFT, buff=0.4)
        XD = 3.5   # centro de la mitad derecha
        p1 = rotulo2(["1. Pre-escalonar la matriz", "(método de eliminación)"],
                     ["1. Reduce it to pre-echelon form", "(elimination method)"], 34, WHITE).move_to([XD, 0.75, 0])
        p2 = rotulo2(["2. Reordenar las columnas:", "las no nulas, por la fila de su pivote,", "y después las nulas"],
                     ["2. Reorder the columns:", "the nonzero ones by their pivot's row,", "and then the zero columns"], 34, WHITE).move_to([XD, -0.55, 0])
        p3 = rotulo2(["Reordenar: una secuencia de intercambios", "Intercambio: una secuencia de", "transformaciones elementales"],
                     ["Reordering: a sequence of interchanges", "Interchange: a sequence of", "elementary operations"], 32, COLOR_TAU).move_to([XD, -2.0, 0])
        r_met = rotulo("Método de eliminación gaussiana", "Gaussian elimination", 40, COLOR_ESCALAR).move_to([XD, -3.2, 0])
        e_S = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(S, DOWN, buff=0.3)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto se puede hacer con cualquier matriz. <bookmark mark='t'/> Para toda matriz existe una secuencia de transformaciones elementales que la convierte en una matriz escalonada.""",
                                    """We are going to prove that this can be done with any matrix. <bookmark mark='t'/> For every matrix there is a sequence of elementary operations that turns it into an echelon matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(enun), run_time=0.8)
        self.wait(0.8)
        
        # primer paso: pre-escalonar (Teorema de la eliminación, L04-V06)
        with self.voiceover(text=tr("""Tomemos una matriz cualquiera. <bookmark mark='p'/> Ya demostramos que el método de eliminación la pre-escalona con transformaciones elementales.""",
                                    """Take any matrix. <bookmark mark='p'/> We already proved that the elimination method reduces it to pre-echelon form with elementary operations.""")) as tracker:
            self.play(FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], FadeIn(nomA), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(p1), FadeOut(nomA), run_time=0.5)
            self.play(*[a for j, col in enumerate(PRE) for i, t in enumerate(col) if t != "*"
                        for a in cambia(i, j, r"\blacksquare" if t == "P" else "0", COLOR_PIVOTE if t == "P" else WHITE)], run_time=0.9)
        self.wait(0.8)
        
        # segundo paso: reordenar las columnas
        with self.voiceover(text=tr("""Ya vimos que en una matriz pre-escalonada <bookmark mark='f'/> cada pivote está en una fila distinta. <bookmark mark='o'/> Así que podemos reordenar sus columnas: <bookmark mark='a'/> primero las no nulas, con cada pivote más abajo que el anterior, <bookmark mark='b'/> y después las nulas.""",
                                    """We already saw that in a pre-echelon matrix <bookmark mark='f'/> each pivot is in a different row. <bookmark mark='o'/> So we can reorder its columns: <bookmark mark='a'/> first the nonzero ones, with each pivot lower than the previous one, <bookmark mark='b'/> and then the zero columns.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = [Rectangle(width=NC*px, height=0.8*py, stroke_width=0, fill_color=COLOR_PIVOTE, fill_opacity=0.25).move_to([S.get_x(), ys[i], 0])
                  for i, j in pivotes(_n)]
            for f in ff:
                self.play(FadeIn(f), run_time=0.3)
            self.wait_until_bookmark("o")
            self.play(*[FadeOut(f) for f in ff], FadeIn(p2), run_time=0.5)
            self.wait_until_bookmark("a")
            columnas = [VGroup(*[cel[(i, j)] for i in range(NF)]) for j in range(NC)]
            self.play(*[columnas[j].animate(path_arc=-PI/3 if lugar < j else PI/3).shift([xs[lugar] - xs[j], 0, 0])
                        for lugar, j in enumerate(ORDEN) if lugar != j], run_time=1.5)
            self.wait_until_bookmark("b")
            fn = [franja_col(j) for j in range(len(filas_piv), NC)]
            self.play(*[FadeIn(f) for f in fn], run_time=0.4)
        self.play(*[FadeOut(f) for f in fn], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La matriz que resulta <bookmark mark='e'/> es escalonada.""",
                                    """The resulting matrix <bookmark mark='e'/> is an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            esc = escalera_xy(xs, ys, filas_piv, ys[-1] - py/2)
            self.play(Create(esc), run_time=1.0)
            self.play(FadeIn(e_S), run_time=0.4)
        self.wait(0.8)
        
        # el reordenamiento es una secuencia de intercambios, y cada intercambio, de transformaciones elementales (L04-V05)
        with self.voiceover(text=tr("""Ese reordenamiento se consigue con intercambios, como en el ejemplo. <bookmark mark='s'/> Y ya vimos que cada intercambio es una secuencia de transformaciones elementales.""",
                                    """That reordering is done with interchanges, as in the example. <bookmark mark='s'/> And we already saw that each interchange is a sequence of elementary operations.""")) as tracker:
            self.play(FadeIn(p3[0]), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(p3[1]), FadeIn(p3[2]), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, hemos escalonado la matriz con una secuencia de transformaciones elementales, <bookmark mark='c'/> como queríamos demostrar. <bookmark mark='g'/> Este procedimiento es el método de eliminación gaussiana.""",
                                    """So we have reduced the matrix to echelon form with a sequence of elementary operations, <bookmark mark='c'/> which is what we wanted to prove. <bookmark mark='g'/> This procedure is the method of Gaussian elimination.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
            self.wait_until_bookmark("g")
            self.play(FadeIn(r_met), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El método de eliminación gaussiana", "Gaussian elimination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, escala=0.8)
        P = pinta_pivotes(matriz(A2_COLS, escala=0.8), A2_COLS)
        G = pinta_pivotes(matriz(G_COLS, escala=0.8), G_COLS)
        fe = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2), det_su(*PASO_2[0], nl=2)], font_size=50)
        fe.bloques[1][2:4].set_color(COLOR_ESCALAR); fe.bloques[2][2:4].set_color(COLOR_ESCALAR)   # los números -1 son dos glifos
        fi = flecha_in(*IN_A[0], font_size=52)
        esquema([A, fe, P, fi, G], 0.4, buff=0.3)
        l_el = rotulo("eliminación", "elimination", 28, COLOR_TAU).next_to(fe.asta, DOWN, buff=0.2)
        l_in = rotulo("intercambio", "interchange", 28, COLOR_TAU).next_to(VGroup(*fi[0][6:]), DOWN, buff=0.2)
        e_P = rotulo("pre-escalonada", "pre-echelon", 34).next_to(P, DOWN, buff=0.75)
        e_G = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(G, DOWN, buff=0.75)
        pivP = pivotes(A2_COLS)   # (1, 0), (0, 1)
        esc = escalera(G, G_COLS)
        
        with self.voiceover(text=tr("""Apliquemos el método de eliminación gaussiana <bookmark mark='a'/> a esta matriz.""",
                                    """Let us apply Gaussian elimination <bookmark mark='a'/> to this matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), run_time=0.6)
        self.wait(0.6)
        
        # primero, la eliminación (los pasos son los de L04-V06: aquí, en una sola flecha)
        with self.voiceover(text=tr("""Primero la pre-escalonamos con el método de eliminación. <bookmark mark='p'/> Aquí hacen falta tres transformaciones de Tipo uno, <bookmark mark='k'/> y llegamos a esta matriz pre-escalonada.""",
                                    """First we reduce it to pre-echelon form with the elimination method. <bookmark mark='p'/> Here it takes three Type one operations, <bookmark mark='k'/> and we reach this pre-echelon matrix.""")) as tracker:
            self.play(FadeIn(l_el), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeIn(fe.asta), FadeIn(fe.tau), *[FadeIn(b) for b in fe.bloques], run_time=0.6)
            antes = destaca(self, fe.bloques, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, fe.bloques, antes)
            fv = [franja_derecha(P, i, j) for i, j in pivP]
            self.play(FadeIn(P), FadeIn(e_P), run_time=0.6)
            self.play(*[FadeIn(f) for f in fv], run_time=0.4)
        self.play(*[FadeOut(f) for f in fv], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sus pivotes <bookmark mark='a'/> están en la segunda fila <bookmark mark='b'/> y en la primera. El pivote de la primera columna está más abajo que el de la segunda, así que esta matriz no es escalonada.""",
                                    """Its pivots <bookmark mark='a'/> are in the second row <bookmark mark='b'/> and in the first. The pivot of the first column is lower than the pivot of the second, so this matrix is not an echelon matrix.""")) as tracker:
            ff = []
            for marca, (i, j) in zip("ab", pivP):
                self.wait_until_bookmark(marca)
                ff.append(franja_fila(P, i, COLOR_PIVOTE))
                self.play(FadeIn(ff[-1]), run_time=0.3)
            self.wait(max(0.5, tracker.get_remaining_duration()))
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr("Escalone esta matriz reordenando sus columnas.",
                                             "Reorder the columns to get an echelon matrix."),
                               invitacion_voz=tr("Pause el vídeo e intente escalonar esta matriz reordenando sus columnas.",
                                                 "Pause the video and try to reduce this matrix to echelon form by reordering its columns."))
        
        with self.voiceover(text=tr("""Basta <bookmark mark='i'/> intercambiar las dos primeras columnas. <bookmark mark='n'/> La columna nula ya estaba a la derecha.""",
                                    """We just need <bookmark mark='i'/> to interchange the first two columns. <bookmark mark='n'/> The zero column was already on the right.""")) as tracker:
            self.wait_until_bookmark("i")
            fa, fb = franja_columna(P, 0), franja_columna(P, 1)
            self.play(FadeIn(fa), FadeIn(fb), FadeIn(fi), FadeIn(l_in), FadeIn(G.get_brackets()), run_time=0.5)
            self.play(*viajan_in(P, G, *IN_A[0]), run_time=1.2)
            self.wait_until_bookmark("n")
            fn = franja_columna(G, 2, GRAY_B)
            self.play(FadeOut(fa), FadeOut(fb), FadeIn(fn), run_time=0.4)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ahora cada pivote está más abajo que el anterior, <bookmark mark='e'/> y la matriz es escalonada.""",
                                    """Now each pivot is lower than the previous one, <bookmark mark='e'/> and the matrix is an echelon matrix.""")) as tracker:
            pg = [comp(G, i, j) for i, j in pivotes(G_COLS)]; antes = destaca(self, pg, factor=1.4)
            self.wait_until_bookmark("e")
            suelta(self, pg, antes)
            self.play(Create(esc), run_time=1.0)
            self.play(FadeIn(e_G), run_time=0.4)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, escala=0.55)
        P = pinta_pivotes(matriz(A2_COLS, escala=0.55), A2_COLS)
        G = pinta_pivotes(matriz(G_COLS, escala=0.55), G_COLS)
        fe = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2), det_su(*PASO_2[0], nl=2)], font_size=40)
        fe.bloques[1][2:4].set_color(COLOR_ESCALAR); fe.bloques[2][2:4].set_color(COLOR_ESCALAR)
        fi = flecha_in(*IN_A[0], font_size=44)
        esquema([A, fe, P, fi, G], 1.55, buff=0.3)
        esc = escalera(G, G_COLS)
        r_esc = rotulo2([r"\textbf{Escalonada}: cada pivote, más abajo que los de su izquierda,", "y las columnas nulas, a la derecha de las demás"],
                        [r"\textbf{Echelon}: each pivot lower than the pivots to its left,", "and the zero columns to the right of all the others"], 32, WHITE).move_to([0, 0.15, 0])
        r_pre = rotulo("Toda matriz escalonada es pre-escalonada", "Every echelon matrix is a pre-echelon matrix", 32, WHITE).move_to([0, -0.7, 0])
        r_met = rotulo(r"\textbf{Eliminación gaussiana}: pre-escalonar y reordenar las columnas",
                       r"\textbf{Gaussian elimination}: reduce to pre-echelon form and reorder the columns", 32, WHITE).move_to([0, -1.3, 0])
        r_teo = rotulo("Toda matriz se puede escalonar", "Every matrix can be reduced to echelon form", 40, COLOR_ESCALAR).move_to([0, -2.15, 0])
        r_for = rotulo("La matriz que resulta: una forma escalonada de la matriz inicial",
                       "The resulting matrix: an echelon form of the initial matrix", 32).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una matriz es escalonada <bookmark mark='r'/> si cada pivote está más abajo que los pivotes de su izquierda, y las columnas nulas están a la derecha de las demás.""",
                                    """Let us sum up. A matrix is an echelon matrix <bookmark mark='r'/> if each pivot is lower than the pivots to its left, and the zero columns are to the right of all the others.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, fe.asta, fe.tau, *fe.bloques, P, fi.op, VGroup(*fi[0][6:]), G)], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_esc), Create(esc), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Toda matriz escalonada <bookmark mark='r'/> es pre-escalonada, <bookmark mark='k'/> pero una matriz pre-escalonada puede no ser escalonada.""",
                                    """Every echelon matrix <bookmark mark='r'/> is a pre-echelon matrix, <bookmark mark='k'/> but a pre-echelon matrix may not be an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_pre), run_time=0.5)
            self.wait_until_bookmark("k")
            mk = marco(P, GRAY_B, buff=0.1)
            self.play(Create(mk), run_time=0.5)
            self.wait(max(0.5, tracker.get_remaining_duration()))
        self.play(FadeOut(mk), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""El método de eliminación gaussiana <bookmark mark='g'/> primero pre-escalona la matriz, <bookmark mark='e'/> con el método de eliminación, <bookmark mark='i'/> y después reordena sus columnas con intercambios.""",
                                    """Gaussian elimination <bookmark mark='g'/> first reduces the matrix to pre-echelon form, <bookmark mark='e'/> with the elimination method, <bookmark mark='i'/> and then reorders its columns with interchanges.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(r_met), run_time=0.5)
            self.wait_until_bookmark("e")
            antes = destaca(self, fe.bloques, factor=1.2)
            self.wait_until_bookmark("i")
            suelta(self, fe.bloques, antes)
            op = [fi.op]; antes = destaca(self, op, factor=1.25)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, op, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, toda matriz se puede escalonar con transformaciones elementales. <bookmark mark='f'/> A la matriz que resulta la llamamos una forma escalonada de la matriz inicial.""",
                                    """So every matrix can be reduced to echelon form with elementary operations. <bookmark mark='f'/> The matrix we get is called an echelon form of the initial matrix.""")) as tracker:
            self.play(FadeIn(r_teo), run_time=0.5)
            self.play(Create(marco(r_teo, buff=0.18)), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(Create(marco(G, COLOR_PIVOTE, buff=0.1)), FadeIn(r_for), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las matrices escalonadas reducidas y el método de eliminación Gauss-Jordan.""",
                                    """In the next video we will see matrices in reduced echelon form and the method of Gauss-Jordan elimination.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V07_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V07_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        
        with self.voiceover(text=tr("""En este vídeo veremos las matrices escalonadas y el método de eliminación gaussiana. Demostraremos que toda matriz se puede escalonar con transformaciones elementales de sus columnas.""",
                                    """In this video we will see echelon matrices and the method of Gaussian elimination. We will prove that every matrix can be reduced to echelon form with elementary operations on its columns.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V07_E02_Escalonada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices escalonadas", "Echelon matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L = matriz(L_COLS, escala=0.75).move_to([-3.2, -0.4, 0])
        piv = pivotes(L_COLS)   # (1, 0), (3, 1), (4, 2)
        r_piv = rotulo2([r"\textbf{Pivote} de una columna no nula:", "su primera componente no nula"],
                        [r"\textbf{Pivot} of a nonzero column:", "its first nonzero component"], 32).move_to([3.3, 2.25, 0])
        d_tit = rotulo(r"Matriz \textbf{escalonada}:", r"\textbf{Echelon} matrix:", 38, COLOR_ESCALAR)
        d_1 = rotulo2(["1. cada pivote está más abajo", "que los pivotes de su izquierda"],
                      ["1. each pivot is lower", "than the pivots to its left"], 36, WHITE)
        d_2 = rotulo2(["2. las columnas nulas están", "a la derecha de las demás"],
                      ["2. the zero columns are", "to the right of all the others"], 36, WHITE)
        VGroup(d_tit, d_1, d_2).arrange(DOWN, buff=0.32).move_to([3.3, -0.05, 0])
        r_esc = rotulo("escalera descendente", "descending staircase", 36, COLOR_PIVOTE).move_to([3.3, -2.5, 0])
        num = [tx(str(i + 1), COLOR_PIVOTE, 40).next_to(L.get_brackets()[0], LEFT, buff=0.3).set_y(L.get_rows()[i].get_y())
               for i, j in piv]
        esc = escalera(L, L_COLS)
        
        with self.voiceover(text=tr("""Tomemos esta matriz. <bookmark mark='p'/> El pivote de una columna es su primera componente no nula: <bookmark mark='a'/> este siete, <bookmark mark='b'/> este tres <bookmark mark='c'/> y este uno.""",
                                    """Take this matrix. <bookmark mark='p'/> The pivot of a column is its first nonzero component: <bookmark mark='a'/> this seven, <bookmark mark='b'/> this three, <bookmark mark='c'/> and the one at the bottom.""")) as tracker:
            self.play(Write(cabecera), FadeIn(L), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(r_piv), run_time=0.5)
            for marca, (i, j) in zip("abc", piv):
                self.wait_until_bookmark(marca)
                nombra_pivote(self, comp(L, i, j), run_time=0.25)
        self.wait(0.8)
        
        # la fila de cada pivote: las franjas se quedan, para que se vea que bajan
        ff = [franja_fila(L, i, COLOR_PIVOTE) for i, j in piv]
        with self.voiceover(text=tr("""Observe ahora la fila de cada pivote. <bookmark mark='a'/> El primero está en la segunda fila, <bookmark mark='b'/> el siguiente en la cuarta <bookmark mark='c'/> y el último en la quinta.""",
                                    """Now look at the row of each pivot. <bookmark mark='a'/> The first one is in the second row, <bookmark mark='b'/> the next one in the fourth, <bookmark mark='c'/> and the last one in the fifth.""")) as tracker:
            for marca, f, n in zip("abc", ff, num):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(f), FadeIn(n), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Conforme nos movemos de izquierda a derecha, <bookmark mark='d'/> cada pivote está más abajo que los anteriores.""",
                                    """As we move from left to right, <bookmark mark='d'/> each pivot is lower than the previous ones.""")) as tracker:
            self.wait_until_bookmark("d")
            pn = [comp(L, i, j) for i, j in piv] + num
            antes = destaca(self, pn, factor=1.35)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, pn, antes)
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Y la columna nula <bookmark mark='n'/> está a la derecha de todas las demás.""",
                                    """And the zero column <bookmark mark='n'/> is to the right of all the others.""")) as tracker:
            self.wait_until_bookmark("n")
            fn = franja_columna(L, 3, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
        self.wait(0.8)
        
        # la definición, con sus dos condiciones
        with self.voiceover(text=tr("""Decimos que una matriz es escalonada <bookmark mark='r'/> si cumple esas dos condiciones. <bookmark mark='a'/> Cada pivote está más abajo que los pivotes de su izquierda. <bookmark mark='b'/> Y las columnas nulas, si las hay, están a la derecha de las demás.""",
                                    """We say that a matrix is an echelon matrix <bookmark mark='r'/> if it satisfies those two conditions. <bookmark mark='a'/> Each pivot is lower than the pivots to its left. <bookmark mark='b'/> And the zero columns, if there are any, are to the right of all the others.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_tit), FadeOut(fn), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(d_1), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_2), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Los pivotes describen <bookmark mark='e'/> una escalera descendente, <bookmark mark='r'/> y de ahí viene el nombre de matriz escalonada.""",
                                    """The pivots trace <bookmark mark='e'/> a descending staircase, <bookmark mark='r'/> and that is where the name echelon matrix comes from.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(Create(esc), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_esc), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V07_E03_YPreEscalonada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Escalonada y pre-escalonada", "Echelon and pre-echelon"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L = pinta_pivotes(matriz(L_COLS, escala=0.75), L_COLS).move_to([-3.2, -0.6, 0])
        e_L = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(L, DOWN, buff=0.3)
        piv = pivotes(L_COLS)   # (1, 0), (3, 1), (4, 2)
        fr = [franja_derecha(L, i, j) for i, j in piv]
        ceros = [comp(L, i, k) for i, j in piv for k in range(j + 1, len(L_COLS))]
        d_pre = rotulo2([r"Matriz \textbf{pre-escalonada}:", "las componentes a la derecha", "de cada pivote son nulas"],
                        [r"\textbf{Pre-echelon} matrix:", "the components to the right", "of each pivot are zero"], 36, WHITE).move_to([3.3, -0.4, 0])
        d_pre[0].set_color(COLOR_ESCALAR)
        r_con = rotulo("Toda matriz escalonada es pre-escalonada", "Every echelon matrix is a pre-echelon matrix", 38, COLOR_ESCALAR).move_to([0, 2.3, 0])
        K = pinta_pivotes(matriz(K_COLS, escala=0.75), K_COLS).move_to([3.3, -0.6, 0])
        e_K = Tex(tr("pre-escalonada,", "pre-echelon,"), tr(" pero no escalonada", " but not echelon"), tex_template=myTemplate, font_size=34).set_color(GRAY_A)
        e_K.next_to(K, DOWN, buff=0.3)
        pivK = pivotes(K_COLS)   # (3, 0), (4, 2), (1, 3)
        
        with self.voiceover(text=tr("""Observe ahora, en esta matriz escalonada, las componentes que hay <bookmark mark='d'/> a la derecha de cada pivote, en su misma fila. <bookmark mark='z'/> Todas son ceros.""",
                                    """Now look, in this echelon matrix, at the components <bookmark mark='d'/> to the right of each pivot, in its own row. <bookmark mark='z'/> They are all zeros.""")) as tracker:
            self.play(Write(cabecera), FadeIn(L), FadeIn(e_L), run_time=1.0)
            self.wait_until_bookmark("d")
            for f in fr:
                self.play(FadeIn(f), run_time=0.4)
            self.wait_until_bookmark("z")
            antes = senala(self, ceros)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, ceros, antes)
        self.wait(0.6)
        
        # el argumento, con el pivote 7: una columna a su derecha, o es nula, o tiene su pivote más abajo
        with self.voiceover(text=tr("""No es una casualidad. Una columna situada a la derecha de un pivote, <bookmark mark='n'/> o bien es nula, <bookmark mark='p'/> o bien tiene su pivote más abajo. <bookmark mark='s'/> Y por encima de un pivote solo hay ceros. <bookmark mark='z'/> En los dos casos, su componente en la fila del pivote es cero.""",
                                    """This is no coincidence. A column to the right of a pivot <bookmark mark='n'/> is either a zero column, <bookmark mark='p'/> or has its pivot lower down. <bookmark mark='s'/> And above a pivot there are only zeros. <bookmark mark='z'/> In both cases, its component in the pivot's row is zero.""")) as tracker:
            siete = [comp(L, *piv[0])]
            self.play(FadeOut(fr[1]), FadeOut(fr[2]), run_time=0.4)
            antes7 = destaca(self, siete, factor=1.35)
            self.wait_until_bookmark("n")
            fn = franja_columna(L, 3, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("p")
            fc = franja_columna(L, 1, GRAY_B)
            self.play(FadeOut(fn), FadeIn(fc), run_time=0.3)
            tres = [comp(L, *piv[1])]; antes3 = destaca(self, tres, factor=1.35)
            self.wait_until_bookmark("s")
            encima = [comp(L, i, 1) for i in range(piv[1][0])]; antes = senala(self, encima)
            self.wait_until_bookmark("z")
            suelta(self, encima + tres, antes + antes3)
            fila7 = [comp(L, piv[0][0], k) for k in range(1, len(L_COLS))]
            self.play(FadeOut(fc), run_time=0.3)
            antes = senala(self, fila7)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, fila7 + siete, antes + antes7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Lo mismo ocurre con cualquier pivote de una matriz escalonada. <bookmark mark='r'/> Y una matriz es pre-escalonada si las componentes a la derecha de cada pivote son nulas. <bookmark mark='t'/> Así pues, toda matriz escalonada es pre-escalonada.""",
                                    """The same happens with any pivot of an echelon matrix. <bookmark mark='r'/> And a matrix is pre-echelon if the components to the right of each pivot are zero. <bookmark mark='t'/> So every echelon matrix is a pre-echelon matrix.""")) as tracker:
            self.play(FadeIn(fr[1]), FadeIn(fr[2]), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_pre), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_con), run_time=0.5)
            self.play(Create(marco(r_con, buff=0.18)), run_time=0.6)
        self.wait(1.0)
        
        # al revés no: la matriz K del libro es pre-escalonada y no es escalonada
        self.play(FadeOut(d_pre), *[FadeOut(f) for f in fr], run_time=0.5)
        with self.voiceover(text=tr("""Al revés no es cierto. <bookmark mark='k'/> Esta otra matriz es pre-escalonada, <bookmark mark='f'/> pero sus pivotes no bajan de izquierda a derecha: <bookmark mark='u'/> el de la última columna está más arriba que los otros dos. <bookmark mark='n'/> Además, tiene una columna nula a la izquierda de dos columnas que no lo son.""",
                                    """The converse is not true. <bookmark mark='k'/> This other matrix is pre-echelon, <bookmark mark='f'/> but its pivots do not go down from left to right: <bookmark mark='u'/> the pivot of the last column is higher than the other two. <bookmark mark='n'/> Besides, it has a zero column to the left of two columns that are not zero.""")) as tracker:
            self.wait_until_bookmark("k")
            frK = [franja_derecha(K, i, j) for i, j in pivK if j < len(K_COLS) - 1]
            self.play(FadeIn(K), FadeIn(e_K[0]), run_time=0.6)
            self.play(*[FadeIn(f) for f in frK], run_time=0.4)
            self.wait_until_bookmark("f")
            self.play(*[FadeOut(f) for f in frK], FadeIn(e_K[1]), run_time=0.4)
            self.wait_until_bookmark("u")
            fu = franja_fila(K, pivK[2][0], COLOR_ESCALAR)
            self.play(FadeIn(fu), run_time=0.3)
            ult = [comp(K, *pivK[2])]; antes = destaca(self, ult, factor=1.35)
            self.wait_until_bookmark("n")
            suelta(self, ult, antes)
            fn = franja_columna(K, 1, GRAY_B)
            self.play(FadeOut(fu), FadeIn(fn), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V07_E04_Reordenar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Reordenar las columnas", "Reordering the columns"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        K0, K1, K2 = [pinta_pivotes(matriz(c, escala=0.76, h_buff=0.85), c) for c in (K_COLS, K1_COLS, L_COLS)]
        f1, f2 = flecha_in(*IN_K[0], font_size=50), flecha_in(*IN_K[1], font_size=50)
        esquema([K0, f1, K1, f2, K2], -0.2, buff=0.3)
        nf = dict(filas_de_pivote(K0, K_COLS))     # columna -> número de la fila de su pivote
        e_K = rotulo("pre-escalonada", "pre-echelon", 34).next_to(K0, DOWN, buff=0.3)
        e_L = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(K2, DOWN, buff=0.3)
        esc = escalera(K2, L_COLS)
        
        with self.voiceover(text=tr("""Una matriz pre-escalonada se puede convertir en una matriz escalonada reordenando sus columnas. <bookmark mark='k'/> Veámoslo primero en este ejemplo.""",
                                    """A pre-echelon matrix can be turned into an echelon matrix by reordering its columns. <bookmark mark='k'/> Let us see it first in this example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K0), FadeIn(e_K), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Los pivotes de esta matriz <bookmark mark='a'/> están en las filas cuarta, <bookmark mark='b'/> quinta <bookmark mark='c'/> y segunda.""",
                                    """The pivots of this matrix <bookmark mark='a'/> are in the fourth row, <bookmark mark='b'/> the fifth <bookmark mark='c'/> and the second.""")) as tracker:
            for marca, (i, j) in zip("abc", pivotes(K_COLS)):
                self.wait_until_bookmark(marca)
                ff = franja_fila(K0, i, COLOR_PIVOTE)
                self.play(FadeIn(ff), FadeIn(nf[j]), run_time=0.3)
                self.play(FadeOut(ff), run_time=0.25)
        self.wait(0.6)
        
        # primer intercambio: la columna del pivote más alto, al primer lugar
        with self.voiceover(text=tr("""La columna que debe ir primera es la del pivote más alto, <bookmark mark='u'/> que ahora está en el cuarto lugar. <bookmark mark='i'/> Así que intercambiamos la primera columna y la cuarta.""",
                                    """The column that must go first is the one with the highest pivot, <bookmark mark='u'/> which is now in fourth place. <bookmark mark='i'/> So we interchange the first column and the fourth.""")) as tracker:
            self.wait_until_bookmark("u")
            fa = franja_columna(K0, 3)
            self.play(FadeIn(fa), run_time=0.3)
            alto = [nf[3]]; antes = destaca(self, alto, factor=1.4)
            self.wait_until_bookmark("i")
            suelta(self, alto, antes)
            fb = franja_columna(K0, 0)
            self.play(FadeIn(fb), FadeIn(f1), FadeIn(K1.get_brackets()), run_time=0.5)
            self.play(*viajan_in(K0, K1, *IN_K[0]), run_time=1.2)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        # segundo intercambio: la columna del pivote siguiente, al segundo lugar
        with self.voiceover(text=tr("""En el segundo lugar debe ir la columna del pivote siguiente, <bookmark mark='u'/> que ha quedado en el cuarto lugar. <bookmark mark='i'/> Intercambiamos la segunda columna y la cuarta.""",
                                    """The second place is for the column with the next pivot, <bookmark mark='u'/> which is now in fourth place. <bookmark mark='i'/> We interchange the second column and the fourth.""")) as tracker:
            self.wait_until_bookmark("u")
            fa = franja_columna(K1, 3)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("i")
            fb = franja_columna(K1, 1)
            self.play(FadeIn(fb), FadeIn(f2), FadeIn(K2.get_brackets()), run_time=0.5)
            self.play(*viajan_in(K1, K2, *IN_K[1]), run_time=1.2)
        self.play(FadeOut(fa), FadeOut(fb), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La tercera columna <bookmark mark='t'/> ya está en su sitio, <bookmark mark='n'/> y la columna nula ha quedado a la derecha. <bookmark mark='e'/> La matriz que resulta es escalonada.""",
                                    """The third column <bookmark mark='t'/> is already in its place, <bookmark mark='n'/> and the zero column has ended up on the right. <bookmark mark='e'/> The resulting matrix is an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("t")
            ft = franja_columna(K2, 2, COLOR_PIVOTE)
            self.play(FadeIn(ft), run_time=0.3)
            self.wait_until_bookmark("n")
            fn = franja_columna(K2, 3, GRAY_B)
            self.play(FadeOut(ft), FadeIn(fn), run_time=0.3)
            self.wait_until_bookmark("e")
            self.play(FadeOut(fn), Create(esc), run_time=1.0)
            self.play(FadeIn(e_L), run_time=0.4)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V07_E05_Corolario(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Toda matriz se puede escalonar", "Every matrix has an echelon form"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E1 = Tex(tr("Para toda matriz ", "For every matrix "), r"$\Mat{A}$", tr(" existe una secuencia ", " there is a sequence "),
                 r"$\OEg[1]\cdots\OEg[k]$", tex_template=myTemplate, font_size=40)
        E2 = Tex(tr("tal que ", "such that "), r"$\SITEC{1}{k}{\Mat{A}}$", tr(" es escalonada", " is an echelon matrix"),
                 tex_template=myTemplate, font_size=40)
        assert len(E1[1]) == 1 and len(E1[3]) == 7 and len(E2[1]) == 8
        E1[1].set_color(COLOR_MA); E1[3].set_color(COLOR_TAU); E2[1][0].set_color(COLOR_MA); E2[1][1:].set_color(COLOR_TAU)
        enun = VGroup(E1, E2).arrange(DOWN, buff=0.25).move_to([0, 2.2, 0])
        
        NF, NC, ESC = 4, 5, 0.8
        PRE = [["0", "P", "*", "*"], ["0"]*4, ["P", "0", "*", "*"], ["0", "0", "0", "P"], ["0"]*4]   # las columnas, pre-escalonadas
        ORDEN = [2, 0, 3, 1, 4]                                  # la columna de PRE que va a cada lugar al reordenar
        _n = [[{"0": 0, "P": 1, "*": 5}[x] for x in c] for c in PRE]
        assert es_preescalonada(_n) and not es_escalonada(_n) and intercambios_para_escalonar(_n)[1] == [_n[k] for k in ORDEN]
        filas_piv = [i for i, j in pivotes([_n[k] for k in ORDEN])]     # tras reordenar: 0, 1 y 3
        S = esq_matriz([[r"\ast"]*NC for _ in range(NF)], ESC).move_to([-3.4, -1.0, 0])
        cel = {(i, j): S.get_rows()[i][j].set_color(GRAY_B) for i in range(NF) for j in range(NC)}
        xs, ys = [c.get_x() for c in S.get_columns()], [f.get_y() for f in S.get_rows()]
        px, py = xs[1] - xs[0], ys[0] - ys[1]
        
        def cambia(i, j, t, color=WHITE):
            """La componente (i, j) del esquema pasa a ser t: animaciones."""
            vieja = cel[(i, j)]
            cel[(i, j)] = MathTex(t, tex_template=myTemplate).scale(ESC).set_color(color).move_to([xs[j], ys[i], 0])
            return [FadeOut(vieja), FadeIn(cel[(i, j)])]
        
        def franja_col(j, color=GRAY_B):
            return Rectangle(width=px*0.8, height=S.get_brackets()[0].height, stroke_width=0, fill_color=color,
                             fill_opacity=0.25).move_to([xs[j], S.get_y(), 0])
        
        nomA = tx(r"\Mat{A}", COLOR_MA, 52).next_to(S, LEFT, buff=0.4)
        XD = 3.5   # centro de la mitad derecha
        p1 = rotulo2(["1. Pre-escalonar la matriz", "(método de eliminación)"],
                     ["1. Reduce it to pre-echelon form", "(elimination method)"], 34, WHITE).move_to([XD, 0.75, 0])
        p2 = rotulo2(["2. Reordenar las columnas:", "las no nulas, por la fila de su pivote,", "y después las nulas"],
                     ["2. Reorder the columns:", "the nonzero ones by their pivot's row,", "and then the zero columns"], 34, WHITE).move_to([XD, -0.55, 0])
        p3 = rotulo2(["Reordenar: una secuencia de intercambios", "Intercambio: una secuencia de", "transformaciones elementales"],
                     ["Reordering: a sequence of interchanges", "Interchange: a sequence of", "elementary operations"], 32, COLOR_TAU).move_to([XD, -2.0, 0])
        r_met = rotulo("Método de eliminación gaussiana", "Gaussian elimination", 40, COLOR_ESCALAR).move_to([XD, -3.2, 0])
        e_S = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(S, DOWN, buff=0.3)
        
        with self.voiceover(text=tr("""Vamos a demostrar que esto se puede hacer con cualquier matriz. <bookmark mark='t'/> Para toda matriz existe una secuencia de transformaciones elementales que la convierte en una matriz escalonada.""",
                                    """We are going to prove that this can be done with any matrix. <bookmark mark='t'/> For every matrix there is a sequence of elementary operations that turns it into an echelon matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(enun), run_time=0.8)
        self.wait(0.8)
        
        # primer paso: pre-escalonar (Teorema de la eliminación, L04-V06)
        with self.voiceover(text=tr("""Tomemos una matriz cualquiera. <bookmark mark='p'/> Ya demostramos que el método de eliminación la pre-escalona con transformaciones elementales.""",
                                    """Take any matrix. <bookmark mark='p'/> We already proved that the elimination method reduces it to pre-echelon form with elementary operations.""")) as tracker:
            self.play(FadeIn(S.get_brackets()), *[FadeIn(c) for c in cel.values()], FadeIn(nomA), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(p1), FadeOut(nomA), run_time=0.5)
            self.play(*[a for j, col in enumerate(PRE) for i, t in enumerate(col) if t != "*"
                        for a in cambia(i, j, r"\blacksquare" if t == "P" else "0", COLOR_PIVOTE if t == "P" else WHITE)], run_time=0.9)
        self.wait(0.8)
        
        # segundo paso: reordenar las columnas
        with self.voiceover(text=tr("""Ya vimos que en una matriz pre-escalonada <bookmark mark='f'/> cada pivote está en una fila distinta. <bookmark mark='o'/> Así que podemos reordenar sus columnas: <bookmark mark='a'/> primero las no nulas, con cada pivote más abajo que el anterior, <bookmark mark='b'/> y después las nulas.""",
                                    """We already saw that in a pre-echelon matrix <bookmark mark='f'/> each pivot is in a different row. <bookmark mark='o'/> So we can reorder its columns: <bookmark mark='a'/> first the nonzero ones, with each pivot lower than the previous one, <bookmark mark='b'/> and then the zero columns.""")) as tracker:
            self.wait_until_bookmark("f")
            ff = [Rectangle(width=NC*px, height=0.8*py, stroke_width=0, fill_color=COLOR_PIVOTE, fill_opacity=0.25).move_to([S.get_x(), ys[i], 0])
                  for i, j in pivotes(_n)]
            for f in ff:
                self.play(FadeIn(f), run_time=0.3)
            self.wait_until_bookmark("o")
            self.play(*[FadeOut(f) for f in ff], FadeIn(p2), run_time=0.5)
            self.wait_until_bookmark("a")
            columnas = [VGroup(*[cel[(i, j)] for i in range(NF)]) for j in range(NC)]
            self.play(*[columnas[j].animate(path_arc=-PI/3 if lugar < j else PI/3).shift([xs[lugar] - xs[j], 0, 0])
                        for lugar, j in enumerate(ORDEN) if lugar != j], run_time=1.5)
            self.wait_until_bookmark("b")
            fn = [franja_col(j) for j in range(len(filas_piv), NC)]
            self.play(*[FadeIn(f) for f in fn], run_time=0.4)
        self.play(*[FadeOut(f) for f in fn], run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La matriz que resulta <bookmark mark='e'/> es escalonada.""",
                                    """The resulting matrix <bookmark mark='e'/> is an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            esc = escalera_xy(xs, ys, filas_piv, ys[-1] - py/2)
            self.play(Create(esc), run_time=1.0)
            self.play(FadeIn(e_S), run_time=0.4)
        self.wait(0.8)
        
        # el reordenamiento es una secuencia de intercambios, y cada intercambio, de transformaciones elementales (L04-V05)
        with self.voiceover(text=tr("""Ese reordenamiento se consigue con intercambios, como en el ejemplo. <bookmark mark='s'/> Y ya vimos que cada intercambio es una secuencia de transformaciones elementales.""",
                                    """That reordering is done with interchanges, as in the example. <bookmark mark='s'/> And we already saw that each interchange is a sequence of elementary operations.""")) as tracker:
            self.play(FadeIn(p3[0]), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(p3[1]), FadeIn(p3[2]), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, hemos escalonado la matriz con una secuencia de transformaciones elementales, <bookmark mark='c'/> como queríamos demostrar. <bookmark mark='g'/> Este procedimiento es el método de eliminación gaussiana.""",
                                    """So we have reduced the matrix to echelon form with a sequence of elementary operations, <bookmark mark='c'/> which is what we wanted to prove. <bookmark mark='g'/> This procedure is the method of Gaussian elimination.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(marco(enun, buff=0.15)), run_time=0.8)
            self.wait_until_bookmark("g")
            self.play(FadeIn(r_met), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L04_V07_E06_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El método de eliminación gaussiana", "Gaussian elimination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, escala=0.8)
        P = pinta_pivotes(matriz(A2_COLS, escala=0.8), A2_COLS)
        G = pinta_pivotes(matriz(G_COLS, escala=0.8), G_COLS)
        fe = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2), det_su(*PASO_2[0], nl=2)], font_size=50)
        fe.bloques[1][2:4].set_color(COLOR_ESCALAR); fe.bloques[2][2:4].set_color(COLOR_ESCALAR)   # los números -1 son dos glifos
        fi = flecha_in(*IN_A[0], font_size=52)
        esquema([A, fe, P, fi, G], 0.4, buff=0.3)
        l_el = rotulo("eliminación", "elimination", 28, COLOR_TAU).next_to(fe.asta, DOWN, buff=0.2)
        l_in = rotulo("intercambio", "interchange", 28, COLOR_TAU).next_to(VGroup(*fi[0][6:]), DOWN, buff=0.2)
        e_P = rotulo("pre-escalonada", "pre-echelon", 34).next_to(P, DOWN, buff=0.75)
        e_G = rotulo("escalonada", "echelon", 34, COLOR_PIVOTE).next_to(G, DOWN, buff=0.75)
        pivP = pivotes(A2_COLS)   # (1, 0), (0, 1)
        esc = escalera(G, G_COLS)
        
        with self.voiceover(text=tr("""Apliquemos el método de eliminación gaussiana <bookmark mark='a'/> a esta matriz.""",
                                    """Let us apply Gaussian elimination <bookmark mark='a'/> to this matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A), run_time=0.6)
        self.wait(0.6)
        
        # primero, la eliminación (los pasos son los de L04-V06: aquí, en una sola flecha)
        with self.voiceover(text=tr("""Primero la pre-escalonamos con el método de eliminación. <bookmark mark='p'/> Aquí hacen falta tres transformaciones de Tipo uno, <bookmark mark='k'/> y llegamos a esta matriz pre-escalonada.""",
                                    """First we reduce it to pre-echelon form with the elimination method. <bookmark mark='p'/> Here it takes three Type one operations, <bookmark mark='k'/> and we reach this pre-echelon matrix.""")) as tracker:
            self.play(FadeIn(l_el), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeIn(fe.asta), FadeIn(fe.tau), *[FadeIn(b) for b in fe.bloques], run_time=0.6)
            antes = destaca(self, fe.bloques, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, fe.bloques, antes)
            fv = [franja_derecha(P, i, j) for i, j in pivP]
            self.play(FadeIn(P), FadeIn(e_P), run_time=0.6)
            self.play(*[FadeIn(f) for f in fv], run_time=0.4)
        self.play(*[FadeOut(f) for f in fv], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sus pivotes <bookmark mark='a'/> están en la segunda fila <bookmark mark='b'/> y en la primera. El pivote de la primera columna está más abajo que el de la segunda, así que esta matriz no es escalonada.""",
                                    """Its pivots <bookmark mark='a'/> are in the second row <bookmark mark='b'/> and in the first. The pivot of the first column is lower than the pivot of the second, so this matrix is not an echelon matrix.""")) as tracker:
            ff = []
            for marca, (i, j) in zip("ab", pivP):
                self.wait_until_bookmark(marca)
                ff.append(franja_fila(P, i, COLOR_PIVOTE))
                self.play(FadeIn(ff[-1]), run_time=0.3)
            self.wait(max(0.5, tracker.get_remaining_duration()))
        self.play(*[FadeOut(f) for f in ff], run_time=0.3)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr("Escalone esta matriz reordenando sus columnas.",
                                             "Reorder the columns to get an echelon matrix."),
                               invitacion_voz=tr("Pause el vídeo e intente escalonar esta matriz reordenando sus columnas.",
                                                 "Pause the video and try to reduce this matrix to echelon form by reordering its columns."))
        
        with self.voiceover(text=tr("""Basta <bookmark mark='i'/> intercambiar las dos primeras columnas. <bookmark mark='n'/> La columna nula ya estaba a la derecha.""",
                                    """We just need <bookmark mark='i'/> to interchange the first two columns. <bookmark mark='n'/> The zero column was already on the right.""")) as tracker:
            self.wait_until_bookmark("i")
            fa, fb = franja_columna(P, 0), franja_columna(P, 1)
            self.play(FadeIn(fa), FadeIn(fb), FadeIn(fi), FadeIn(l_in), FadeIn(G.get_brackets()), run_time=0.5)
            self.play(*viajan_in(P, G, *IN_A[0]), run_time=1.2)
            self.wait_until_bookmark("n")
            fn = franja_columna(G, 2, GRAY_B)
            self.play(FadeOut(fa), FadeOut(fb), FadeIn(fn), run_time=0.4)
        self.play(FadeOut(fn), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Ahora cada pivote está más abajo que el anterior, <bookmark mark='e'/> y la matriz es escalonada.""",
                                    """Now each pivot is lower than the previous one, <bookmark mark='e'/> and the matrix is an echelon matrix.""")) as tracker:
            pg = [comp(G, i, j) for i, j in pivotes(G_COLS)]; antes = destaca(self, pg, factor=1.4)
            self.wait_until_bookmark("e")
            suelta(self, pg, antes)
            self.play(Create(esc), run_time=1.0)
            self.play(FadeIn(e_G), run_time=0.4)
        self.wait(1.5)   # entre escenas

class L04_V07_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, escala=0.55)
        P = pinta_pivotes(matriz(A2_COLS, escala=0.55), A2_COLS)
        G = pinta_pivotes(matriz(G_COLS, escala=0.55), G_COLS)
        fe = flecha_apilada([det_su(*PASO_1[0]), det_su(*PASO_1[1], nl=2), det_su(*PASO_2[0], nl=2)], font_size=40)
        fe.bloques[1][2:4].set_color(COLOR_ESCALAR); fe.bloques[2][2:4].set_color(COLOR_ESCALAR)
        fi = flecha_in(*IN_A[0], font_size=44)
        esquema([A, fe, P, fi, G], 1.55, buff=0.3)
        esc = escalera(G, G_COLS)
        r_esc = rotulo2([r"\textbf{Escalonada}: cada pivote, más abajo que los de su izquierda,", "y las columnas nulas, a la derecha de las demás"],
                        [r"\textbf{Echelon}: each pivot lower than the pivots to its left,", "and the zero columns to the right of all the others"], 32, WHITE).move_to([0, 0.15, 0])
        r_pre = rotulo("Toda matriz escalonada es pre-escalonada", "Every echelon matrix is a pre-echelon matrix", 32, WHITE).move_to([0, -0.7, 0])
        r_met = rotulo(r"\textbf{Eliminación gaussiana}: pre-escalonar y reordenar las columnas",
                       r"\textbf{Gaussian elimination}: reduce to pre-echelon form and reorder the columns", 32, WHITE).move_to([0, -1.3, 0])
        r_teo = rotulo("Toda matriz se puede escalonar", "Every matrix can be reduced to echelon form", 40, COLOR_ESCALAR).move_to([0, -2.15, 0])
        r_for = rotulo("La matriz que resulta: una forma escalonada de la matriz inicial",
                       "The resulting matrix: an echelon form of the initial matrix", 32).move_to([0, -3.05, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una matriz es escalonada <bookmark mark='r'/> si cada pivote está más abajo que los pivotes de su izquierda, y las columnas nulas están a la derecha de las demás.""",
                                    """Let us sum up. A matrix is an echelon matrix <bookmark mark='r'/> if each pivot is lower than the pivots to its left, and the zero columns are to the right of all the others.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, fe.asta, fe.tau, *fe.bloques, P, fi.op, VGroup(*fi[0][6:]), G)], run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_esc), Create(esc), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Toda matriz escalonada <bookmark mark='r'/> es pre-escalonada, <bookmark mark='k'/> pero una matriz pre-escalonada puede no ser escalonada.""",
                                    """Every echelon matrix <bookmark mark='r'/> is a pre-echelon matrix, <bookmark mark='k'/> but a pre-echelon matrix may not be an echelon matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r_pre), run_time=0.5)
            self.wait_until_bookmark("k")
            mk = marco(P, GRAY_B, buff=0.1)
            self.play(Create(mk), run_time=0.5)
            self.wait(max(0.5, tracker.get_remaining_duration()))
        self.play(FadeOut(mk), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""El método de eliminación gaussiana <bookmark mark='g'/> primero pre-escalona la matriz, <bookmark mark='e'/> con el método de eliminación, <bookmark mark='i'/> y después reordena sus columnas con intercambios.""",
                                    """Gaussian elimination <bookmark mark='g'/> first reduces the matrix to pre-echelon form, <bookmark mark='e'/> with the elimination method, <bookmark mark='i'/> and then reorders its columns with interchanges.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(r_met), run_time=0.5)
            self.wait_until_bookmark("e")
            antes = destaca(self, fe.bloques, factor=1.2)
            self.wait_until_bookmark("i")
            suelta(self, fe.bloques, antes)
            op = [fi.op]; antes = destaca(self, op, factor=1.25)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, op, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, toda matriz se puede escalonar con transformaciones elementales. <bookmark mark='f'/> A la matriz que resulta la llamamos una forma escalonada de la matriz inicial.""",
                                    """So every matrix can be reduced to echelon form with elementary operations. <bookmark mark='f'/> The matrix we get is called an echelon form of the initial matrix.""")) as tracker:
            self.play(FadeIn(r_teo), run_time=0.5)
            self.play(Create(marco(r_teo, buff=0.18)), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(Create(marco(G, COLOR_PIVOTE, buff=0.1)), FadeIn(r_for), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las matrices escalonadas reducidas y el método de eliminación Gauss-Jordan.""",
                                    """In the next video we will see matrices in reduced echelon form and the method of Gauss-Jordan elimination.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
