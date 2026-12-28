from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Caracterización de las matrices invertibles", "Characterization of invertible matrices")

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

from fractions import Fraction

COLOR_MA = COLOR_B                      # la matriz K (y su inversa), naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_PIVOTE = ManimColor("#57E05A")    # los pivotes: verde vivo (L04-V06)
COLOR_NO = RED_C                        # lo que impide la inversa: una columna nula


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


def texto(t, font_size=36, color=GRAY_A):
    return Tex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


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


def franja_izquierda(m, i, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre las componentes que hay a la izquierda de la componente (i, j) (desde 0) de la matriz
    m, en su misma fila, desde el corchete: las que se anulan con el pivote (i, j) para llegar a la identidad."""
    cols, filas = m.get_columns(), m.get_rows()
    assert j > 0, "a la izquierda de la primera columna no hay componentes"
    paso = cols[1].get_x() - cols[0].get_x()
    x0, x1 = cols[0].get_x() - paso/2, cols[j].get_x() - paso/2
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


def transforma(cols, pasos):
    """Aplica a una matriz dada por sus columnas una lista de transformaciones (índices desde 1, como en el libro):
    ("in", i, j), intercambio de las columnas i y j; (l, i, j), Tipo I: suma l veces la columna i a la j; (a, i),
    Tipo II: multiplica por a la columna i."""
    for p in pasos:
        if p[0] == "in":
            cols = intercambia(cols, p[1], p[2])
        elif len(p) == 3:
            cols = suma_columna(cols, *p)
        else:
            cols = multiplica_columna(cols, *p)
    return cols


def q_tex(q):
    """LaTeX de un número racional: el entero, o la fracción con el signo delante."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return ("-" if q < 0 else "") + rf"\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def matriz_q(columnas, escala=0.7, h_buff=1.25, v_buff=1.2):
    """Una matriz numérica con fracciones, dada por sus columnas (sus componentes son fórmulas)."""
    return esq_matriz([[q_tex(x) for x in fila] for fila in zip(*columnas)], escala, h_buff, v_buff)


def flecha_sec(font_size=52):
    """La flecha de un esquema con la secuencia tau_1 ... tau_k encima (12 glifos: la secuencia, 0 a 6)."""
    return flecha_tau(r"\OEg[1]\cdots\OEg[k]", k_sec(0), 7, font_size)


def entero(escena, m):
    """Tras nacer glifo a glifo, la fórmula m (una MathTex) vuelve a estar en la escena como un solo objeto."""
    escena.remove(*m[0]); escena.add(m)


def nace_eq(escena, mo, md, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=1.0, arco=0):
    """Una igualdad entera (MathTex md) nace de otra (mo), glifo a glifo; índices de glifos de mo y md. Lo que no
    cambia (fijos) baja atenuado y sin el igual, que iría en `aparecen` (solo, se leería como una igualdad falsa); en
    la marca viaja lo que el paso mueve (moviles), surge lo nuevo y lo atenuado se enciende. Si dos glifos de origen
    van al mismo destino, el segundo viaja como copia y se retira. Comprueba que cada glifo del destino tiene origen o
    aparece."""
    go, gd = mo[0], md[0]
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen))
    assert cubiertos == list(range(len(gd))), (cubiertos, len(gd))
    for _, j in fijos:
        gd[j].set_opacity(0.3)
    if fijos or extra:
        escena.play(*extra, *[TransformFromCopy(go[i], gd[j]) for i, j in fijos], run_time=t_fijos)
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:
            viajero = go[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, gd[j].copy(), path_arc=arco))
        else:
            vistos.add(j); anims.append(TransformFromCopy(go[i], gd[j], path_arc=arco))
    escena.play(*anims, *[gd[j].animate.set_opacity(1) for _, j in fijos], *[FadeIn(gd[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)
    entero(escena, md)

# ---- propio de L05-V05 ----
COLOR_K = WHITE          # las formas pre-escalonadas: blancas (resultado de la eliminación, como en L05-V08)
COLOR_MB = PURPLE_A      # la matriz B de los ejemplos: morado (colores de la tanda de las lecciones 3 a 5)
COLORES_LETRA = {r"$\Mat{A}$": COLOR_MA, r"$\MatT{A}$": COLOR_MA, r"$\Mat{B}$": COLOR_MB, r"$\Mat{E}$": COLOR_TAU,
                 r"$\Mat{K}$": COLOR_K}


def frase(trozos, font_size=34, color=WHITE):
    """Un Tex hecho de trozos; los que son una letra de matriz (entre dólares) llevan su color."""
    t = Tex(*trozos, tex_template=myTemplate, font_size=font_size).set_color(color)
    for k, z in enumerate(trozos):
        if z in COLORES_LETRA:
            t[k].set_color(COLORES_LETRA[z])
    return t


def propiedades(font_size, xp, ys):
    """Las tres propiedades equivalentes (Corolario 5.1.13), numeradas, alineadas por la izquierda en xp y a las
    alturas ys. El número (trozo 0), en amarillo."""
    textos = [[tr("Las formas pre-escalonadas de ", "The pre-echelon forms of "), r"$\Mat{A}$",
               tr(" no tienen columnas nulas", " have no zero columns")],
              [r"$\Mat{A}$", tr(" es un producto de matrices elementales", " is a product of elementary matrices")],
              [r"$\Mat{A}$", tr(" tiene inversa", " is invertible")]]
    props = []
    for k, (trozos, y) in enumerate(zip(textos, ys)):
        p = frase([rf"{k + 1}.\;"] + trozos, font_size)
        p[0].set_color(COLOR_ESCALAR)
        props.append(p.move_to([0, y, 0]).align_to([xp, 0, 0], LEFT))
    return props


def flechas_entre(props, xp, simbolo=r"\Downarrow", ys=None):
    """Una flecha entre cada dos propiedades consecutivas, un poco a la derecha de xp."""
    ys = ys or [p.get_y() for p in props]
    return [tx(simbolo, COLOR_ESCALAR, 40).move_to([xp + 1.0, (a + b)/2, 0]) for a, b in zip(ys, ys[1:])]


def flecha_vuelta(props):
    """La flecha curva que va de la tercera propiedad a la primera, por la izquierda."""
    return CurvedArrow(props[2].get_left() + 0.2*LEFT, props[0].get_left() + 0.2*LEFT, angle=-PI/2, color=COLOR_ESCALAR,
                       stroke_width=4, tip_length=0.22)


# el ejemplo del libro (Sección 5.1.3): filas (2,-1,0), (-1,2,-1) y (0,-1,2), y las cuatro transformaciones de Elim
A_COLS = [[2, -1, 0], [-1, 2, -1], [0, -1, 2]]
PASOS_A = [(2, 2), (1, 1, 2), (3, 3), (1, 2, 3)]
KA_COLS = transforma(A_COLS, PASOS_A)
assert KA_COLS == [[2, -1, 0], [0, 3, -2], [0, 0, 4]] and es_preescalonada(KA_COLS)
assert pivotes(KA_COLS) == [(0, 0), (1, 1), (2, 2)]                 # tres pivotes: ninguna columna nula
# la matriz singular de las escenas 5 y 6: filas (1,2,3), (4,5,6) y (7,8,9)
B_COLS = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
PASOS_B = [(-2, 1, 2), (-3, 1, 3), (-2, 2, 3)]
KB_COLS = transforma(B_COLS, PASOS_B)
assert KB_COLS == [[1, 4, 7], [0, -3, -6], [0, 0, 0]] and es_preescalonada(KB_COLS)
assert B_COLS[2] == [2*b - a for a, b in zip(B_COLS[0], B_COLS[1])]   # tercera columna = 2 (segunda) - (primera)
PASOS_C = [(-2, 2, 3), (1, 1, 3)]                                     # restar de la tercera esa combinación lineal
N_COLS = transforma(B_COLS, PASOS_C)
assert N_COLS == [[1, 4, 7], [2, 5, 8], [0, 0, 0]]

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L05-V05/glifos.py)
P0 = r"\TrC{\Mat{A}}=\Mat{K}"                                    # 10 glifos
P1 = r"\Mat{A}\TrCpE{\Mat{I}}=\Mat{K}"                           # 13
DE = r"\Mat{E}=\TrC{\Mat{I}}"                                    # 10
P2 = r"\Mat{A}\Mat{E}=\Mat{K}"                                   # 4
P3 = r"\Mat{A}\Mat{E}\InvMat{E}=\Mat{K}\InvMat{E}"               # 10
P4 = r"\Mat{A}=\Mat{K}\InvMat{E}"                                # 6
EI = r"\InvMat{E}=\TrC[\InvOEg[k]\cdots\InvOEg[1]]{\Mat{I}}"     # 16
CL = r"\VectC{B}{3}=2\,\VectC{B}{2}-\VectC{B}{1}"                # 12
K_P0 = {0: COLOR_MA, **k_sec(1)}
K_P1 = {0: COLOR_MA, 2: COLOR_TAU, **k_sec(3)}
K_DE = {0: COLOR_TAU, 2: COLOR_TAU, **k_sec(3)}
K_P2 = {0: COLOR_MA, 1: COLOR_TAU}
K_P3 = {0: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 3, 4, 7, 8, 9)}}
K_P4 = {0: COLOR_MA, 3: COLOR_TAU, 4: COLOR_TAU, 5: COLOR_TAU}
K_EI = {k: COLOR_TAU for k in (0, 1, 2, *range(4, 16))}
K_CL = {0: COLOR_MB, 5: COLOR_MB, 9: COLOR_MB, 4: COLOR_ESCALAR}

class L05_V05_CaracterizacionInvertibles(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        E1 = 0.8
        A, K = matriz(A_COLS, escala=E1), pinta_pivotes(matriz(KA_COLS, escala=E1), KA_COLS)
        fl = flecha_apilada([det_pr(2, 2), det_su(1, 1, 2), det_pr(3, 3), det_su(1, 2, 3)], font_size=48)
        esquema([A, fl, K], -0.8, x=0.45)
        nomA = colorea(tx(r"\Mat{A}=", font_size=50), {0: COLOR_MA}, 2).next_to(A, LEFT, buff=0.25)
        d_pre = rotulo("forma pre-escalonada", "pre-echelon form", 34).next_to(K, DOWN, buff=0.25)
        d_sin = rotulo("sin columnas nulas", "no zero columns", 34, COLOR_ESCALAR).next_to(d_pre, DOWN, buff=0.15)
        d_inv = frase([r"$\Mat{A}$", tr(" tiene inversa", " is invertible")], 38).next_to(A, DOWN, buff=0.3)
        piv = pivotes(KA_COLS)
        
        with self.voiceover(text=tr("""En este vídeo veremos la manera de saber si una matriz cuadrada tiene inversa: basta aplicar el método de eliminación y mirar las columnas del resultado.""",
                                    """In this video we will see a way to tell whether a square matrix is invertible: it is enough to apply the elimination method and look at the columns of the result.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz de orden tres. <bookmark mark='f'/> Con cuatro transformaciones elementales de sus columnas <bookmark mark='k'/> obtenemos una forma pre-escalonada.""",
                                    """Take this matrix of order three. <bookmark mark='f'/> With four elementary operations on its columns <bookmark mark='k'/> we get a pre-echelon form.""")) as tracker:
            self.play(FadeIn(nomA), FadeIn(A), run_time=0.8)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fl, shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K), FadeIn(d_pre), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la derecha de cada pivote <bookmark mark='f'/> solo hay ceros. <bookmark mark='c'/> Y ninguna de sus columnas es nula: las tres tienen pivote.""",
                                    """To the right of each pivot <bookmark mark='f'/> there are only zeros. <bookmark mark='c'/> And none of its columns is a zero column: all three have a pivot.""")) as tracker:
            pv = [comp(K, i, j) for i, j in piv]; antes_p = destaca(self, pv, factor=1.4)
            self.wait_until_bookmark("f")
            suelta(self, pv, antes_p)
            fv = [franja_derecha(K, i, j) for i, j in piv if j < 2]
            self.play(*[FadeIn(f) for f in fv], run_time=0.4)
            ceros = [comp(K, i, c) for i, j in piv for c in range(j + 1, 3)]; antes = senala(self, ceros)
            self.wait_until_bookmark("c")
            suelta(self, ceros, antes)
            self.play(*[FadeOut(f) for f in fv], run_time=0.3)
            for j in range(3):
                f = franja_columna(K, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.25)
                self.play(FadeOut(f), run_time=0.25)
            self.play(FadeIn(d_sin), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veremos que eso basta para asegurar <bookmark mark='r'/> que la matriz inicial tiene inversa.""",
                                    """We will see that this is enough to guarantee <bookmark mark='r'/> that the initial matrix is invertible.""")) as tracker:
            self.play(Create(marco(d_sin, buff=0.1)), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_inv), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Tres propiedades equivalentes", "Three equivalent properties"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -4.6, [0.9, -0.5, -1.9]
        hip = frase([r"$\Mat{A}$", tr(" cuadrada, de orden $n$:", " square, of order $n$:")], 38, GRAY_A)
        hip[0].set_color(COLOR_MA)
        hip.move_to([0, 2.1, 0]).align_to([XP, 0, 0], LEFT)
        props = propiedades(38, XP, YP)
        baja = flechas_entre(props, XP, ys=YP)
        vuelve = flecha_vuelta(props)
        
        with self.voiceover(text=tr("""El resultado de este vídeo habla de una matriz cuadrada cualquiera, <bookmark mark='h'/> y dice que estas tres propiedades son equivalentes. <bookmark mark='a'/> La primera: sus formas pre-escalonadas no tienen columnas nulas. <bookmark mark='b'/> La segunda: la matriz es un producto de matrices elementales. <bookmark mark='c'/> Y la tercera: la matriz tiene inversa.""",
                                    """The result of this video is about any square matrix, <bookmark mark='h'/> and it says that these three properties are equivalent. <bookmark mark='a'/> The first: its pre-echelon forms have no zero columns. <bookmark mark='b'/> The second: the matrix is a product of elementary matrices. <bookmark mark='c'/> And the third: the matrix is invertible.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(hip), run_time=0.6)
            for marca, p in zip("abc", props):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(p, shift=0.2*RIGHT), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Que sean equivalentes significa que una matriz cuadrada que cumple una de ellas, <bookmark mark='e'/> cumple las tres.""",
                                    """Being equivalent means that a square matrix that has one of them <bookmark mark='e'/> has all three.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(*[p[0].animate.scale(1.3) for p in props], run_time=0.3)
            self.wait(max(0.5, tracker.get_remaining_duration() - 0.3))
            self.play(*[p[0].animate.scale(1/1.3) for p in props], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarlo veremos que la primera <bookmark mark='x'/> lleva a la segunda, la segunda <bookmark mark='y'/> a la tercera, <bookmark mark='z'/> y la tercera a la primera.""",
                                    """To prove it we will see that the first <bookmark mark='x'/> leads to the second, the second <bookmark mark='y'/> to the third, <bookmark mark='z'/> and the third to the first.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(baja[0], shift=0.2*DOWN), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(FadeIn(baja[1], shift=0.2*DOWN), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(Create(vuelve), run_time=0.8)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("De la primera propiedad a la segunda", "From the first property to the second"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1 = frase([tr("Si una forma pre-escalonada de ", "If a pre-echelon form of "), r"$\Mat{A}$", tr(" no tiene columnas nulas,", " has no zero columns,")], 32)
        e2 = frase([r"$\Mat{A}$", tr(" es un producto de matrices elementales", " is a product of elementary matrices")], 32)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.14).move_to([0, 2.5, 0])
        YS, XI, XD = [1.55, 0.65, -0.4, -1.75, -2.45], -2.6, 3.4
        G = [colorea(tx(t, font_size=50), k, n) for t, k, n in ((P0, K_P0, 10), (P1, K_P1, 13), (P2, K_P2, 4), (P3, K_P3, 10), (P4, K_P4, 6))]
        for g, ig, y in zip(G, (8, 11, 2, 5, 1), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][ig].get_x())*RIGHT)
        r1 = rotulo2(["transformar las columnas con una secuencia", "es multiplicar por la identidad transformada"],
                     ["operating on the columns with a sequence", "is multiplying by the transformed identity"], 30).move_to([XD, YS[1], 0])
        dE = colorea(tx(DE, font_size=46), K_DE, 10)
        r2 = rotulo("producto de matrices elementales", "product of elementary matrices", 30)
        gE = VGroup(dE, r2).arrange(DOWN, buff=0.14).move_to([XD, YS[2], 0])
        rK = VGroup(frase([r"$\Mat{K}$", tr(" sin columnas nulas:", " with no zero columns:")], 28, GRAY_A),
                    rotulo("producto de matrices elementales", "product of elementary matrices", 28)).arrange(DOWN, buff=0.12)
        rK[0][0].set_color(COLOR_K)
        rK.move_to([XI, (YS[2] + YS[3])/2 + 0.05, 0])
        r3 = frase([tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\InvMat{E}$"], 30, GRAY_A).move_to([XD, YS[3], 0])
        r3[1].set_color(COLOR_TAU)
        fEI = colorea(tx(EI, font_size=44), K_EI, 16).move_to([XD, YS[4], 0])
        t_fin = frase([r"$\Mat{A}$", tr(" es un producto de matrices elementales", " is a product of elementary matrices")], 38).move_to([0, -3.3, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrar que, si una forma pre-escalonada de la matriz no tiene columnas nulas, <bookmark mark='e'/> la matriz es un producto de matrices elementales.""",
                                    """Let us prove that, if a pre-echelon form of the matrix has no zero columns, <bookmark mark='e'/> the matrix is a product of elementary matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(e1), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(e2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que toda matriz se puede pre-escalonar: <bookmark mark='a'/> existe una secuencia de transformaciones elementales que la transforma <bookmark mark='k'/> en una forma pre-escalonada.""",
                                    """We already saw that every matrix can be brought to pre-echelon form: <bookmark mark='a'/> there is a sequence of elementary operations that turns it <bookmark mark='k'/> into a pre-echelon form.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(G[0]), run_time=0.8)
            self.wait_until_bookmark("k")
            kk = [G[0][0][9]]; antes = destaca(self, kk, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, kk, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una secuencia a las columnas de una matriz es multiplicarla, por la derecha, <bookmark mark='m'/> por la identidad transformada con esa secuencia.""",
                                    """Applying a sequence to the columns of a matrix is the same as multiplying it, on the right, <bookmark mark='m'/> by the identity transformed with that sequence.""")) as tracker:
            nace_eq(self, G[0], G[1], fijos=[(0, 0), (9, 12)], moviles=[(k, k + 2) for k in range(1, 8)], aparecen=[1, 2, 10, 11],
                    marca="m", extra=[FadeIn(r1)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='d'/> es un producto de matrices elementales. <bookmark mark='n'/> Para abreviar, la escribimos con la letra E.""",
                                    """The transformed identity <bookmark mark='d'/> is a product of elementary matrices. <bookmark mark='n'/> For short, we write it with the letter 'E'.""")) as tracker:
            par = [VGroup(*G[1][0][1:11])]
            antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("d")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("n")
            suelta(self, par, antes)
            self.play(FadeIn(dE), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, el producto de las dos matrices <bookmark mark='p'/> es la forma pre-escalonada.""",
                                    """So the product of the two matrices <bookmark mark='p'/> is the pre-echelon form.""")) as tracker:
            nace_eq(self, G[1], G[2], fijos=[(0, 0)], moviles=[(k, 1) for k in range(1, 11)] + [(12, 3)], aparecen=[2], marca="p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Supongamos que esta forma pre-escalonada <bookmark mark='s'/> no tiene columnas nulas. En el vídeo anterior demostramos que, en ese caso, <bookmark mark='q'/> es un producto de matrices elementales.""",
                                    """Suppose that this pre-echelon form <bookmark mark='s'/> has no zero columns. In the previous video we proved that, in that case, <bookmark mark='q'/> it is a product of elementary matrices.""")) as tracker:
            self.wait_until_bookmark("s")
            kk = [G[2][0][3]]; antes = destaca(self, kk, factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, kk, antes)
            self.play(FadeIn(rK), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad transformada es invertible, porque todo producto de matrices elementales lo es. <bookmark mark='m'/> Multiplicamos los dos lados de la igualdad, por la derecha, por su inversa.""",
                                    """The transformed identity is invertible, because every product of elementary matrices is. <bookmark mark='m'/> We multiply both sides of the equality, on the right, by its inverse.""")) as tracker:
            antes = destaca(self, [r2], factor=1.12)
            self.wait_until_bookmark("m")
            suelta(self, [r2], antes)
            nace_eq(self, G[2], G[3], fijos=[(0, 0), (1, 1), (3, 6)], aparecen=[2, 3, 4, 5, 7, 8, 9], extra=[FadeIn(r3)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la izquierda, <bookmark mark='i'/> el producto de una matriz por su inversa es la identidad, <bookmark mark='k'/> y solo queda la matriz inicial.""",
                                    """On the left, <bookmark mark='i'/> the product of a matrix and its inverse is the identity, <bookmark mark='k'/> and only the initial matrix remains.""")) as tracker:
            g3, g4 = G[3][0], G[4][0]
            self.wait_until_bookmark("i")
            par = [VGroup(*g3[1:5])]; antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, par, antes)
            self.play(TransformFromCopy(g3[0], g4[0]), TransformFromCopy(g3[5], g4[1]),
                      *[TransformFromCopy(g3[k + 4], g4[k]) for k in (2, 3, 4, 5)], run_time=0.9)
        entero(self, G[4])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la derecha hay dos factores. <bookmark mark='f'/> El primero es un producto de matrices elementales. <bookmark mark='g'/> Y el segundo es la inversa de un producto de matrices elementales, <bookmark mark='o'/> que es otro producto de matrices elementales.""",
                                    """On the right there are two factors. <bookmark mark='f'/> The first is a product of elementary matrices. <bookmark mark='g'/> And the second is the inverse of a product of elementary matrices, <bookmark mark='o'/> which is another product of elementary matrices.""")) as tracker:
            self.wait_until_bookmark("f")
            uno = [G[4][0][2], rK]; antes = destaca(self, uno, factor=1.1)
            self.wait_until_bookmark("g")
            suelta(self, uno, antes)
            dos = [VGroup(*G[4][0][3:6])]; antes = destaca(self, dos, factor=1.3)
            self.wait_until_bookmark("o")
            self.play(FadeIn(fEI), run_time=0.7)
            self.wait(max(0.4, tracker.get_remaining_duration()))
            suelta(self, dos, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> la matriz es un producto de matrices elementales.""",
                                    """So <bookmark mark='t'/> the matrix is a product of elementary matrices.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_fin), run_time=0.6)
            self.play(Create(marco(t_fin, buff=0.15)), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Las tres son equivalentes", "The three are equivalent"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -5.6, [2.4, 1.35, 0.3]
        props = propiedades(34, XP, YP)
        baja = flechas_entre(props, XP, ys=YP)
        j1 = rotulo("lo acabamos de demostrar", "we have just proved it", 28).next_to(baja[0], RIGHT, buff=0.3)
        j2 = rotulo("todo producto de matrices elementales es invertible", "every product of elementary matrices is invertible", 28).next_to(baja[1], RIGHT, buff=0.3)
        vuelve = flecha_vuelta(props)
        eq = colorea(tx(P2, font_size=54), K_P2, 4).move_to([-4.2, -1.35, 0])
        dE = colorea(tx(DE, font_size=40), K_DE, 10).move_to([-4.2, -2.3, 0])
        XT = -1.7
        tK = frase([r"$\Rightarrow\quad$", r"$\Mat{K}$", tr(" es invertible", " is invertible")], 36).move_to([0, -1.35, 0]).align_to([XT, 0, 0], LEFT)
        tN = frase([r"$\Rightarrow\quad$", r"$\Mat{K}$", tr(" no tiene columnas nulas", " has no zero columns")], 36).move_to([0, -2.2, 0]).align_to([XT, 0, 0], LEFT)
        j3 = rotulo("una matriz cuadrada con una columna nula es singular", "a square matrix with a zero column is singular", 28).move_to([0, -2.85, 0]).align_to([XT, 0, 0], LEFT)
        
        with self.voiceover(text=tr("""Hemos demostrado que la primera propiedad <bookmark mark='a'/> lleva a la segunda.""",
                                    """We have proved that the first property <bookmark mark='a'/> leads to the second.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(p) for p in props], run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(baja[0], shift=0.2*DOWN), FadeIn(j1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda lleva a la tercera, <bookmark mark='b'/> porque todo producto de matrices elementales es invertible.""",
                                    """The second leads to the third, <bookmark mark='b'/> because every product of elementary matrices is invertible.""")) as tracker:
            self.play(FadeIn(baja[1], shift=0.2*DOWN), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(j2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Falta ver que la tercera lleva a la primera. Supongamos que la matriz tiene inversa, <bookmark mark='k'/> y tomemos una cualquiera de sus formas pre-escalonadas.""",
                                    """It remains to see that the third leads to the first. Suppose that the matrix is invertible, <bookmark mark='k'/> and take any one of its pre-echelon forms.""")) as tracker:
            tres = [props[2]]; antes = destaca(self, tres, factor=1.08)
            self.wait_until_bookmark("k")
            suelta(self, tres, antes)
            self.play(FadeIn(eq), run_time=0.7)
            kk = [eq[0][3]]; antes = destaca(self, kk, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, kk, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es el producto de dos matrices invertibles: <bookmark mark='x'/> la matriz inicial <bookmark mark='y'/> y la identidad transformada. Ya demostramos que un producto de matrices invertibles <bookmark mark='z'/> también es invertible.""",
                                    """It is the product of two invertible matrices: <bookmark mark='x'/> the initial matrix <bookmark mark='y'/> and the transformed identity. We already proved that a product of invertible matrices <bookmark mark='z'/> is also invertible.""")) as tracker:
            self.wait_until_bookmark("x")
            la = [eq[0][0]]; antes = destaca(self, la, factor=1.4)
            self.wait_until_bookmark("y")
            suelta(self, la, antes)
            le = [eq[0][1]]; antes = destaca(self, le, factor=1.4)
            self.play(FadeIn(dE), run_time=0.5)
            self.wait(1.0)
            suelta(self, le, antes)
            self.wait_until_bookmark("z")
            self.play(FadeIn(tK), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz invertible <bookmark mark='v'/> no tiene columnas nulas, porque una matriz cuadrada con una columna nula es singular.""",
                                    """And an invertible matrix <bookmark mark='v'/> has no zero columns, because a square matrix with a zero column is singular.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(tN), run_time=0.7)
            self.play(FadeIn(j3), run_time=0.6)
            self.wait(max(0.2, tracker.get_remaining_duration() - 0.9))
            self.play(Create(vuelve), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada propiedad lleva a la siguiente, <bookmark mark='e'/> así que las tres son equivalentes.""",
                                    """Each property leads to the next one, <bookmark mark='e'/> so the three are equivalent.""")) as tracker:
            for f in (baja[0], baja[1], vuelve):
                self.play(f.animate.set_stroke(width=8), run_time=0.25)
                self.play(f.animate.set_stroke(width=4), run_time=0.25)
            self.wait_until_bookmark("e")
            self.play(*[p[0].animate.scale(1.3) for p in props], run_time=0.3)
            self.wait(max(0.4, tracker.get_remaining_duration() - 0.3))
            self.play(*[p[0].animate.scale(1/1.3) for p in props], run_time=0.3)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Basta una forma pre-escalonada", "One pre-echelon form is enough"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1 = frase([tr("Si una forma pre-escalonada de ", "If one pre-echelon form of "), r"$\Mat{A}$", tr(" no tiene columnas nulas,", " has no zero columns,")], 32)
        e2 = frase([tr("ninguna de sus formas pre-escalonadas las tiene", "none of its pre-echelon forms has any")], 32)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.14).move_to([0, 2.45, 0])
        E5, Y1, Y2 = 0.6, 0.75, -2.05
        Aa, Ka = matriz(A_COLS, escala=E5), pinta_pivotes(matriz(KA_COLS, escala=E5), KA_COLS)
        fa = flecha_sec(46)
        esquema([Aa, fa, Ka], Y1, x=-1.2)
        Bb, Kb = matriz(B_COLS, escala=E5), pinta_pivotes(matriz(KB_COLS, escala=E5), KB_COLS)
        fb = flecha_apilada([det_su(*p, nl=2) for p in PASOS_B], font_size=44)
        for b in fb.bloques:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -2 o -3, son dos glifos
        esquema([Bb, fb, Kb], Y2)
        VGroup(Bb, fb, Kb).shift((Aa.get_x() - Bb.get_x())*RIGHT)
        nA = colorea(tx(r"\Mat{A}=", font_size=44), {0: COLOR_MA}, 2).next_to(Aa, LEFT, buff=0.2)
        nB = colorea(tx(r"\Mat{B}=", font_size=44), {0: COLOR_MB}, 2).next_to(Bb, LEFT, buff=0.2)
        rA = frase([r"$\Mat{A}$", tr(" es invertible", " is invertible")], 36, COLOR_PIVOTE).next_to(Ka, RIGHT, buff=0.5)
        rA[0].set_color(COLOR_MA)
        rB = frase([r"$\Mat{B}$", tr(" es singular", " is singular")], 36, COLOR_NO).next_to(Kb, RIGHT, buff=0.5)
        rB[0].set_color(COLOR_MB)
        
        with self.voiceover(text=tr("""Una matriz tiene muchas formas pre-escalonadas, pero la demostración solo ha usado una. <bookmark mark='t'/> Si una de ellas no tiene columnas nulas, la matriz es invertible, <bookmark mark='n'/> y entonces ninguna las tiene.""",
                                    """A matrix has many pre-echelon forms, but the proof has used only one. <bookmark mark='t'/> If one of them has no zero columns, the matrix is invertible, <bookmark mark='n'/> and then none of them has any.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(e1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(e2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para saber si una matriz cuadrada es invertible, basta pre-escalonarla <bookmark mark='r'/> y mirar las columnas del resultado.""",
                                    """To find out whether a square matrix is invertible, it is enough to bring it to pre-echelon form <bookmark mark='r'/> and look at the columns of the result.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(marco(enun, buff=0.15)), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la matriz del principio, <bookmark mark='a'/> la forma pre-escalonada <bookmark mark='k'/> no tenía columnas nulas. <bookmark mark='i'/> Por tanto, esa matriz es invertible.""",
                                    """For the matrix we started with, <bookmark mark='a'/> the pre-echelon form <bookmark mark='k'/> had no zero columns. <bookmark mark='i'/> Therefore, that matrix is invertible.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(Aa), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(fa, shift=0.3*RIGHT), FadeIn(Ka), run_time=0.7)
            self.wait_until_bookmark("k")
            for j in range(3):
                f = franja_columna(Ka, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.play(FadeOut(f), run_time=0.2)
            self.wait_until_bookmark("i")
            self.play(FadeIn(rA), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos ahora esta otra matriz. <bookmark mark='f'/> Tres transformaciones elementales la pre-escalonan, <bookmark mark='z'/> y su tercera columna queda nula. <bookmark mark='s'/> Por tanto, esta matriz es singular.""",
                                    """Now take this other matrix. <bookmark mark='f'/> Three elementary operations bring it to pre-echelon form, <bookmark mark='z'/> and its third column becomes a zero column. <bookmark mark='s'/> Therefore, this matrix is singular.""")) as tracker:
            self.play(FadeIn(nB), FadeIn(Bb), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fb, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(Kb), run_time=0.6)
            self.wait_until_bookmark("z")
            fn = franja_columna(Kb, 2, COLOR_NO)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(rB), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una columna que es combinación lineal de las demás", "A column that is a linear combination of the others"), font_size=40).set_color(COLOR_TITULO).to_edge(UP)
        e1 = frase([tr("Si una columna de ", "If a column of "), r"$\Mat{A}$", tr(" (cuadrada) es combinación lineal de las demás,", " (square) is a linear combination of the others,")], 32)
        e2 = frase([r"$\Mat{A}$", tr(" es singular", " is singular")], 32)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.14).move_to([0, 2.45, 0])
        E6, Y6 = 0.65, 0.35
        Bm, Nm = matriz(B_COLS, escala=E6), matriz(N_COLS, escala=E6)
        fc = flecha_apilada([det_su(*PASOS_C[0], nl=2), det_su(*PASOS_C[1])], font_size=48)
        fc.bloques[0][2:4].set_color(COLOR_ESCALAR)       # el número -2 son dos glifos
        esquema([Bm, fc, Nm], Y6, x=-0.7)
        nB = colorea(tx(r"\Mat{B}=", font_size=46), {0: COLOR_MB}, 2).next_to(Bm, LEFT, buff=0.2)
        cl = colorea(tx(CL, font_size=40), K_CL, 12).next_to(Bm, DOWN, buff=0.3)
        nBE = colorea(tx(r"=\Mat{B}\Mat{E}", font_size=46), {1: COLOR_MB, 2: COLOR_TAU}, 3).next_to(Nm, RIGHT, buff=0.2)
        sN = rotulo("columna nula: singular", "zero column: singular", 32, COLOR_NO).next_to(Nm, DOWN, buff=0.3)
        tE = frase([r"$\Mat{E}$", tr(" es un producto de matrices elementales: es invertible", " is a product of elementary matrices: it is invertible")], 32, GRAY_A).move_to([0, -1.7, 0])
        tE[0].set_color(COLOR_TAU)
        tB = frase([r"$\Mat{B}$", tr(" es singular", " is singular")], 40).move_to([0, -2.4, 0])
        tF = frase([tr("una fila es combinación lineal de las demás", "a row is a linear combination of the others"), r"$\quad\Rightarrow\quad$", r"$\MatT{A}$",
                    tr(" singular", " singular"), r"$\quad\Rightarrow\quad$", r"$\Mat{A}$", tr(" singular", " singular")], 32).move_to([0, -3.3, 0])
        tF.scale_to_fit_width(min(tF.width, 12.6))
        
        with self.voiceover(text=tr("""En esta matriz singular, <bookmark mark='c'/> la tercera columna es una combinación lineal de las otras dos: <bookmark mark='f'/> dos veces la segunda, <bookmark mark='g'/> menos la primera.""",
                                    """In this singular matrix, <bookmark mark='c'/> the third column is a linear combination of the other two: <bookmark mark='f'/> twice the second, <bookmark mark='g'/> minus the first.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nB), FadeIn(Bm), run_time=1.0)
            self.wait_until_bookmark("c")
            f3 = franja_columna(Bm, 2, COLOR_TAU)
            self.play(FadeIn(f3), run_time=0.4)
            self.wait_until_bookmark("f")
            f2 = franja_columna(Bm, 1, COLOR_ESCALAR)
            self.play(FadeIn(cl), FadeIn(f2), run_time=0.6)
            self.wait_until_bookmark("g")
            f1 = franja_columna(Bm, 0, COLOR_ESCALAR)
            self.play(FadeOut(f2), FadeIn(f1), run_time=0.4)
        self.play(FadeOut(f1), FadeOut(f3), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Vamos a demostrar que, si una columna de una matriz cuadrada <bookmark mark='e'/> es combinación lineal de las demás, <bookmark mark='s'/> la matriz es singular.""",
                                    """Let us prove that, if a column of a square matrix <bookmark mark='e'/> is a linear combination of the others, <bookmark mark='s'/> the matrix is singular.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(e1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(e2), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre que una matriz así es singular.", "Prove that such a matrix is singular."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que una matriz así es singular.",
                                                 "Pause the video and try to prove that such a matrix is singular."),
                               pista=tr("convierta esa columna en una columna nula.", "turn that column into a zero column."),
                               pista_voz=tr("con transformaciones elementales, esa columna se puede convertir en una columna nula.",
                                            "with elementary operations, that column can be turned into a zero column."))
        
        with self.voiceover(text=tr("""Restamos de esa columna la combinación lineal. <bookmark mark='s'/> En este ejemplo, le restamos dos veces la segunda columna <bookmark mark='u'/> y le sumamos la primera. <bookmark mark='z'/> La tercera columna queda nula.""",
                                    """We subtract the linear combination from that column. <bookmark mark='s'/> In this example, we subtract twice the second column from it <bookmark mark='u'/> and add the first. <bookmark mark='z'/> The third column becomes a zero column.""")) as tracker:
            f3 = franja_columna(Bm, 2, COLOR_TAU)
            self.play(FadeIn(f3), run_time=0.4)
            self.wait_until_bookmark("s")
            f2 = franja_columna(Bm, 1, COLOR_ESCALAR)
            self.play(FadeIn(f2), FadeIn(fc.asta), FadeIn(fc.tau), FadeIn(fc.bloques[0]), run_time=0.6)
            self.wait_until_bookmark("u")
            f1 = franja_columna(Bm, 0, COLOR_ESCALAR)
            self.play(FadeOut(f2), FadeIn(f1), FadeIn(fc.bloques[1]), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(FadeIn(Nm.get_brackets()), TransformFromCopy(Bm.get_columns()[0], Nm.get_columns()[0]),
                      TransformFromCopy(Bm.get_columns()[1], Nm.get_columns()[1]), FadeIn(Nm.get_columns()[2]), run_time=0.9)
        self.play(FadeOut(f1), FadeOut(f3), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos usado transformaciones elementales. Por tanto, la matriz que resulta <bookmark mark='p'/> es el producto de la matriz inicial por una identidad transformada. <bookmark mark='n'/> Y es singular, porque tiene una columna nula.""",
                                    """We have used elementary operations. Therefore, the resulting matrix <bookmark mark='p'/> is the product of the initial matrix by a transformed identity. <bookmark mark='n'/> And it is singular, because it has a zero column.""")) as tracker:
            antes = destaca(self, [fc.tau], factor=1.4)
            self.wait_until_bookmark("p")
            suelta(self, [fc.tau], antes)
            self.play(FadeIn(nBE), run_time=0.6)
            self.wait_until_bookmark("n")
            fn = franja_columna(Nm, 2, COLOR_NO)
            self.play(FadeIn(fn), FadeIn(sN), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='q'/> es invertible. Si la matriz inicial también lo fuera, <bookmark mark='w'/> el producto sería invertible, y no lo es. <bookmark mark='s'/> Por tanto, la matriz inicial es singular.""",
                                    """The transformed identity <bookmark mark='q'/> is invertible. If the initial matrix were invertible too, <bookmark mark='w'/> the product would be invertible, and it is not. <bookmark mark='s'/> Therefore, the initial matrix is singular.""")) as tracker:
            le = [nBE[0][2]]; antes = destaca(self, le, factor=1.4)
            self.wait_until_bookmark("q")
            self.play(FadeIn(tE), run_time=0.6)
            self.wait_until_bookmark("w")
            suelta(self, le, antes)
            be = [VGroup(*nBE[0][1:3])]; antes = destaca(self, be, factor=1.25)
            self.wait_until_bookmark("s")
            suelta(self, be, antes)
            self.play(FadeIn(tB), run_time=0.6)
            self.play(Create(marco(tB, buff=0.14)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Este razonamiento vale siempre que una columna sea combinación lineal de las demás: <bookmark mark='r'/> basta restarle esa combinación lineal.""",
                                    """This argument works whenever a column is a linear combination of the others: <bookmark mark='r'/> it is enough to subtract that linear combination from it.""")) as tracker:
            self.play(Create(marco(enun, buff=0.15)), run_time=0.7)
            self.wait_until_bookmark("r")
            resta = [VGroup(fc.tau, *fc.bloques)]; antes = destaca(self, resta, factor=1.15)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, resta, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las filas ocurre lo mismo. <bookmark mark='f'/> Si una fila es combinación lineal de las demás, <bookmark mark='t'/> la transpuesta tiene una columna que lo es, y por tanto es singular. <bookmark mark='a'/> Y ya vimos que, entonces, la matriz también es singular.""",
                                    """The same happens with rows. <bookmark mark='f'/> If a row is a linear combination of the others, <bookmark mark='t'/> the transpose has a column that is one, and so it is singular. <bookmark mark='a'/> And we already saw that, then, the matrix is singular too.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(tF[0]), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(tF[1]), FadeIn(tF[2]), FadeIn(tF[3]), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(tF[4]), FadeIn(tF[5]), FadeIn(tF[6]), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -4.3, [2.3, 1.3, 0.3]
        props = propiedades(36, XP, YP)
        dobles = flechas_entre(props, XP, r"\Updownarrow", ys=YP)
        t2 = frase([tr("Para saber si ", "To find out whether "), r"$\Mat{A}$",
                    tr(" es invertible: pre-escalonarla y mirar las columnas", " is invertible: bring it to pre-echelon form and look at the columns")], 34).move_to([0, -1.2, 0])
        t2.scale_to_fit_width(min(t2.width, 12.4))
        t3 = frase([tr(r"una columna o una fila es combinación lineal de las demás$\quad\Rightarrow\quad$", r"a column or a row is a linear combination of the others$\quad\Rightarrow\quad$"),
                    r"$\Mat{A}$", tr(" es singular", " is singular")], 34).move_to([0, -2.6, 0])
        t3.scale_to_fit_width(min(t3.width, 12.4))
        
        with self.voiceover(text=tr("""Resumamos. Para una matriz cuadrada, tres propiedades son equivalentes: <bookmark mark='a'/> que sus formas pre-escalonadas no tengan columnas nulas, <bookmark mark='b'/> que sea un producto de matrices elementales, <bookmark mark='c'/> y que tenga inversa.""",
                                    """Let us sum up. For a square matrix, three properties are equivalent: <bookmark mark='a'/> that its pre-echelon forms have no zero columns, <bookmark mark='b'/> that it is a product of elementary matrices, <bookmark mark='c'/> and that it is invertible.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(props[0]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(dobles[0]), FadeIn(props[1]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(dobles[1]), FadeIn(props[2]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, para saber si una matriz cuadrada es invertible, <bookmark mark='t'/> basta pre-escalonarla y mirar sus columnas.""",
                                    """That is why, to find out whether a square matrix is invertible, <bookmark mark='t'/> it is enough to bring it to pre-echelon form and look at its columns.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t2), run_time=0.7)
            self.play(Create(marco(t2, buff=0.2)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si una columna o una fila es combinación lineal de las demás, <bookmark mark='s'/> la matriz es singular.""",
                                    """And if a column or a row is a linear combination of the others, <bookmark mark='s'/> the matrix is singular.""")) as tracker:
            self.play(FadeIn(t3[0]), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(t3[1]), FadeIn(t3[2]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que, si el producto de dos matrices cuadradas es la identidad, cada una es la inversa de la otra.""",
                                    """In the next video we will see that, if the product of two square matrices is the identity, each one is the inverse of the other.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V05_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        E1 = 0.8
        A, K = matriz(A_COLS, escala=E1), pinta_pivotes(matriz(KA_COLS, escala=E1), KA_COLS)
        fl = flecha_apilada([det_pr(2, 2), det_su(1, 1, 2), det_pr(3, 3), det_su(1, 2, 3)], font_size=48)
        esquema([A, fl, K], -0.8, x=0.45)
        nomA = colorea(tx(r"\Mat{A}=", font_size=50), {0: COLOR_MA}, 2).next_to(A, LEFT, buff=0.25)
        d_pre = rotulo("forma pre-escalonada", "pre-echelon form", 34).next_to(K, DOWN, buff=0.25)
        d_sin = rotulo("sin columnas nulas", "no zero columns", 34, COLOR_ESCALAR).next_to(d_pre, DOWN, buff=0.15)
        d_inv = frase([r"$\Mat{A}$", tr(" tiene inversa", " is invertible")], 38).next_to(A, DOWN, buff=0.3)
        piv = pivotes(KA_COLS)
        
        with self.voiceover(text=tr("""En este vídeo veremos la manera de saber si una matriz cuadrada tiene inversa: basta aplicar el método de eliminación y mirar las columnas del resultado.""",
                                    """In this video we will see a way to tell whether a square matrix is invertible: it is enough to apply the elimination method and look at the columns of the result.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz de orden tres. <bookmark mark='f'/> Con cuatro transformaciones elementales de sus columnas <bookmark mark='k'/> obtenemos una forma pre-escalonada.""",
                                    """Take this matrix of order three. <bookmark mark='f'/> With four elementary operations on its columns <bookmark mark='k'/> we get a pre-echelon form.""")) as tracker:
            self.play(FadeIn(nomA), FadeIn(A), run_time=0.8)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fl, shift=0.3*RIGHT), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(FadeIn(K), FadeIn(d_pre), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""A la derecha de cada pivote <bookmark mark='f'/> solo hay ceros. <bookmark mark='c'/> Y ninguna de sus columnas es nula: las tres tienen pivote.""",
                                    """To the right of each pivot <bookmark mark='f'/> there are only zeros. <bookmark mark='c'/> And none of its columns is a zero column: all three have a pivot.""")) as tracker:
            pv = [comp(K, i, j) for i, j in piv]; antes_p = destaca(self, pv, factor=1.4)
            self.wait_until_bookmark("f")
            suelta(self, pv, antes_p)
            fv = [franja_derecha(K, i, j) for i, j in piv if j < 2]
            self.play(*[FadeIn(f) for f in fv], run_time=0.4)
            ceros = [comp(K, i, c) for i, j in piv for c in range(j + 1, 3)]; antes = senala(self, ceros)
            self.wait_until_bookmark("c")
            suelta(self, ceros, antes)
            self.play(*[FadeOut(f) for f in fv], run_time=0.3)
            for j in range(3):
                f = franja_columna(K, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.25)
                self.play(FadeOut(f), run_time=0.25)
            self.play(FadeIn(d_sin), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veremos que eso basta para asegurar <bookmark mark='r'/> que la matriz inicial tiene inversa.""",
                                    """We will see that this is enough to guarantee <bookmark mark='r'/> that the initial matrix is invertible.""")) as tracker:
            self.play(Create(marco(d_sin, buff=0.1)), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(d_inv), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V05_E02_Enunciado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Tres propiedades equivalentes", "Three equivalent properties"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -4.6, [0.9, -0.5, -1.9]
        hip = frase([r"$\Mat{A}$", tr(" cuadrada, de orden $n$:", " square, of order $n$:")], 38, GRAY_A)
        hip[0].set_color(COLOR_MA)
        hip.move_to([0, 2.1, 0]).align_to([XP, 0, 0], LEFT)
        props = propiedades(38, XP, YP)
        baja = flechas_entre(props, XP, ys=YP)
        vuelve = flecha_vuelta(props)
        
        with self.voiceover(text=tr("""El resultado de este vídeo habla de una matriz cuadrada cualquiera, <bookmark mark='h'/> y dice que estas tres propiedades son equivalentes. <bookmark mark='a'/> La primera: sus formas pre-escalonadas no tienen columnas nulas. <bookmark mark='b'/> La segunda: la matriz es un producto de matrices elementales. <bookmark mark='c'/> Y la tercera: la matriz tiene inversa.""",
                                    """The result of this video is about any square matrix, <bookmark mark='h'/> and it says that these three properties are equivalent. <bookmark mark='a'/> The first: its pre-echelon forms have no zero columns. <bookmark mark='b'/> The second: the matrix is a product of elementary matrices. <bookmark mark='c'/> And the third: the matrix is invertible.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("h")
            self.play(FadeIn(hip), run_time=0.6)
            for marca, p in zip("abc", props):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(p, shift=0.2*RIGHT), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Que sean equivalentes significa que una matriz cuadrada que cumple una de ellas, <bookmark mark='e'/> cumple las tres.""",
                                    """Being equivalent means that a square matrix that has one of them <bookmark mark='e'/> has all three.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(*[p[0].animate.scale(1.3) for p in props], run_time=0.3)
            self.wait(max(0.5, tracker.get_remaining_duration() - 0.3))
            self.play(*[p[0].animate.scale(1/1.3) for p in props], run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarlo veremos que la primera <bookmark mark='x'/> lleva a la segunda, la segunda <bookmark mark='y'/> a la tercera, <bookmark mark='z'/> y la tercera a la primera.""",
                                    """To prove it we will see that the first <bookmark mark='x'/> leads to the second, the second <bookmark mark='y'/> to the third, <bookmark mark='z'/> and the third to the first.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(baja[0], shift=0.2*DOWN), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(FadeIn(baja[1], shift=0.2*DOWN), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(Create(vuelve), run_time=0.8)
        self.wait(1.5)   # entre escenas

class L05_V05_E03_ProductoDeElementales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("De la primera propiedad a la segunda", "From the first property to the second"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1 = frase([tr("Si una forma pre-escalonada de ", "If a pre-echelon form of "), r"$\Mat{A}$", tr(" no tiene columnas nulas,", " has no zero columns,")], 32)
        e2 = frase([r"$\Mat{A}$", tr(" es un producto de matrices elementales", " is a product of elementary matrices")], 32)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.14).move_to([0, 2.5, 0])
        YS, XI, XD = [1.55, 0.65, -0.4, -1.75, -2.45], -2.6, 3.4
        G = [colorea(tx(t, font_size=50), k, n) for t, k, n in ((P0, K_P0, 10), (P1, K_P1, 13), (P2, K_P2, 4), (P3, K_P3, 10), (P4, K_P4, 6))]
        for g, ig, y in zip(G, (8, 11, 2, 5, 1), YS):   # alineadas por su signo igual
            g.move_to([0, y, 0])
            g.shift((XI - g[0][ig].get_x())*RIGHT)
        r1 = rotulo2(["transformar las columnas con una secuencia", "es multiplicar por la identidad transformada"],
                     ["operating on the columns with a sequence", "is multiplying by the transformed identity"], 30).move_to([XD, YS[1], 0])
        dE = colorea(tx(DE, font_size=46), K_DE, 10)
        r2 = rotulo("producto de matrices elementales", "product of elementary matrices", 30)
        gE = VGroup(dE, r2).arrange(DOWN, buff=0.14).move_to([XD, YS[2], 0])
        rK = VGroup(frase([r"$\Mat{K}$", tr(" sin columnas nulas:", " with no zero columns:")], 28, GRAY_A),
                    rotulo("producto de matrices elementales", "product of elementary matrices", 28)).arrange(DOWN, buff=0.12)
        rK[0][0].set_color(COLOR_K)
        rK.move_to([XI, (YS[2] + YS[3])/2 + 0.05, 0])
        r3 = frase([tr("multiplicamos los dos lados por ", "we multiply both sides by "), r"$\InvMat{E}$"], 30, GRAY_A).move_to([XD, YS[3], 0])
        r3[1].set_color(COLOR_TAU)
        fEI = colorea(tx(EI, font_size=44), K_EI, 16).move_to([XD, YS[4], 0])
        t_fin = frase([r"$\Mat{A}$", tr(" es un producto de matrices elementales", " is a product of elementary matrices")], 38).move_to([0, -3.3, 0])
        
        with self.voiceover(text=tr("""Vamos a demostrar que, si una forma pre-escalonada de la matriz no tiene columnas nulas, <bookmark mark='e'/> la matriz es un producto de matrices elementales.""",
                                    """Let us prove that, if a pre-echelon form of the matrix has no zero columns, <bookmark mark='e'/> the matrix is a product of elementary matrices.""")) as tracker:
            self.play(Write(cabecera), FadeIn(e1), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(e2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que toda matriz se puede pre-escalonar: <bookmark mark='a'/> existe una secuencia de transformaciones elementales que la transforma <bookmark mark='k'/> en una forma pre-escalonada.""",
                                    """We already saw that every matrix can be brought to pre-echelon form: <bookmark mark='a'/> there is a sequence of elementary operations that turns it <bookmark mark='k'/> into a pre-echelon form.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(G[0]), run_time=0.8)
            self.wait_until_bookmark("k")
            kk = [G[0][0][9]]; antes = destaca(self, kk, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, kk, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una secuencia a las columnas de una matriz es multiplicarla, por la derecha, <bookmark mark='m'/> por la identidad transformada con esa secuencia.""",
                                    """Applying a sequence to the columns of a matrix is the same as multiplying it, on the right, <bookmark mark='m'/> by the identity transformed with that sequence.""")) as tracker:
            nace_eq(self, G[0], G[1], fijos=[(0, 0), (9, 12)], moviles=[(k, k + 2) for k in range(1, 8)], aparecen=[1, 2, 10, 11],
                    marca="m", extra=[FadeIn(r1)])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='d'/> es un producto de matrices elementales. <bookmark mark='n'/> Para abreviar, la escribimos con la letra E.""",
                                    """The transformed identity <bookmark mark='d'/> is a product of elementary matrices. <bookmark mark='n'/> For short, we write it with the letter 'E'.""")) as tracker:
            par = [VGroup(*G[1][0][1:11])]
            antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("d")
            self.play(FadeIn(r2), run_time=0.5)
            self.wait_until_bookmark("n")
            suelta(self, par, antes)
            self.play(FadeIn(dE), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, el producto de las dos matrices <bookmark mark='p'/> es la forma pre-escalonada.""",
                                    """So the product of the two matrices <bookmark mark='p'/> is the pre-echelon form.""")) as tracker:
            nace_eq(self, G[1], G[2], fijos=[(0, 0)], moviles=[(k, 1) for k in range(1, 11)] + [(12, 3)], aparecen=[2], marca="p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Supongamos que esta forma pre-escalonada <bookmark mark='s'/> no tiene columnas nulas. En el vídeo anterior demostramos que, en ese caso, <bookmark mark='q'/> es un producto de matrices elementales.""",
                                    """Suppose that this pre-echelon form <bookmark mark='s'/> has no zero columns. In the previous video we proved that, in that case, <bookmark mark='q'/> it is a product of elementary matrices.""")) as tracker:
            self.wait_until_bookmark("s")
            kk = [G[2][0][3]]; antes = destaca(self, kk, factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, kk, antes)
            self.play(FadeIn(rK), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad transformada es invertible, porque todo producto de matrices elementales lo es. <bookmark mark='m'/> Multiplicamos los dos lados de la igualdad, por la derecha, por su inversa.""",
                                    """The transformed identity is invertible, because every product of elementary matrices is. <bookmark mark='m'/> We multiply both sides of the equality, on the right, by its inverse.""")) as tracker:
            antes = destaca(self, [r2], factor=1.12)
            self.wait_until_bookmark("m")
            suelta(self, [r2], antes)
            nace_eq(self, G[2], G[3], fijos=[(0, 0), (1, 1), (3, 6)], aparecen=[2, 3, 4, 5, 7, 8, 9], extra=[FadeIn(r3)], t_fijos=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la izquierda, <bookmark mark='i'/> el producto de una matriz por su inversa es la identidad, <bookmark mark='k'/> y solo queda la matriz inicial.""",
                                    """On the left, <bookmark mark='i'/> the product of a matrix and its inverse is the identity, <bookmark mark='k'/> and only the initial matrix remains.""")) as tracker:
            g3, g4 = G[3][0], G[4][0]
            self.wait_until_bookmark("i")
            par = [VGroup(*g3[1:5])]; antes = destaca(self, par, factor=1.2)
            self.wait_until_bookmark("k")
            suelta(self, par, antes)
            self.play(TransformFromCopy(g3[0], g4[0]), TransformFromCopy(g3[5], g4[1]),
                      *[TransformFromCopy(g3[k + 4], g4[k]) for k in (2, 3, 4, 5)], run_time=0.9)
        entero(self, G[4])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""A la derecha hay dos factores. <bookmark mark='f'/> El primero es un producto de matrices elementales. <bookmark mark='g'/> Y el segundo es la inversa de un producto de matrices elementales, <bookmark mark='o'/> que es otro producto de matrices elementales.""",
                                    """On the right there are two factors. <bookmark mark='f'/> The first is a product of elementary matrices. <bookmark mark='g'/> And the second is the inverse of a product of elementary matrices, <bookmark mark='o'/> which is another product of elementary matrices.""")) as tracker:
            self.wait_until_bookmark("f")
            uno = [G[4][0][2], rK]; antes = destaca(self, uno, factor=1.1)
            self.wait_until_bookmark("g")
            suelta(self, uno, antes)
            dos = [VGroup(*G[4][0][3:6])]; antes = destaca(self, dos, factor=1.3)
            self.wait_until_bookmark("o")
            self.play(FadeIn(fEI), run_time=0.7)
            self.wait(max(0.4, tracker.get_remaining_duration()))
            suelta(self, dos, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='t'/> la matriz es un producto de matrices elementales.""",
                                    """So <bookmark mark='t'/> the matrix is a product of elementary matrices.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_fin), run_time=0.6)
            self.play(Create(marco(t_fin, buff=0.15)), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V05_E04_Equivalentes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Las tres son equivalentes", "The three are equivalent"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -5.6, [2.4, 1.35, 0.3]
        props = propiedades(34, XP, YP)
        baja = flechas_entre(props, XP, ys=YP)
        j1 = rotulo("lo acabamos de demostrar", "we have just proved it", 28).next_to(baja[0], RIGHT, buff=0.3)
        j2 = rotulo("todo producto de matrices elementales es invertible", "every product of elementary matrices is invertible", 28).next_to(baja[1], RIGHT, buff=0.3)
        vuelve = flecha_vuelta(props)
        eq = colorea(tx(P2, font_size=54), K_P2, 4).move_to([-4.2, -1.35, 0])
        dE = colorea(tx(DE, font_size=40), K_DE, 10).move_to([-4.2, -2.3, 0])
        XT = -1.7
        tK = frase([r"$\Rightarrow\quad$", r"$\Mat{K}$", tr(" es invertible", " is invertible")], 36).move_to([0, -1.35, 0]).align_to([XT, 0, 0], LEFT)
        tN = frase([r"$\Rightarrow\quad$", r"$\Mat{K}$", tr(" no tiene columnas nulas", " has no zero columns")], 36).move_to([0, -2.2, 0]).align_to([XT, 0, 0], LEFT)
        j3 = rotulo("una matriz cuadrada con una columna nula es singular", "a square matrix with a zero column is singular", 28).move_to([0, -2.85, 0]).align_to([XT, 0, 0], LEFT)
        
        with self.voiceover(text=tr("""Hemos demostrado que la primera propiedad <bookmark mark='a'/> lleva a la segunda.""",
                                    """We have proved that the first property <bookmark mark='a'/> leads to the second.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(p) for p in props], run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(baja[0], shift=0.2*DOWN), FadeIn(j1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda lleva a la tercera, <bookmark mark='b'/> porque todo producto de matrices elementales es invertible.""",
                                    """The second leads to the third, <bookmark mark='b'/> because every product of elementary matrices is invertible.""")) as tracker:
            self.play(FadeIn(baja[1], shift=0.2*DOWN), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(j2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Falta ver que la tercera lleva a la primera. Supongamos que la matriz tiene inversa, <bookmark mark='k'/> y tomemos una cualquiera de sus formas pre-escalonadas.""",
                                    """It remains to see that the third leads to the first. Suppose that the matrix is invertible, <bookmark mark='k'/> and take any one of its pre-echelon forms.""")) as tracker:
            tres = [props[2]]; antes = destaca(self, tres, factor=1.08)
            self.wait_until_bookmark("k")
            suelta(self, tres, antes)
            self.play(FadeIn(eq), run_time=0.7)
            kk = [eq[0][3]]; antes = destaca(self, kk, factor=1.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, kk, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es el producto de dos matrices invertibles: <bookmark mark='x'/> la matriz inicial <bookmark mark='y'/> y la identidad transformada. Ya demostramos que un producto de matrices invertibles <bookmark mark='z'/> también es invertible.""",
                                    """It is the product of two invertible matrices: <bookmark mark='x'/> the initial matrix <bookmark mark='y'/> and the transformed identity. We already proved that a product of invertible matrices <bookmark mark='z'/> is also invertible.""")) as tracker:
            self.wait_until_bookmark("x")
            la = [eq[0][0]]; antes = destaca(self, la, factor=1.4)
            self.wait_until_bookmark("y")
            suelta(self, la, antes)
            le = [eq[0][1]]; antes = destaca(self, le, factor=1.4)
            self.play(FadeIn(dE), run_time=0.5)
            self.wait(1.0)
            suelta(self, le, antes)
            self.wait_until_bookmark("z")
            self.play(FadeIn(tK), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una matriz invertible <bookmark mark='v'/> no tiene columnas nulas, porque una matriz cuadrada con una columna nula es singular.""",
                                    """And an invertible matrix <bookmark mark='v'/> has no zero columns, because a square matrix with a zero column is singular.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(tN), run_time=0.7)
            self.play(FadeIn(j3), run_time=0.6)
            self.wait(max(0.2, tracker.get_remaining_duration() - 0.9))
            self.play(Create(vuelve), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada propiedad lleva a la siguiente, <bookmark mark='e'/> así que las tres son equivalentes.""",
                                    """Each property leads to the next one, <bookmark mark='e'/> so the three are equivalent.""")) as tracker:
            for f in (baja[0], baja[1], vuelve):
                self.play(f.animate.set_stroke(width=8), run_time=0.25)
                self.play(f.animate.set_stroke(width=4), run_time=0.25)
            self.wait_until_bookmark("e")
            self.play(*[p[0].animate.scale(1.3) for p in props], run_time=0.3)
            self.wait(max(0.4, tracker.get_remaining_duration() - 0.3))
            self.play(*[p[0].animate.scale(1/1.3) for p in props], run_time=0.3)
        self.wait(1.5)   # entre escenas

class L05_V05_E05_BastaUnaForma(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Basta una forma pre-escalonada", "One pre-echelon form is enough"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        e1 = frase([tr("Si una forma pre-escalonada de ", "If one pre-echelon form of "), r"$\Mat{A}$", tr(" no tiene columnas nulas,", " has no zero columns,")], 32)
        e2 = frase([tr("ninguna de sus formas pre-escalonadas las tiene", "none of its pre-echelon forms has any")], 32)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.14).move_to([0, 2.45, 0])
        E5, Y1, Y2 = 0.6, 0.75, -2.05
        Aa, Ka = matriz(A_COLS, escala=E5), pinta_pivotes(matriz(KA_COLS, escala=E5), KA_COLS)
        fa = flecha_sec(46)
        esquema([Aa, fa, Ka], Y1, x=-1.2)
        Bb, Kb = matriz(B_COLS, escala=E5), pinta_pivotes(matriz(KB_COLS, escala=E5), KB_COLS)
        fb = flecha_apilada([det_su(*p, nl=2) for p in PASOS_B], font_size=44)
        for b in fb.bloques:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -2 o -3, son dos glifos
        esquema([Bb, fb, Kb], Y2)
        VGroup(Bb, fb, Kb).shift((Aa.get_x() - Bb.get_x())*RIGHT)
        nA = colorea(tx(r"\Mat{A}=", font_size=44), {0: COLOR_MA}, 2).next_to(Aa, LEFT, buff=0.2)
        nB = colorea(tx(r"\Mat{B}=", font_size=44), {0: COLOR_MB}, 2).next_to(Bb, LEFT, buff=0.2)
        rA = frase([r"$\Mat{A}$", tr(" es invertible", " is invertible")], 36, COLOR_PIVOTE).next_to(Ka, RIGHT, buff=0.5)
        rA[0].set_color(COLOR_MA)
        rB = frase([r"$\Mat{B}$", tr(" es singular", " is singular")], 36, COLOR_NO).next_to(Kb, RIGHT, buff=0.5)
        rB[0].set_color(COLOR_MB)
        
        with self.voiceover(text=tr("""Una matriz tiene muchas formas pre-escalonadas, pero la demostración solo ha usado una. <bookmark mark='t'/> Si una de ellas no tiene columnas nulas, la matriz es invertible, <bookmark mark='n'/> y entonces ninguna las tiene.""",
                                    """A matrix has many pre-echelon forms, but the proof has used only one. <bookmark mark='t'/> If one of them has no zero columns, the matrix is invertible, <bookmark mark='n'/> and then none of them has any.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(e1), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(e2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para saber si una matriz cuadrada es invertible, basta pre-escalonarla <bookmark mark='r'/> y mirar las columnas del resultado.""",
                                    """To find out whether a square matrix is invertible, it is enough to bring it to pre-echelon form <bookmark mark='r'/> and look at the columns of the result.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(marco(enun, buff=0.15)), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la matriz del principio, <bookmark mark='a'/> la forma pre-escalonada <bookmark mark='k'/> no tenía columnas nulas. <bookmark mark='i'/> Por tanto, esa matriz es invertible.""",
                                    """For the matrix we started with, <bookmark mark='a'/> the pre-echelon form <bookmark mark='k'/> had no zero columns. <bookmark mark='i'/> Therefore, that matrix is invertible.""")) as tracker:
            self.play(FadeIn(nA), FadeIn(Aa), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(fa, shift=0.3*RIGHT), FadeIn(Ka), run_time=0.7)
            self.wait_until_bookmark("k")
            for j in range(3):
                f = franja_columna(Ka, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.2)
                self.play(FadeOut(f), run_time=0.2)
            self.wait_until_bookmark("i")
            self.play(FadeIn(rA), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos ahora esta otra matriz. <bookmark mark='f'/> Tres transformaciones elementales la pre-escalonan, <bookmark mark='z'/> y su tercera columna queda nula. <bookmark mark='s'/> Por tanto, esta matriz es singular.""",
                                    """Now take this other matrix. <bookmark mark='f'/> Three elementary operations bring it to pre-echelon form, <bookmark mark='z'/> and its third column becomes a zero column. <bookmark mark='s'/> Therefore, this matrix is singular.""")) as tracker:
            self.play(FadeIn(nB), FadeIn(Bb), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(fb, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(Kb), run_time=0.6)
            self.wait_until_bookmark("z")
            fn = franja_columna(Kb, 2, COLOR_NO)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(rB), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V05_E06_ColumnaCombinacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una columna que es combinación lineal de las demás", "A column that is a linear combination of the others"), font_size=40).set_color(COLOR_TITULO).to_edge(UP)
        e1 = frase([tr("Si una columna de ", "If a column of "), r"$\Mat{A}$", tr(" (cuadrada) es combinación lineal de las demás,", " (square) is a linear combination of the others,")], 32)
        e2 = frase([r"$\Mat{A}$", tr(" es singular", " is singular")], 32)
        enun = VGroup(e1, e2).arrange(DOWN, buff=0.14).move_to([0, 2.45, 0])
        E6, Y6 = 0.65, 0.35
        Bm, Nm = matriz(B_COLS, escala=E6), matriz(N_COLS, escala=E6)
        fc = flecha_apilada([det_su(*PASOS_C[0], nl=2), det_su(*PASOS_C[1])], font_size=48)
        fc.bloques[0][2:4].set_color(COLOR_ESCALAR)       # el número -2 son dos glifos
        esquema([Bm, fc, Nm], Y6, x=-0.7)
        nB = colorea(tx(r"\Mat{B}=", font_size=46), {0: COLOR_MB}, 2).next_to(Bm, LEFT, buff=0.2)
        cl = colorea(tx(CL, font_size=40), K_CL, 12).next_to(Bm, DOWN, buff=0.3)
        nBE = colorea(tx(r"=\Mat{B}\Mat{E}", font_size=46), {1: COLOR_MB, 2: COLOR_TAU}, 3).next_to(Nm, RIGHT, buff=0.2)
        sN = rotulo("columna nula: singular", "zero column: singular", 32, COLOR_NO).next_to(Nm, DOWN, buff=0.3)
        tE = frase([r"$\Mat{E}$", tr(" es un producto de matrices elementales: es invertible", " is a product of elementary matrices: it is invertible")], 32, GRAY_A).move_to([0, -1.7, 0])
        tE[0].set_color(COLOR_TAU)
        tB = frase([r"$\Mat{B}$", tr(" es singular", " is singular")], 40).move_to([0, -2.4, 0])
        tF = frase([tr("una fila es combinación lineal de las demás", "a row is a linear combination of the others"), r"$\quad\Rightarrow\quad$", r"$\MatT{A}$",
                    tr(" singular", " singular"), r"$\quad\Rightarrow\quad$", r"$\Mat{A}$", tr(" singular", " singular")], 32).move_to([0, -3.3, 0])
        tF.scale_to_fit_width(min(tF.width, 12.6))
        
        with self.voiceover(text=tr("""En esta matriz singular, <bookmark mark='c'/> la tercera columna es una combinación lineal de las otras dos: <bookmark mark='f'/> dos veces la segunda, <bookmark mark='g'/> menos la primera.""",
                                    """In this singular matrix, <bookmark mark='c'/> the third column is a linear combination of the other two: <bookmark mark='f'/> twice the second, <bookmark mark='g'/> minus the first.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nB), FadeIn(Bm), run_time=1.0)
            self.wait_until_bookmark("c")
            f3 = franja_columna(Bm, 2, COLOR_TAU)
            self.play(FadeIn(f3), run_time=0.4)
            self.wait_until_bookmark("f")
            f2 = franja_columna(Bm, 1, COLOR_ESCALAR)
            self.play(FadeIn(cl), FadeIn(f2), run_time=0.6)
            self.wait_until_bookmark("g")
            f1 = franja_columna(Bm, 0, COLOR_ESCALAR)
            self.play(FadeOut(f2), FadeIn(f1), run_time=0.4)
        self.play(FadeOut(f1), FadeOut(f3), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Vamos a demostrar que, si una columna de una matriz cuadrada <bookmark mark='e'/> es combinación lineal de las demás, <bookmark mark='s'/> la matriz es singular.""",
                                    """Let us prove that, if a column of a square matrix <bookmark mark='e'/> is a linear combination of the others, <bookmark mark='s'/> the matrix is singular.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(e1), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(e2), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre que una matriz así es singular.", "Prove that such a matrix is singular."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que una matriz así es singular.",
                                                 "Pause the video and try to prove that such a matrix is singular."),
                               pista=tr("convierta esa columna en una columna nula.", "turn that column into a zero column."),
                               pista_voz=tr("con transformaciones elementales, esa columna se puede convertir en una columna nula.",
                                            "with elementary operations, that column can be turned into a zero column."))
        
        with self.voiceover(text=tr("""Restamos de esa columna la combinación lineal. <bookmark mark='s'/> En este ejemplo, le restamos dos veces la segunda columna <bookmark mark='u'/> y le sumamos la primera. <bookmark mark='z'/> La tercera columna queda nula.""",
                                    """We subtract the linear combination from that column. <bookmark mark='s'/> In this example, we subtract twice the second column from it <bookmark mark='u'/> and add the first. <bookmark mark='z'/> The third column becomes a zero column.""")) as tracker:
            f3 = franja_columna(Bm, 2, COLOR_TAU)
            self.play(FadeIn(f3), run_time=0.4)
            self.wait_until_bookmark("s")
            f2 = franja_columna(Bm, 1, COLOR_ESCALAR)
            self.play(FadeIn(f2), FadeIn(fc.asta), FadeIn(fc.tau), FadeIn(fc.bloques[0]), run_time=0.6)
            self.wait_until_bookmark("u")
            f1 = franja_columna(Bm, 0, COLOR_ESCALAR)
            self.play(FadeOut(f2), FadeIn(f1), FadeIn(fc.bloques[1]), run_time=0.5)
            self.wait_until_bookmark("z")
            self.play(FadeIn(Nm.get_brackets()), TransformFromCopy(Bm.get_columns()[0], Nm.get_columns()[0]),
                      TransformFromCopy(Bm.get_columns()[1], Nm.get_columns()[1]), FadeIn(Nm.get_columns()[2]), run_time=0.9)
        self.play(FadeOut(f1), FadeOut(f3), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos usado transformaciones elementales. Por tanto, la matriz que resulta <bookmark mark='p'/> es el producto de la matriz inicial por una identidad transformada. <bookmark mark='n'/> Y es singular, porque tiene una columna nula.""",
                                    """We have used elementary operations. Therefore, the resulting matrix <bookmark mark='p'/> is the product of the initial matrix by a transformed identity. <bookmark mark='n'/> And it is singular, because it has a zero column.""")) as tracker:
            antes = destaca(self, [fc.tau], factor=1.4)
            self.wait_until_bookmark("p")
            suelta(self, [fc.tau], antes)
            self.play(FadeIn(nBE), run_time=0.6)
            self.wait_until_bookmark("n")
            fn = franja_columna(Nm, 2, COLOR_NO)
            self.play(FadeIn(fn), FadeIn(sN), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La identidad transformada <bookmark mark='q'/> es invertible. Si la matriz inicial también lo fuera, <bookmark mark='w'/> el producto sería invertible, y no lo es. <bookmark mark='s'/> Por tanto, la matriz inicial es singular.""",
                                    """The transformed identity <bookmark mark='q'/> is invertible. If the initial matrix were invertible too, <bookmark mark='w'/> the product would be invertible, and it is not. <bookmark mark='s'/> Therefore, the initial matrix is singular.""")) as tracker:
            le = [nBE[0][2]]; antes = destaca(self, le, factor=1.4)
            self.wait_until_bookmark("q")
            self.play(FadeIn(tE), run_time=0.6)
            self.wait_until_bookmark("w")
            suelta(self, le, antes)
            be = [VGroup(*nBE[0][1:3])]; antes = destaca(self, be, factor=1.25)
            self.wait_until_bookmark("s")
            suelta(self, be, antes)
            self.play(FadeIn(tB), run_time=0.6)
            self.play(Create(marco(tB, buff=0.14)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Este razonamiento vale siempre que una columna sea combinación lineal de las demás: <bookmark mark='r'/> basta restarle esa combinación lineal.""",
                                    """This argument works whenever a column is a linear combination of the others: <bookmark mark='r'/> it is enough to subtract that linear combination from it.""")) as tracker:
            self.play(Create(marco(enun, buff=0.15)), run_time=0.7)
            self.wait_until_bookmark("r")
            resta = [VGroup(fc.tau, *fc.bloques)]; antes = destaca(self, resta, factor=1.15)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, resta, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las filas ocurre lo mismo. <bookmark mark='f'/> Si una fila es combinación lineal de las demás, <bookmark mark='t'/> la transpuesta tiene una columna que lo es, y por tanto es singular. <bookmark mark='a'/> Y ya vimos que, entonces, la matriz también es singular.""",
                                    """The same happens with rows. <bookmark mark='f'/> If a row is a linear combination of the others, <bookmark mark='t'/> the transpose has a column that is one, and so it is singular. <bookmark mark='a'/> And we already saw that, then, the matrix is singular too.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(tF[0]), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(tF[1]), FadeIn(tF[2]), FadeIn(tF[3]), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(tF[4]), FadeIn(tF[5]), FadeIn(tF[6]), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L05_V05_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XP, YP = -4.3, [2.3, 1.3, 0.3]
        props = propiedades(36, XP, YP)
        dobles = flechas_entre(props, XP, r"\Updownarrow", ys=YP)
        t2 = frase([tr("Para saber si ", "To find out whether "), r"$\Mat{A}$",
                    tr(" es invertible: pre-escalonarla y mirar las columnas", " is invertible: bring it to pre-echelon form and look at the columns")], 34).move_to([0, -1.2, 0])
        t2.scale_to_fit_width(min(t2.width, 12.4))
        t3 = frase([tr(r"una columna o una fila es combinación lineal de las demás$\quad\Rightarrow\quad$", r"a column or a row is a linear combination of the others$\quad\Rightarrow\quad$"),
                    r"$\Mat{A}$", tr(" es singular", " is singular")], 34).move_to([0, -2.6, 0])
        t3.scale_to_fit_width(min(t3.width, 12.4))
        
        with self.voiceover(text=tr("""Resumamos. Para una matriz cuadrada, tres propiedades son equivalentes: <bookmark mark='a'/> que sus formas pre-escalonadas no tengan columnas nulas, <bookmark mark='b'/> que sea un producto de matrices elementales, <bookmark mark='c'/> y que tenga inversa.""",
                                    """Let us sum up. For a square matrix, three properties are equivalent: <bookmark mark='a'/> that its pre-echelon forms have no zero columns, <bookmark mark='b'/> that it is a product of elementary matrices, <bookmark mark='c'/> and that it is invertible.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(props[0]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(dobles[0]), FadeIn(props[1]), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(dobles[1]), FadeIn(props[2]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, para saber si una matriz cuadrada es invertible, <bookmark mark='t'/> basta pre-escalonarla y mirar sus columnas.""",
                                    """That is why, to find out whether a square matrix is invertible, <bookmark mark='t'/> it is enough to bring it to pre-echelon form and look at its columns.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t2), run_time=0.7)
            self.play(Create(marco(t2, buff=0.2)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y si una columna o una fila es combinación lineal de las demás, <bookmark mark='s'/> la matriz es singular.""",
                                    """And if a column or a row is a linear combination of the others, <bookmark mark='s'/> the matrix is singular.""")) as tracker:
            self.play(FadeIn(t3[0]), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(t3[1]), FadeIn(t3[2]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que, si el producto de dos matrices cuadradas es la identidad, cada una es la inversa de la otra.""",
                                    """In the next video we will see that, if the product of two square matrices is the identity, each one is the inverse of the other.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
