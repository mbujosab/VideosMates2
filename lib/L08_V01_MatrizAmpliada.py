from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Eliminación sobre la matriz ampliada", "Elimination on the augmented matrix")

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


def etiqueta_parte(m, mob, arriba=True, lado=LEFT, buff=0.25):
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

# --- Colores de la lección 7 (los del plan) ---
VERDE_VIVO = ManimColor("#57E05A")
COLOR_CONJ = ManimColor("#F48FB1")      # conjuntos: rosa claro (lección 6)
COLOR_MA   = COLOR_B                    # matriz de coeficientes: naranja
COLOR_X    = COLOR_A                    # incógnitas, vector de incógnitas y soluciones: azul
COLOR_LD   = VERDE_VIVO                 # vector del lado derecho: verde vivo

# --- El ejemplo: la matriz de coeficientes del libro (Sección 7.1) con otro lado derecho (decisión 3) ---
VARS    = ["x", "y", "z"]
A_FILAS = [[1, 1, -2], [1, -2, 1], [-2, 1, 1]]
B_LD    = [1, -2, 1]
A_COLS  = [list(c) for c in zip(*A_FILAS)]
SOL1, SOL2 = [1, 2, 1], [0, 1, 0]       # dos soluciones
ECS = [([(a, v) for a, v in zip(f, VARS)], b) for f, b in zip(A_FILAS, B_LD)]
REORDEN = [(1, [0, 2, 1]), (0, [1, 0, 2]), (2, [2, 1, 0])]     # (ecuación de origen, orden de sus sumandos)
ECS2 = [([ECS[i][0][j] for j in js], ECS[i][1]) for i, js in REORDEN]


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


assert por(A_COLS, SOL1) == B_LD and por(A_COLS, SOL2) == B_LD and A_COLS[1] == B_LD


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def vector_col(valores, color=WHITE, escala=0.8, v_buff=0.62):
    """Un vector numérico en columna, entre paréntesis (L02-V06)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def vector_inc(letras=VARS, escala=0.8, v_buff=0.62):
    """El vector de incógnitas, en columna y en azul."""
    v = Matrix([[x] for x in letras], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(COLOR_X)
    return v.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada).
    Una clave puede ser un índice o una pareja (desde, hasta) para varios glifos seguidos."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        if isinstance(k, tuple):
            m[0][k[0]:k[1]].set_color(c)
        else:
            m[0][k].set_color(c)
    return m


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def resalta(escena, mobs, factor=1.3, run_time=0.25):
    """La indicación habitual para lo que es blanco o gris: crece y se pone en amarillo. Se deshace con suelta."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.scale(factor).set_color(COLOR_ESCALAR) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    if mobs:
        escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def nombra(escena, pasos, factor=1.25):
    """Indicación sostenida de varias cosas dentro de una locución: pasos = [(marca, [objetos]), ...]. En cada marca
    crecen (con su color) los objetos de ese paso y vuelven a su tamaño los del anterior. Devuelve (objetos, copias)
    del último paso, para soltarlo al acabar la frase: suelta(escena, *ultimo)."""
    mobs, antes = [], []
    for marca, nuevos in pasos:
        escena.wait_until_bookmark(marca)
        vuelven = [Transform(x, a) for x, a in zip(mobs, antes)]
        mobs = list(nuevos); antes = [x.copy() for x in mobs]
        escena.play(*vuelven, *[x.animate.scale(factor) for x in mobs], run_time=0.25)
    return mobs, antes


def franja(mob, color=COLOR_ESCALAR, buff=0.12):
    """Franja translúcida sobre un objeto cualquiera (una ecuación, un vector, una columna de incógnitas)."""
    return Rectangle(width=mob.width + 2*buff, height=mob.height + 2*buff, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to(mob)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m (L02-V09)."""
    f = m.get_rows()[i]
    b = m.get_brackets()
    return Rectangle(width=b[1].get_x() - b[0].get_x(), height=f.height + 0.2, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), f.get_y(), 0])


# --- Sistemas de ecuaciones escritos a partir de sus coeficientes ---
def _termino(j, a):
    """El signo (u operador) y las cifras del término j, de coeficiente a."""
    assert a != 0
    signo = ("-" if a < 0 else "") if j == 0 else ("-" if a < 0 else "+")
    return signo, ("" if abs(a) == 1 else str(abs(a)))


def _lado(terminos):
    """Las celdas del lado izquierdo de una ecuación y, por término, (glifos del signo, glifos de las cifras)."""
    celdas, info = [], []
    for j, (a, v) in enumerate(terminos):
        s, d = _termino(j, a)
        celdas += [s + d + v] if j == 0 else [s, d + v]
        info.append((len(s), len(d)))
    return celdas, info


def _izq(m, g, k, info):
    """Reparte los glifos de un lado izquierdo, que empieza en el glifo k; devuelve el índice siguiente."""
    k0, sig, dig, var = k, [], [], []
    for s, d in info:
        sig.append(g[k:k+s]); k += s
        dig.append(g[k:k+d]); k += d
        var.append(g[k]); k += 1
    m.sig.append(sig); m.dig.append(dig); m.var.append(var); m.izq.append(g[k0:k])
    return k


def sistema(ecs, llave=True, vector=False, font_size=48):
    """Un sistema de ecuaciones (o una ecuación suelta, con llave=False) en una sola MathTex, con las incógnitas en
    columnas. ecs = [(términos, lado derecho), ...] y términos = [(coeficiente, variable), ...]. Con vector=True, el
    vector de los lados izquierdos igualado al vector de los lados derechos. Reparte los glifos en .llave, .sig,
    .dig, .var, .izq, .ig, .ld (y .par, los cuatro paréntesis, si vector)."""
    lados = [_lado(t) for t, _ in ecs]
    n, bs = len(ecs[0][0]), [str(b) for _, b in ecs]
    cols = "rc"*(n - 1) + "r"
    if vector:
        cuerpo = (r"\left(\begin{array}{" + cols + "}" + r"\\ ".join("&".join(c) for c, _ in lados)
                  + r"\end{array}\right)=\left(\begin{array}{r}" + r"\\ ".join(bs) + r"\end{array}\right)")
    else:
        filas = r"\\ ".join("&".join(c + ["=", b]) for (c, _), b in zip(lados, bs))
        cuerpo = (r"\left\{" if llave else "") + r"\begin{array}{" + cols + "cr}" + filas + r"\end{array}" + (r"\right." if llave else "")
    m = MathTex(r"{\arraycolsep=2pt " + cuerpo + "}", tex_template=myTemplate, font_size=font_size)
    g = m[0]
    contenido = sum(s + d + 1 for _, info in lados for s, d in info) + sum(len(b) for b in bs) + (1 if vector else len(ecs))
    resto = len(g) - contenido              # glifos de la llave o de los cuatro paréntesis
    m.coefs = [[a for a, _ in t] for t, _ in ecs]
    m.sig, m.dig, m.var, m.izq, m.ld = [], [], [], [], []
    if vector:
        d = resto // 4
        assert d >= 1 and resto == 4*d, (len(g), contenido)
        m.par, k = [g[0:d]], d
        for _, info in lados:
            k = _izq(m, g, k, info)
        m.par.append(g[k:k+d]); k += d
        m.ig = g[k]; k += 1
        m.par.append(g[k:k+d]); k += d
        for b in bs:
            m.ld.append(g[k:k+len(b)]); k += len(b)
        m.par.append(g[k:k+d]); k += d
    else:
        assert (resto >= 1) if llave else (resto == 0), (len(g), contenido)
        m.llave, m.ig, k = g[0:resto], [], resto
        for (_, info), b in zip(lados, bs):
            k = _izq(m, g, k, info)
            m.ig.append(g[k]); k += 1
            m.ld.append(g[k:k+len(b)]); k += len(b)
    assert k == len(g)
    for vs in m.var:
        for v in vs:
            v.set_color(COLOR_X)
    return m


def coef(S, i, j):
    """Los glifos del coeficiente del término j de la ecuación i: su signo menos, si lo tiene, y sus cifras
    (ninguno si el coeficiente es 1)."""
    return VGroup(*(S.sig[i][j] if S.coefs[i][j] < 0 else []), *S.dig[i][j])


def ecuacion(S, i):
    """Todos los glifos de la ecuación i de un sistema."""
    return VGroup(*S.izq[i], S.ig[i], *S.ld[i])


def variables(S):
    """Todas las incógnitas de un sistema, glifo a glifo."""
    return [v for vs in S.var for v in vs]


def sustituida(terminos, b, valores, font_size=44):
    """La igualdad numérica que queda al reemplazar cada variable por su valor (valores: diccionario; los valores,
    en azul): 1+2-2·1=1. Glifos en .sig, .dig, .pto, .val (por término), .ig y .ld."""
    tex, plan = "", []
    for j, (a, v) in enumerate(terminos):
        s, d = _termino(j, a)
        val = str(valores[v]); assert valores[v] >= 0
        tex += s + d + (r"\cdot " if d else "") + val
        plan.append((len(s), len(d), 1 if d else 0, len(val)))
    m = tx(tex + "=" + str(b), font_size=font_size)
    g, k = m[0], 0
    m.sig, m.dig, m.pto, m.val = [], [], [], []
    for s, d, p, w in plan:
        m.sig.append(g[k:k+s]); k += s
        m.dig.append(g[k:k+d]); k += d
        m.pto.append(g[k:k+p]); k += p
        m.val.append(g[k:k+w].set_color(COLOR_X)); k += w
    m.ig, m.ld = g[k], g[k+1:]
    assert len(m.ld) == len(str(b)), (tex, len(g))
    return m


def anims_sustitucion(S, i, L):
    """La igualdad L (de sustituida) nace de la ecuación i de S: signos, cifras, igual y lado derecho se copian, y
    cada variable se convierte en su valor."""
    an = []
    for j in range(len(L.val)):
        for o, d in ((S.sig[i][j], L.sig[j]), (S.dig[i][j], L.dig[j])):
            if len(d):
                an.append(TransformFromCopy(o, d))
        if len(L.pto[j]):
            an.append(FadeIn(L.pto[j]))
        an.append(TransformFromCopy(S.var[i][j], L.val[j]))
    return an + [TransformFromCopy(S.ig[i], L.ig), TransformFromCopy(S.ld[i], L.ld)]


def anims_reorden(S, S2, reorden):
    """El sistema S2 nace de S: reorden[i2] = (ecuación de S de la que sale la ecuación i2, orden de sus sumandos)."""
    an = [TransformFromCopy(S.llave, S2.llave)]
    for i2, (i, js) in enumerate(reorden):
        for j2, j in enumerate(js):
            an.append(TransformFromCopy(S.var[i][j], S2.var[i2][j2]))
            if len(S2.dig[i2][j2]):
                an.append(TransformFromCopy(S.dig[i][j], S2.dig[i2][j2]))
            if len(S2.sig[i2][j2]):   # un «+» que antes no se escribía, aparece
                an.append(TransformFromCopy(S.sig[i][j], S2.sig[i2][j2]) if len(S.sig[i][j]) else FadeIn(S2.sig[i2][j2]))
        an += [TransformFromCopy(S.ig[i], S2.ig[i2]), TransformFromCopy(S.ld[i], S2.ld[i2])]
    return an


def ec_matricial(centro, escala=0.8):
    """La igualdad del ejemplo con números: la matriz de coeficientes, el vector de incógnitas, el igual y el vector
    del lado derecho, en fila y centrados en `centro`."""
    MA, VX, IG, VB = matriz(A_COLS, escala=escala), vector_inc(escala=escala), tx("=", font_size=60*escala), vector_col(B_LD, escala=escala)
    fila([MA, VX, IG, VB], pegados=(0,)).move_to(centro)
    return MA, VX, IG, VB


def combinacion(y, escala=0.8):
    """La combinación lineal de las columnas de la matriz del ejemplo, cada una con su incógnita a la derecha,
    igualada al vector del lado derecho: (columnas, incógnitas, signos más, igual, vector)."""
    cols = [vector_col(c, escala=escala) for c in A_COLS]
    ks = [tx(v, COLOR_X) for v in VARS]
    mas, ig, vb = [tx("+"), tx("+")], tx("="), vector_col(B_LD, escala=escala)
    fila([cols[0], ks[0], mas[0], cols[1], ks[1], mas[1], cols[2], ks[2], ig, vb], pegados=(0, 3, 6)).move_to([0, y, 0])
    return cols, ks, mas, ig, vb


def etiqueta(letra, color, nombres, arriba=False, font_size=28):
    """La letra de una pieza y, en dos líneas, su nombre, con su color. Se coloca bajo la pieza (o sobre ella, y
    entonces la letra queda abajo, junto a la pieza). [0] es la letra y [1] el nombre."""
    l = tx(letra, color, 44)
    n = VGroup(*[Tex(t, font_size=font_size).set_color(color) for t in nombres]).arrange(DOWN, buff=0.08)
    g = VGroup(l, n)
    n.next_to(l, UP if arriba else DOWN, buff=0.14)
    return g


def sel_ab(font_size=72):
    """La ecuación matricial A x = b, con los colores de la lección: [0][0] A, [0][1] x, [0][2] =, [0][3] b."""
    return colorea(tx(r"\Mat{A}\Vect{x}=\Vect{b}", font_size=font_size), {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}, 4)


def comb_general(font_size=48):
    """A|1 x_1 + ... + A|n x_n = b (17 glifos: A | 1 x 1 + · · · + A | n x n = b)."""
    return colorea(tx(r"\VectC{A}{1}x_1+\cdots+\VectC{A}{n}x_n=\Vect{b}", font_size=font_size),
                   {0: COLOR_MA, (3, 5): COLOR_X, 10: COLOR_MA, (13, 15): COLOR_X, 16: COLOR_LD}, 17)


def rotulo_resolver(font_size=34):
    """«Resolver el sistema: encontrar el conjunto de todas sus soluciones», con «conjunto» en el color de los conjuntos."""
    r = Tex(tr(r"\textbf{Resolver} el sistema: encontrar el ", r"\textbf{Solving} the system: finding the "),
            tr("conjunto", "set"), tr(" de todas sus soluciones", " of all its solutions"), font_size=font_size)
    r[1].set_color(COLOR_CONJ)
    return r

# ---- propio de L08-V01 ----
# los dos ejemplos del libro (Sección 8.1): la misma matriz de coeficientes con dos lados derechos
INC = ["x_1", "x_2", "x_3"]                                # las incógnitas
A8_COLS = [[1, 2, 3, 4], [1, 2, 1, 1], [2, 4, 4, 5]]       # la matriz de coeficientes, por columnas
B8, C8 = [5, 10, 1, -1], [5, -1, 1, -1]                    # con b hay solución; con c, no
NB8, NC8 = [-x for x in B8], [-x for x in C8]
AMP_B, AMP_C = A8_COLS + [NB8], A8_COLS + [NC8]            # las dos matrices ampliadas
I4 = identidad(4)
PASO_A = [(-1, 1, 2), (-2, 1, 3), (5, 1, 4)]               # con el pivote de la primera columna
PASO_B = [(-1, 2, 3), (7, 2, 4)]                           # con el pivote de la segunda
assert all(i != 4 for _, i, _ in PASO_A + PASO_B)          # la última columna no se suma a ninguna otra
KB1, E1 = transforma(AMP_B, PASO_A), transforma(I4, PASO_A)
KB2, E2 = transforma(KB1, PASO_B), transforma(E1, PASO_B)
assert KB1 == [[1, 2, 3, 4], [0, 0, -2, -3], [0, 0, -2, -3], [0, 0, 14, 21]]
assert KB2 == [[1, 2, 3, 4], [0, 0, -2, -3], [0, 0, 0, 0], [0, 0, 0, 0]] and es_preescalonada(KB2) and pivotes(KB2) == [(0, 0), (2, 1)]
assert E2 == [[1, 0, 0, 0], [-1, 1, 0, 0], [-1, -1, 1, 0], [-2, 7, 0, 1]]             # la parte inferior del libro
assert producto(AMP_B, E1) == KB1 and producto(AMP_B, E2) == KB2
KC2 = transforma(transforma(AMP_C, PASO_A), PASO_B)        # las mismas transformaciones con el otro lado derecho
assert KC2 == [[1, 2, 3, 4], [0, 0, -2, -3], [0, 0, 0, 0], [0, 11, 0, 0]] and es_preescalonada(KC2)
assert pivotes(KC2) == [(0, 0), (2, 1), (1, 3)] and producto(AMP_C, E2) == KC2
SOL_P, SOL_H = E2[3][:3], E2[2][:3]                        # una solución de Ax = b y la solución especial de Ax = 0
SOL_1 = [a + b for a, b in zip(SOL_P, SOL_H)]              # la solución con p = 1
assert SOL_P == [-2, 7, 0] and SOL_H == [-1, -1, 1] and SOL_1 == [-3, 6, 1] and E2[3][3] == 1 and E2[2][3] == 0
assert por(A8_COLS, SOL_P) == B8 and por(A8_COLS, SOL_H) == [0, 0, 0, 0] and por(A8_COLS, SOL_1) == B8
ESC_AP = 0.68                                              # escala de las matrices apiladas en fila (escenas 4 y 7)
SUMA_P = ["-2-p", "7-p", "p", "1"]                         # (-2, 7, 0, 1) + p(-1, -1, 1, 0)

# las fórmulas del vídeo y sus colores (glifos contados con tmp/glifos_L08-V01/glifos.py)
T_XU = r"\begin{pmatrix}\Vect{x}\\\hline 1\end{pmatrix}"
T_AMPB = r"\big[\Mat{A}|\!-\!\Vect{b}\big]"                                                       # 6 glifos
T_SEL = r"\Mat{A}\Vect{x}=\Vect{b}"                                                               # 4
T_RESTA = r"\Mat{A}\Vect{x}-\Vect{b}=\Vect{0}"                                                    # 6
T_HOM = r"\left[\begin{array}{c|c}\Mat{A}&-\Vect{b}\end{array}\right]" + T_XU + r"=\Vect{0}"      # 13
T_SII = r"\Longleftrightarrow"                                                                    # 2
T_PERT = T_XU + r"\in\Nulls{" + T_AMPB + "}"                                                      # 15
T_APIL = r"\left[\begin{array}{c|c}\Mat{A}&-\Vect{b}\\\hline \Mat{I}&\\\hline &1\end{array}\right]"   # 14
T_ORDA, T_ORDB, T_BNE0 = r"\Mat{A}\in\R[m\times n]", r"\Vect{b}\in\R[m]", r"\Vect{b}\ne\Vect{0}"   # 6, 4, 4
K_SEL = {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}
K_RESTA = {0: COLOR_MA, 1: COLOR_X, 3: COLOR_LD}
K_HOM = {1: COLOR_MA, 3: COLOR_LD, 4: COLOR_LD, 7: COLOR_X, 9: COLOR_X}
K_AMPB = {1: COLOR_MA, 3: COLOR_LD, 4: COLOR_LD}
K_PERT = {1: COLOR_X, 3: COLOR_X, 6: COLOR_CONJ, 9: COLOR_MA, 11: COLOR_LD, 12: COLOR_LD}
K_APIL = {2: COLOR_MA, 4: COLOR_LD, 5: COLOR_LD}
K_ORDA, K_ORDB = {0: COLOR_MA, (2, 6): COLOR_CONJ}, {0: COLOR_LD, (2, 4): COLOR_CONJ}


def pon_barra(m):
    """Añade a la matriz numérica m la raya vertical que separa su última columna (atributo `barra`), como en la
    matriz ampliada del libro. Va a media distancia entre el borde derecho de la penúltima columna y el izquierdo
    de la última."""
    cols, (ci, cd) = m.get_columns(), m.get_brackets()
    x = (cols[-2].get_right()[0] + cols[-1].get_left()[0])/2
    m.barra = Line([x, ci.get_top()[1] - 0.04, 0], [x, ci.get_bottom()[1] + 0.04, 0], stroke_width=2.5, color=GRAY_B)
    m.add(m.barra)
    return m


def pon_raya(v, margen=0.0):
    """Añade al vector en columna v (o a una matriz) la raya horizontal que separa su última fila (atributo
    `raya_u`), a media altura entre las dos últimas filas."""
    filas, (ci, cd) = v.get_rows(), v.get_brackets()
    y = (filas[-2].get_bottom()[1] + filas[-1].get_top()[1])/2
    v.raya_u = Line([ci.get_x() + margen, y, 0], [cd.get_x() - margen, y, 0], stroke_width=2.5, color=GRAY_B)
    v.add(v.raya_u)
    return v


def apilada_amp(arriba, abajo, escala=ESC_AP, h_buff=1.0, v_buff=0.72):
    """La matriz ampliada `arriba` apilada sobre la identidad (o la identidad transformada) `abajo`, las dos dadas por
    sus columnas, con las rayas del libro: la de `apilada` entre las dos partes (`raya`), otra horizontal sobre la
    última fila (`raya2`) y la vertical ante la última columna (`barra`)."""
    m = apilada(arriba, abajo, escala, h_buff, v_buff)
    pon_barra(m)
    filas, (ci, cd) = m.get_rows(), m.get_brackets()
    y = (filas[-2].get_bottom()[1] + filas[-1].get_top()[1])/2
    m.raya2 = Line([ci.get_left()[0] + 0.04, y, 0], [cd.get_right()[0] - 0.04, y, 0], stroke_width=2.5, color=GRAY_B)
    m.add(m.raya2)
    return m


def se_apila_amp(escena, suelta_, m, run_time=1.1):
    """Como se_apila (L05-V07), para la matriz ampliada: la matriz suelta_ (matriz_t con pon_barra y las medidas de
    m) pasa a ser la parte superior de m, su raya vertical se alarga y aparecen las rayas horizontales y la parte
    inferior. Al acabar, m está en la escena como un solo objeto."""
    escena.play(ReplacementTransform(suelta_.get_entries(), entradas_parte(m, True)),
                ReplacementTransform(suelta_.get_brackets(), m.get_brackets()),
                ReplacementTransform(suelta_.barra, m.barra),
                FadeIn(m.raya), FadeIn(m.raya2), FadeIn(entradas_parte(m, False)), run_time=run_time)
    escena.remove(suelta_); escena.add(m)


def vector_u(valores, color=COLOR_X, escala=0.7, v_buff=0.62):
    """Un vector en columna con una raya sobre su última componente (el vector de incógnitas alargado con un 1, o un
    vector del espacio nulo de la matriz ampliada). Sus componentes son fórmulas."""
    v = Matrix([[str(x)] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject_config={"tex_template": myTemplate})
    v.get_entries().set_color(color)
    return pon_raya(v.scale(escala))


def nace_u(escena, origen, v, extra=(), run_time=0.9):
    """El vector v (de vector_u) aparece con sus componentes viajando desde las de `origen` (la parte inferior de una
    columna de la matriz apilada). Al acabar, v está en la escena como un solo objeto."""
    escena.play(*extra, FadeIn(v.get_brackets()), FadeIn(v.raya_u), TransformFromCopy(origen, v.get_entries()), run_time=run_time)
    escena.add(v)


def nace_vector(escena, origen, v, extra=(), run_time=0.9):
    """El vector v (de vector_col) aparece con sus componentes viajando desde las de `origen` (de L07-V04)."""
    escena.play(*extra, FadeIn(v.get_brackets()), TransformFromCopy(origen, v.get_entries()), run_time=run_time)
    escena.add(v)


def flecha_pasos(pasos, font_size=40):
    """La flecha que agrupa varias transformaciones de Tipo I (flecha_apilada), con el número de cada una en amarillo
    aunque sea negativo (dos glifos)."""
    f = flecha_apilada([det_su(l, i, j, nl=len(str(l))) for l, i, j in pasos], font_size=font_size)
    for b, (l, _, _) in zip(f.bloques, pasos):
        b[2:2 + len(str(l))].set_color(COLOR_ESCALAR)
    return f


def tres_ampliadas(amp_cols, y=0.3, escala=ESC_AP, h_buff=1.0, v_buff=0.72, buff=0.2):
    """Las tres matrices apiladas de la eliminación del ejemplo (la matriz ampliada amp_cols sobre la identidad) y sus
    dos flechas, colocadas en fila a la altura y: (S0, f1, S1, f2, S2)."""
    k1, e1 = transforma(amp_cols, PASO_A), transforma(I4, PASO_A)
    k2, e2 = transforma(k1, PASO_B), transforma(e1, PASO_B)
    S0, S1, S2 = [apilada_amp(k, e, escala, h_buff, v_buff) for k, e in ((amp_cols, I4), (k1, e1), (k2, e2))]
    f1, f2 = flecha_pasos(PASO_A), flecha_pasos(PASO_B)
    esquema([S0, f1, S1, f2, S2], y, buff=buff)
    return S0, f1, S1, f2, S2


def producto_a(v, u, y, x_izq, color_v=COLOR_X, color_u=COLOR_LD, escala=0.6):
    """La matriz de coeficientes del ejemplo por el vector v, igualada al vector u: (matriz, vector, igual,
    resultado), en fila, a la altura y y con el borde izquierdo en x_izq."""
    PA, vv, ig, uu = matriz(A8_COLS, escala=escala), vector_col(v, color_v, escala), tx("=", font_size=40), vector_col(u, color_u, escala)
    g = fila([PA, vv, ig, uu], pegados=(0,))
    g.move_to([0, y, 0]); g.shift((x_izq - g.get_left()[0])*RIGHT)
    return PA, vv, ig, uu

class L08_V01_MatrizAmpliada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        sel = colorea(tx(T_SEL, font_size=72), K_SEL, 4).move_to([0, 1.2, 0])
        r_nh = rotulo("sistema no homogéneo:", "non-homogeneous system:", 38)
        bne0 = colorea(tx(T_BNE0, font_size=44), {0: COLOR_LD}, 4)
        fila([r_nh, bne0], buff=0.3).move_to([0, -0.1, 0])
        amp = colorea(tx(T_AMPB, font_size=48), K_AMPB, 6)
        r_amp = rotulo("la matriz ampliada", "the augmented matrix", 38)
        fila([amp, r_amp], buff=0.4).move_to([0, -1.6, 0])
        r_el = rotulo("eliminación sobre la matriz ampliada: dos ejemplos", "elimination on the augmented matrix: two examples", 38).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Con este vídeo empieza la lección ocho. Veremos que el método de eliminación también sirve para resolver un sistema <bookmark mark='s'/> cuyo vector del lado derecho no es nulo.""",
                                    """This video opens lecture eight. We will see that the elimination method also solves a system <bookmark mark='s'/> whose right-hand side vector is not the zero vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sel), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un sistema así <bookmark mark='n'/> se llama no homogéneo.""",
                                    """Such a system <bookmark mark='n'/> is called non-homogeneous.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_nh), FadeIn(bne0), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo escribiremos como un sistema homogéneo, <bookmark mark='m'/> con una matriz nueva: la matriz ampliada. <bookmark mark='e'/> Y aplicaremos la eliminación a dos ejemplos.""",
                                    """We will write it as a homogeneous system, <bookmark mark='m'/> with a new matrix: the augmented matrix. <bookmark mark='e'/> And we will apply elimination to two examples.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(amp), FadeIn(r_amp), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(r_el), run_time=0.6)
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Como un sistema homogéneo", "As a homogeneous system"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES, YN, YC = 0.7, 1.3, -1.25
        # segundo estado (el más ancho): fija el sitio de la matriz y del vector de incógnitas
        MA, VX = matriz(A8_COLS, escala=ES), vector_inc(INC, escala=ES)
        MAS, VNB, UNO = tx("+", font_size=44), vector_col(NB8, COLOR_LD, ES), tx("1", COLOR_X, 44)
        IG2, V0 = tx("=", font_size=44), vector_col([0, 0, 0, 0], WHITE, ES)
        fila([MA, VX, MAS, VNB, UNO, IG2, V0], pegados=(0, 3)).move_to([0, YN, 0])
        # primer estado: el igual y el lado derecho, a continuación del vector de incógnitas
        IG = tx("=", font_size=44).next_to(VX, RIGHT, buff=0.22).set_y(MA.get_y())
        VB = vector_col(B8, COLOR_LD, ES).next_to(IG, RIGHT, buff=0.22).set_y(MA.get_y())
        # tercer estado: la matriz ampliada por el vector alargado
        MAb, VX1 = pon_barra(matriz(AMP_B, escala=ES)), vector_u(INC + ["1"], COLOR_X, ES)
        MAb.get_columns()[3].set_color(COLOR_LD)
        IG3, V03 = tx("=", font_size=44), vector_col([0, 0, 0, 0], WHITE, ES)
        fila([MAb, VX1, IG3, V03], pegados=(0,)).move_to([0, YN, 0])
        ent3 = VGroup(*[MAb.get_rows()[i][j] for i in range(4) for j in range(3)])     # las componentes que vienen de la matriz
        # la cadena con letras
        c1, c2, c3 = colorea(tx(T_SEL, font_size=40), K_SEL, 4), colorea(tx(T_RESTA, font_size=40), K_RESTA, 6), colorea(tx(T_HOM, font_size=40), K_HOM, 13)
        s1, s2 = tx(T_SII, font_size=40), tx(T_SII, font_size=40)
        fila([c1, s1, c2, s2, c3], buff=0.35).move_to([0, YC, 0])
        r_hom = rotulo("un sistema homogéneo...", "a homogeneous system...", 34).next_to(c3, DOWN, buff=0.3)
        r_cond = rotulo("...con una condición: la última componente del vector de incógnitas es un 1",
                        "...with one condition: the last component of the vector of unknowns is a 1", 34, COLOR_ESCALAR).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""Tomemos este sistema. <bookmark mark='a'/> Su matriz de coeficientes tiene cuatro filas y tres columnas, <bookmark mark='x'/> así que hay cuatro ecuaciones y tres incógnitas. <bookmark mark='b'/> Y el vector del lado derecho no es nulo.""",
                                    """Take this system. <bookmark mark='a'/> Its coefficient matrix has four rows and three columns, <bookmark mark='x'/> so there are four equations and three unknowns. <bookmark mark='b'/> And the right-hand side vector is not the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB), FadeIn(c1), run_time=1.0)
            self.wait_until_bookmark("a")
            fa = franja(MA, COLOR_MA)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("x")
            fx = franja(VX, COLOR_X)
            self.play(FadeOut(fa), FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("b")
            fb = franja(VB, COLOR_LD)
            self.play(FadeOut(fx), FadeIn(fb), run_time=0.3)
        self.play(FadeOut(fb), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Restemos el vector del lado derecho en los dos lados de la igualdad. <bookmark mark='m'/> A la izquierda sumamos su opuesto, <bookmark mark='o'/> y a la derecha queda el vector nulo. <bookmark mark='u'/> Al opuesto lo multiplicamos por el número uno, que no lo cambia.""",
                                    """Let us subtract the right-hand side vector from both sides of the equality. <bookmark mark='m'/> On the left we add its opposite, <bookmark mark='o'/> and on the right we are left with the zero vector. <bookmark mark='u'/> We multiply the opposite by the number one, which does not change it.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(ReplacementTransform(VB, VNB, path_arc=-PI/2), ReplacementTransform(IG, IG2, path_arc=-PI/2), FadeIn(MAS),
                      FadeIn(s1), FadeIn(VGroup(*c2[0][:4])), run_time=1.2)
            self.wait_until_bookmark("o")
            self.play(FadeIn(V0), FadeIn(VGroup(*c2[0][4:])), run_time=0.6)
            entero(self, c2)
            self.wait_until_bookmark("u")
            self.play(FadeIn(UNO), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ahora el lado izquierdo es una combinación lineal de cuatro vectores. Las tres columnas de la matriz <bookmark mark='c'/> están multiplicadas <bookmark mark='i'/> por las incógnitas, <bookmark mark='o'/> y el opuesto del lado derecho está multiplicado por uno. <bookmark mark='j'/> Por tanto, es el producto de una matriz de cuatro columnas por un vector de cuatro componentes.""",
                                    """Now the left-hand side is a linear combination of four vectors. The three columns of the matrix <bookmark mark='c'/> are multiplied <bookmark mark='i'/> by the unknowns, <bookmark mark='o'/> and the opposite of the right-hand side is multiplied by one. <bookmark mark='j'/> So it is the product of a matrix with four columns by a vector with four components.""")) as tracker:
            self.wait_until_bookmark("c")
            fcs = [franja_columna(MA, j, GRAY_B) for j in range(3)]
            self.play(*[FadeIn(f) for f in fcs], run_time=0.4)
            self.wait_until_bookmark("i")
            fx = franja(VX, COLOR_X)
            self.play(FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("o")
            fo, fu = franja(VNB, COLOR_LD), franja(UNO, COLOR_X, 0.08)
            self.play(*[FadeOut(f) for f in fcs], FadeOut(fx), FadeIn(fo), FadeIn(fu), run_time=0.4)
            self.wait_until_bookmark("j")
            self.play(FadeOut(fo), FadeOut(fu), run_time=0.3)
            self.play(ReplacementTransform(MA.get_entries(), ent3), ReplacementTransform(MA.get_brackets(), MAb.get_brackets()),
                      ReplacementTransform(VNB.get_entries(), MAb.get_columns()[3]), FadeOut(VNB.get_brackets()), FadeOut(MAS),
                      ReplacementTransform(VX.get_entries(), VGroup(*VX1.get_entries()[:3])), ReplacementTransform(UNO, VX1.get_entries()[3]),
                      ReplacementTransform(VX.get_brackets(), VX1.get_brackets()), ReplacementTransform(IG2, IG3), ReplacementTransform(V0, V03),
                      FadeIn(MAb.barra), FadeIn(VX1.raya_u), FadeIn(s2), FadeIn(c3), run_time=1.5)
            self.remove(MA, VX, VNB); self.add(MAb, VX1, IG3, V03)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cada paso se puede deshacer, <bookmark mark='e'/> así que las tres igualdades tienen las mismas soluciones.""",
                                    """Each step can be undone, <bookmark mark='e'/> so the three equalities have the same solutions.""")) as tracker:
            self.wait_until_bookmark("e")
            antes = resalta(self, [s1, s2])
        self.wait(0.4)
        suelta(self, [s1, s2], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El sistema ha quedado escrito <bookmark mark='h'/> como un sistema homogéneo, pero con una condición: <bookmark mark='c'/> la última componente del vector de incógnitas debe ser un uno.""",
                                    """The system is now written <bookmark mark='h'/> as a homogeneous system, but with one condition: <bookmark mark='c'/> the last component of the vector of unknowns must be a one.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(r_hom), run_time=0.5)
            self.wait_until_bookmark("c")
            unos = [VX1.get_entries()[3], c3[0][9]]
            antes = destaca(self, unos, factor=1.4)
            self.play(FadeIn(r_cond), run_time=0.6)
        self.wait(0.6)
        suelta(self, unos, antes)
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La matriz ampliada", "The augmented matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.7
        MAb, VX1 = pon_barra(matriz(AMP_B, escala=ES)), vector_u(INC + ["1"], COLOR_X, ES)
        MAb.get_columns()[3].set_color(COLOR_LD)
        IG3, V03 = tx("=", font_size=44), vector_col([0, 0, 0, 0], WHITE, ES)
        fila([MAb, VX1, IG3, V03], pegados=(0,)).move_to([-3.2, 1.45, 0])
        amp = colorea(tx(T_AMPB, font_size=60), K_AMPB, 6).move_to([3.7, 2.2, 0])
        nombre = rotulo("matriz ampliada", "augmented matrix", 38, WHITE).next_to(amp, DOWN, buff=0.25)
        oa, ob = colorea(tx(T_ORDA, font_size=42), K_ORDA, 6), colorea(tx(T_ORDB, font_size=42), K_ORDB, 4)
        fila([oa, ob], buff=0.6).move_to([3.7, 0.55, 0])
        orden = rotulo2(["la matriz ampliada", r"es de orden $m$ por $n+1$"], ["the augmented matrix", r"has order $m$ by $n+1$"], 32).move_to([3.7, -0.25, 0])
        r_sol = rotulo2(["las soluciones del sistema corresponden a los vectores del espacio nulo", "de la matriz ampliada que tienen un 1 como última componente"],
                        ["the solutions of the system correspond to the vectors of the null space", "of the augmented matrix whose last component is a 1"], 32).move_to([0, -1.25, 0])
        c1, sii, pert = colorea(tx(T_SEL, font_size=44), K_SEL, 4), tx(T_SII, font_size=44), colorea(tx(T_PERT, font_size=44), K_PERT, 15)
        fila([c1, sii, pert], buff=0.4).move_to([0, -2.75, 0])
        m_fin = marco(VGroup(c1, sii, pert), buff=0.18)
        
        with self.voiceover(text=tr("""Esta matriz <bookmark mark='m'/> se llama matriz de coeficientes ampliada, o simplemente matriz ampliada. La obtenemos al añadir <bookmark mark='a'/> a las columnas de la matriz de coeficientes <bookmark mark='o'/> el opuesto del vector del lado derecho.""",
                                    """This matrix <bookmark mark='m'/> is called the augmented coefficient matrix, or simply the augmented matrix. We get it by appending <bookmark mark='a'/> to the columns of the coefficient matrix <bookmark mark='o'/> the opposite of the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MAb), FadeIn(VX1), FadeIn(IG3), FadeIn(V03), run_time=1.0)
            self.wait_until_bookmark("m")
            fm = franja(MAb, GRAY_B, 0.0)
            self.play(FadeIn(fm), FadeIn(amp), FadeIn(nombre), run_time=0.6)
            self.wait_until_bookmark("a")
            fa = franja(VGroup(*MAb.get_columns()[:3]), COLOR_MA, 0.1)
            self.play(FadeOut(fm), FadeIn(fa), run_time=0.4)
            self.wait_until_bookmark("o")
            fo = franja_columna(MAb, 3, COLOR_LD)
            self.play(FadeOut(fa), FadeIn(fo), run_time=0.4)
        self.play(FadeOut(fo), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La línea vertical <bookmark mark='l'/> separa las dos partes. <bookmark mark='s'/> Y no hay que olvidar el cambio de signo.""",
                                    """The vertical line <bookmark mark='l'/> separates the two parts. <bookmark mark='s'/> And we must not forget the change of sign.""")) as tracker:
            self.wait_until_bookmark("l")
            barras = [MAb.barra, amp[0][2]]
            b_antes = [x.copy() for x in barras]
            self.play(*[x.animate.set_color(COLOR_ESCALAR) for x in barras], MAb.barra.animate.set_stroke(width=6), run_time=0.3)
            self.wait_until_bookmark("s")
            signos = [*MAb.get_columns()[3], amp[0][3]]
            self.play(*[Transform(x, a) for x, a in zip(barras, b_antes)], run_time=0.25)
            antes = destaca(self, signos, factor=1.3)
        self.wait(0.5)
        suelta(self, signos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si la matriz de coeficientes <bookmark mark='a'/> es de orden 'm' por 'n', <bookmark mark='b'/> la matriz ampliada tiene una columna más.""",
                                    """If the coefficient matrix <bookmark mark='a'/> is of order 'm' by 'n', <bookmark mark='b'/> the augmented matrix has one more column.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(oa), FadeIn(ob), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(orden), run_time=0.6)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Las soluciones del sistema <bookmark mark='s'/> corresponden a los vectores del espacio nulo de la matriz ampliada <bookmark mark='u'/> que tienen un uno como última componente.""",
                                    """The solutions of the system <bookmark mark='s'/> correspond to the vectors of the null space of the augmented matrix <bookmark mark='u'/> whose last component is a one.""")) as tracker:
            self.play(FadeIn(c1), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sol), FadeIn(sii), FadeIn(pert), run_time=0.7)
            self.wait_until_bookmark("u")
            unos = [pert[0][3], VX1.get_entries()[3]]
            antes = destaca(self, unos, factor=1.4)
            self.play(Create(m_fin), run_time=0.6)
        self.wait(0.5)
        suelta(self, unos, antes)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(TITULO, font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, f1, S1, f2, S2 = tres_ampliadas(AMP_B, 0.3)
        comp(S1, 0, 0).set_color(COLOR_PIVOTE)
        for i, j in pivotes(KB2):
            comp(S2, i, j).set_color(COLOR_PIVOTE)
        M0 = pon_barra(matriz_t(AMP_B, ESC_AP, 1.0, 0.72)).move_to(S0)
        cond = rotulo("la última columna no se suma a las demás ni cambia de sitio",
                      "the last column is not added to the others and does not change place", 34, COLOR_ESCALAR).move_to([0, -3.4, 0])
        
        with self.voiceover(text=tr("""Para resolver el sistema usamos el método de eliminación. Apilamos la matriz ampliada <bookmark mark='a'/> sobre la matriz identidad de orden cuatro, que tiene su mismo número de columnas.""",
                                    """To solve the system we use the elimination method. We stack the augmented matrix <bookmark mark='a'/> on top of the identity matrix of order four, which has the same number of columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila_amp(self, M0, S0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y pre-escalonamos la parte superior <bookmark mark='k'/> con transformaciones elementales de las columnas. Lo hacemos con una condición: <bookmark mark='c'/> la última columna no se suma a las demás ni cambia de sitio.""",
                                    """And we reduce the upper part <bookmark mark='k'/> to pre-echelon form with elementary operations on the columns. We do it with one condition: <bookmark mark='c'/> the last column is not added to the others and does not change place.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S0, None, True, GRAY_B)
            self.play(FadeIn(gk), run_time=0.4)
            self.wait_until_bookmark("c")
            fu = franja_columna(S0, 3, COLOR_ESCALAR)
            self.play(FadeOut(gk), FadeIn(fu), FadeIn(cond), run_time=0.5)
        self.play(FadeOut(fu), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El pivote de la primera columna <bookmark mark='p'/> es este uno. Para anular las componentes que tiene a su derecha, <bookmark mark='a'/> restamos de la segunda columna la primera, <bookmark mark='b'/> y restamos de la tercera dos veces la primera. <bookmark mark='c'/> A la última columna le sumamos cinco veces la primera.""",
                                    """The pivot of the first column <bookmark mark='p'/> is the number one at the top. To eliminate the components on its right, <bookmark mark='a'/> we subtract the first column from the second, <bookmark mark='b'/> and we subtract twice the first column from the third. <bookmark mark='c'/> To the last column we add five times the first.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S0, 0, 0))
            fd = franja_derecha(S0, 0, 0)
            self.play(FadeIn(fd), run_time=0.3)
            fr = paso_columnas(self, S0, f1, PASO_A, "abc", antes=[fd])
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda columna, el pivote <bookmark mark='p'/> es este menos dos. Para anular las componentes que tiene a su derecha, <bookmark mark='a'/> restamos de la tercera columna la segunda. <bookmark mark='b'/> Y a la última le sumamos siete veces la segunda.""",
                                    """In the second column, the pivot <bookmark mark='p'/> is this minus two. To eliminate the components on its right, <bookmark mark='a'/> we subtract the second column from the third. <bookmark mark='b'/> And to the last column we add seven times the second.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S1, 2, 1))
            fd = franja_derecha(S1, 2, 1)
            self.play(FadeIn(fd), run_time=0.3)
            fr = paso_columnas(self, S1, f2, PASO_B, "ab", antes=[fd])
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> ya es pre-escalonada, <bookmark mark='n'/> y sus dos últimas columnas son nulas.""",
                                    """The upper part <bookmark mark='k'/> is now in pre-echelon form, <bookmark mark='n'/> and its last two columns are zero columns.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), run_time=0.4)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(FadeOut(gk), *[FadeIn(f) for f in fns], run_time=0.4)
        self.wait(0.6)
        self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Fijémonos en la última fila. <bookmark mark='f'/> Como la última columna no se ha sumado a las demás, la fila conserva sus ceros, <bookmark mark='u'/> y el uno sigue en su sitio.""",
                                    """Let us look at the last row. <bookmark mark='f'/> Since the last column has not been added to the others, the row keeps its zeros, <bookmark mark='u'/> and the one stays in its place.""")) as tracker:
            self.wait_until_bookmark("f")
            ffs = [franja_fila(S, 7, GRAY_B) for S in (S0, S1, S2)]
            self.play(*[FadeIn(f) for f in ffs], run_time=0.4)
            self.wait_until_bookmark("u")
            unos = [comp(S, 7, 3) for S in (S0, S1, S2)]
            antes = resalta(self, unos, factor=1.4)
        self.wait(0.6)
        suelta(self, unos, antes)
        self.play(*[FadeOut(f) for f in ffs], run_time=0.3)
        self.wait(1.3)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una solución a la vista", "A solution in plain sight"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada_amp(KB2, E2, 0.7, 1.05, 0.8).move_to([-4.5, -0.45, 0])
        for i, j in pivotes(KB2):
            comp(S, i, j).set_color(COLOR_PIVOTE)
        r_esp = rotulo2(["soluciones especiales del sistema homogéneo", "de la matriz ampliada"],
                        ["special solutions of the homogeneous system", "of the augmented matrix"], 32).move_to([2.3, 2.35, 0])
        m1 = marco(comp(S, 7, 3), COLOR_ESCALAR, 0.08)
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=48), {0: COLOR_X}, 2), vector_col(SOL_P, COLOR_X, 0.7)
        fila([xeq, xs]).move_to([0.2, 0.7, 0])
        r_sol = rotulo("una solución del sistema", "a solution of the system", 32).next_to(xs, RIGHT, buff=0.45)
        PA, vv, ig, uu = producto_a(SOL_P, B8, -2.0, -1.1)
        
        with self.voiceover(text=tr("""Ya vimos que los vectores que quedan <bookmark mark='n'/> bajo las columnas nulas de la parte superior <bookmark mark='e'/> son las soluciones especiales del sistema homogéneo. <bookmark mark='t'/> Aquí hay dos, y son soluciones del sistema homogéneo de la matriz ampliada.""",
                                    """We already saw that the vectors left <bookmark mark='n'/> below the zero columns of the upper part <bookmark mark='e'/> are the special solutions of the homogeneous system. <bookmark mark='t'/> Here there are two, and they are solutions of the homogeneous system of the augmented matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.wait_until_bookmark("e")
            fxs = [franja_parte(S, j, False, COLOR_X) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fxs], *[parte(S, j, False).animate.set_color(COLOR_X) for j in (2, 3)], run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_esp), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La de la última columna <bookmark mark='u'/> acaba en uno. Así que cumple la condición, <bookmark mark='x'/> y sus tres primeras componentes forman una solución del sistema.""",
                                    """The one in the last column <bookmark mark='u'/> ends in one. So it satisfies the condition, <bookmark mark='x'/> and its first three components form a solution of the system.""")) as tracker:
            self.play(FadeOut(fns[0]), FadeOut(fxs[0]), run_time=0.3)
            self.wait_until_bookmark("u")
            self.play(Create(m1), run_time=0.5)
            self.wait_until_bookmark("x")
            nace_vector(self, VGroup(*parte(S, 3, False)[:3]), xs, extra=[FadeIn(xeq)])
            self.play(FadeIn(r_sol), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Comprobémoslo. <bookmark mark='m'/> La matriz de coeficientes por este vector <bookmark mark='r'/> da el vector del lado derecho.""",
                                    """Let us check it. <bookmark mark='m'/> The coefficient matrix times this vector <bookmark mark='r'/> gives the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA), TransformFromCopy(xs, vv), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig), FadeIn(uu), run_time=0.6)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Más soluciones", "More solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada_amp(KB2, E2, 0.7, 1.05, 0.8).move_to([-4.5, -0.45, 0])
        for i, j in pivotes(KB2):
            comp(S, i, j).set_color(COLOR_PIVOTE)
        for j in (2, 3):
            parte(S, j, False).set_color(COLOR_X)
        m1, m0 = marco(comp(S, 7, 3), COLOR_ESCALAR, 0.08), marco(comp(S, 7, 2), GRAY_B, 0.08)
        EV, XI = 0.62, -1.9
        u1, u2, u3 = vector_u(E2[3], COLOR_X, EV), vector_u(E2[2], COLOR_X, EV), vector_u(SUMA_P, COLOR_X, EV)
        mas, pp, ig = tx("+", font_size=40), tx("p", COLOR_ESCALAR, 44), tx("=", font_size=40)
        g1 = fila([u1, mas, pp, u2, ig, u3], pegados=(2,)).move_to([0, 1.7, 0])
        g1.shift((XI - g1.get_left()[0])*RIGHT)
        xeq, x1, x2 = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_col(SOL_P, COLOR_X, EV), vector_col(SOL_H, COLOR_X, EV)
        mas2, pp2 = tx("+", font_size=40), tx("p", COLOR_ESCALAR, 44)
        g2 = fila([xeq, x1, mas2, pp2, x2], pegados=(3,)).move_to([0, -0.35, 0])
        g2.shift((XI - g2.get_left()[0])*RIGHT)
        r_inf = rotulo("infinitas soluciones", "infinitely many solutions", 36, COLOR_ESCALAR).next_to(g2, RIGHT, buff=0.7)
        lab = colorea(tx("p=1", font_size=44), {0: COLOR_ESCALAR}, 3)
        PA, vv, ig3, uu = producto_a(SOL_1, B8, -2.45, XI + lab.width + 0.5, escala=0.55)
        lab.next_to(PA, LEFT, buff=0.5)
        
        with self.voiceover(text=tr("""La otra solución especial <bookmark mark='o'/> acaba en cero. Sumemos a la que acaba en uno <bookmark mark='a'/> un múltiplo cualquiera <bookmark mark='b'/> de la que acaba en cero. Como el espacio nulo es un subespacio, <bookmark mark='c'/> obtenemos otro vector del espacio nulo de la matriz ampliada, <bookmark mark='u'/> que también acaba en uno.""",
                                    """The other special solution <bookmark mark='o'/> ends in zero. Let us add to the one that ends in one <bookmark mark='a'/> any multiple <bookmark mark='b'/> of the one that ends in zero. Since the null space is a subspace, <bookmark mark='c'/> we get another vector of the null space of the augmented matrix, <bookmark mark='u'/> which also ends in one.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), FadeIn(m1), run_time=1.0)
            self.wait_until_bookmark("o")
            fo = franja_parte(S, 2, False, COLOR_X)
            self.play(FadeIn(fo), Create(m0), run_time=0.5)
            self.wait_until_bookmark("a")
            nace_u(self, parte(S, 3, False), u1, extra=[FadeOut(fo)])
            self.wait_until_bookmark("b")
            nace_u(self, parte(S, 2, False), u2, extra=[FadeIn(mas), FadeIn(pp)])
            self.wait_until_bookmark("c")
            self.play(FadeIn(ig), FadeIn(u3), run_time=0.7)
            self.wait_until_bookmark("u")
            unos = [u3.get_entries()[3]]
            antes = destaca(self, unos, factor=1.5)
        self.wait(0.5)
        suelta(self, unos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sus tres primeras componentes <bookmark mark='x'/> forman otra solución del sistema. <bookmark mark='p'/> El número p es un parámetro: con cada valor de p obtenemos una solución. <bookmark mark='i'/> Así que el sistema tiene infinitas soluciones.""",
                                    """Its first three components <bookmark mark='x'/> form another solution of the system. <bookmark mark='p'/> The number p is a parameter: each value of p gives a solution. <bookmark mark='i'/> So the system has infinitely many solutions.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(xeq), FadeIn(mas2), FadeIn(x1.get_brackets()), FadeIn(x2.get_brackets()),
                      TransformFromCopy(VGroup(*u1.get_entries()[:3]), x1.get_entries()), TransformFromCopy(pp, pp2),
                      TransformFromCopy(VGroup(*u2.get_entries()[:3]), x2.get_entries()), run_time=1.1)
            self.add(x1, x2)
            self.wait_until_bookmark("p")
            pes = [pp, pp2]
            antes = destaca(self, pes, factor=1.5)
            self.wait_until_bookmark("i")
            suelta(self, pes, antes)
            self.play(FadeIn(r_inf), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Elija un valor de $p$ y compruebe que obtiene una solución.", "Choose a value of $p$ and check that you get a solution."),
                               invitacion_voz=tr("Pause el vídeo, elija un valor del parámetro y compruebe que el vector obtenido es una solución del sistema.",
                                                 "Pause the video, choose a value of the parameter and check that the vector you get is a solution of the system."))
        
        with self.voiceover(text=tr("""Con p igual a uno, por ejemplo, <bookmark mark='v'/> obtenemos este vector. <bookmark mark='m'/> Y su producto por la matriz de coeficientes <bookmark mark='r'/> es de nuevo el vector del lado derecho.""",
                                    """With p equal to one, for example, <bookmark mark='v'/> we get this vector. <bookmark mark='m'/> And its product by the coefficient matrix <bookmark mark='r'/> is again the right-hand side vector.""")) as tracker:
            self.play(FadeIn(lab), run_time=0.5)
            self.wait_until_bookmark("v")
            self.play(FadeIn(vv), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig3), FadeIn(uu), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Más adelante demostraremos que no hay más soluciones que estas.""",
                                    """Later on we will prove that there are no other solutions.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un sistema sin solución", "A system with no solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, S2 = apilada_amp(AMP_C, I4), apilada_amp(KC2, E2)
        fs = flecha_sec(44)
        esquema([S0, fs, S2], 0.5, buff=0.25, x=-2.9)
        axc, vc = colorea(tx(r"\Mat{A}\Vect{x}=", font_size=44), {0: COLOR_MA, 1: COLOR_X}, 3), vector_col(C8, COLOR_LD, 0.6)
        fila([axc, vc]).move_to([4.4, 1.8, 0])
        pp, um = tx("p", COLOR_ESCALAR, 44), vector_u(E2[2], COLOR_X, 0.6)
        fila([pp, um], pegados=(0,)).move_to([3.4, -0.55, 0])
        r_cero = rotulo2(["todos acaban", "en 0"], ["they all end", "in 0"], 32).next_to(um, RIGHT, buff=0.4)
        r_ning = rotulo("ningún vector del espacio nulo de la matriz ampliada acaba en 1",
                        "no vector of the null space of the augmented matrix ends in 1", 32).move_to([0, -2.45, 0])
        r_no = rotulo("El sistema no tiene solución", "The system has no solution", 40, COLOR_NO).move_to([0, -3.25, 0])
        m_no = marco(r_no, COLOR_NO, 0.15)
        cero = comp(S2, 7, 2)
        m0 = marco(cero, COLOR_NO, 0.08)
        
        with self.voiceover(text=tr("""Cambiemos ahora el vector del lado derecho. <bookmark mark='c'/> En la matriz ampliada solo cambia la última columna.""",
                                    """Let us now change the right-hand side vector. <bookmark mark='c'/> In the augmented matrix only the last column changes.""")) as tracker:
            self.play(Write(cabecera), FadeIn(axc), FadeIn(vc), FadeIn(S0), run_time=1.0)
            self.wait_until_bookmark("c")
            fc = franja_parte(S0, 3, True, COLOR_LD)
            self.play(FadeIn(fc), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las mismas transformaciones <bookmark mark='t'/> dan esta matriz apilada. <bookmark mark='n'/> Ahora la última columna de la parte superior no es nula: <bookmark mark='p'/> su pivote es este once. Y no podemos anularlo, <bookmark mark='z'/> porque en su fila las demás columnas tienen ceros.""",
                                    """The same operations <bookmark mark='t'/> give this stacked matrix. <bookmark mark='n'/> Now the last column of the upper part is not a zero column: <bookmark mark='p'/> its pivot is this eleven. And we cannot eliminate it, <bookmark mark='z'/> because in its row the other columns have zeros.""")) as tracker:
            self.play(FadeOut(fc), FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(S2), run_time=0.7)
            self.wait_until_bookmark("n")
            fn = franja_parte(S2, 3, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S2, 1, 3))
            self.wait_until_bookmark("z")
            fz = franja_izquierda(S2, 1, 3, GRAY_B)
            self.play(FadeOut(fn), FadeIn(fz), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior es pre-escalonada, <bookmark mark='n'/> y solo tiene una columna nula. <bookmark mark='e'/> Así que hay una sola solución especial, <bookmark mark='z'/> y acaba en cero.""",
                                    """The upper part is in pre-echelon form, <bookmark mark='n'/> and it has only one zero column. <bookmark mark='e'/> So there is a single special solution, <bookmark mark='z'/> and it ends in zero.""")) as tracker:
            self.play(FadeOut(fz), comp(S2, 0, 0).animate.set_color(COLOR_PIVOTE), comp(S2, 2, 1).animate.set_color(COLOR_PIVOTE), run_time=0.4)
            self.wait_until_bookmark("n")
            fn = franja_parte(S2, 2, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("e")
            fx = franja_parte(S2, 2, False, COLOR_X)
            self.play(FadeIn(fx), VGroup(*parte(S2, 2, False)[:3]).animate.set_color(COLOR_X), run_time=0.4)
            self.wait_until_bookmark("z")
            self.play(cero.animate.set_color(COLOR_NO), Create(m0), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que todos los vectores del espacio nulo son combinaciones lineales de las soluciones especiales. <bookmark mark='m'/> Aquí son los múltiplos de este vector, <bookmark mark='c'/> y todos acaban en cero. <bookmark mark='n'/> Ninguno acaba en uno, <bookmark mark='s'/> así que el sistema no tiene solución.""",
                                    """We already saw that all the vectors of the null space are linear combinations of the special solutions. <bookmark mark='m'/> Here they are the multiples of this vector, <bookmark mark='c'/> and they all end in zero. <bookmark mark='n'/> None of them ends in one, <bookmark mark='s'/> so the system has no solution.""")) as tracker:
            self.wait_until_bookmark("m")
            um.get_entries()[3].set_color(COLOR_NO)
            nace_u(self, parte(S2, 2, False), um, extra=[FadeIn(pp), FadeOut(fn), FadeOut(fx)])
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_cero), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_ning), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_no), Create(m_no), run_time=0.7)
        self.wait(1.5)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        c1, sii, c3 = colorea(tx(T_SEL, font_size=44), K_SEL, 4), tx(T_SII, font_size=44), colorea(tx(T_HOM, font_size=44), K_HOM, 13)
        fila([c1, sii, c3], buff=0.4).move_to([0, 2.05, 0])
        ap, fs = colorea(tx(T_APIL, font_size=44), K_APIL, 14), flecha_sec(48)
        p1 = rotulo2(["se pre-escalona la parte superior", "sin sumar la última columna a las demás"],
                     ["the upper part is reduced to pre-echelon form", "without adding the last column to the others"], 32)
        esquema([ap, fs], 0.0, buff=0.3)
        p1.next_to(fs, RIGHT, buff=0.4).set_y(0.0)
        VGroup(ap, fs, p1).set_x(0)
        r1 = rotulo("primer ejemplo: la última columna se anula; debajo queda una solución",
                    "first example: the last column becomes zero; a solution is left below it", 32).move_to([0, -1.9, 0])
        r2 = rotulo("segundo ejemplo: no se puede anular; el sistema no tiene solución",
                    "second example: it cannot be made zero; the system has no solution", 32).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Resumamos. Las soluciones de un sistema <bookmark mark='s'/> corresponden a los vectores del espacio nulo de su matriz ampliada <bookmark mark='u'/> que tienen un uno como última componente.""",
                                    """Let us sum up. The solutions of a system <bookmark mark='s'/> correspond to the vectors of the null space of its augmented matrix <bookmark mark='u'/> whose last component is a one.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("s")
            self.play(FadeIn(c1), run_time=0.5)
            self.play(FadeIn(sii), FadeIn(c3), run_time=0.7)
            self.wait_until_bookmark("u")
            unos = [c3[0][9]]
            antes = destaca(self, unos, factor=1.5)
        self.wait(0.4)
        suelta(self, unos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para buscarlos, <bookmark mark='a'/> apilamos la matriz ampliada sobre la identidad, <bookmark mark='e'/> y pre-escalonamos la parte superior sin sumar la última columna a las demás.""",
                                    """To look for them, <bookmark mark='a'/> we stack the augmented matrix on top of the identity, <bookmark mark='e'/> and we reduce the upper part to pre-echelon form without adding the last column to the others.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ap), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(fs, shift=0.3*RIGHT), FadeIn(p1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el primer ejemplo, <bookmark mark='p'/> la última columna de la parte superior se ha anulado, y debajo ha quedado una solución. <bookmark mark='q'/> En el segundo no se ha podido anular, y el sistema no tiene solución.""",
                                    """In the first example, <bookmark mark='p'/> the last column of the upper part has become a zero column, and a solution has been left below it. <bookmark mark='q'/> In the second it could not be made zero, and the system has no solution.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(r2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo demostraremos que esto ocurre con cualquier sistema, y describiremos el conjunto de todas sus soluciones.""",
                                    """In the next video we will prove that this happens with every system, and we will describe the set of all its solutions.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L08_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L08_V01_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        sel = colorea(tx(T_SEL, font_size=72), K_SEL, 4).move_to([0, 1.2, 0])
        r_nh = rotulo("sistema no homogéneo:", "non-homogeneous system:", 38)
        bne0 = colorea(tx(T_BNE0, font_size=44), {0: COLOR_LD}, 4)
        fila([r_nh, bne0], buff=0.3).move_to([0, -0.1, 0])
        amp = colorea(tx(T_AMPB, font_size=48), K_AMPB, 6)
        r_amp = rotulo("la matriz ampliada", "the augmented matrix", 38)
        fila([amp, r_amp], buff=0.4).move_to([0, -1.6, 0])
        r_el = rotulo("eliminación sobre la matriz ampliada: dos ejemplos", "elimination on the augmented matrix: two examples", 38).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Con este vídeo empieza la lección ocho. Veremos que el método de eliminación también sirve para resolver un sistema <bookmark mark='s'/> cuyo vector del lado derecho no es nulo.""",
                                    """This video opens lecture eight. We will see that the elimination method also solves a system <bookmark mark='s'/> whose right-hand side vector is not the zero vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("s")
            self.play(FadeIn(sel), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un sistema así <bookmark mark='n'/> se llama no homogéneo.""",
                                    """Such a system <bookmark mark='n'/> is called non-homogeneous.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_nh), FadeIn(bne0), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo escribiremos como un sistema homogéneo, <bookmark mark='m'/> con una matriz nueva: la matriz ampliada. <bookmark mark='e'/> Y aplicaremos la eliminación a dos ejemplos.""",
                                    """We will write it as a homogeneous system, <bookmark mark='m'/> with a new matrix: the augmented matrix. <bookmark mark='e'/> And we will apply elimination to two examples.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(amp), FadeIn(r_amp), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(r_el), run_time=0.6)
        self.wait(1.3)   # entre escenas

class L08_V01_E02_ComoHomogeneo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Como un sistema homogéneo", "As a homogeneous system"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES, YN, YC = 0.7, 1.3, -1.25
        # segundo estado (el más ancho): fija el sitio de la matriz y del vector de incógnitas
        MA, VX = matriz(A8_COLS, escala=ES), vector_inc(INC, escala=ES)
        MAS, VNB, UNO = tx("+", font_size=44), vector_col(NB8, COLOR_LD, ES), tx("1", COLOR_X, 44)
        IG2, V0 = tx("=", font_size=44), vector_col([0, 0, 0, 0], WHITE, ES)
        fila([MA, VX, MAS, VNB, UNO, IG2, V0], pegados=(0, 3)).move_to([0, YN, 0])
        # primer estado: el igual y el lado derecho, a continuación del vector de incógnitas
        IG = tx("=", font_size=44).next_to(VX, RIGHT, buff=0.22).set_y(MA.get_y())
        VB = vector_col(B8, COLOR_LD, ES).next_to(IG, RIGHT, buff=0.22).set_y(MA.get_y())
        # tercer estado: la matriz ampliada por el vector alargado
        MAb, VX1 = pon_barra(matriz(AMP_B, escala=ES)), vector_u(INC + ["1"], COLOR_X, ES)
        MAb.get_columns()[3].set_color(COLOR_LD)
        IG3, V03 = tx("=", font_size=44), vector_col([0, 0, 0, 0], WHITE, ES)
        fila([MAb, VX1, IG3, V03], pegados=(0,)).move_to([0, YN, 0])
        ent3 = VGroup(*[MAb.get_rows()[i][j] for i in range(4) for j in range(3)])     # las componentes que vienen de la matriz
        # la cadena con letras
        c1, c2, c3 = colorea(tx(T_SEL, font_size=40), K_SEL, 4), colorea(tx(T_RESTA, font_size=40), K_RESTA, 6), colorea(tx(T_HOM, font_size=40), K_HOM, 13)
        s1, s2 = tx(T_SII, font_size=40), tx(T_SII, font_size=40)
        fila([c1, s1, c2, s2, c3], buff=0.35).move_to([0, YC, 0])
        r_hom = rotulo("un sistema homogéneo...", "a homogeneous system...", 34).next_to(c3, DOWN, buff=0.3)
        r_cond = rotulo("...con una condición: la última componente del vector de incógnitas es un 1",
                        "...with one condition: the last component of the vector of unknowns is a 1", 34, COLOR_ESCALAR).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""Tomemos este sistema. <bookmark mark='a'/> Su matriz de coeficientes tiene cuatro filas y tres columnas, <bookmark mark='x'/> así que hay cuatro ecuaciones y tres incógnitas. <bookmark mark='b'/> Y el vector del lado derecho no es nulo.""",
                                    """Take this system. <bookmark mark='a'/> Its coefficient matrix has four rows and three columns, <bookmark mark='x'/> so there are four equations and three unknowns. <bookmark mark='b'/> And the right-hand side vector is not the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(VX), FadeIn(IG), FadeIn(VB), FadeIn(c1), run_time=1.0)
            self.wait_until_bookmark("a")
            fa = franja(MA, COLOR_MA)
            self.play(FadeIn(fa), run_time=0.3)
            self.wait_until_bookmark("x")
            fx = franja(VX, COLOR_X)
            self.play(FadeOut(fa), FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("b")
            fb = franja(VB, COLOR_LD)
            self.play(FadeOut(fx), FadeIn(fb), run_time=0.3)
        self.play(FadeOut(fb), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Restemos el vector del lado derecho en los dos lados de la igualdad. <bookmark mark='m'/> A la izquierda sumamos su opuesto, <bookmark mark='o'/> y a la derecha queda el vector nulo. <bookmark mark='u'/> Al opuesto lo multiplicamos por el número uno, que no lo cambia.""",
                                    """Let us subtract the right-hand side vector from both sides of the equality. <bookmark mark='m'/> On the left we add its opposite, <bookmark mark='o'/> and on the right we are left with the zero vector. <bookmark mark='u'/> We multiply the opposite by the number one, which does not change it.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(ReplacementTransform(VB, VNB, path_arc=-PI/2), ReplacementTransform(IG, IG2, path_arc=-PI/2), FadeIn(MAS),
                      FadeIn(s1), FadeIn(VGroup(*c2[0][:4])), run_time=1.2)
            self.wait_until_bookmark("o")
            self.play(FadeIn(V0), FadeIn(VGroup(*c2[0][4:])), run_time=0.6)
            entero(self, c2)
            self.wait_until_bookmark("u")
            self.play(FadeIn(UNO), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ahora el lado izquierdo es una combinación lineal de cuatro vectores. Las tres columnas de la matriz <bookmark mark='c'/> están multiplicadas <bookmark mark='i'/> por las incógnitas, <bookmark mark='o'/> y el opuesto del lado derecho está multiplicado por uno. <bookmark mark='j'/> Por tanto, es el producto de una matriz de cuatro columnas por un vector de cuatro componentes.""",
                                    """Now the left-hand side is a linear combination of four vectors. The three columns of the matrix <bookmark mark='c'/> are multiplied <bookmark mark='i'/> by the unknowns, <bookmark mark='o'/> and the opposite of the right-hand side is multiplied by one. <bookmark mark='j'/> So it is the product of a matrix with four columns by a vector with four components.""")) as tracker:
            self.wait_until_bookmark("c")
            fcs = [franja_columna(MA, j, GRAY_B) for j in range(3)]
            self.play(*[FadeIn(f) for f in fcs], run_time=0.4)
            self.wait_until_bookmark("i")
            fx = franja(VX, COLOR_X)
            self.play(FadeIn(fx), run_time=0.3)
            self.wait_until_bookmark("o")
            fo, fu = franja(VNB, COLOR_LD), franja(UNO, COLOR_X, 0.08)
            self.play(*[FadeOut(f) for f in fcs], FadeOut(fx), FadeIn(fo), FadeIn(fu), run_time=0.4)
            self.wait_until_bookmark("j")
            self.play(FadeOut(fo), FadeOut(fu), run_time=0.3)
            self.play(ReplacementTransform(MA.get_entries(), ent3), ReplacementTransform(MA.get_brackets(), MAb.get_brackets()),
                      ReplacementTransform(VNB.get_entries(), MAb.get_columns()[3]), FadeOut(VNB.get_brackets()), FadeOut(MAS),
                      ReplacementTransform(VX.get_entries(), VGroup(*VX1.get_entries()[:3])), ReplacementTransform(UNO, VX1.get_entries()[3]),
                      ReplacementTransform(VX.get_brackets(), VX1.get_brackets()), ReplacementTransform(IG2, IG3), ReplacementTransform(V0, V03),
                      FadeIn(MAb.barra), FadeIn(VX1.raya_u), FadeIn(s2), FadeIn(c3), run_time=1.5)
            self.remove(MA, VX, VNB); self.add(MAb, VX1, IG3, V03)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Cada paso se puede deshacer, <bookmark mark='e'/> así que las tres igualdades tienen las mismas soluciones.""",
                                    """Each step can be undone, <bookmark mark='e'/> so the three equalities have the same solutions.""")) as tracker:
            self.wait_until_bookmark("e")
            antes = resalta(self, [s1, s2])
        self.wait(0.4)
        suelta(self, [s1, s2], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El sistema ha quedado escrito <bookmark mark='h'/> como un sistema homogéneo, pero con una condición: <bookmark mark='c'/> la última componente del vector de incógnitas debe ser un uno.""",
                                    """The system is now written <bookmark mark='h'/> as a homogeneous system, but with one condition: <bookmark mark='c'/> the last component of the vector of unknowns must be a one.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(FadeIn(r_hom), run_time=0.5)
            self.wait_until_bookmark("c")
            unos = [VX1.get_entries()[3], c3[0][9]]
            antes = destaca(self, unos, factor=1.4)
            self.play(FadeIn(r_cond), run_time=0.6)
        self.wait(0.6)
        suelta(self, unos, antes)
        self.wait(1.3)   # entre escenas

class L08_V01_E03_MatrizAmpliada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La matriz ampliada", "The augmented matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.7
        MAb, VX1 = pon_barra(matriz(AMP_B, escala=ES)), vector_u(INC + ["1"], COLOR_X, ES)
        MAb.get_columns()[3].set_color(COLOR_LD)
        IG3, V03 = tx("=", font_size=44), vector_col([0, 0, 0, 0], WHITE, ES)
        fila([MAb, VX1, IG3, V03], pegados=(0,)).move_to([-3.2, 1.45, 0])
        amp = colorea(tx(T_AMPB, font_size=60), K_AMPB, 6).move_to([3.7, 2.2, 0])
        nombre = rotulo("matriz ampliada", "augmented matrix", 38, WHITE).next_to(amp, DOWN, buff=0.25)
        oa, ob = colorea(tx(T_ORDA, font_size=42), K_ORDA, 6), colorea(tx(T_ORDB, font_size=42), K_ORDB, 4)
        fila([oa, ob], buff=0.6).move_to([3.7, 0.55, 0])
        orden = rotulo2(["la matriz ampliada", r"es de orden $m$ por $n+1$"], ["the augmented matrix", r"has order $m$ by $n+1$"], 32).move_to([3.7, -0.25, 0])
        r_sol = rotulo2(["las soluciones del sistema corresponden a los vectores del espacio nulo", "de la matriz ampliada que tienen un 1 como última componente"],
                        ["the solutions of the system correspond to the vectors of the null space", "of the augmented matrix whose last component is a 1"], 32).move_to([0, -1.25, 0])
        c1, sii, pert = colorea(tx(T_SEL, font_size=44), K_SEL, 4), tx(T_SII, font_size=44), colorea(tx(T_PERT, font_size=44), K_PERT, 15)
        fila([c1, sii, pert], buff=0.4).move_to([0, -2.75, 0])
        m_fin = marco(VGroup(c1, sii, pert), buff=0.18)
        
        with self.voiceover(text=tr("""Esta matriz <bookmark mark='m'/> se llama matriz de coeficientes ampliada, o simplemente matriz ampliada. La obtenemos al añadir <bookmark mark='a'/> a las columnas de la matriz de coeficientes <bookmark mark='o'/> el opuesto del vector del lado derecho.""",
                                    """This matrix <bookmark mark='m'/> is called the augmented coefficient matrix, or simply the augmented matrix. We get it by appending <bookmark mark='a'/> to the columns of the coefficient matrix <bookmark mark='o'/> the opposite of the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MAb), FadeIn(VX1), FadeIn(IG3), FadeIn(V03), run_time=1.0)
            self.wait_until_bookmark("m")
            fm = franja(MAb, GRAY_B, 0.0)
            self.play(FadeIn(fm), FadeIn(amp), FadeIn(nombre), run_time=0.6)
            self.wait_until_bookmark("a")
            fa = franja(VGroup(*MAb.get_columns()[:3]), COLOR_MA, 0.1)
            self.play(FadeOut(fm), FadeIn(fa), run_time=0.4)
            self.wait_until_bookmark("o")
            fo = franja_columna(MAb, 3, COLOR_LD)
            self.play(FadeOut(fa), FadeIn(fo), run_time=0.4)
        self.play(FadeOut(fo), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La línea vertical <bookmark mark='l'/> separa las dos partes. <bookmark mark='s'/> Y no hay que olvidar el cambio de signo.""",
                                    """The vertical line <bookmark mark='l'/> separates the two parts. <bookmark mark='s'/> And we must not forget the change of sign.""")) as tracker:
            self.wait_until_bookmark("l")
            barras = [MAb.barra, amp[0][2]]
            b_antes = [x.copy() for x in barras]
            self.play(*[x.animate.set_color(COLOR_ESCALAR) for x in barras], MAb.barra.animate.set_stroke(width=6), run_time=0.3)
            self.wait_until_bookmark("s")
            signos = [*MAb.get_columns()[3], amp[0][3]]
            self.play(*[Transform(x, a) for x, a in zip(barras, b_antes)], run_time=0.25)
            antes = destaca(self, signos, factor=1.3)
        self.wait(0.5)
        suelta(self, signos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Si la matriz de coeficientes <bookmark mark='a'/> es de orden 'm' por 'n', <bookmark mark='b'/> la matriz ampliada tiene una columna más.""",
                                    """If the coefficient matrix <bookmark mark='a'/> is of order 'm' by 'n', <bookmark mark='b'/> the augmented matrix has one more column.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(oa), FadeIn(ob), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(orden), run_time=0.6)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Las soluciones del sistema <bookmark mark='s'/> corresponden a los vectores del espacio nulo de la matriz ampliada <bookmark mark='u'/> que tienen un uno como última componente.""",
                                    """The solutions of the system <bookmark mark='s'/> correspond to the vectors of the null space of the augmented matrix <bookmark mark='u'/> whose last component is a one.""")) as tracker:
            self.play(FadeIn(c1), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sol), FadeIn(sii), FadeIn(pert), run_time=0.7)
            self.wait_until_bookmark("u")
            unos = [pert[0][3], VX1.get_entries()[3]]
            antes = destaca(self, unos, factor=1.4)
            self.play(Create(m_fin), run_time=0.6)
        self.wait(0.5)
        suelta(self, unos, antes)
        self.wait(1.4)   # entre escenas

class L08_V01_E04_Eliminacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(TITULO, font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, f1, S1, f2, S2 = tres_ampliadas(AMP_B, 0.3)
        comp(S1, 0, 0).set_color(COLOR_PIVOTE)
        for i, j in pivotes(KB2):
            comp(S2, i, j).set_color(COLOR_PIVOTE)
        M0 = pon_barra(matriz_t(AMP_B, ESC_AP, 1.0, 0.72)).move_to(S0)
        cond = rotulo("la última columna no se suma a las demás ni cambia de sitio",
                      "the last column is not added to the others and does not change place", 34, COLOR_ESCALAR).move_to([0, -3.4, 0])
        
        with self.voiceover(text=tr("""Para resolver el sistema usamos el método de eliminación. Apilamos la matriz ampliada <bookmark mark='a'/> sobre la matriz identidad de orden cuatro, que tiene su mismo número de columnas.""",
                                    """To solve the system we use the elimination method. We stack the augmented matrix <bookmark mark='a'/> on top of the identity matrix of order four, which has the same number of columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(M0), run_time=1.0)
            self.wait_until_bookmark("a")
            se_apila_amp(self, M0, S0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y pre-escalonamos la parte superior <bookmark mark='k'/> con transformaciones elementales de las columnas. Lo hacemos con una condición: <bookmark mark='c'/> la última columna no se suma a las demás ni cambia de sitio.""",
                                    """And we reduce the upper part <bookmark mark='k'/> to pre-echelon form with elementary operations on the columns. We do it with one condition: <bookmark mark='c'/> the last column is not added to the others and does not change place.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S0, None, True, GRAY_B)
            self.play(FadeIn(gk), run_time=0.4)
            self.wait_until_bookmark("c")
            fu = franja_columna(S0, 3, COLOR_ESCALAR)
            self.play(FadeOut(gk), FadeIn(fu), FadeIn(cond), run_time=0.5)
        self.play(FadeOut(fu), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El pivote de la primera columna <bookmark mark='p'/> es este uno. Para anular las componentes que tiene a su derecha, <bookmark mark='a'/> restamos de la segunda columna la primera, <bookmark mark='b'/> y restamos de la tercera dos veces la primera. <bookmark mark='c'/> A la última columna le sumamos cinco veces la primera.""",
                                    """The pivot of the first column <bookmark mark='p'/> is the number one at the top. To eliminate the components on its right, <bookmark mark='a'/> we subtract the first column from the second, <bookmark mark='b'/> and we subtract twice the first column from the third. <bookmark mark='c'/> To the last column we add five times the first.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S0, 0, 0))
            fd = franja_derecha(S0, 0, 0)
            self.play(FadeIn(fd), run_time=0.3)
            fr = paso_columnas(self, S0, f1, PASO_A, "abc", antes=[fd])
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda columna, el pivote <bookmark mark='p'/> es este menos dos. Para anular las componentes que tiene a su derecha, <bookmark mark='a'/> restamos de la tercera columna la segunda. <bookmark mark='b'/> Y a la última le sumamos siete veces la segunda.""",
                                    """In the second column, the pivot <bookmark mark='p'/> is this minus two. To eliminate the components on its right, <bookmark mark='a'/> we subtract the second column from the third. <bookmark mark='b'/> And to the last column we add seven times the second.""")) as tracker:
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S1, 2, 1))
            fd = franja_derecha(S1, 2, 1)
            self.play(FadeIn(fd), run_time=0.3)
            fr = paso_columnas(self, S1, f2, PASO_B, "ab", antes=[fd])
            self.wait(max(0.3, tracker.get_remaining_duration() - 0.7))
            self.play(*[FadeOut(f) for f in fr], FadeIn(S2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior <bookmark mark='k'/> ya es pre-escalonada, <bookmark mark='n'/> y sus dos últimas columnas son nulas.""",
                                    """The upper part <bookmark mark='k'/> is now in pre-echelon form, <bookmark mark='n'/> and its last two columns are zero columns.""")) as tracker:
            self.wait_until_bookmark("k")
            gk = franja_parte(S2, None, True, GRAY_B)
            self.play(FadeIn(gk), run_time=0.4)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S2, j, True, GRAY_B) for j in (2, 3)]
            self.play(FadeOut(gk), *[FadeIn(f) for f in fns], run_time=0.4)
        self.wait(0.6)
        self.play(*[FadeOut(f) for f in fns], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Fijémonos en la última fila. <bookmark mark='f'/> Como la última columna no se ha sumado a las demás, la fila conserva sus ceros, <bookmark mark='u'/> y el uno sigue en su sitio.""",
                                    """Let us look at the last row. <bookmark mark='f'/> Since the last column has not been added to the others, the row keeps its zeros, <bookmark mark='u'/> and the one stays in its place.""")) as tracker:
            self.wait_until_bookmark("f")
            ffs = [franja_fila(S, 7, GRAY_B) for S in (S0, S1, S2)]
            self.play(*[FadeIn(f) for f in ffs], run_time=0.4)
            self.wait_until_bookmark("u")
            unos = [comp(S, 7, 3) for S in (S0, S1, S2)]
            antes = resalta(self, unos, factor=1.4)
        self.wait(0.6)
        suelta(self, unos, antes)
        self.play(*[FadeOut(f) for f in ffs], run_time=0.3)
        self.wait(1.3)   # entre escenas

class L08_V01_E05_UnaSolucion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una solución a la vista", "A solution in plain sight"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada_amp(KB2, E2, 0.7, 1.05, 0.8).move_to([-4.5, -0.45, 0])
        for i, j in pivotes(KB2):
            comp(S, i, j).set_color(COLOR_PIVOTE)
        r_esp = rotulo2(["soluciones especiales del sistema homogéneo", "de la matriz ampliada"],
                        ["special solutions of the homogeneous system", "of the augmented matrix"], 32).move_to([2.3, 2.35, 0])
        m1 = marco(comp(S, 7, 3), COLOR_ESCALAR, 0.08)
        xeq, xs = colorea(tx(r"\Vect{x}=", font_size=48), {0: COLOR_X}, 2), vector_col(SOL_P, COLOR_X, 0.7)
        fila([xeq, xs]).move_to([0.2, 0.7, 0])
        r_sol = rotulo("una solución del sistema", "a solution of the system", 32).next_to(xs, RIGHT, buff=0.45)
        PA, vv, ig, uu = producto_a(SOL_P, B8, -2.0, -1.1)
        
        with self.voiceover(text=tr("""Ya vimos que los vectores que quedan <bookmark mark='n'/> bajo las columnas nulas de la parte superior <bookmark mark='e'/> son las soluciones especiales del sistema homogéneo. <bookmark mark='t'/> Aquí hay dos, y son soluciones del sistema homogéneo de la matriz ampliada.""",
                                    """We already saw that the vectors left <bookmark mark='n'/> below the zero columns of the upper part <bookmark mark='e'/> are the special solutions of the homogeneous system. <bookmark mark='t'/> Here there are two, and they are solutions of the homogeneous system of the augmented matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=1.0)
            self.wait_until_bookmark("n")
            fns = [franja_parte(S, j, True, GRAY_B) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fns], run_time=0.4)
            self.wait_until_bookmark("e")
            fxs = [franja_parte(S, j, False, COLOR_X) for j in (2, 3)]
            self.play(*[FadeIn(f) for f in fxs], *[parte(S, j, False).animate.set_color(COLOR_X) for j in (2, 3)], run_time=0.5)
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_esp), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La de la última columna <bookmark mark='u'/> acaba en uno. Así que cumple la condición, <bookmark mark='x'/> y sus tres primeras componentes forman una solución del sistema.""",
                                    """The one in the last column <bookmark mark='u'/> ends in one. So it satisfies the condition, <bookmark mark='x'/> and its first three components form a solution of the system.""")) as tracker:
            self.play(FadeOut(fns[0]), FadeOut(fxs[0]), run_time=0.3)
            self.wait_until_bookmark("u")
            self.play(Create(m1), run_time=0.5)
            self.wait_until_bookmark("x")
            nace_vector(self, VGroup(*parte(S, 3, False)[:3]), xs, extra=[FadeIn(xeq)])
            self.play(FadeIn(r_sol), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Comprobémoslo. <bookmark mark='m'/> La matriz de coeficientes por este vector <bookmark mark='r'/> da el vector del lado derecho.""",
                                    """Let us check it. <bookmark mark='m'/> The coefficient matrix times this vector <bookmark mark='r'/> gives the right-hand side vector.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA), TransformFromCopy(xs, vv), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig), FadeIn(uu), run_time=0.6)
        self.wait(1.5)   # entre escenas

class L08_V01_E06_MasSoluciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Más soluciones", "More solutions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = apilada_amp(KB2, E2, 0.7, 1.05, 0.8).move_to([-4.5, -0.45, 0])
        for i, j in pivotes(KB2):
            comp(S, i, j).set_color(COLOR_PIVOTE)
        for j in (2, 3):
            parte(S, j, False).set_color(COLOR_X)
        m1, m0 = marco(comp(S, 7, 3), COLOR_ESCALAR, 0.08), marco(comp(S, 7, 2), GRAY_B, 0.08)
        EV, XI = 0.62, -1.9
        u1, u2, u3 = vector_u(E2[3], COLOR_X, EV), vector_u(E2[2], COLOR_X, EV), vector_u(SUMA_P, COLOR_X, EV)
        mas, pp, ig = tx("+", font_size=40), tx("p", COLOR_ESCALAR, 44), tx("=", font_size=40)
        g1 = fila([u1, mas, pp, u2, ig, u3], pegados=(2,)).move_to([0, 1.7, 0])
        g1.shift((XI - g1.get_left()[0])*RIGHT)
        xeq, x1, x2 = colorea(tx(r"\Vect{x}=", font_size=44), {0: COLOR_X}, 2), vector_col(SOL_P, COLOR_X, EV), vector_col(SOL_H, COLOR_X, EV)
        mas2, pp2 = tx("+", font_size=40), tx("p", COLOR_ESCALAR, 44)
        g2 = fila([xeq, x1, mas2, pp2, x2], pegados=(3,)).move_to([0, -0.35, 0])
        g2.shift((XI - g2.get_left()[0])*RIGHT)
        r_inf = rotulo("infinitas soluciones", "infinitely many solutions", 36, COLOR_ESCALAR).next_to(g2, RIGHT, buff=0.7)
        lab = colorea(tx("p=1", font_size=44), {0: COLOR_ESCALAR}, 3)
        PA, vv, ig3, uu = producto_a(SOL_1, B8, -2.45, XI + lab.width + 0.5, escala=0.55)
        lab.next_to(PA, LEFT, buff=0.5)
        
        with self.voiceover(text=tr("""La otra solución especial <bookmark mark='o'/> acaba en cero. Sumemos a la que acaba en uno <bookmark mark='a'/> un múltiplo cualquiera <bookmark mark='b'/> de la que acaba en cero. Como el espacio nulo es un subespacio, <bookmark mark='c'/> obtenemos otro vector del espacio nulo de la matriz ampliada, <bookmark mark='u'/> que también acaba en uno.""",
                                    """The other special solution <bookmark mark='o'/> ends in zero. Let us add to the one that ends in one <bookmark mark='a'/> any multiple <bookmark mark='b'/> of the one that ends in zero. Since the null space is a subspace, <bookmark mark='c'/> we get another vector of the null space of the augmented matrix, <bookmark mark='u'/> which also ends in one.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), FadeIn(m1), run_time=1.0)
            self.wait_until_bookmark("o")
            fo = franja_parte(S, 2, False, COLOR_X)
            self.play(FadeIn(fo), Create(m0), run_time=0.5)
            self.wait_until_bookmark("a")
            nace_u(self, parte(S, 3, False), u1, extra=[FadeOut(fo)])
            self.wait_until_bookmark("b")
            nace_u(self, parte(S, 2, False), u2, extra=[FadeIn(mas), FadeIn(pp)])
            self.wait_until_bookmark("c")
            self.play(FadeIn(ig), FadeIn(u3), run_time=0.7)
            self.wait_until_bookmark("u")
            unos = [u3.get_entries()[3]]
            antes = destaca(self, unos, factor=1.5)
        self.wait(0.5)
        suelta(self, unos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Sus tres primeras componentes <bookmark mark='x'/> forman otra solución del sistema. <bookmark mark='p'/> El número p es un parámetro: con cada valor de p obtenemos una solución. <bookmark mark='i'/> Así que el sistema tiene infinitas soluciones.""",
                                    """Its first three components <bookmark mark='x'/> form another solution of the system. <bookmark mark='p'/> The number p is a parameter: each value of p gives a solution. <bookmark mark='i'/> So the system has infinitely many solutions.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(xeq), FadeIn(mas2), FadeIn(x1.get_brackets()), FadeIn(x2.get_brackets()),
                      TransformFromCopy(VGroup(*u1.get_entries()[:3]), x1.get_entries()), TransformFromCopy(pp, pp2),
                      TransformFromCopy(VGroup(*u2.get_entries()[:3]), x2.get_entries()), run_time=1.1)
            self.add(x1, x2)
            self.wait_until_bookmark("p")
            pes = [pp, pp2]
            antes = destaca(self, pes, factor=1.5)
            self.wait_until_bookmark("i")
            suelta(self, pes, antes)
            self.play(FadeIn(r_inf), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Elija un valor de $p$ y compruebe que obtiene una solución.", "Choose a value of $p$ and check that you get a solution."),
                               invitacion_voz=tr("Pause el vídeo, elija un valor del parámetro y compruebe que el vector obtenido es una solución del sistema.",
                                                 "Pause the video, choose a value of the parameter and check that the vector you get is a solution of the system."))
        
        with self.voiceover(text=tr("""Con p igual a uno, por ejemplo, <bookmark mark='v'/> obtenemos este vector. <bookmark mark='m'/> Y su producto por la matriz de coeficientes <bookmark mark='r'/> es de nuevo el vector del lado derecho.""",
                                    """With p equal to one, for example, <bookmark mark='v'/> we get this vector. <bookmark mark='m'/> And its product by the coefficient matrix <bookmark mark='r'/> is again the right-hand side vector.""")) as tracker:
            self.play(FadeIn(lab), run_time=0.5)
            self.wait_until_bookmark("v")
            self.play(FadeIn(vv), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig3), FadeIn(uu), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Más adelante demostraremos que no hay más soluciones que estas.""",
                                    """Later on we will prove that there are no other solutions.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

class L08_V01_E07_SinSolucion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un sistema sin solución", "A system with no solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S0, S2 = apilada_amp(AMP_C, I4), apilada_amp(KC2, E2)
        fs = flecha_sec(44)
        esquema([S0, fs, S2], 0.5, buff=0.25, x=-2.9)
        axc, vc = colorea(tx(r"\Mat{A}\Vect{x}=", font_size=44), {0: COLOR_MA, 1: COLOR_X}, 3), vector_col(C8, COLOR_LD, 0.6)
        fila([axc, vc]).move_to([4.4, 1.8, 0])
        pp, um = tx("p", COLOR_ESCALAR, 44), vector_u(E2[2], COLOR_X, 0.6)
        fila([pp, um], pegados=(0,)).move_to([3.4, -0.55, 0])
        r_cero = rotulo2(["todos acaban", "en 0"], ["they all end", "in 0"], 32).next_to(um, RIGHT, buff=0.4)
        r_ning = rotulo("ningún vector del espacio nulo de la matriz ampliada acaba en 1",
                        "no vector of the null space of the augmented matrix ends in 1", 32).move_to([0, -2.45, 0])
        r_no = rotulo("El sistema no tiene solución", "The system has no solution", 40, COLOR_NO).move_to([0, -3.25, 0])
        m_no = marco(r_no, COLOR_NO, 0.15)
        cero = comp(S2, 7, 2)
        m0 = marco(cero, COLOR_NO, 0.08)
        
        with self.voiceover(text=tr("""Cambiemos ahora el vector del lado derecho. <bookmark mark='c'/> En la matriz ampliada solo cambia la última columna.""",
                                    """Let us now change the right-hand side vector. <bookmark mark='c'/> In the augmented matrix only the last column changes.""")) as tracker:
            self.play(Write(cabecera), FadeIn(axc), FadeIn(vc), FadeIn(S0), run_time=1.0)
            self.wait_until_bookmark("c")
            fc = franja_parte(S0, 3, True, COLOR_LD)
            self.play(FadeIn(fc), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las mismas transformaciones <bookmark mark='t'/> dan esta matriz apilada. <bookmark mark='n'/> Ahora la última columna de la parte superior no es nula: <bookmark mark='p'/> su pivote es este once. Y no podemos anularlo, <bookmark mark='z'/> porque en su fila las demás columnas tienen ceros.""",
                                    """The same operations <bookmark mark='t'/> give this stacked matrix. <bookmark mark='n'/> Now the last column of the upper part is not a zero column: <bookmark mark='p'/> its pivot is this eleven. And we cannot eliminate it, <bookmark mark='z'/> because in its row the other columns have zeros.""")) as tracker:
            self.play(FadeOut(fc), FadeIn(fs, shift=0.3*RIGHT), run_time=0.6)
            self.wait_until_bookmark("t")
            self.play(FadeIn(S2), run_time=0.7)
            self.wait_until_bookmark("n")
            fn = franja_parte(S2, 3, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("p")
            nombra_pivote(self, comp(S2, 1, 3))
            self.wait_until_bookmark("z")
            fz = franja_izquierda(S2, 1, 3, GRAY_B)
            self.play(FadeOut(fn), FadeIn(fz), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La parte superior es pre-escalonada, <bookmark mark='n'/> y solo tiene una columna nula. <bookmark mark='e'/> Así que hay una sola solución especial, <bookmark mark='z'/> y acaba en cero.""",
                                    """The upper part is in pre-echelon form, <bookmark mark='n'/> and it has only one zero column. <bookmark mark='e'/> So there is a single special solution, <bookmark mark='z'/> and it ends in zero.""")) as tracker:
            self.play(FadeOut(fz), comp(S2, 0, 0).animate.set_color(COLOR_PIVOTE), comp(S2, 2, 1).animate.set_color(COLOR_PIVOTE), run_time=0.4)
            self.wait_until_bookmark("n")
            fn = franja_parte(S2, 2, True, GRAY_B)
            self.play(FadeIn(fn), run_time=0.4)
            self.wait_until_bookmark("e")
            fx = franja_parte(S2, 2, False, COLOR_X)
            self.play(FadeIn(fx), VGroup(*parte(S2, 2, False)[:3]).animate.set_color(COLOR_X), run_time=0.4)
            self.wait_until_bookmark("z")
            self.play(cero.animate.set_color(COLOR_NO), Create(m0), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que todos los vectores del espacio nulo son combinaciones lineales de las soluciones especiales. <bookmark mark='m'/> Aquí son los múltiplos de este vector, <bookmark mark='c'/> y todos acaban en cero. <bookmark mark='n'/> Ninguno acaba en uno, <bookmark mark='s'/> así que el sistema no tiene solución.""",
                                    """We already saw that all the vectors of the null space are linear combinations of the special solutions. <bookmark mark='m'/> Here they are the multiples of this vector, <bookmark mark='c'/> and they all end in zero. <bookmark mark='n'/> None of them ends in one, <bookmark mark='s'/> so the system has no solution.""")) as tracker:
            self.wait_until_bookmark("m")
            um.get_entries()[3].set_color(COLOR_NO)
            nace_u(self, parte(S2, 2, False), um, extra=[FadeIn(pp), FadeOut(fn), FadeOut(fx)])
            self.wait_until_bookmark("c")
            self.play(FadeIn(r_cero), run_time=0.5)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_ning), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_no), Create(m_no), run_time=0.7)
        self.wait(1.5)   # entre escenas

class L08_V01_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        c1, sii, c3 = colorea(tx(T_SEL, font_size=44), K_SEL, 4), tx(T_SII, font_size=44), colorea(tx(T_HOM, font_size=44), K_HOM, 13)
        fila([c1, sii, c3], buff=0.4).move_to([0, 2.05, 0])
        ap, fs = colorea(tx(T_APIL, font_size=44), K_APIL, 14), flecha_sec(48)
        p1 = rotulo2(["se pre-escalona la parte superior", "sin sumar la última columna a las demás"],
                     ["the upper part is reduced to pre-echelon form", "without adding the last column to the others"], 32)
        esquema([ap, fs], 0.0, buff=0.3)
        p1.next_to(fs, RIGHT, buff=0.4).set_y(0.0)
        VGroup(ap, fs, p1).set_x(0)
        r1 = rotulo("primer ejemplo: la última columna se anula; debajo queda una solución",
                    "first example: the last column becomes zero; a solution is left below it", 32).move_to([0, -1.9, 0])
        r2 = rotulo("segundo ejemplo: no se puede anular; el sistema no tiene solución",
                    "second example: it cannot be made zero; the system has no solution", 32).move_to([0, -2.7, 0])
        
        with self.voiceover(text=tr("""Resumamos. Las soluciones de un sistema <bookmark mark='s'/> corresponden a los vectores del espacio nulo de su matriz ampliada <bookmark mark='u'/> que tienen un uno como última componente.""",
                                    """Let us sum up. The solutions of a system <bookmark mark='s'/> correspond to the vectors of the null space of its augmented matrix <bookmark mark='u'/> whose last component is a one.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("s")
            self.play(FadeIn(c1), run_time=0.5)
            self.play(FadeIn(sii), FadeIn(c3), run_time=0.7)
            self.wait_until_bookmark("u")
            unos = [c3[0][9]]
            antes = destaca(self, unos, factor=1.5)
        self.wait(0.4)
        suelta(self, unos, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para buscarlos, <bookmark mark='a'/> apilamos la matriz ampliada sobre la identidad, <bookmark mark='e'/> y pre-escalonamos la parte superior sin sumar la última columna a las demás.""",
                                    """To look for them, <bookmark mark='a'/> we stack the augmented matrix on top of the identity, <bookmark mark='e'/> and we reduce the upper part to pre-echelon form without adding the last column to the others.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ap), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(fs, shift=0.3*RIGHT), FadeIn(p1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el primer ejemplo, <bookmark mark='p'/> la última columna de la parte superior se ha anulado, y debajo ha quedado una solución. <bookmark mark='q'/> En el segundo no se ha podido anular, y el sistema no tiene solución.""",
                                    """In the first example, <bookmark mark='p'/> the last column of the upper part has become a zero column, and a solution has been left below it. <bookmark mark='q'/> In the second it could not be made zero, and the system has no solution.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("q")
            self.play(FadeIn(r2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo demostraremos que esto ocurre con cualquier sistema, y describiremos el conjunto de todas sus soluciones.""",
                                    """In the next video we will prove that this happens with every system, and we will describe the set of all its solutions.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
