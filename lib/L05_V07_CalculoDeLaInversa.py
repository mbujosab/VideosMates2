from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Cómo calcular la inversa de una matriz", "How to find the inverse of a matrix")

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

# ---- propio de L05-V07 ----
COLOR_MB = PURPLE_A      # la matriz B: morado (colores de la tanda de las lecciones 3 a 5)
COLOR_X = COLOR_A        # el vector que queda debajo de la columna nula: azul


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05; copia de L05-V08)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def q_tfrac(q):
    r"""Como q_tex, con la fracción pequeña (\tfrac), para que quepa en una fila de una matriz apilada."""
    return q_tex(q).replace(r"\frac", r"\tfrac")


def matriz_t(columnas, escala=0.7, h_buff=1.15, v_buff=0.9):
    r"""Una matriz numérica dada por sus columnas, con las fracciones pequeñas (\tfrac) y las medidas de las matrices
    apiladas de este vídeo: la matriz suelta que después se apila (se_apila)."""
    return esq_matriz([[q_tfrac(x) for x in fila] for fila in zip(*columnas)], escala, h_buff, v_buff)


def apilada(arriba, abajo, escala=0.7, h_buff=1.15, v_buff=0.9, alto=None):
    """La matriz apilada numérica: la matriz `arriba` sobre la matriz `abajo` (las dos dadas por sus columnas, con el
    mismo número de columnas; admiten fracciones, que se escriben pequeñas), con una raya entre las dos partes, como en
    el libro. Atributos: `raya` (es parte de la matriz) y `na` (filas de la parte superior). Las columnas son las
    largas. Las componentes se apoyan por abajo en su fila (como en IntegerMatrix), así que la raya va a media altura
    entre el pie de la última fila de arriba y la cabeza de la primera de abajo; `alto` es la altura de esa cabeza
    (por defecto, la de una cifra; con fracciones en alguna matriz de la misma fila, la de la fracción en todas)."""
    assert len(arriba) == len(abajo), "las dos matrices deben tener el mismo número de columnas"
    cols = [list(a) + list(b) for a, b in zip(arriba, abajo)]
    m = matriz_t(cols, escala, h_buff, v_buff)
    m.na = len(arriba[0])
    filas, (ci, cd) = m.get_rows(), m.get_brackets()
    alto = alto if alto is not None else min(e.height for e in m.get_entries())
    y = (filas[m.na - 1][0].get_bottom()[1] + filas[m.na][0].get_bottom()[1] + alto)/2
    m.raya = Line([ci.get_left()[0] + 0.04, y, 0], [cd.get_right()[0] - 0.04, y, 0], stroke_width=2.5, color=GRAY_B)
    m.add(m.raya)
    return m


def parte(m, j, arriba=True):
    """Las componentes de la columna j (desde 0) de la matriz apilada m que están en su parte superior (o inferior)."""
    col = m.get_columns()[j]
    return VGroup(*(col[:m.na] if arriba else col[m.na:]))


def entradas_parte(m, arriba=True):
    """Todas las componentes de la parte superior (o inferior) de la matriz apilada m, por filas."""
    filas = m.get_rows()
    return VGroup(*[e for f in (filas[:m.na] if arriba else filas[m.na:]) for e in f])


def y_parte(m, arriba=True):
    """La altura del centro de la parte superior (o inferior) de la matriz apilada m."""
    ci = m.get_brackets()[0]
    return ((ci.get_top()[1] if arriba else ci.get_bottom()[1]) + m.raya.get_y())/2


def franja_parte(m, j=None, arriba=True, color=COLOR_ESCALAR):
    """Franja translúcida sobre la parte superior (o inferior) de la columna j (desde 0) de la matriz apilada m; con
    j=None, sobre toda esa parte."""
    ci, cd = m.get_brackets()
    y0, y1 = sorted([m.raya.get_y(), ci.get_top()[1] if arriba else ci.get_bottom()[1]])
    if j is None:
        x, ancho = (ci.get_x() + cd.get_x())/2, cd.get_x() - ci.get_x()
    else:
        col = m.get_columns()[j]
        x, ancho = col.get_x(), col.width + 0.3
    return Rectangle(width=ancho, height=y1 - y0 - 0.08, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([x, (y0 + y1)/2, 0])


def etiqueta(m, mob, arriba=True, lado=LEFT, buff=0.25):
    """Coloca la fórmula mob a un lado de la matriz apilada m, a la altura del centro de una de sus partes."""
    mob.next_to(m, lado, buff=buff)
    return mob.set_y(y_parte(m, arriba))


def apila_tex(a, b):
    r"""LaTeX de una matriz apilada con letras, como en el libro: a sobre b, con una raya (\hline) entre las dos."""
    return r"\begin{bmatrix}" + a + r"\\\hline " + b + r"\end{bmatrix}"


def se_apila(escena, suelta_, m, run_time=1.1):
    """La matriz suelta_ (hecha con matriz_t y las medidas de m) pasa a ser la parte superior de la matriz apilada m,
    y aparecen la raya y la parte inferior. Al acabar, m está en la escena como un solo objeto."""
    escena.play(ReplacementTransform(suelta_.get_entries(), entradas_parte(m, True)),
                ReplacementTransform(suelta_.get_brackets(), m.get_brackets()),
                FadeIn(m.raya), FadeIn(entradas_parte(m, False)), run_time=run_time)
    escena.remove(suelta_); escena.add(m)


def paso_columnas(escena, origen, flecha, pasos, marcas, antes=()):
    """Las transformaciones de Tipo I de una flecha de detalles apilados aparecen una a una, cada una en su marca, con
    una franja amarilla en la columna que se suma y otra celeste en la que cambia (sobre la matriz `origen`). Devuelve
    las franjas que quedan en pantalla."""
    fr = list(antes)
    for k, (marca, (l, i, j)) in enumerate(zip(marcas, pasos)):
        escena.wait_until_bookmark(marca)
        nuevas = [franja_columna(origen, i - 1, COLOR_ESCALAR), franja_columna(origen, j - 1, COLOR_TAU)]
        escena.play(*[FadeOut(f) for f in fr], *[FadeIn(f) for f in nuevas],
                    *([FadeIn(flecha.asta), FadeIn(flecha.tau)] if k == 0 else []), FadeIn(flecha.bloques[k]), run_time=0.5)
        fr = nuevas
    return fr


# escena 2: dos matrices con el mismo número de columnas (filas (1,2) y (3,4); fila (5,6)) y una transformación
A2_COLS, B2_COLS, PASO_2 = [[1, 3], [2, 4]], [[5], [6]], [(-2, 1, 2)]
A2T_COLS, B2T_COLS = transforma(A2_COLS, PASO_2), transforma(B2_COLS, PASO_2)
assert A2T_COLS == [[1, 3], [0, -2]] and B2T_COLS == [[5], [-4]]
# la regla del apartado: transformar la matriz apilada es transformar cada parte y apilar
assert transforma([a + b for a, b in zip(A2_COLS, B2_COLS)], PASO_2) == [a + b for a, b in zip(A2T_COLS, B2T_COLS)]

# escena 3: el ejemplo del libro, filas (5,0) y (2,-2)
A3_COLS = [[5, 2], [0, -2]]
PASO_3A = [(1, 2, 1)]                                        # anular el 2 que hay a la izquierda del pivote -2
PASO_3B = [(Fraction(1, 5), 1), (Fraction(-1, 2), 2)]        # dividir cada columna por su pivote
assert es_preescalonada(A3_COLS) and pivotes(A3_COLS) == [(0, 0), (1, 1)]
A3T1, I3T1 = transforma(A3_COLS, PASO_3A), transforma(identidad(2), PASO_3A)
A3T2, I3T2 = transforma(A3T1, PASO_3B), transforma(I3T1, PASO_3B)
assert A3T1 == [[5, 0], [0, -2]] and I3T1 == [[1, 1], [0, 1]]
assert A3T2 == identidad(2) and I3T2 == [[Fraction(1, 5), Fraction(1, 5)], [0, Fraction(-1, 2)]]   # la inversa del libro
assert producto(A3_COLS, I3T2) == identidad(2) and producto(I3T2, A3_COLS) == identidad(2)

# escena 4: la matriz singular del libro, filas (1,2) y (2,4)
A4_COLS, PASO_4 = [[1, 2], [2, 4]], [(-2, 1, 2)]
A4T, I4T = transforma(A4_COLS, PASO_4), transforma(identidad(2), PASO_4)
assert A4T == [[1, 2], [0, 0]] and es_preescalonada(A4T) and I4T == [[1, 0], [-2, 1]]
X4 = I4T[1]                                                   # el vector de debajo de la columna nula
assert X4 == [-2, 1] and por(A4_COLS, X4) == [0, 0]
assert producto(A4_COLS, I4T) == A4T                          # cada columna de arriba es la matriz por la de debajo

# escena 5: la matriz de orden tres del libro, filas (1,1,1), (1,2,2) y (1,2,3)
A5_COLS = [[1, 1, 1], [1, 2, 2], [1, 2, 3]]
PASO_5A = [(-1, 1, 2), (-1, 1, 3), (-1, 2, 3)]                # pre-escalonar
PASO_5B = [(-1, 2, 1), (-1, 3, 2)]                            # anular a la izquierda de los pivotes
A5T1, I5T1 = transforma(A5_COLS, PASO_5A), transforma(identidad(3), PASO_5A)
A5T2, I5T2 = transforma(A5T1, PASO_5B), transforma(I5T1, PASO_5B)
assert A5T1 == [[1, 1, 1], [0, 1, 1], [0, 0, 1]] and es_preescalonada(A5T1) and pivotes(A5T1) == [(0, 0), (1, 1), (2, 2)]
assert A5T2 == identidad(3) and I5T2 == [[2, -1, 0], [-1, 2, -1], [0, -1, 1]]
assert producto(A5_COLS, I5T2) == identidad(3) and producto(I5T2, A5_COLS) == identidad(3)

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L05-V07/glifos.py)
T_AB = apila_tex(r"\Mat{A}", r"\Mat{B}")
T_E1 = r"\TEC{" + T_AB + "}=" + apila_tex(r"\TEC{\Mat{A}}", r"\TEC{\Mat{B}}")       # 14 glifos
T_EK = r"\TrC{" + T_AB + "}=" + apila_tex(r"\TrC{\Mat{A}}", r"\TrC{\Mat{B}}")       # 32
T_AI = apila_tex(r"\Mat{A}", r"\Mat{I}")                                            # 5
T_AIK = apila_tex(r"\TrC{\Mat{A}}", r"\TrC{\Mat{I}}")                               # 19
T_IA = apila_tex(r"\Mat{I}", r"\InvMat{A}")                                         # 7
T_RI = apila_tex(r"\Mat{R}", r"\TrC{\Mat{I}}")                                      # 12
K_E1 = {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_TAU, 8: COLOR_MA, 9: COLOR_TAU, 11: COLOR_MB, 12: COLOR_TAU}
K_EK = {1: COLOR_MA, 3: COLOR_MB, **k_sec(5), 14: COLOR_MA, **k_sec(15), 23: COLOR_MB, **k_sec(24)}
K_AI = {1: COLOR_MA}
K_AIK = {1: COLOR_MA, **k_sec(2), 10: COLOR_TAU, **k_sec(11)}
K_IA = {3: COLOR_MA, 4: COLOR_MA, 5: COLOR_MA}
K_RI = {3: COLOR_TAU, **k_sec(4)}
K_INV = {0: COLOR_MA, 1: COLOR_MA, 2: COLOR_MA}


def letra_A(font_size=44):
    return colorea(tx(r"\Mat{A}", font_size=font_size), {0: COLOR_MA}, 1)


def letra_I(font_size=44):
    return tx(r"\Mat{I}", font_size=font_size)


def letra_inv(font_size=44):
    return colorea(tx(r"\InvMat{A}", font_size=font_size), K_INV, 3)

class L05_V07_CalculoDeLaInversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        a1, i1, i2, a2 = letra_A(64), letra_I(64), letra_I(64), letra_inv(64)
        fa, fb = flecha_sec(60), flecha_sec(60)
        esquema([a1, fa, i1], 1.0, buff=0.45)
        esquema([i2, fb, a2], -0.9, buff=0.45)
        VGroup(i2, fb, a2).shift((fa.get_x() - fb.get_x())*RIGHT)
        i2.set_x(a1.get_x()); a2.set_x(i1.get_x() + 0.25)
        pregunta = rotulo("¿Y las dos a la vez?", "And both at once?", 42, COLOR_ESCALAR).move_to([0, -2.5, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos un método para calcular la inversa de una matriz con transformaciones elementales.""",
                                    """In this video we will see a method for finding the inverse of a matrix with elementary operations.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que, si una secuencia de transformaciones elementales <bookmark mark='f'/> convierte una matriz cuadrada <bookmark mark='a'/> en la identidad, <bookmark mark='i'/> la misma secuencia <bookmark mark='g'/> convierte la identidad <bookmark mark='j'/> en su inversa.""",
                                    """We already saw that, if a sequence of elementary operations <bookmark mark='f'/> turns a square matrix <bookmark mark='a'/> into the identity, <bookmark mark='i'/> the same sequence <bookmark mark='g'/> turns the identity <bookmark mark='j'/> into its inverse.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fa, shift=0.3*RIGHT), FadeIn(a1), run_time=0.6)
            self.wait_until_bookmark("a")
            antes = destaca(self, [a1])
            self.wait_until_bookmark("i")
            suelta(self, [a1], antes)
            self.play(FadeIn(i1), run_time=0.5)
            self.wait_until_bookmark("g")
            self.play(TransformFromCopy(fa, fb), FadeIn(i2), run_time=0.8)
            self.wait_until_bookmark("j")
            self.play(FadeIn(a2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así, para calcular la inversa habría que hacer dos veces el mismo trabajo: <bookmark mark='a'/> transformar la matriz, <bookmark mark='b'/> y después transformar la identidad.""",
                                    """So, to find the inverse we would have to do the same work twice: <bookmark mark='a'/> transform the matrix, <bookmark mark='b'/> and then transform the identity.""")) as tracker:
            m1, m2 = marco(VGroup(a1, fa, i1), GRAY_B, 0.25), marco(VGroup(i2, fb, a2), GRAY_B, 0.25)
            x0, x1 = min(m1.get_left()[0], m2.get_left()[0]), max(m1.get_right()[0], m2.get_right()[0])
            for m in (m1, m2):
                m.stretch_to_fit_width(x1 - x0).set_x((x0 + x1)/2)     # los dos recuadros, igual de anchos
            self.wait_until_bookmark("a")
            self.play(Create(m1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(Create(m2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veremos que las dos transformaciones <bookmark mark='p'/> se pueden hacer a la vez.""",
                                    """We will see that the two transformations <bookmark mark='p'/> can be done at once.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(pregunta, shift=0.2*UP), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices apiladas", "Stacked matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E2, H2, V2 = 0.7, 1.15, 0.8
        MA = matriz_t(A2_COLS, E2, H2, V2).move_to([-4.9, 1.75, 0])
        MB = matriz_t(B2_COLS, E2, H2, V2).move_to([-4.9, 0.1, 0])
        nA = colorea(tx(r"\Mat{A}=", font_size=46), {0: COLOR_MA}, 2).next_to(MA, LEFT, buff=0.2)
        nB = colorea(tx(r"\Mat{B}=", font_size=46), {0: COLOR_MB}, 2).next_to(MB, LEFT, buff=0.2)
        S0, S1 = apilada(A2_COLS, B2_COLS, E2, H2, V2), apilada(A2T_COLS, B2T_COLS, E2, H2, V2)
        f1 = flecha_su(-2, 1, 2, font_size=52, nl=2)
        esquema([S0, f1, S1], 1.0, x=1.0)
        eA = etiqueta(S1, colorea(tx(r"\TEC{\Mat{A}}", font_size=44), {0: COLOR_MA, 1: COLOR_TAU}, 2), True, RIGHT)
        eB = etiqueta(S1, colorea(tx(r"\TEC{\Mat{B}}", font_size=44), {0: COLOR_MB, 1: COLOR_TAU}, 2), False, RIGHT)
        r1 = colorea(tx(T_E1, font_size=44), K_E1, 14).move_to([-3.6, -2.2, 0])
        rk = colorea(tx(T_EK, font_size=44), K_EK, 32).move_to([2.6, -2.2, 0])
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices, que tienen el mismo número de columnas.""",
                                    """Take these two matrices, which have the same number of columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(MA), FadeIn(nB), FadeIn(MB), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si colocamos la segunda <bookmark mark='s'/> debajo de la primera, obtenemos una matriz apilada. <bookmark mark='r'/> Una raya separa su parte superior de su parte inferior.""",
                                    """If we place the second one <bookmark mark='s'/> below the first, we get a stacked matrix. <bookmark mark='r'/> A line separates its upper part from its lower part.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(S0.get_brackets()), TransformFromCopy(MA.get_entries(), entradas_parte(S0, True)),
                      TransformFromCopy(MB.get_entries(), entradas_parte(S0, False)), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(Create(S0.raya), run_time=0.6)
            self.add(S0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cada columna de la matriz apilada <bookmark mark='c'/> es una columna de la primera matriz, alargada con la columna correspondiente de la segunda.""",
                                    """Each column of the stacked matrix <bookmark mark='c'/> is a column of the first matrix, extended with the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("c")
            for j in range(2):
                f = franja_columna(S0, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.3)
                self.wait(0.8)
                self.play(FadeOut(f), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Apliquemos una transformación elemental a las columnas de la matriz apilada: <bookmark mark='t'/> restamos de la segunda columna dos veces la primera.""",
                                    """Let us apply an elementary operation to the columns of the stacked matrix: <bookmark mark='t'/> we subtract twice the first column from the second.""")) as tracker:
            self.wait_until_bookmark("t")
            fi, fj = franja_columna(S0, 0, COLOR_ESCALAR), franja_columna(S0, 1, COLOR_TAU)
            self.play(FadeIn(fi), FadeIn(fj), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S1.get_brackets()), FadeIn(S1.raya), TransformFromCopy(S0.get_columns()[0], S1.get_columns()[0]),
                      FadeIn(S1.get_columns()[1]), run_time=1.0)
            self.add(S1)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La transformación ha actuado a la vez en las dos partes. <bookmark mark='a'/> La parte superior es la primera matriz, transformada. <bookmark mark='b'/> Y la parte inferior es la segunda matriz, con esa misma transformación.""",
                                    """The operation has acted on both parts at once. <bookmark mark='a'/> The upper part is the first matrix, transformed. <bookmark mark='b'/> And the lower part is the second matrix, with that same operation.""")) as tracker:
            self.wait_until_bookmark("a")
            ga = franja_parte(S1, None, True, COLOR_MA)
            self.play(FadeIn(ga), FadeIn(eA), run_time=0.6)
            self.wait_until_bookmark("b")
            gb = franja_parte(S1, None, False, COLOR_MB)
            self.play(FadeOut(ga), FadeIn(gb), FadeIn(eB), run_time=0.6)
        self.play(FadeOut(gb), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, transformar las columnas de una matriz apilada <bookmark mark='e'/> da lo mismo que transformar cada parte por separado <bookmark mark='f'/> y apilar los resultados.""",
                                    """So transforming the columns of a stacked matrix <bookmark mark='e'/> gives the same as transforming each part separately <bookmark mark='f'/> and stacking the results.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(VGroup(*r1[0][:6])), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*r1[0][6:])), run_time=0.7)
            entero(self, r1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con una secuencia de transformaciones elementales <bookmark mark='k'/> ocurre lo mismo, porque cada transformación actúa a la vez en las dos partes.""",
                                    """With a sequence of elementary operations <bookmark mark='k'/> the same happens, because each operation acts on both parts at once.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(rk), run_time=0.8)
            self.play(Create(marco(rk, buff=0.18)), run_time=0.6)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La inversa, paso a paso", "The inverse, step by step"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E3, H3, V3 = 0.7, 1.15, 1.0
        AF = tx(q_tfrac(Fraction(1, 5))).height*E3     # la altura de una fracción: la misma raya en las tres matrices
        S0, S1, S2 = [apilada(a, b, E3, H3, V3, AF) for a, b in ((A3_COLS, identidad(2)), (A3T1, I3T1), (A3T2, I3T2))]
        f1 = flecha_su(1, 2, 1, font_size=52)
        f2 = flecha_apilada([det_pr(q_tex(a), i, nl=3 if a > 0 else 4) for a, i in PASO_3B], font_size=52)
        f2.bloques[0][2:5].set_color(COLOR_ESCALAR)     # la fracción son tres glifos
        f2.bloques[1][2:6].set_color(COLOR_ESCALAR)     # y con el signo, cuatro
        YF = 0.85
        esquema([S0, f1, S1, f2, S2], YF)
        for S in (S1, S2):
            for k in range(2):
                comp(S, k, k).set_color(COLOR_PIVOTE)
        M0 = matriz_t(A3_COLS, E3, H3, V3).move_to(S0)
        lA, lI = etiqueta(S0, letra_A(), True, LEFT), etiqueta(S0, letra_I(), False, LEFT)
        rI, rA = etiqueta(S2, letra_I(), True, RIGHT), etiqueta(S2, letra_inv(), False, RIGHT)
        # la fila de símbolos
        g0, g1, g2 = colorea(tx(T_AI, font_size=44), K_AI, 5), colorea(tx(T_AIK, font_size=44), K_AIK, 19), colorea(tx(T_IA, font_size=44), K_IA, 7)
        fs, ig = flecha_sec(48), tx("=", font_size=44)
        esquema([g0, fs, g1], -2.45)
        ig.next_to(g1, RIGHT, buff=0.25); g2.next_to(ig, RIGHT, buff=0.25)
        VGroup(g0, fs, g1, ig, g2).set_x(0)
        
        with self.voiceover(text=tr("""Vamos a usarlo para calcular la inversa de esta matriz de orden dos. <bookmark mark='a'/> La apilamos con la matriz identidad del mismo orden: <bookmark mark='b'/> la matriz en la parte superior <bookmark mark='c'/> y la identidad en la inferior.""",
                                    """Let us use this to find the inverse of this matrix of order two. <bookmark mark='a'/> We stack it on top of the identity matrix of the same order: <bookmark mark='b'/> the matrix in the upper part <bookmark mark='c'/> and the identity in the lower part.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(lA), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(lI), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora aplicamos la eliminación Gauss-Jordan a las columnas de la matriz apilada, <bookmark mark='g'/> fijándonos en la parte superior.""",
                                    """Now we apply Gauss-Jordan elimination to the columns of the stacked matrix, <bookmark mark='g'/> looking at the upper part.""")) as tracker:
            self.wait_until_bookmark("g")
            gs = franja_parte(S0, None, True, GRAY_B)
            self.play(FadeIn(gs), run_time=0.5)
        self.play(FadeOut(gs), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Los pivotes de la parte superior <bookmark mark='p'/> son el cinco y el menos dos. A la izquierda del menos dos <bookmark mark='q'/> hay un dos. Para anularlo, <bookmark mark='s'/> sumamos la segunda columna a la primera.""",
                                    """The pivots of the upper part <bookmark mark='p'/> are the five and the minus two. To the left of the minus two <bookmark mark='q'/> there is a two. To eliminate it, <bookmark mark='s'/> we add the second column to the first.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S0, 0, 0))
            nombra_pivote(self, comp(S0, 1, 1))
            self.wait_until_bookmark("q")
            fz = franja_izquierda(S0, 1, 1)
            self.play(FadeIn(fz), run_time=0.3)
            antes = destaca(self, [comp(S0, 1, 0)], factor=1.35)
            self.wait_until_bookmark("s")
            suelta(self, [comp(S0, 1, 0)], antes)
            fi, fj = franja_columna(S0, 1, COLOR_ESCALAR), franja_columna(S0, 0, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fi), FadeIn(fj), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S1.get_brackets()), FadeIn(S1.raya), TransformFromCopy(S0.get_columns()[1], S1.get_columns()[1]),
                      FadeIn(S1.get_columns()[0]), run_time=1.0)
            self.add(S1)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Como las columnas son las de la matriz apilada, la suma <bookmark mark='d'/> también ha cambiado la parte inferior.""",
                                    """Since the columns are those of the stacked matrix, the sum <bookmark mark='d'/> has also changed the lower part.""")) as tracker:
            self.wait_until_bookmark("d")
            abajo = [*parte(S1, 0, False)]
            antes = senala(self, abajo)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, abajo, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Después dividimos cada columna por su pivote: <bookmark mark='m'/> multiplicamos la primera por un quinto <bookmark mark='n'/> y la segunda por menos un medio.""",
                                    """Next we divide each column by its pivot: <bookmark mark='m'/> we multiply the first by one fifth <bookmark mark='n'/> and the second by minus one half.""")) as tracker:
            fc = None
            for k, marca in enumerate("mn"):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(S1, k, COLOR_TAU)
                self.play(*([FadeOut(fc)] if fc is not None else [FadeIn(f2.asta), FadeIn(f2.tau)]), FadeIn(nueva),
                          FadeIn(f2.bloques[k]), run_time=0.5)
                fc = nueva
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.6))
            self.play(FadeOut(fc), FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la parte superior <bookmark mark='i'/> hemos llegado a la identidad. <bookmark mark='j'/> Así que la parte inferior es la inversa de la matriz.""",
                                    """In the upper part <bookmark mark='i'/> we have reached the identity. <bookmark mark='j'/> So the lower part is the inverse of the matrix.""")) as tracker:
            self.wait_until_bookmark("i")
            gi = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gi), FadeIn(rI), run_time=0.6)
            self.wait_until_bookmark("j")
            m_inv = marco(entradas_parte(S2, False), COLOR_MA, 0.1)
            self.play(FadeOut(gi), Create(m_inv), FadeIn(rA), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La razón es la del principio. La secuencia ha convertido la matriz en la identidad. <bookmark mark='t'/> Y como se ha aplicado también a la identidad de la parte inferior, <bookmark mark='u'/> la ha convertido en la inversa.""",
                                    """The reason is the one from the beginning. The sequence has turned the matrix into the identity. <bookmark mark='t'/> And since it has also been applied to the identity in the lower part, <bookmark mark='u'/> it has turned it into the inverse.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(g0), FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(g1), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(ig), FadeIn(g2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Puede comprobarlo multiplicando <bookmark mark='a'/> la matriz por su inversa: el producto es la identidad.""",
                                    """You can check it by multiplying <bookmark mark='a'/> the matrix by its inverse: the product is the identity.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(Create(marco(entradas_parte(S0, True), COLOR_MA, 0.1)), run_time=0.6)
            self.play(Indicate(m_inv, color=COLOR_MA, scale_factor=1.08), run_time=0.8)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Si la matriz es singular", "When the matrix is singular"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E4, H4, V4 = 0.7, 1.15, 0.9
        S0, S1 = apilada(A4_COLS, identidad(2), E4, H4, V4), apilada(A4T, I4T, E4, H4, V4)
        f1 = flecha_su(-2, 1, 2, font_size=52, nl=2)
        YF = 0.9
        esquema([S0, f1, S1], YF, x=-3.1)
        M0 = matriz_t(A4_COLS, E4, H4, V4).move_to(S0)
        lA, lI = etiqueta(S0, letra_A(), True, LEFT), etiqueta(S0, letra_I(), False, LEFT)
        d_sing = rotulo("singular: no tiene inversa", "singular: it has no inverse", 34, COLOR_NO).next_to(S1, DOWN, buff=0.3)
        d_basta = rotulo("basta que aparezca una columna nula", "one zero column is enough", 30).next_to(d_sing, DOWN, buff=0.25)
        VGroup(d_sing, d_basta).set_x(min(S1.get_x(), -0.3 - max(d_sing.width, d_basta.width)/2))
        XD = 3.7
        regla = regla_general(46).move_to([XD, 2.2, 0])
        PA, vx, v0 = matriz(A4_COLS, escala=0.7), vector_col(X4, COLOR_X, 0.7), vector_col([0, 0], WHITE, 0.7)
        igp = tx("=", font_size=44)
        VGroup(PA, vx, igp, v0).arrange(RIGHT, buff=0.2).move_to([XD, 0.45, 0])
        d_si = rotulo("si la matriz tuviera inversa:", "if the matrix had an inverse:", 32).move_to([XD, -1.15, 0])
        vx2, v02, ig2 = vector_col(X4, COLOR_X, 0.7), vector_col([0, 0], WHITE, 0.7), tx("=", font_size=44)
        VGroup(vx2, ig2, v02).arrange(RIGHT, buff=0.25).move_to([XD, -2.3, 0])
        aspa = Cross(ig2, stroke_color=COLOR_NO, stroke_width=5, scale_factor=1.5)
        
        with self.voiceover(text=tr("""Veamos ahora esta otra matriz. <bookmark mark='a'/> La apilamos con la identidad, <bookmark mark='t'/> y restamos de la segunda columna dos veces la primera.""",
                                    """Now look at this other matrix. <bookmark mark='a'/> We stack it on top of the identity, <bookmark mark='t'/> and subtract twice the first column from the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
            self.wait_until_bookmark("t")
            fi, fj = franja_columna(S0, 0, COLOR_ESCALAR), franja_columna(S0, 1, COLOR_TAU)
            self.play(FadeIn(fi), FadeIn(fj), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S1.get_brackets()), FadeIn(S1.raya), TransformFromCopy(S0.get_columns()[0], S1.get_columns()[0]),
                      FadeIn(S1.get_columns()[1]), run_time=1.0)
            self.add(S1)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En la parte superior <bookmark mark='c'/> ha aparecido una columna nula. <bookmark mark='s'/> Ya vimos que, si una forma pre-escalonada de una matriz cuadrada tiene una columna nula, la matriz es singular: no tiene inversa.""",
                                    """In the upper part <bookmark mark='c'/> a zero column has appeared. <bookmark mark='s'/> We already saw that, if a pre-echelon form of a square matrix has a zero column, the matrix is singular: it has no inverse.""")) as tracker:
            self.wait_until_bookmark("c")
            fn = franja_parte(S1, 1, True, COLOR_NO)
            self.play(FadeIn(fn), run_time=0.5)
            self.wait_until_bookmark("s")
            self.wait(max(0.2, tracker.get_remaining_duration() - 2.6))
            self.play(FadeIn(d_sing), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que no hace falta seguir hasta la forma escalonada reducida: <bookmark mark='b'/> en cuanto aparece una columna nula, sabemos que no hay inversa.""",
                                    """So there is no need to go on to the reduced echelon form: <bookmark mark='b'/> as soon as a zero column appears, we know there is no inverse.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_basta), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La parte inferior, además, enseña la causa. Recuerde que transformar las columnas de una matriz <bookmark mark='g'/> es multiplicarla por la identidad transformada, <bookmark mark='r'/> que es justo la parte inferior.""",
                                    """The lower part also shows the cause. Recall that transforming the columns of a matrix <bookmark mark='g'/> is multiplying it by the transformed identity, <bookmark mark='r'/> which is exactly the lower part.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(regla), run_time=0.7)
            self.wait_until_bookmark("r")
            it = [VGroup(*regla[0][4:8])]
            antes = destaca(self, it, factor=1.25)
            gi = franja_parte(S1, None, False, COLOR_TAU)
            self.play(FadeIn(gi), run_time=0.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, it, antes)
        self.play(FadeOut(gi), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Por eso cada columna de la parte superior <bookmark mark='p'/> es el producto de la matriz inicial por la columna que tiene debajo.""",
                                    """That is why each column of the upper part <bookmark mark='p'/> is the product of the initial matrix by the column below it.""")) as tracker:
            self.wait_until_bookmark("p")
            for j in range(2):
                pa, pb = franja_parte(S1, j, True, GRAY_B), franja_parte(S1, j, False, COLOR_TAU)
                self.play(FadeIn(pa), FadeIn(pb), run_time=0.3)
                self.wait(0.9)
                self.play(FadeOut(pa), FadeOut(pb), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Debajo de la columna nula <bookmark mark='x'/> está este vector. <bookmark mark='m'/> Así que la matriz inicial por este vector da el vector nulo.""",
                                    """Below the zero column <bookmark mark='x'/> there is this vector. <bookmark mark='m'/> So the initial matrix times this vector gives the zero vector.""")) as tracker:
            self.wait_until_bookmark("x")
            fx = franja_parte(S1, 1, False, COLOR_X)
            self.play(FadeIn(fx), parte(S1, 1, False).animate.set_color(COLOR_X), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA), FadeIn(vx.get_brackets()), TransformFromCopy(parte(S1, 1, False), vx.get_entries()), run_time=0.9)
            self.add(vx)
            self.play(FadeIn(igp), FadeIn(v0), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si la matriz tuviera inversa, <bookmark mark='i'/> multiplicando los dos lados por ella obtendríamos que este vector es nulo. <bookmark mark='n'/> Y no lo es.""",
                                    """If the matrix had an inverse, <bookmark mark='i'/> multiplying both sides by it we would get that this vector is zero. <bookmark mark='n'/> And it is not.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(d_si), run_time=0.5)
            self.wait(max(0.2, tracker.get_remaining_duration() - 3.2))
            self.play(TransformFromCopy(vx, vx2), FadeIn(ig2), FadeIn(v02), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(Create(aspa), run_time=0.5)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un ejemplo de orden tres", "An example of order three"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E5, H5, V5 = 0.6, 1.0, 0.72
        S0, S1, S2 = apilada(A5_COLS, identidad(3), E5, H5, V5), apilada(A5T1, I5T1, E5, H5, V5), apilada(A5T2, I5T2, E5, H5, V5)
        f1 = flecha_apilada([det_su(*p, nl=2) for p in PASO_5A], font_size=44)
        f2 = flecha_apilada([det_su(*p, nl=2) for p in PASO_5B], font_size=44)
        for b in [*f1.bloques, *f2.bloques]:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -1, son dos glifos
        YF = 0.45
        esquema([S0, f1, S1, f2, S2], YF, buff=0.22)
        for S in (S1, S2):
            for k in range(3):
                comp(S, k, k).set_color(COLOR_PIVOTE)
        M0 = matriz_t(A5_COLS, E5, H5, V5).move_to(S0)
        lA, lI = etiqueta(S0, letra_A(40), True, LEFT, 0.15), etiqueta(S0, letra_I(40), False, LEFT, 0.15)
        rI, rA = etiqueta(S2, letra_I(40), True, RIGHT, 0.15), etiqueta(S2, letra_inv(40), False, RIGHT, 0.15)
        
        with self.voiceover(text=tr("""Calculemos ahora la inversa de esta matriz de orden tres. <bookmark mark='a'/> La apilamos con la identidad de orden tres.""",
                                    """Let us now find the inverse of this matrix of order three. <bookmark mark='a'/> We stack it on top of the identity of order three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Calcule la inversa de esta matriz.", "Find the inverse of this matrix."),
                               invitacion_voz=tr("Pause el vídeo e intente calcular la inversa, aplicando la eliminación Gauss-Jordan a las columnas de la matriz apilada.",
                                                 "Pause the video and try to find the inverse, by applying Gauss-Jordan elimination to the columns of the stacked matrix."))
        
        with self.voiceover(text=tr("""Primero pre-escalonamos la parte superior. <bookmark mark='a'/> Restamos la primera columna de la segunda <bookmark mark='b'/> y de la tercera, <bookmark mark='c'/> y después la segunda de la tercera.""",
                                    """First we reduce the upper part to pre-echelon form. <bookmark mark='a'/> We subtract the first column from the second <bookmark mark='b'/> and from the third, <bookmark mark='c'/> and then the second from the third.""")) as tracker:
            fr = paso_columnas(self, S0, f1, PASO_5A, "abc")
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los tres pivotes <bookmark mark='p'/> ya son unos, y no hay columnas nulas. Solo falta anular las componentes de su izquierda: <bookmark mark='d'/> restamos la segunda columna de la primera, <bookmark mark='e'/> y la tercera de la segunda.""",
                                    """The three pivots <bookmark mark='p'/> are already ones, and there are no zero columns. We only need to eliminate the components on their left: <bookmark mark='d'/> we subtract the second column from the first, <bookmark mark='e'/> and the third from the second.""")) as tracker:
            self.wait_until_bookmark("p")
            pv = [comp(S1, k, k) for k in range(3)]
            antes = destaca(self, pv, factor=1.4)
            self.wait(1.0)
            suelta(self, pv, antes)
            fr = paso_columnas(self, S1, f2, PASO_5B, "de")
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='i'/> es la identidad. <bookmark mark='j'/> Y la parte inferior es la inversa.""",
                                    """The upper part <bookmark mark='i'/> is the identity. <bookmark mark='j'/> And the lower part is the inverse.""")) as tracker:
            self.wait_until_bookmark("i")
            gi = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gi), FadeIn(rI), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeOut(gi), Create(marco(entradas_parte(S2, False), COLOR_MA, 0.1)), FadeIn(rA), run_time=0.7)
        self.wait(1.8)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1 = colorea(tx(T_AI, font_size=50), K_AI, 5), colorea(tx(T_RI, font_size=50), K_RI, 12)
        fs = flecha_sec(52)
        esquema([g0, fs, g1], 1.7, buff=0.35)
        p1 = rotulo(r"eliminación Gauss-Jordan de las columnas, hasta que $\Mat{R}$ es escalonada reducida",
                    r"Gauss-Jordan elimination on the columns, until $\Mat{R}$ is in reduced echelon form", 32).move_to([0, 0.35, 0])
        p2 = Tex(r"$\Mat{R}$", tr(" tiene alguna columna nula ", " has a zero column "), r"$\Rightarrow$", r" $\Mat{A}$",
                 tr(" es singular", " is singular"), tex_template=myTemplate, font_size=38).move_to([0, -0.9, 0])
        p2[3].set_color(COLOR_MA); p2[4].set_color(COLOR_NO)
        p3 = Tex(r"$\Mat{R}$", tr(" no tiene columnas nulas ", " has no zero columns "), r"$\Rightarrow$", r" $\Mat{R}=\Mat{I}$",
                 tr(r"\quad y\quad ", r"\quad and\quad "), r"$\TrC{\Mat{I}}$", r"$\,=\,$", r"$\InvMat{A}$",
                 tex_template=myTemplate, font_size=38).move_to([0, -2.2, 0])
        p3[5].set_color(COLOR_TAU); p3[7].set_color(COLOR_MA)
        
        with self.voiceover(text=tr("""Resumamos el método para calcular la inversa de una matriz cuadrada. <bookmark mark='a'/> Apilamos la matriz con la identidad del mismo orden. <bookmark mark='b'/> Después aplicamos la eliminación Gauss-Jordan a las columnas, hasta que la parte superior sea una matriz escalonada reducida.""",
                                    """Let us sum up the method for finding the inverse of a square matrix. <bookmark mark='a'/> We stack the matrix on top of the identity of the same order. <bookmark mark='b'/> Then we apply Gauss-Jordan elimination to the columns, until the upper part is in reduced echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(g1), FadeIn(p1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si la parte superior tiene alguna columna nula, <bookmark mark='n'/> la matriz es singular.""",
                                    """If the upper part has a zero column, <bookmark mark='n'/> the matrix is singular.""")) as tracker:
            self.play(FadeIn(VGroup(p2[0], p2[1])), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(p2[2], p2[3], p2[4])), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si no tiene columnas nulas, hay un pivote en cada fila, <bookmark mark='i'/> y la parte superior es la identidad. <bookmark mark='j'/> Entonces la parte inferior es la inversa.""",
                                    """If it has no zero columns, there is a pivot in every row, <bookmark mark='i'/> and the upper part is the identity. <bookmark mark='j'/> Then the lower part is the inverse.""")) as tracker:
            self.play(FadeIn(VGroup(p3[0], p3[1])), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(p3[2], p3[3])), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(VGroup(*p3[4:])), run_time=0.6)
            self.play(Create(marco(p3, buff=0.2)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo definiremos el rango de una matriz.""",
                                    """In the next video we will define the rank of a matrix.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L05_V07_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L05_V07_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        a1, i1, i2, a2 = letra_A(64), letra_I(64), letra_I(64), letra_inv(64)
        fa, fb = flecha_sec(60), flecha_sec(60)
        esquema([a1, fa, i1], 1.0, buff=0.45)
        esquema([i2, fb, a2], -0.9, buff=0.45)
        VGroup(i2, fb, a2).shift((fa.get_x() - fb.get_x())*RIGHT)
        i2.set_x(a1.get_x()); a2.set_x(i1.get_x() + 0.25)
        pregunta = rotulo("¿Y las dos a la vez?", "And both at once?", 42, COLOR_ESCALAR).move_to([0, -2.5, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos un método para calcular la inversa de una matriz con transformaciones elementales.""",
                                    """In this video we will see a method for finding the inverse of a matrix with elementary operations.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que, si una secuencia de transformaciones elementales <bookmark mark='f'/> convierte una matriz cuadrada <bookmark mark='a'/> en la identidad, <bookmark mark='i'/> la misma secuencia <bookmark mark='g'/> convierte la identidad <bookmark mark='j'/> en su inversa.""",
                                    """We already saw that, if a sequence of elementary operations <bookmark mark='f'/> turns a square matrix <bookmark mark='a'/> into the identity, <bookmark mark='i'/> the same sequence <bookmark mark='g'/> turns the identity <bookmark mark='j'/> into its inverse.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fa, shift=0.3*RIGHT), FadeIn(a1), run_time=0.6)
            self.wait_until_bookmark("a")
            antes = destaca(self, [a1])
            self.wait_until_bookmark("i")
            suelta(self, [a1], antes)
            self.play(FadeIn(i1), run_time=0.5)
            self.wait_until_bookmark("g")
            self.play(TransformFromCopy(fa, fb), FadeIn(i2), run_time=0.8)
            self.wait_until_bookmark("j")
            self.play(FadeIn(a2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así, para calcular la inversa habría que hacer dos veces el mismo trabajo: <bookmark mark='a'/> transformar la matriz, <bookmark mark='b'/> y después transformar la identidad.""",
                                    """So, to find the inverse we would have to do the same work twice: <bookmark mark='a'/> transform the matrix, <bookmark mark='b'/> and then transform the identity.""")) as tracker:
            m1, m2 = marco(VGroup(a1, fa, i1), GRAY_B, 0.25), marco(VGroup(i2, fb, a2), GRAY_B, 0.25)
            x0, x1 = min(m1.get_left()[0], m2.get_left()[0]), max(m1.get_right()[0], m2.get_right()[0])
            for m in (m1, m2):
                m.stretch_to_fit_width(x1 - x0).set_x((x0 + x1)/2)     # los dos recuadros, igual de anchos
            self.wait_until_bookmark("a")
            self.play(Create(m1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(Create(m2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veremos que las dos transformaciones <bookmark mark='p'/> se pueden hacer a la vez.""",
                                    """We will see that the two transformations <bookmark mark='p'/> can be done at once.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(pregunta, shift=0.2*UP), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L05_V07_E02_Apilar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices apiladas", "Stacked matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E2, H2, V2 = 0.7, 1.15, 0.8
        MA = matriz_t(A2_COLS, E2, H2, V2).move_to([-4.9, 1.75, 0])
        MB = matriz_t(B2_COLS, E2, H2, V2).move_to([-4.9, 0.1, 0])
        nA = colorea(tx(r"\Mat{A}=", font_size=46), {0: COLOR_MA}, 2).next_to(MA, LEFT, buff=0.2)
        nB = colorea(tx(r"\Mat{B}=", font_size=46), {0: COLOR_MB}, 2).next_to(MB, LEFT, buff=0.2)
        S0, S1 = apilada(A2_COLS, B2_COLS, E2, H2, V2), apilada(A2T_COLS, B2T_COLS, E2, H2, V2)
        f1 = flecha_su(-2, 1, 2, font_size=52, nl=2)
        esquema([S0, f1, S1], 1.0, x=1.0)
        eA = etiqueta(S1, colorea(tx(r"\TEC{\Mat{A}}", font_size=44), {0: COLOR_MA, 1: COLOR_TAU}, 2), True, RIGHT)
        eB = etiqueta(S1, colorea(tx(r"\TEC{\Mat{B}}", font_size=44), {0: COLOR_MB, 1: COLOR_TAU}, 2), False, RIGHT)
        r1 = colorea(tx(T_E1, font_size=44), K_E1, 14).move_to([-3.6, -2.2, 0])
        rk = colorea(tx(T_EK, font_size=44), K_EK, 32).move_to([2.6, -2.2, 0])
        
        with self.voiceover(text=tr("""Tomemos estas dos matrices, que tienen el mismo número de columnas.""",
                                    """Take these two matrices, which have the same number of columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(MA), FadeIn(nB), FadeIn(MB), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si colocamos la segunda <bookmark mark='s'/> debajo de la primera, obtenemos una matriz apilada. <bookmark mark='r'/> Una raya separa su parte superior de su parte inferior.""",
                                    """If we place the second one <bookmark mark='s'/> below the first, we get a stacked matrix. <bookmark mark='r'/> A line separates its upper part from its lower part.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(S0.get_brackets()), TransformFromCopy(MA.get_entries(), entradas_parte(S0, True)),
                      TransformFromCopy(MB.get_entries(), entradas_parte(S0, False)), run_time=1.2)
            self.wait_until_bookmark("r")
            self.play(Create(S0.raya), run_time=0.6)
            self.add(S0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Cada columna de la matriz apilada <bookmark mark='c'/> es una columna de la primera matriz, alargada con la columna correspondiente de la segunda.""",
                                    """Each column of the stacked matrix <bookmark mark='c'/> is a column of the first matrix, extended with the corresponding column of the second.""")) as tracker:
            self.wait_until_bookmark("c")
            for j in range(2):
                f = franja_columna(S0, j, GRAY_B)
                self.play(FadeIn(f), run_time=0.3)
                self.wait(0.8)
                self.play(FadeOut(f), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Apliquemos una transformación elemental a las columnas de la matriz apilada: <bookmark mark='t'/> restamos de la segunda columna dos veces la primera.""",
                                    """Let us apply an elementary operation to the columns of the stacked matrix: <bookmark mark='t'/> we subtract twice the first column from the second.""")) as tracker:
            self.wait_until_bookmark("t")
            fi, fj = franja_columna(S0, 0, COLOR_ESCALAR), franja_columna(S0, 1, COLOR_TAU)
            self.play(FadeIn(fi), FadeIn(fj), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S1.get_brackets()), FadeIn(S1.raya), TransformFromCopy(S0.get_columns()[0], S1.get_columns()[0]),
                      FadeIn(S1.get_columns()[1]), run_time=1.0)
            self.add(S1)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La transformación ha actuado a la vez en las dos partes. <bookmark mark='a'/> La parte superior es la primera matriz, transformada. <bookmark mark='b'/> Y la parte inferior es la segunda matriz, con esa misma transformación.""",
                                    """The operation has acted on both parts at once. <bookmark mark='a'/> The upper part is the first matrix, transformed. <bookmark mark='b'/> And the lower part is the second matrix, with that same operation.""")) as tracker:
            self.wait_until_bookmark("a")
            ga = franja_parte(S1, None, True, COLOR_MA)
            self.play(FadeIn(ga), FadeIn(eA), run_time=0.6)
            self.wait_until_bookmark("b")
            gb = franja_parte(S1, None, False, COLOR_MB)
            self.play(FadeOut(ga), FadeIn(gb), FadeIn(eB), run_time=0.6)
        self.play(FadeOut(gb), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así, transformar las columnas de una matriz apilada <bookmark mark='e'/> da lo mismo que transformar cada parte por separado <bookmark mark='f'/> y apilar los resultados.""",
                                    """So transforming the columns of a stacked matrix <bookmark mark='e'/> gives the same as transforming each part separately <bookmark mark='f'/> and stacking the results.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(VGroup(*r1[0][:6])), run_time=0.7)
            self.wait_until_bookmark("f")
            self.play(FadeIn(VGroup(*r1[0][6:])), run_time=0.7)
            entero(self, r1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con una secuencia de transformaciones elementales <bookmark mark='k'/> ocurre lo mismo, porque cada transformación actúa a la vez en las dos partes.""",
                                    """With a sequence of elementary operations <bookmark mark='k'/> the same happens, because each operation acts on both parts at once.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(FadeIn(rk), run_time=0.8)
            self.play(Create(marco(rk, buff=0.18)), run_time=0.6)
        self.wait(1.4)   # entre escenas

class L05_V07_E03_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La inversa, paso a paso", "The inverse, step by step"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E3, H3, V3 = 0.7, 1.15, 1.0
        AF = tx(q_tfrac(Fraction(1, 5))).height*E3     # la altura de una fracción: la misma raya en las tres matrices
        S0, S1, S2 = [apilada(a, b, E3, H3, V3, AF) for a, b in ((A3_COLS, identidad(2)), (A3T1, I3T1), (A3T2, I3T2))]
        f1 = flecha_su(1, 2, 1, font_size=52)
        f2 = flecha_apilada([det_pr(q_tex(a), i, nl=3 if a > 0 else 4) for a, i in PASO_3B], font_size=52)
        f2.bloques[0][2:5].set_color(COLOR_ESCALAR)     # la fracción son tres glifos
        f2.bloques[1][2:6].set_color(COLOR_ESCALAR)     # y con el signo, cuatro
        YF = 0.85
        esquema([S0, f1, S1, f2, S2], YF)
        for S in (S1, S2):
            for k in range(2):
                comp(S, k, k).set_color(COLOR_PIVOTE)
        M0 = matriz_t(A3_COLS, E3, H3, V3).move_to(S0)
        lA, lI = etiqueta(S0, letra_A(), True, LEFT), etiqueta(S0, letra_I(), False, LEFT)
        rI, rA = etiqueta(S2, letra_I(), True, RIGHT), etiqueta(S2, letra_inv(), False, RIGHT)
        # la fila de símbolos
        g0, g1, g2 = colorea(tx(T_AI, font_size=44), K_AI, 5), colorea(tx(T_AIK, font_size=44), K_AIK, 19), colorea(tx(T_IA, font_size=44), K_IA, 7)
        fs, ig = flecha_sec(48), tx("=", font_size=44)
        esquema([g0, fs, g1], -2.45)
        ig.next_to(g1, RIGHT, buff=0.25); g2.next_to(ig, RIGHT, buff=0.25)
        VGroup(g0, fs, g1, ig, g2).set_x(0)
        
        with self.voiceover(text=tr("""Vamos a usarlo para calcular la inversa de esta matriz de orden dos. <bookmark mark='a'/> La apilamos con la matriz identidad del mismo orden: <bookmark mark='b'/> la matriz en la parte superior <bookmark mark='c'/> y la identidad en la inferior.""",
                                    """Let us use this to find the inverse of this matrix of order two. <bookmark mark='a'/> We stack it on top of the identity matrix of the same order: <bookmark mark='b'/> the matrix in the upper part <bookmark mark='c'/> and the identity in the lower part.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(lA), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(lI), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora aplicamos la eliminación Gauss-Jordan a las columnas de la matriz apilada, <bookmark mark='g'/> fijándonos en la parte superior.""",
                                    """Now we apply Gauss-Jordan elimination to the columns of the stacked matrix, <bookmark mark='g'/> looking at the upper part.""")) as tracker:
            self.wait_until_bookmark("g")
            gs = franja_parte(S0, None, True, GRAY_B)
            self.play(FadeIn(gs), run_time=0.5)
        self.play(FadeOut(gs), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Los pivotes de la parte superior <bookmark mark='p'/> son el cinco y el menos dos. A la izquierda del menos dos <bookmark mark='q'/> hay un dos. Para anularlo, <bookmark mark='s'/> sumamos la segunda columna a la primera.""",
                                    """The pivots of the upper part <bookmark mark='p'/> are the five and the minus two. To the left of the minus two <bookmark mark='q'/> there is a two. To eliminate it, <bookmark mark='s'/> we add the second column to the first.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S0, 0, 0))
            nombra_pivote(self, comp(S0, 1, 1))
            self.wait_until_bookmark("q")
            fz = franja_izquierda(S0, 1, 1)
            self.play(FadeIn(fz), run_time=0.3)
            antes = destaca(self, [comp(S0, 1, 0)], factor=1.35)
            self.wait_until_bookmark("s")
            suelta(self, [comp(S0, 1, 0)], antes)
            fi, fj = franja_columna(S0, 1, COLOR_ESCALAR), franja_columna(S0, 0, COLOR_TAU)
            self.play(FadeOut(fz), FadeIn(fi), FadeIn(fj), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S1.get_brackets()), FadeIn(S1.raya), TransformFromCopy(S0.get_columns()[1], S1.get_columns()[1]),
                      FadeIn(S1.get_columns()[0]), run_time=1.0)
            self.add(S1)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Como las columnas son las de la matriz apilada, la suma <bookmark mark='d'/> también ha cambiado la parte inferior.""",
                                    """Since the columns are those of the stacked matrix, the sum <bookmark mark='d'/> has also changed the lower part.""")) as tracker:
            self.wait_until_bookmark("d")
            abajo = [*parte(S1, 0, False)]
            antes = senala(self, abajo)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, abajo, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Después dividimos cada columna por su pivote: <bookmark mark='m'/> multiplicamos la primera por un quinto <bookmark mark='n'/> y la segunda por menos un medio.""",
                                    """Next we divide each column by its pivot: <bookmark mark='m'/> we multiply the first by one fifth <bookmark mark='n'/> and the second by minus one half.""")) as tracker:
            fc = None
            for k, marca in enumerate("mn"):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(S1, k, COLOR_TAU)
                self.play(*([FadeOut(fc)] if fc is not None else [FadeIn(f2.asta), FadeIn(f2.tau)]), FadeIn(nueva),
                          FadeIn(f2.bloques[k]), run_time=0.5)
                fc = nueva
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.6))
            self.play(FadeOut(fc), FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la parte superior <bookmark mark='i'/> hemos llegado a la identidad. <bookmark mark='j'/> Así que la parte inferior es la inversa de la matriz.""",
                                    """In the upper part <bookmark mark='i'/> we have reached the identity. <bookmark mark='j'/> So the lower part is the inverse of the matrix.""")) as tracker:
            self.wait_until_bookmark("i")
            gi = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gi), FadeIn(rI), run_time=0.6)
            self.wait_until_bookmark("j")
            m_inv = marco(entradas_parte(S2, False), COLOR_MA, 0.1)
            self.play(FadeOut(gi), Create(m_inv), FadeIn(rA), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La razón es la del principio. La secuencia ha convertido la matriz en la identidad. <bookmark mark='t'/> Y como se ha aplicado también a la identidad de la parte inferior, <bookmark mark='u'/> la ha convertido en la inversa.""",
                                    """The reason is the one from the beginning. The sequence has turned the matrix into the identity. <bookmark mark='t'/> And since it has also been applied to the identity in the lower part, <bookmark mark='u'/> it has turned it into the inverse.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(g0), FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(g1), run_time=0.6)
            self.wait_until_bookmark("u")
            self.play(FadeIn(ig), FadeIn(g2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Puede comprobarlo multiplicando <bookmark mark='a'/> la matriz por su inversa: el producto es la identidad.""",
                                    """You can check it by multiplying <bookmark mark='a'/> the matrix by its inverse: the product is the identity.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(Create(marco(entradas_parte(S0, True), COLOR_MA, 0.1)), run_time=0.6)
            self.play(Indicate(m_inv, color=COLOR_MA, scale_factor=1.08), run_time=0.8)
        self.wait(1.5)   # entre escenas

class L05_V07_E04_Singular(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Si la matriz es singular", "When the matrix is singular"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E4, H4, V4 = 0.7, 1.15, 0.9
        S0, S1 = apilada(A4_COLS, identidad(2), E4, H4, V4), apilada(A4T, I4T, E4, H4, V4)
        f1 = flecha_su(-2, 1, 2, font_size=52, nl=2)
        YF = 0.9
        esquema([S0, f1, S1], YF, x=-3.1)
        M0 = matriz_t(A4_COLS, E4, H4, V4).move_to(S0)
        lA, lI = etiqueta(S0, letra_A(), True, LEFT), etiqueta(S0, letra_I(), False, LEFT)
        d_sing = rotulo("singular: no tiene inversa", "singular: it has no inverse", 34, COLOR_NO).next_to(S1, DOWN, buff=0.3)
        d_basta = rotulo("basta que aparezca una columna nula", "one zero column is enough", 30).next_to(d_sing, DOWN, buff=0.25)
        VGroup(d_sing, d_basta).set_x(min(S1.get_x(), -0.3 - max(d_sing.width, d_basta.width)/2))
        XD = 3.7
        regla = regla_general(46).move_to([XD, 2.2, 0])
        PA, vx, v0 = matriz(A4_COLS, escala=0.7), vector_col(X4, COLOR_X, 0.7), vector_col([0, 0], WHITE, 0.7)
        igp = tx("=", font_size=44)
        VGroup(PA, vx, igp, v0).arrange(RIGHT, buff=0.2).move_to([XD, 0.45, 0])
        d_si = rotulo("si la matriz tuviera inversa:", "if the matrix had an inverse:", 32).move_to([XD, -1.15, 0])
        vx2, v02, ig2 = vector_col(X4, COLOR_X, 0.7), vector_col([0, 0], WHITE, 0.7), tx("=", font_size=44)
        VGroup(vx2, ig2, v02).arrange(RIGHT, buff=0.25).move_to([XD, -2.3, 0])
        aspa = Cross(ig2, stroke_color=COLOR_NO, stroke_width=5, scale_factor=1.5)
        
        with self.voiceover(text=tr("""Veamos ahora esta otra matriz. <bookmark mark='a'/> La apilamos con la identidad, <bookmark mark='t'/> y restamos de la segunda columna dos veces la primera.""",
                                    """Now look at this other matrix. <bookmark mark='a'/> We stack it on top of the identity, <bookmark mark='t'/> and subtract twice the first column from the second.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
            self.wait_until_bookmark("t")
            fi, fj = franja_columna(S0, 0, COLOR_ESCALAR), franja_columna(S0, 1, COLOR_TAU)
            self.play(FadeIn(fi), FadeIn(fj), FadeIn(f1, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(S1.get_brackets()), FadeIn(S1.raya), TransformFromCopy(S0.get_columns()[0], S1.get_columns()[0]),
                      FadeIn(S1.get_columns()[1]), run_time=1.0)
            self.add(S1)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En la parte superior <bookmark mark='c'/> ha aparecido una columna nula. <bookmark mark='s'/> Ya vimos que, si una forma pre-escalonada de una matriz cuadrada tiene una columna nula, la matriz es singular: no tiene inversa.""",
                                    """In the upper part <bookmark mark='c'/> a zero column has appeared. <bookmark mark='s'/> We already saw that, if a pre-echelon form of a square matrix has a zero column, the matrix is singular: it has no inverse.""")) as tracker:
            self.wait_until_bookmark("c")
            fn = franja_parte(S1, 1, True, COLOR_NO)
            self.play(FadeIn(fn), run_time=0.5)
            self.wait_until_bookmark("s")
            self.wait(max(0.2, tracker.get_remaining_duration() - 2.6))
            self.play(FadeIn(d_sing), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que no hace falta seguir hasta la forma escalonada reducida: <bookmark mark='b'/> en cuanto aparece una columna nula, sabemos que no hay inversa.""",
                                    """So there is no need to go on to the reduced echelon form: <bookmark mark='b'/> as soon as a zero column appears, we know there is no inverse.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(d_basta), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La parte inferior, además, enseña la causa. Recuerde que transformar las columnas de una matriz <bookmark mark='g'/> es multiplicarla por la identidad transformada, <bookmark mark='r'/> que es justo la parte inferior.""",
                                    """The lower part also shows the cause. Recall that transforming the columns of a matrix <bookmark mark='g'/> is multiplying it by the transformed identity, <bookmark mark='r'/> which is exactly the lower part.""")) as tracker:
            self.wait_until_bookmark("g")
            self.play(FadeIn(regla), run_time=0.7)
            self.wait_until_bookmark("r")
            it = [VGroup(*regla[0][4:8])]
            antes = destaca(self, it, factor=1.25)
            gi = franja_parte(S1, None, False, COLOR_TAU)
            self.play(FadeIn(gi), run_time=0.4)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, it, antes)
        self.play(FadeOut(gi), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Por eso cada columna de la parte superior <bookmark mark='p'/> es el producto de la matriz inicial por la columna que tiene debajo.""",
                                    """That is why each column of the upper part <bookmark mark='p'/> is the product of the initial matrix by the column below it.""")) as tracker:
            self.wait_until_bookmark("p")
            for j in range(2):
                pa, pb = franja_parte(S1, j, True, GRAY_B), franja_parte(S1, j, False, COLOR_TAU)
                self.play(FadeIn(pa), FadeIn(pb), run_time=0.3)
                self.wait(0.9)
                self.play(FadeOut(pa), FadeOut(pb), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Debajo de la columna nula <bookmark mark='x'/> está este vector. <bookmark mark='m'/> Así que la matriz inicial por este vector da el vector nulo.""",
                                    """Below the zero column <bookmark mark='x'/> there is this vector. <bookmark mark='m'/> So the initial matrix times this vector gives the zero vector.""")) as tracker:
            self.wait_until_bookmark("x")
            fx = franja_parte(S1, 1, False, COLOR_X)
            self.play(FadeIn(fx), parte(S1, 1, False).animate.set_color(COLOR_X), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA), FadeIn(vx.get_brackets()), TransformFromCopy(parte(S1, 1, False), vx.get_entries()), run_time=0.9)
            self.add(vx)
            self.play(FadeIn(igp), FadeIn(v0), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si la matriz tuviera inversa, <bookmark mark='i'/> multiplicando los dos lados por ella obtendríamos que este vector es nulo. <bookmark mark='n'/> Y no lo es.""",
                                    """If the matrix had an inverse, <bookmark mark='i'/> multiplying both sides by it we would get that this vector is zero. <bookmark mark='n'/> And it is not.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(d_si), run_time=0.5)
            self.wait(max(0.2, tracker.get_remaining_duration() - 3.2))
            self.play(TransformFromCopy(vx, vx2), FadeIn(ig2), FadeIn(v02), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(Create(aspa), run_time=0.5)
        self.wait(1.5)   # entre escenas

class L05_V07_E05_OrdenTres(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un ejemplo de orden tres", "An example of order three"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E5, H5, V5 = 0.6, 1.0, 0.72
        S0, S1, S2 = apilada(A5_COLS, identidad(3), E5, H5, V5), apilada(A5T1, I5T1, E5, H5, V5), apilada(A5T2, I5T2, E5, H5, V5)
        f1 = flecha_apilada([det_su(*p, nl=2) for p in PASO_5A], font_size=44)
        f2 = flecha_apilada([det_su(*p, nl=2) for p in PASO_5B], font_size=44)
        for b in [*f1.bloques, *f2.bloques]:
            b[2:4].set_color(COLOR_ESCALAR)       # el número, -1, son dos glifos
        YF = 0.45
        esquema([S0, f1, S1, f2, S2], YF, buff=0.22)
        for S in (S1, S2):
            for k in range(3):
                comp(S, k, k).set_color(COLOR_PIVOTE)
        M0 = matriz_t(A5_COLS, E5, H5, V5).move_to(S0)
        lA, lI = etiqueta(S0, letra_A(40), True, LEFT, 0.15), etiqueta(S0, letra_I(40), False, LEFT, 0.15)
        rI, rA = etiqueta(S2, letra_I(40), True, RIGHT, 0.15), etiqueta(S2, letra_inv(40), False, RIGHT, 0.15)
        
        with self.voiceover(text=tr("""Calculemos ahora la inversa de esta matriz de orden tres. <bookmark mark='a'/> La apilamos con la identidad de orden tres.""",
                                    """Let us now find the inverse of this matrix of order three. <bookmark mark='a'/> We stack it on top of the identity of order three.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila(self, M0, S0)
            self.play(FadeIn(lA), FadeIn(lI), run_time=0.4)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Calcule la inversa de esta matriz.", "Find the inverse of this matrix."),
                               invitacion_voz=tr("Pause el vídeo e intente calcular la inversa, aplicando la eliminación Gauss-Jordan a las columnas de la matriz apilada.",
                                                 "Pause the video and try to find the inverse, by applying Gauss-Jordan elimination to the columns of the stacked matrix."))
        
        with self.voiceover(text=tr("""Primero pre-escalonamos la parte superior. <bookmark mark='a'/> Restamos la primera columna de la segunda <bookmark mark='b'/> y de la tercera, <bookmark mark='c'/> y después la segunda de la tercera.""",
                                    """First we reduce the upper part to pre-echelon form. <bookmark mark='a'/> We subtract the first column from the second <bookmark mark='b'/> and from the third, <bookmark mark='c'/> and then the second from the third.""")) as tracker:
            fr = paso_columnas(self, S0, f1, PASO_5A, "abc")
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los tres pivotes <bookmark mark='p'/> ya son unos, y no hay columnas nulas. Solo falta anular las componentes de su izquierda: <bookmark mark='d'/> restamos la segunda columna de la primera, <bookmark mark='e'/> y la tercera de la segunda.""",
                                    """The three pivots <bookmark mark='p'/> are already ones, and there are no zero columns. We only need to eliminate the components on their left: <bookmark mark='d'/> we subtract the second column from the first, <bookmark mark='e'/> and the third from the second.""")) as tracker:
            self.wait_until_bookmark("p")
            pv = [comp(S1, k, k) for k in range(3)]
            antes = destaca(self, pv, factor=1.4)
            self.wait(1.0)
            suelta(self, pv, antes)
            fr = paso_columnas(self, S1, f2, PASO_5B, "de")
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='i'/> es la identidad. <bookmark mark='j'/> Y la parte inferior es la inversa.""",
                                    """The upper part <bookmark mark='i'/> is the identity. <bookmark mark='j'/> And the lower part is the inverse.""")) as tracker:
            self.wait_until_bookmark("i")
            gi = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gi), FadeIn(rI), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeOut(gi), Create(marco(entradas_parte(S2, False), COLOR_MA, 0.1)), FadeIn(rA), run_time=0.7)
        self.wait(1.8)   # entre escenas

class L05_V07_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        g0, g1 = colorea(tx(T_AI, font_size=50), K_AI, 5), colorea(tx(T_RI, font_size=50), K_RI, 12)
        fs = flecha_sec(52)
        esquema([g0, fs, g1], 1.7, buff=0.35)
        p1 = rotulo(r"eliminación Gauss-Jordan de las columnas, hasta que $\Mat{R}$ es escalonada reducida",
                    r"Gauss-Jordan elimination on the columns, until $\Mat{R}$ is in reduced echelon form", 32).move_to([0, 0.35, 0])
        p2 = Tex(r"$\Mat{R}$", tr(" tiene alguna columna nula ", " has a zero column "), r"$\Rightarrow$", r" $\Mat{A}$",
                 tr(" es singular", " is singular"), tex_template=myTemplate, font_size=38).move_to([0, -0.9, 0])
        p2[3].set_color(COLOR_MA); p2[4].set_color(COLOR_NO)
        p3 = Tex(r"$\Mat{R}$", tr(" no tiene columnas nulas ", " has no zero columns "), r"$\Rightarrow$", r" $\Mat{R}=\Mat{I}$",
                 tr(r"\quad y\quad ", r"\quad and\quad "), r"$\TrC{\Mat{I}}$", r"$\,=\,$", r"$\InvMat{A}$",
                 tex_template=myTemplate, font_size=38).move_to([0, -2.2, 0])
        p3[5].set_color(COLOR_TAU); p3[7].set_color(COLOR_MA)
        
        with self.voiceover(text=tr("""Resumamos el método para calcular la inversa de una matriz cuadrada. <bookmark mark='a'/> Apilamos la matriz con la identidad del mismo orden. <bookmark mark='b'/> Después aplicamos la eliminación Gauss-Jordan a las columnas, hasta que la parte superior sea una matriz escalonada reducida.""",
                                    """Let us sum up the method for finding the inverse of a square matrix. <bookmark mark='a'/> We stack the matrix on top of the identity of the same order. <bookmark mark='b'/> Then we apply Gauss-Jordan elimination to the columns, until the upper part is in reduced echelon form.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(g0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.play(FadeIn(g1), FadeIn(p1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si la parte superior tiene alguna columna nula, <bookmark mark='n'/> la matriz es singular.""",
                                    """If the upper part has a zero column, <bookmark mark='n'/> the matrix is singular.""")) as tracker:
            self.play(FadeIn(VGroup(p2[0], p2[1])), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(p2[2], p2[3], p2[4])), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si no tiene columnas nulas, hay un pivote en cada fila, <bookmark mark='i'/> y la parte superior es la identidad. <bookmark mark='j'/> Entonces la parte inferior es la inversa.""",
                                    """If it has no zero columns, there is a pivot in every row, <bookmark mark='i'/> and the upper part is the identity. <bookmark mark='j'/> Then the lower part is the inverse.""")) as tracker:
            self.play(FadeIn(VGroup(p3[0], p3[1])), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(p3[2], p3[3])), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(VGroup(*p3[4:])), run_time=0.6)
            self.play(Create(marco(p3, buff=0.2)), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo definiremos el rango de una matriz.""",
                                    """In the next video we will define the rank of a matrix.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
