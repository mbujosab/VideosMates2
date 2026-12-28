from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Secuencias de transformaciones elementales", "Sequences of elementary operations")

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

COLOR_MA = COLOR_B                  # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_MB = PURPLE_A                 # la matriz B, morado
COLOR_MC = ManimColor("#57E05A")    # la matriz C, verde vivo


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


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada)."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados (dos factores de un producto)."""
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


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09; Marcos, 2026-12-19)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def rotulo(es, en, font_size=34, color=GRAY_A):
    return Tex(tr(es, en), tex_template=myTemplate, font_size=font_size).set_color(color)


def rotulo2(es, en, font_size=34, color=GRAY_A, buff=0.14):
    """Un rótulo en dos líneas centradas (cada idioma, un par de líneas): Tex parte por su cuenta una línea larga y
    deja la segunda a la izquierda."""
    return VGroup(*[rotulo(a, b, font_size, color) for a, b in zip(es, en)]).arrange(DOWN, buff=buff)


def apila(lineas, x_ig, ys):
    """Las líneas de una cadena (cada una empieza por el igual, su glifo 0), con los iguales en la columna x_ig y a
    las alturas ys."""
    for l, y in zip(lineas, ys):
        ig = l[0][0]
        l.shift([x_ig - ig.get_x(), y - ig.get_y(), 0])
    return lineas


def junta(L0, k0, L1, k1, buff=0.25):
    """Coloca la primera expresión de una cadena, L0, a la izquierda de la línea L1 (que empieza por el igual) y sobre
    su misma línea de base: el pie del glifo k0 de L0, a la altura del pie del glifo k1 de L1 (la misma letra o el
    mismo paréntesis en las dos)."""
    L0.next_to(L1, LEFT, buff=buff)
    L0.shift([0, L1[0][k1].get_bottom()[1] - L0[0][k0].get_bottom()[1], 0])
    return L0


def baja(Lo, Ld, copias=(), viajan=(), aparecen=(), funden=(), arco=0, igual=True):
    """Un paso de una cadena, de la línea Lo a la línea Ld (L03-V05): el igual (glifo 0 de Ld) aparece con la línea; los
    pares (a, b) de `copias` se copian del glifo a de Lo al b de Ld; los de `viajan`, también (son los que el paso
    mueve: van con arco si se da); los glifos de `aparecen` nacen en Ld. Lo que no se nombra de Lo, no baja.
    `funden`: pares (a, b) en los que el glifo b de Ld ya recibe otra copia (dos letras iguales que se juntan en una):
    una copia del glifo a viaja hasta b y se desvanece allí. No se puede hacer con dos TransformFromCopy al mismo
    destino: la segunda dejaría el glifo de destino en el sitio del origen.
    Añadido en L04-V04: comprueba que todos los glifos de Ld nacen, y cada uno una sola vez."""
    destinos = [b for _, b in copias] + [b for _, b in viajan] + list(aparecen) + ([0] if igual else [])
    assert sorted(destinos) == list(range(0 if igual else 1, len(Ld[0]))), (Ld.tex_string, sorted(destinos))
    return (([FadeIn(Ld[0][0])] if igual else []) + [TransformFromCopy(Lo[0][a], Ld[0][b]) for a, b in copias] +
            [TransformFromCopy(Lo[0][a], Ld[0][b], path_arc=arco) for a, b in viajan] +
            [FadeOut(Lo[0][a].copy(), target_position=Ld[0][b].get_center()) for a, b in funden] +
            [FadeIn(Ld[0][k]) for k in aparecen])


def tramo(a, b, n):
    """Los pares (a, b), (a+1, b+1)... de n glifos seguidos (una secuencia o un producto que pasa entero)."""
    return tuple((a + d, b + d) for d in range(n))


def fuera(lineas):
    """Quita una cadena cuyos glifos se han ido añadiendo uno a uno."""
    return [FadeOut(g) for l in lineas for g in l[0]]


# el ejemplo del libro (Sección 4.1, «Notación»): una matriz de orden 2 por 3 y una secuencia de dos transformaciones
A_COLS = [[0, 7], [1, 0], [5, 4]]
OP_A = (3, 2)                                   # primero: multiplica por 3 la columna 2 (Tipo II)
OP_B = (2, 1, 2)                                # después: suma 2 veces la columna 1 a la columna 2 (Tipo I)
A1_COLS = multiplica_columna(A_COLS, *OP_A)     # columnas (0, 7), (3, 0) y (5, 4)
A2_COLS = suma_columna(A1_COLS, *OP_B)          # columnas (0, 7), (3, 14) y (5, 4)
E1_COLS = multiplica_columna(identidad(3), *OP_A)   # la matriz elemental de Tipo II
E2_COLS = suma_columna(identidad(3), *OP_B)         # la matriz elemental de Tipo I
E_COLS = suma_columna(E1_COLS, *OP_B)               # la identidad transformada con la secuencia
assert A2_COLS == [[0, 7], [3, 14], [5, 4]]         # el resultado del libro
assert producto(producto(A_COLS, E1_COLS), E2_COLS) == A2_COLS
assert producto(E1_COLS, E2_COLS) == E_COLS and producto(A_COLS, E_COLS) == A2_COLS

# la cadena de la escena 3 (dos transformaciones) y la fórmula para k
T_C = [r"\TrC[{\OEg[1]\OEg[2]}]{\Mat{A}}",
       r"=\TECp[2]{\TEC[1]{\Mat{A}}}",
       r"=\TECP[2]{\Mat{A}\TECpE[1]{\Mat{I}}}",
       r"=\Parentesis{\Mat{A}\TECpE[1]{\Mat{I}}}\TECpE[2]{\Mat{I}}",
       r"=\Mat{A}\TECpE[1]{\Mat{I}}\TECpE[2]{\Mat{I}}"]
N_C = [5, 8, 11, 14, 12]
K_C = [{0: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 3, 4)}},
       {2: COLOR_MA, **{k: COLOR_TAU for k in (3, 4, 6, 7)}},
       {2: COLOR_MA, **{k: COLOR_TAU for k in (4, 5, 6, 9, 10)}},
       {2: COLOR_MA, **{k: COLOR_TAU for k in (4, 5, 6, 10, 11, 12)}},
       {1: COLOR_MA, **{k: COLOR_TAU for k in (3, 4, 5, 8, 9, 10)}}]
T_GK = r"\SITEC{1}{k}{\Mat{A}}=\Mat{A}\TECpE[1]{\Mat{I}}\dotsm\TECpE[k]{\Mat{I}}"
K_GK = {0: COLOR_MA, **k_sec(1), 9: COLOR_MA, **{k: COLOR_TAU for k in (11, 12, 13, 19, 20, 21)}}

# la identidad transformada (escena 4)
T_IK = [r"\SITEC{1}{k}{\Mat{I}}",
        r"=\Mat{I}\TECpE[1]{\Mat{I}}\dotsm\TECpE[k]{\Mat{I}}",
        r"=\TECpE[1]{\Mat{I}}\dotsm\TECpE[k]{\Mat{I}}"]
N_IK = [8, 15, 14]
K_IK = [{0: COLOR_TAU, **k_sec(1)},
        {k: COLOR_TAU for k in (3, 4, 5, 11, 12, 13)},
        {k: COLOR_TAU for k in (2, 3, 4, 10, 11, 12)}]
K_IKL = {0: COLOR_TAU, **k_sec(1), **{8 + k: COLOR_TAU for k in (2, 3, 4, 10, 11, 12)}}   # IK0 e IK2 en una línea, 22

# la linealidad (escena 5): la suma y el producto por un escalar
T_S = [r"\SITEC{1}{k}{\big(\Mat{A}+\Mat{B}\big)}",
       r"=\big(\Mat{A}+\Mat{B}\big)\SITECpE{1}{k}{\Mat{I}}",
       r"=\Mat{A}\SITECpE{1}{k}{\Mat{I}}+\Mat{B}\SITECpE{1}{k}{\Mat{I}}",
       r"=\SITEC{1}{k}{\Mat{A}}+\SITEC{1}{k}{\Mat{B}}"]
N_S = [12, 16, 24, 18]
K_S = [{1: COLOR_MA, 3: COLOR_MB, **k_sec(5)},
       {2: COLOR_MA, 4: COLOR_MB, 7: COLOR_TAU, **k_sec(8)},
       {1: COLOR_MA, 3: COLOR_TAU, **k_sec(4), 13: COLOR_MB, 15: COLOR_TAU, **k_sec(16)},
       {1: COLOR_MA, **k_sec(2), 10: COLOR_MB, **k_sec(11)}]
T_E = [r"\SITEC{1}{k}{\big(\lambda\Mat{A}\big)}",
       r"=\big(\lambda\Mat{A}\big)\SITECpE{1}{k}{\Mat{I}}",
       r"=\lambda\big(\Mat{A}\SITECpE{1}{k}{\Mat{I}}\big)",
       r"=\lambda\big(\SITEC{1}{k}{\Mat{A}}\big)"]
N_E = [11, 15, 15, 12]
K_E = [{1: COLOR_ESCALAR, 2: COLOR_MA, **k_sec(4)},
       {2: COLOR_ESCALAR, 3: COLOR_MA, 6: COLOR_TAU, **k_sec(7)},
       {1: COLOR_ESCALAR, 3: COLOR_MA, 5: COLOR_TAU, **k_sec(6)},
       {1: COLOR_ESCALAR, 3: COLOR_MA, **k_sec(4)}]
K_ST1 = {**K_S[0], **{12 + k: c for k, c in K_S[3].items()}}   # S0 y S3 en una línea: 30 glifos, el igual es el 12
K_ST2 = {**K_E[0], **{11 + k: c for k, c in K_E[3].items()}}   # E0 y E3 en una línea: 23 glifos, el igual es el 11


def cadena(textos, colores, ns, font_size):
    """Las líneas de una cadena, coloreadas y con su número de glifos comprobado."""
    return [colorea(tx(t, font_size=font_size), k, n) for t, k, n in zip(textos, colores, ns)]


def regla_distributiva(font_size=28):
    """(A + B)C = AC + BC: el producto de matrices es distributivo respecto a la suma (L03-V03)."""
    return colorea(tx(r"(\Mat{A}+\Mat{B})\Mat{C}=\Mat{A}\Mat{C}+\Mat{B}\Mat{C}", font_size=font_size),
                   {1: COLOR_MA, 3: COLOR_MB, 5: COLOR_MC, 7: COLOR_MA, 8: COLOR_MC, 10: COLOR_MB, 11: COLOR_MC}, 12)


def regla_asociativa_escalar(font_size=28):
    """(λA)B = λ(AB): el producto de matrices es asociativo respecto al producto por un escalar (L03-V03)."""
    return colorea(tx(r"(\lambda\Mat{A})\Mat{B}=\lambda(\Mat{A}\Mat{B})", font_size=font_size),
                   {1: COLOR_ESCALAR, 2: COLOR_MA, 4: COLOR_MB, 6: COLOR_ESCALAR, 8: COLOR_MA, 9: COLOR_MB}, 11)


def esquema_ejemplo(y, escala=0.8, font_size=60, primera=A_COLS, medio=A1_COLS, ultima=A2_COLS):
    """El esquema del ejemplo: matriz, flecha con la transformación de Tipo II, matriz, flecha con la de Tipo I,
    matriz. Devuelve las tres matrices y las dos flechas, ya colocadas a la altura y."""
    M0, M1, M2 = [matriz(c, escala=escala) for c in (primera, medio, ultima)]
    f1, f2 = flecha_pr(*OP_A, font_size=font_size), flecha_su(*OP_B, font_size=font_size)
    esquema([M0, f1, M1, f2, M2], y)
    return M0, f1, M1, f2, M2

class L04_V04_SecuenciasDeTransformaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        (a, i), (l, i2, j2) = OP_A, OP_B
        A, f1, A1, f2, A2 = esquema_ejemplo(1.5)
        sec = rotulo("secuencia de transformaciones elementales", "sequence of elementary operations", 34, COLOR_TAU)
        sec.move_to([0, 0.52, 0])
        # la secuencia como subíndice de la matriz
        Ab, A2b, ig = matriz(A_COLS), matriz(A2_COLS), tx("=")
        o1, o2 = tau_pr(*OP_A, font_size=44), tau_su(*OP_B, font_size=44)
        Ab.move_to([0, -0.65, 0]); subindices(Ab, [o1, o2])
        ig.next_to(o2, RIGHT, buff=0.35).set_y(Ab.get_y())
        A2b.next_to(ig, RIGHT, buff=0.35).set_y(Ab.get_y())
        VGroup(Ab, o1, o2, ig, A2b).set_x(-1.6)
        # los dos pasos con una sola flecha
        Ac, A2c = matriz(A_COLS, escala=0.7), matriz(A2_COLS, escala=0.7)
        f12 = flecha_apilada([det_pr(*OP_A), det_su(*OP_B)], font_size=52)
        esquema([Ac, f12, A2c], -2.95, x=1.6)
        
        with self.voiceover(text=tr("""En este vídeo aplicaremos varias transformaciones elementales, una detrás de otra, a las columnas de una matriz. Veremos la notación de una secuencia de transformaciones, y que aplicarla da lo mismo que multiplicar por un producto de matrices elementales.""",
                                    """In this video we will apply several elementary operations, one after another, to the columns of a matrix. We will see the notation for a sequence of operations, and that applying it gives the same as multiplying by a product of elementary matrices.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        # primer paso: Tipo II
        with self.voiceover(text=tr("""Tomemos esta matriz. Primero multiplicamos <bookmark mark='p'/> su segunda columna <bookmark mark='t'/> por tres.""",
                                    """Take this matrix. First we multiply <bookmark mark='p'/> its second column <bookmark mark='t'/> by three.""")) as tracker:
            self.play(FadeIn(A), run_time=0.8)
            self.wait_until_bookmark("p")
            fr = franja_columna(A, i-1, COLOR_TAU)
            self.play(FadeIn(fr), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(FadeIn(f1), run_time=0.5)
            self.play(FadeIn(A1.get_brackets()), FadeIn(A1.get_columns()[i-1]),
                      *[TransformFromCopy(A.get_columns()[c], A1.get_columns()[c]) for c in range(3) if c != i-1], run_time=0.9)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        # segundo paso: Tipo I, sobre la matriz obtenida
        with self.voiceover(text=tr("""Después, en la matriz que hemos obtenido, sumamos <bookmark mark='m'/> dos veces la primera columna <bookmark mark='j'/> a la segunda.""",
                                    """Then, in the matrix we have obtained, we add <bookmark mark='m'/> twice the first column <bookmark mark='j'/> to the second.""")) as tracker:
            self.wait_until_bookmark("m")
            fi, fj = franja_columna(A1, i2-1, COLOR_ESCALAR), franja_columna(A1, j2-1, COLOR_TAU)
            self.play(FadeIn(fi), FadeIn(f2), run_time=0.5)
            self.wait_until_bookmark("j")
            self.play(FadeIn(fj), run_time=0.3)
            self.play(FadeIn(A2.get_brackets()), FadeIn(A2.get_columns()[j2-1]),
                      *[TransformFromCopy(A1.get_columns()[c], A2.get_columns()[c]) for c in range(3) if c != j2-1], run_time=0.9)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos aplicado <bookmark mark='r'/> una secuencia de dos transformaciones elementales. Sobre cada flecha <bookmark mark='s'/> escribimos la transformación de ese paso.""",
                                    """We have applied <bookmark mark='r'/> a sequence of two elementary operations. Above each arrow <bookmark mark='s'/> we write the operation of that step.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(sec), run_time=0.6)
            self.wait_until_bookmark("s")
            antes = destaca(self, [f1.op, f2.op], factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [f1.op, f2.op], antes)
        self.wait(0.8)
        
        # la secuencia, como subíndice: a la izquierda la que se aplica primero
        with self.voiceover(text=tr("""También podemos escribir la secuencia <bookmark mark='s'/> como subíndice de la matriz: <bookmark mark='a'/> a la izquierda la transformación que se aplica primero, <bookmark mark='b'/> y a su derecha la siguiente.""",
                                    """We can also write the sequence <bookmark mark='s'/> as a subscript of the matrix: <bookmark mark='a'/> on the left the operation that is applied first, <bookmark mark='b'/> and on its right the next one.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(A, Ab), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(*[TransformFromCopy(g, d) for g, d in zip(f1.op, o1[0])], run_time=0.9)
            self.wait_until_bookmark("b")
            self.play(*[TransformFromCopy(g, d) for g, d in zip(f2.op, o2[0])], run_time=0.9)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La matriz con los dos subíndices <bookmark mark='e'/> es la matriz transformada.""",
                                    """The matrix with the two subscripts <bookmark mark='e'/> is the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ig), TransformFromCopy(A2, A2b), run_time=0.8)
        self.wait(0.8)
        
        # los dos pasos con una sola flecha
        with self.voiceover(text=tr("""O bien dar los dos pasos con una sola flecha. <bookmark mark='f'/> Bajo la letra tau van los detalles de las dos transformaciones, <bookmark mark='u'/> en el orden en que se aplican.""",
                                    """Or we can take both steps with a single arrow. <bookmark mark='f'/> Under the letter tau go the details of the two operations, <bookmark mark='u'/> in the order in which they are applied.""")) as tracker:
            self.play(FadeIn(Ac), FadeIn(f12.asta), FadeIn(A2c), run_time=0.8)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f12.tau), *[FadeIn(b) for b in f12.bloques], run_time=0.6)
            self.wait_until_bookmark("u")
            for b in f12.bloques:
                antes = destaca(self, [b], factor=1.25)
                self.wait(0.5)
                suelta(self, [b], antes, run_time=0.2)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un producto de matrices", "A product of matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        (a, i), (l, i2, j2) = OP_A, OP_B
        A, f1, A1, f2, A2 = esquema_ejemplo(1.75, escala=0.65, font_size=52)
        G = regla_general(font_size=44).move_to([0, 0.25, 0])
        Ap, E1, E2, A2p, ig = matriz(A_COLS, 0.7), matriz(E1_COLS, 0.7), matriz(E2_COLS, 0.7), matriz(A2_COLS, 0.7), tx("=")
        fila([Ap, E1, E2, ig, A2p], pegados=(0, 1), buff=0.3).move_to([0, -1.5, 0])
        E1.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR)      # el 3 de la diagonal
        E2.get_rows()[i2-1][j2-1].set_color(COLOR_ESCALAR)    # el 2: fila del primer índice, columna del último
        n1, n2 = elem_pr(*OP_A, font_size=44), elem_su(*OP_B, font_size=44)
        n1.next_to(E1, DOWN, buff=0.15); n2.next_to(E2, DOWN, buff=0.15)
        
        with self.voiceover(text=tr("""Volvamos al ejemplo. <bookmark mark='g'/> Ya vimos que aplicar una transformación elemental a las columnas de una matriz es multiplicarla, por la derecha, por su matriz elemental.""",
                                    """Back to the example. <bookmark mark='g'/> We already saw that applying an elementary operation to the columns of a matrix is multiplying it, on the right, by its elementary matrix.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, f1, A1, f2, A2)], run_time=1.0)
            self.wait_until_bookmark("g")
            self.play(FadeIn(G), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que el primer paso <bookmark mark='a'/> es multiplicar la matriz <bookmark mark='e'/> por esta matriz elemental de Tipo dos.""",
                                    """So the first step <bookmark mark='a'/> is to multiply the matrix <bookmark mark='e'/> by this elementary matrix of Type two.""")) as tracker:
            antes = destaca(self, [f1.op], factor=1.25)
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(A, Ap), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E1), FadeIn(n1), run_time=0.7)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            suelta(self, [f1.op], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y el segundo paso <bookmark mark='e'/> es multiplicar el resultado por esta otra, de Tipo uno.""",
                                    """And the second step <bookmark mark='e'/> is to multiply the result by this other one, of Type one.""")) as tracker:
            antes = destaca(self, [f2.op], factor=1.25)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E2), FadeIn(n2), run_time=0.7)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            suelta(self, [f2.op], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto de las tres matrices <bookmark mark='r'/> es la matriz transformada.""",
                                    """The product of the three matrices <bookmark mark='r'/> is the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig), TransformFromCopy(A2, A2p), run_time=0.9)
        self.wait(0.8)
        
        # mismo orden: cada transformación, con su matriz elemental
        with self.voiceover(text=tr("""Las matrices elementales <bookmark mark='o'/> se multiplican en el mismo orden en que se aplican las transformaciones.""",
                                    """The elementary matrices <bookmark mark='o'/> are multiplied in the same order in which the operations are applied.""")) as tracker:
            self.wait_until_bookmark("o")
            for f, n in ((f1, n1), (f2, n2)):
                antes = destaca(self, [f.op, n], factor=1.25)
                self.wait(0.8)
                suelta(self, [f.op, n], antes, run_time=0.2)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una secuencia como producto", "A sequence as a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        C0, C1, C2, C3, C4 = cadena(T_C, K_C, N_C, 52)
        apila([C1, C2, C3, C4], -2.2, [2.05, 0.8, -0.4, -1.5]); junta(C0, 0, C1, 2)
        S1 = regla_general(30).move_to([4.0, 0.8, 0])
        S2 = regla_general(30).move_to([4.0, -0.4, 0])
        S3 = rotulo("producto asociativo", "associative product", 30).move_to([4.0, -1.5, 0])
        GK = colorea(tx(T_GK, font_size=52), K_GK, 23).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""Veámoslo con letras. Tomemos una matriz y una secuencia de dos transformaciones elementales, <bookmark mark='n'/> numeradas con un subíndice.""",
                                    """Let us see it with letters. Take a matrix and a sequence of two elementary operations, <bookmark mark='n'/> numbered with a subscript.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.play(FadeIn(C0), run_time=0.6)
            self.wait_until_bookmark("n")
            numeros = [C0[0][2], C0[0][4]]; antes = destaca(self, numeros, factor=1.5)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, numeros, antes)
        self.wait(0.6)
        
        # la secuencia, paso a paso: primero la matriz con la primera transformación; después, el igual y la segunda
        with self.voiceover(text=tr("""Aplicar la secuencia <bookmark mark='d'/> es aplicar la primera transformación a la matriz, <bookmark mark='e'/> y la segunda al resultado.""",
                                    """Applying the sequence <bookmark mark='d'/> means applying the first operation to the matrix, <bookmark mark='e'/> and the second one to the result.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(C0[0][o], C1[0][d]) for o, d in ((0, 2), (1, 3), (2, 4))], run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(C1[0][0]), FadeIn(C1[0][1]), FadeIn(C1[0][5]),
                      *[TransformFromCopy(C0[0][o], C1[0][d]) for o, d in ((3, 6), (4, 7))], run_time=0.9)
        self.wait(0.8)
        
        # la regla, aplicada a la matriz de dentro (tau 1 viaja junto a la identidad)
        with self.voiceover(text=tr("""Transformar las columnas es multiplicar por la matriz elemental, <bookmark mark='h'/> así que podemos escribir la matriz de dentro como un producto.""",
                                    """Transforming the columns is multiplying by the elementary matrix, <bookmark mark='h'/> so we can write the inner matrix as a product.""")) as tracker:
            self.play(FadeIn(S1), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(*baja(C1, C2, copias=((1, 1), (2, 2), (5, 8), (6, 9), (7, 10)), viajan=((3, 5), (4, 6)), aparecen=(3, 4, 7)), run_time=1.1)
        self.wait(0.6)
        
        # la misma regla, aplicada al producto (tau 2 viaja junto a otra identidad)
        with self.voiceover(text=tr("""Por la misma regla, <bookmark mark='k'/> la segunda transformación es otro producto por una matriz elemental.""",
                                    """By the same rule, <bookmark mark='k'/> the second operation is another product by an elementary matrix.""")) as tracker:
            self.play(FadeIn(S2), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*baja(C2, C3, copias=tramo(1, 1, 8), viajan=((9, 11), (10, 12)), aparecen=(9, 10, 13)), run_time=1.1)
        self.wait(0.6)
        
        # el producto es asociativo: los paréntesis de fuera sobran
        with self.voiceover(text=tr("""El producto de matrices es asociativo, <bookmark mark='o'/> así que los paréntesis de fuera sobran <bookmark mark='q'/> y podemos quitarlos.""",
                                    """The product of matrices is associative, <bookmark mark='o'/> so the outer parentheses are not needed <bookmark mark='q'/> and we can drop them.""")) as tracker:
            self.play(FadeIn(S3), run_time=0.5)
            self.wait_until_bookmark("o")
            pares = [C3[0][1], C3[0][8]]; antes = destaca(self, pares, factor=1.25)
            self.wait_until_bookmark("q")
            suelta(self, pares, antes, run_time=0.2)
            self.play(*baja(C3, C4, copias=tramo(2, 1, 6) + tramo(9, 7, 5)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> aplicar las dos transformaciones es multiplicar la matriz por las dos matrices elementales.""",
                                    """So <bookmark mark='x'/> applying the two operations is multiplying the matrix by the two elementary matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [C0, VGroup(*C4[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        # una secuencia más larga
        with self.voiceover(text=tr("""Con una secuencia más larga ocurre lo mismo: <bookmark mark='s'/> cada transformación añade una matriz elemental al producto.""",
                                    """With a longer sequence the same happens: <bookmark mark='s'/> each operation adds one elementary matrix to the product.""")) as tracker:
            self.play(FadeIn(GK[0][:8]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(GK[0][8:]), run_time=0.6)
            self.play(Create(marco(GK)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        fijos = list(self.mobjects)   # la marca de autoría
        cabecera = Tex(tr("Producto de matrices elementales", "A product of elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        (a, i), (l, i2, j2) = OP_A, OP_B
        I3, f1, E1, f2, E = esquema_ejemplo(1.6, escala=0.65, font_size=52, primera=identidad(3), medio=E1_COLS, ultima=E_COLS)
        for M in (E1, E):
            M.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR)
        E.get_rows()[i2-1][j2-1].set_color(COLOR_ESCALAR)
        nE = colorea(tx(r"\TrC[" + t_pr(*OP_A) + t_su(*OP_B) + r"]{\Mat{I}}", font_size=44), {0: COLOR_TAU, **k_tau2(1), **k_tau(8)}, 17)
        nE.next_to(E, DOWN, buff=0.15)
        Ap, Ep, A2p, ig = matriz(A_COLS, 0.7), matriz(E_COLS, 0.7), matriz(A2_COLS, 0.7), tx("=")
        Ep.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR); Ep.get_rows()[i2-1][j2-1].set_color(COLOR_ESCALAR)
        fila([Ap, Ep, ig, A2p], pegados=(0,), buff=0.3).move_to([-1.2, -2.0, 0])
        # con letras
        GK = colorea(tx(T_GK, font_size=48), K_GK, 23).move_to([0, 2.05, 0])
        I0, I1, I2 = cadena(T_IK, K_IK, N_IK, 52)
        apila([I1, I2], -1.4, [0.7, -0.45]); junta(I0, 0, I1, 1)
        SI = tx(r"\Mat{I}\Mat{A}=\Mat{A}", font_size=30).move_to([4.6, -0.45, 0])
        pe = rotulo("producto de matrices elementales", "a product of elementary matrices", 32, COLOR_TAU)
        pe.next_to(VGroup(*I2[0][1:]), DOWN, buff=0.25)
        R = regla_secuencia(font_size=60).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Apliquemos ahora la secuencia del ejemplo <bookmark mark='i'/> a las columnas de la matriz identidad de orden tres.""",
                                    """Now let us apply the sequence of the example <bookmark mark='i'/> to the columns of the identity matrix of order three.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.7)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""El primer paso <bookmark mark='a'/> da la matriz elemental de Tipo dos, <bookmark mark='b'/> y el segundo da esta matriz.""",
                                    """The first step <bookmark mark='a'/> gives the elementary matrix of Type two, <bookmark mark='b'/> and the second one gives this matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(f1), FadeIn(E1), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(f2), FadeIn(E), run_time=0.8)
            self.play(FadeIn(nE), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si multiplicamos por ella <bookmark mark='p'/> la matriz del ejemplo, <bookmark mark='r'/> obtenemos otra vez la matriz transformada.""",
                                    """If we multiply <bookmark mark='p'/> the matrix of the example by it, <bookmark mark='r'/> we get the transformed matrix again.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(Ap), TransformFromCopy(E, Ep), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig), FadeIn(A2p), run_time=0.7)
        self.wait(1.5)
        
        # el ejemplo se va; con letras
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not cabecera and mob not in fijos], run_time=0.6)   # la marca de autoría se queda
        
        with self.voiceover(text=tr("""Hemos visto que aplicar una secuencia de transformaciones <bookmark mark='g'/> es multiplicar por las matrices elementales de la secuencia.""",
                                    """We have seen that applying a sequence of operations <bookmark mark='g'/> is multiplying by the elementary matrices of the sequence.""")) as tracker:
            self.play(FadeIn(GK[0][:8]), run_time=0.6)
            self.wait_until_bookmark("g")
            self.play(FadeIn(GK[0][8:]), run_time=0.6)
        self.wait(0.6)
        
        # con la identidad: el primer factor es la identidad, y se puede quitar
        with self.voiceover(text=tr("""Si la matriz es una identidad, <bookmark mark='i'/> el primer factor del producto es la identidad, <bookmark mark='q'/> y podemos quitarlo.""",
                                    """If the matrix is an identity, <bookmark mark='i'/> the first factor of the product is the identity, <bookmark mark='q'/> and we can drop it.""")) as tracker:
            self.play(*[TransformFromCopy(GK[0][d], I0[0][d]) for d in range(8)], run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I1[0][0]), *[TransformFromCopy(GK[0][9 + d], I1[0][1 + d]) for d in range(14)], run_time=0.9)
            antes = destaca(self, [I1[0][1]], factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, [I1[0][1]], antes, run_time=0.2)
            self.play(FadeIn(SI), *baja(I1, I2, copias=tramo(2, 1, 13)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, la matriz identidad transformada con la secuencia <bookmark mark='x'/> es un producto de matrices elementales.""",
                                    """So the identity matrix transformed with the sequence <bookmark mark='x'/> is a product of elementary matrices.""")) as tracker:
            antes = destaca(self, [I0], factor=1.15)
            self.wait_until_bookmark("x")
            suelta(self, [I0], antes, run_time=0.2)
            der = [VGroup(*I2[0][1:])]; antes = destaca(self, der, factor=1.1)
            self.play(FadeIn(pe), run_time=0.5)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, der, antes)
        self.wait(0.8)
        
        # el recuadro del libro
        with self.voiceover(text=tr("""Por tanto, aplicar una secuencia de transformaciones elementales a una matriz <bookmark mark='s'/> es multiplicarla, por la derecha, <bookmark mark='m'/> por la matriz identidad transformada con esa secuencia.""",
                                    """Therefore, applying a sequence of elementary operations to a matrix <bookmark mark='s'/> is multiplying it, on the right, <bookmark mark='m'/> by the identity matrix transformed with that sequence.""")) as tracker:
            self.play(FadeIn(R[0][:8]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(R[0][8:10]), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(R[0][10:]), run_time=0.6)
            self.play(Create(marco(R)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un operador lineal", "A linear operator"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = regla_secuencia(font_size=44).move_to([-1.5, 2.3, 0])
        lin = rotulo("operador lineal", "linear operator", 38, COLOR_ESCALAR).next_to(R, RIGHT, buff=1.0)
        ST1 = colorea(tx(T_S[0] + T_S[3], font_size=44), K_ST1, 30).move_to([0, 1.25, 0])
        ST2 = colorea(tx(T_E[0] + T_E[3], font_size=44), K_ST2, 23).move_to([0, 0.3, 0])
        ST2.shift([ST1[0][12].get_x() - ST2[0][11].get_x(), 0, 0])
        ys, x_ig, x_rot = [-0.95, -1.95, -2.95], -2.4, 4.9
        S0, S1, S2, S3 = cadena(T_S, K_S, N_S, 44)
        apila([S1, S2, S3], x_ig, ys); junta(S0, 0, S1, 1)
        rS = [regla_secuencia(28), regla_distributiva(28), regla_secuencia(28)]
        E0, E1, E2, E3 = cadena(T_E, K_E, N_E, 44)
        apila([E1, E2, E3], x_ig, ys); junta(E0, 0, E1, 1)
        rE = [regla_secuencia(28), regla_asociativa_escalar(28), regla_secuencia(28)]
        for rs in (rS, rE):
            for r, y in zip(rs, ys):
                r.move_to([x_rot, y, 0])
        
        with self.voiceover(text=tr("""Aplicar una secuencia de transformaciones elementales <bookmark mark='r'/> es multiplicar por una matriz. Y el producto de matrices es lineal en el primer factor.""",
                                    """Applying a sequence of elementary operations <bookmark mark='r'/> is multiplying by a matrix. And the product of matrices is linear in its first factor.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(R), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por eso aplicar una secuencia de transformaciones <bookmark mark='l'/> también es lineal.""",
                                    """That is why applying a sequence of operations <bookmark mark='l'/> is also linear.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(lin), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Transformar una suma de matrices <bookmark mark='a'/> da la suma de las matrices transformadas.""",
                                    """Transforming a sum of matrices <bookmark mark='a'/> gives the sum of the transformed matrices.""")) as tracker:
            self.play(FadeIn(ST1[0][:12]), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(ST1[0][12:]), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y transformar el producto de una matriz por un escalar <bookmark mark='b'/> da la matriz transformada, multiplicada por ese escalar.""",
                                    """And transforming the product of a matrix by a scalar <bookmark mark='b'/> gives the transformed matrix, multiplied by that scalar.""")) as tracker:
            self.play(FadeIn(ST2[0][:11]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ST2[0][11:]), run_time=0.6)
        self.wait(0.8)
        
        # la primera igualdad se propone como ejercicio: una pausa; las piezas están en pantalla y la voz las nombra
        m1 = marco(ST1)
        self.pausa_para_pensar(invitacion=tr("Demuestre la primera igualdad.", "Prove the first equality."),
                               invitacion_voz=tr("""Pause el vídeo e intente demostrar la primera igualdad. Necesitará la regla de arriba y la propiedad distributiva del producto de matrices.""",
                                                 """Pause the video and try to prove the first equality. You will need the rule at the top and the distributive property of the product of matrices."""),
                               al_invitar=lambda: self.play(Create(m1), run_time=0.6))
        self.wait(0.5)
        
        # primer paso: la regla (la secuencia viaja junto a la identidad)
        with self.voiceover(text=tr("""Empezamos por la suma de dos matrices, transformada. <bookmark mark='g'/> Aplicar la secuencia es multiplicar por la matriz identidad transformada, <bookmark mark='h'/> así que podemos escribir este producto.""",
                                    """We start from the sum of two matrices, transformed. <bookmark mark='g'/> Applying the sequence is multiplying by the transformed identity matrix, <bookmark mark='h'/> so we can write this product.""")) as tracker:
            self.play(*[TransformFromCopy(ST1[0][d], S0[0][d]) for d in range(12)], run_time=0.8)
            self.wait_until_bookmark("g")
            self.play(FadeIn(rS[0]), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(*baja(S0, S1, copias=tramo(0, 1, 5), viajan=tramo(5, 8, 7), aparecen=(6, 7, 15)), run_time=1.1)
        self.wait(0.6)
        
        # segundo paso: la propiedad distributiva (la identidad transformada se reparte entre los dos sumandos)
        with self.voiceover(text=tr("""El producto de matrices es distributivo respecto a la suma, <bookmark mark='k'/> así que podemos multiplicar cada sumando por separado.""",
                                    """The product of matrices distributes over addition, <bookmark mark='k'/> so we can multiply each term separately.""")) as tracker:
            self.play(FadeIn(rS[1]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*baja(S1, S2, copias=((2, 1), (3, 12), (4, 13)), viajan=tramo(6, 2, 10) + tramo(6, 14, 10)), run_time=1.2)
        self.wait(0.6)
        
        # tercer paso: la regla, de derecha a izquierda (las secuencias vuelven a ser subíndices)
        with self.voiceover(text=tr("""Y cada uno de esos productos <bookmark mark='q'/> es una matriz transformada.""",
                                    """And each of those products <bookmark mark='q'/> is a transformed matrix.""")) as tracker:
            self.play(FadeIn(rS[2]), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(*baja(S2, S3, copias=((1, 1), (12, 9), (13, 10)), viajan=tramo(4, 2, 7) + tramo(16, 11, 7)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> transformar una suma da la suma de las transformadas.""",
                                    """So <bookmark mark='x'/> transforming a sum gives the sum of the transformed matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [S0, VGroup(*S3[0][1:])]; antes = destaca(self, extremos, factor=1.12)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(1.0)
        
        # la cadena de la suma se va; la del escalar, en el mismo sitio y en una sola locución
        m2 = marco(ST2)
        self.play(*fuera([S0, S1, S2, S3]), *[FadeOut(r) for r in rS], ReplacementTransform(m1, m2), run_time=0.7)
        
        with self.voiceover(text=tr("""Con un escalar los pasos son parecidos. <bookmark mark='a'/> Escribimos la matriz transformada como un producto. <bookmark mark='b'/> Usamos que el producto de matrices es asociativo respecto al producto por un escalar. <bookmark mark='c'/> Y volvemos a escribir la matriz transformada.""",
                                    """With a scalar the steps are similar. <bookmark mark='a'/> We write the transformed matrix as a product. <bookmark mark='b'/> We use that the product of matrices is associative with respect to scalar multiplication. <bookmark mark='c'/> And we write the transformed matrix again.""")) as tracker:
            self.play(*[TransformFromCopy(ST2[0][d], E0[0][d]) for d in range(11)], run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(rE[0]), *baja(E0, E1, copias=tramo(0, 1, 4), viajan=tramo(4, 7, 7), aparecen=(5, 6, 14)), run_time=1.1)
            self.wait_until_bookmark("b")
            self.play(FadeIn(rE[1]), *baja(E1, E2, copias=((3, 3),) + tramo(5, 4, 10), viajan=((2, 1), (1, 2), (4, 14)), arco=-PI/3), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(rE[2]), *baja(E2, E3, copias=((1, 1), (2, 2), (3, 3), (14, 11)), viajan=tramo(6, 4, 7)), run_time=1.1)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        Esq = colorea(tx(r"\Mat{A}\xrightarrow{\OEg[1]}\TEC[1]{\Mat{A}}\xrightarrow{\OEg[2]}\cdots\xrightarrow{\OEg[k]}\SITEC{1}{k}{\Mat{A}}", font_size=52),
                      {0: COLOR_MA, 5: COLOR_MA, 19: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 6, 7, 8, 9, 15, 16)}, **k_sec(20)}, 27)
        Esq.move_to([0, 2.15, 0])
        GK = colorea(tx(T_GK, font_size=48), K_GK, 23).move_to([0, 0.95, 0])
        IK = colorea(tx(T_IK[0] + T_IK[2], font_size=48), K_IKL, 22).move_to([0, -0.2, 0])
        R = regla_secuencia(font_size=56).move_to([0, -1.55, 0])
        lin = rotulo("Aplicar una secuencia de transformaciones es un operador lineal",
                     "Applying a sequence of operations is a linear operator", 36, COLOR_ESCALAR).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una secuencia de transformaciones elementales <bookmark mark='e'/> se aplica paso a paso, y se escribe <bookmark mark='n'/> como subíndice a la derecha de la matriz.""",
                                    """Let us sum up. A sequence of elementary operations <bookmark mark='e'/> is applied step by step, and we write it <bookmark mark='n'/> as a subscript on the right of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(Esq[0][:19]), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Esq[0][19:]), run_time=0.6)
            sub = [VGroup(*Esq[0][20:])]; antes = destaca(self, sub, factor=1.3)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, sub, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicarla da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='p'/> por las matrices elementales de la secuencia, en el mismo orden.""",
                                    """Applying it gives the same as multiplying the matrix, on the right, <bookmark mark='p'/> by the elementary matrices of the sequence, in the same order.""")) as tracker:
            self.play(FadeIn(GK[0][:10]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(GK[0][10:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de esas matrices elementales <bookmark mark='i'/> es la matriz identidad transformada con la secuencia.""",
                                    """The product of those elementary matrices <bookmark mark='i'/> is the identity matrix transformed with the sequence.""")) as tracker:
            self.play(FadeIn(IK[0][9:]), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(IK[0][:9]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que aplicar la secuencia a una matriz <bookmark mark='m'/> es multiplicarla por la identidad transformada.""",
                                    """So applying the sequence to a matrix <bookmark mark='m'/> is multiplying it by the transformed identity.""")) as tracker:
            self.play(FadeIn(R[0][:8]), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(R[0][8:]), run_time=0.6)
            self.play(Create(marco(R)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como es un producto de matrices, <bookmark mark='l'/> es lineal.""",
                                    """And since it is a product of matrices, <bookmark mark='l'/> it is linear.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(lin), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos una secuencia de transformaciones elementales para intercambiar dos columnas.""",
                                    """In the next video we will use a sequence of elementary operations to interchange two columns.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V04_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V04_E01_Ejemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        (a, i), (l, i2, j2) = OP_A, OP_B
        A, f1, A1, f2, A2 = esquema_ejemplo(1.5)
        sec = rotulo("secuencia de transformaciones elementales", "sequence of elementary operations", 34, COLOR_TAU)
        sec.move_to([0, 0.52, 0])
        # la secuencia como subíndice de la matriz
        Ab, A2b, ig = matriz(A_COLS), matriz(A2_COLS), tx("=")
        o1, o2 = tau_pr(*OP_A, font_size=44), tau_su(*OP_B, font_size=44)
        Ab.move_to([0, -0.65, 0]); subindices(Ab, [o1, o2])
        ig.next_to(o2, RIGHT, buff=0.35).set_y(Ab.get_y())
        A2b.next_to(ig, RIGHT, buff=0.35).set_y(Ab.get_y())
        VGroup(Ab, o1, o2, ig, A2b).set_x(-1.6)
        # los dos pasos con una sola flecha
        Ac, A2c = matriz(A_COLS, escala=0.7), matriz(A2_COLS, escala=0.7)
        f12 = flecha_apilada([det_pr(*OP_A), det_su(*OP_B)], font_size=52)
        esquema([Ac, f12, A2c], -2.95, x=1.6)
        
        with self.voiceover(text=tr("""En este vídeo aplicaremos varias transformaciones elementales, una detrás de otra, a las columnas de una matriz. Veremos la notación de una secuencia de transformaciones, y que aplicarla da lo mismo que multiplicar por un producto de matrices elementales.""",
                                    """In this video we will apply several elementary operations, one after another, to the columns of a matrix. We will see the notation for a sequence of operations, and that applying it gives the same as multiplying by a product of elementary matrices.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        # primer paso: Tipo II
        with self.voiceover(text=tr("""Tomemos esta matriz. Primero multiplicamos <bookmark mark='p'/> su segunda columna <bookmark mark='t'/> por tres.""",
                                    """Take this matrix. First we multiply <bookmark mark='p'/> its second column <bookmark mark='t'/> by three.""")) as tracker:
            self.play(FadeIn(A), run_time=0.8)
            self.wait_until_bookmark("p")
            fr = franja_columna(A, i-1, COLOR_TAU)
            self.play(FadeIn(fr), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(FadeIn(f1), run_time=0.5)
            self.play(FadeIn(A1.get_brackets()), FadeIn(A1.get_columns()[i-1]),
                      *[TransformFromCopy(A.get_columns()[c], A1.get_columns()[c]) for c in range(3) if c != i-1], run_time=0.9)
        self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.6)
        
        # segundo paso: Tipo I, sobre la matriz obtenida
        with self.voiceover(text=tr("""Después, en la matriz que hemos obtenido, sumamos <bookmark mark='m'/> dos veces la primera columna <bookmark mark='j'/> a la segunda.""",
                                    """Then, in the matrix we have obtained, we add <bookmark mark='m'/> twice the first column <bookmark mark='j'/> to the second.""")) as tracker:
            self.wait_until_bookmark("m")
            fi, fj = franja_columna(A1, i2-1, COLOR_ESCALAR), franja_columna(A1, j2-1, COLOR_TAU)
            self.play(FadeIn(fi), FadeIn(f2), run_time=0.5)
            self.wait_until_bookmark("j")
            self.play(FadeIn(fj), run_time=0.3)
            self.play(FadeIn(A2.get_brackets()), FadeIn(A2.get_columns()[j2-1]),
                      *[TransformFromCopy(A1.get_columns()[c], A2.get_columns()[c]) for c in range(3) if c != j2-1], run_time=0.9)
        self.play(FadeOut(fi), FadeOut(fj), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos aplicado <bookmark mark='r'/> una secuencia de dos transformaciones elementales. Sobre cada flecha <bookmark mark='s'/> escribimos la transformación de ese paso.""",
                                    """We have applied <bookmark mark='r'/> a sequence of two elementary operations. Above each arrow <bookmark mark='s'/> we write the operation of that step.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(sec), run_time=0.6)
            self.wait_until_bookmark("s")
            antes = destaca(self, [f1.op, f2.op], factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, [f1.op, f2.op], antes)
        self.wait(0.8)
        
        # la secuencia, como subíndice: a la izquierda la que se aplica primero
        with self.voiceover(text=tr("""También podemos escribir la secuencia <bookmark mark='s'/> como subíndice de la matriz: <bookmark mark='a'/> a la izquierda la transformación que se aplica primero, <bookmark mark='b'/> y a su derecha la siguiente.""",
                                    """We can also write the sequence <bookmark mark='s'/> as a subscript of the matrix: <bookmark mark='a'/> on the left the operation that is applied first, <bookmark mark='b'/> and on its right the next one.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(TransformFromCopy(A, Ab), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(*[TransformFromCopy(g, d) for g, d in zip(f1.op, o1[0])], run_time=0.9)
            self.wait_until_bookmark("b")
            self.play(*[TransformFromCopy(g, d) for g, d in zip(f2.op, o2[0])], run_time=0.9)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La matriz con los dos subíndices <bookmark mark='e'/> es la matriz transformada.""",
                                    """The matrix with the two subscripts <bookmark mark='e'/> is the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ig), TransformFromCopy(A2, A2b), run_time=0.8)
        self.wait(0.8)
        
        # los dos pasos con una sola flecha
        with self.voiceover(text=tr("""O bien dar los dos pasos con una sola flecha. <bookmark mark='f'/> Bajo la letra tau van los detalles de las dos transformaciones, <bookmark mark='u'/> en el orden en que se aplican.""",
                                    """Or we can take both steps with a single arrow. <bookmark mark='f'/> Under the letter tau go the details of the two operations, <bookmark mark='u'/> in the order in which they are applied.""")) as tracker:
            self.play(FadeIn(Ac), FadeIn(f12.asta), FadeIn(A2c), run_time=0.8)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f12.tau), *[FadeIn(b) for b in f12.bloques], run_time=0.6)
            self.wait_until_bookmark("u")
            for b in f12.bloques:
                antes = destaca(self, [b], factor=1.25)
                self.wait(0.5)
                suelta(self, [b], antes, run_time=0.2)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V04_E02_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un producto de matrices", "A product of matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        (a, i), (l, i2, j2) = OP_A, OP_B
        A, f1, A1, f2, A2 = esquema_ejemplo(1.75, escala=0.65, font_size=52)
        G = regla_general(font_size=44).move_to([0, 0.25, 0])
        Ap, E1, E2, A2p, ig = matriz(A_COLS, 0.7), matriz(E1_COLS, 0.7), matriz(E2_COLS, 0.7), matriz(A2_COLS, 0.7), tx("=")
        fila([Ap, E1, E2, ig, A2p], pegados=(0, 1), buff=0.3).move_to([0, -1.5, 0])
        E1.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR)      # el 3 de la diagonal
        E2.get_rows()[i2-1][j2-1].set_color(COLOR_ESCALAR)    # el 2: fila del primer índice, columna del último
        n1, n2 = elem_pr(*OP_A, font_size=44), elem_su(*OP_B, font_size=44)
        n1.next_to(E1, DOWN, buff=0.15); n2.next_to(E2, DOWN, buff=0.15)
        
        with self.voiceover(text=tr("""Volvamos al ejemplo. <bookmark mark='g'/> Ya vimos que aplicar una transformación elemental a las columnas de una matriz es multiplicarla, por la derecha, por su matriz elemental.""",
                                    """Back to the example. <bookmark mark='g'/> We already saw that applying an elementary operation to the columns of a matrix is multiplying it, on the right, by its elementary matrix.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(x) for x in (A, f1, A1, f2, A2)], run_time=1.0)
            self.wait_until_bookmark("g")
            self.play(FadeIn(G), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que el primer paso <bookmark mark='a'/> es multiplicar la matriz <bookmark mark='e'/> por esta matriz elemental de Tipo dos.""",
                                    """So the first step <bookmark mark='a'/> is to multiply the matrix <bookmark mark='e'/> by this elementary matrix of Type two.""")) as tracker:
            antes = destaca(self, [f1.op], factor=1.25)
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(A, Ap), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E1), FadeIn(n1), run_time=0.7)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            suelta(self, [f1.op], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y el segundo paso <bookmark mark='e'/> es multiplicar el resultado por esta otra, de Tipo uno.""",
                                    """And the second step <bookmark mark='e'/> is to multiply the result by this other one, of Type one.""")) as tracker:
            antes = destaca(self, [f2.op], factor=1.25)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E2), FadeIn(n2), run_time=0.7)
            self.wait(max(0.3, tracker.get_remaining_duration()))
            suelta(self, [f2.op], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto de las tres matrices <bookmark mark='r'/> es la matriz transformada.""",
                                    """The product of the three matrices <bookmark mark='r'/> is the transformed matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig), TransformFromCopy(A2, A2p), run_time=0.9)
        self.wait(0.8)
        
        # mismo orden: cada transformación, con su matriz elemental
        with self.voiceover(text=tr("""Las matrices elementales <bookmark mark='o'/> se multiplican en el mismo orden en que se aplican las transformaciones.""",
                                    """The elementary matrices <bookmark mark='o'/> are multiplied in the same order in which the operations are applied.""")) as tracker:
            self.wait_until_bookmark("o")
            for f, n in ((f1, n1), (f2, n2)):
                antes = destaca(self, [f.op, n], factor=1.25)
                self.wait(0.8)
                suelta(self, [f.op, n], antes, run_time=0.2)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V04_E03_ConLetras(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una secuencia como producto", "A sequence as a product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        C0, C1, C2, C3, C4 = cadena(T_C, K_C, N_C, 52)
        apila([C1, C2, C3, C4], -2.2, [2.05, 0.8, -0.4, -1.5]); junta(C0, 0, C1, 2)
        S1 = regla_general(30).move_to([4.0, 0.8, 0])
        S2 = regla_general(30).move_to([4.0, -0.4, 0])
        S3 = rotulo("producto asociativo", "associative product", 30).move_to([4.0, -1.5, 0])
        GK = colorea(tx(T_GK, font_size=52), K_GK, 23).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""Veámoslo con letras. Tomemos una matriz y una secuencia de dos transformaciones elementales, <bookmark mark='n'/> numeradas con un subíndice.""",
                                    """Let us see it with letters. Take a matrix and a sequence of two elementary operations, <bookmark mark='n'/> numbered with a subscript.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.play(FadeIn(C0), run_time=0.6)
            self.wait_until_bookmark("n")
            numeros = [C0[0][2], C0[0][4]]; antes = destaca(self, numeros, factor=1.5)
            self.wait(max(0.6, tracker.get_remaining_duration()))
            suelta(self, numeros, antes)
        self.wait(0.6)
        
        # la secuencia, paso a paso: primero la matriz con la primera transformación; después, el igual y la segunda
        with self.voiceover(text=tr("""Aplicar la secuencia <bookmark mark='d'/> es aplicar la primera transformación a la matriz, <bookmark mark='e'/> y la segunda al resultado.""",
                                    """Applying the sequence <bookmark mark='d'/> means applying the first operation to the matrix, <bookmark mark='e'/> and the second one to the result.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(C0[0][o], C1[0][d]) for o, d in ((0, 2), (1, 3), (2, 4))], run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(C1[0][0]), FadeIn(C1[0][1]), FadeIn(C1[0][5]),
                      *[TransformFromCopy(C0[0][o], C1[0][d]) for o, d in ((3, 6), (4, 7))], run_time=0.9)
        self.wait(0.8)
        
        # la regla, aplicada a la matriz de dentro (tau 1 viaja junto a la identidad)
        with self.voiceover(text=tr("""Transformar las columnas es multiplicar por la matriz elemental, <bookmark mark='h'/> así que podemos escribir la matriz de dentro como un producto.""",
                                    """Transforming the columns is multiplying by the elementary matrix, <bookmark mark='h'/> so we can write the inner matrix as a product.""")) as tracker:
            self.play(FadeIn(S1), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(*baja(C1, C2, copias=((1, 1), (2, 2), (5, 8), (6, 9), (7, 10)), viajan=((3, 5), (4, 6)), aparecen=(3, 4, 7)), run_time=1.1)
        self.wait(0.6)
        
        # la misma regla, aplicada al producto (tau 2 viaja junto a otra identidad)
        with self.voiceover(text=tr("""Por la misma regla, <bookmark mark='k'/> la segunda transformación es otro producto por una matriz elemental.""",
                                    """By the same rule, <bookmark mark='k'/> the second operation is another product by an elementary matrix.""")) as tracker:
            self.play(FadeIn(S2), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*baja(C2, C3, copias=tramo(1, 1, 8), viajan=((9, 11), (10, 12)), aparecen=(9, 10, 13)), run_time=1.1)
        self.wait(0.6)
        
        # el producto es asociativo: los paréntesis de fuera sobran
        with self.voiceover(text=tr("""El producto de matrices es asociativo, <bookmark mark='o'/> así que los paréntesis de fuera sobran <bookmark mark='q'/> y podemos quitarlos.""",
                                    """The product of matrices is associative, <bookmark mark='o'/> so the outer parentheses are not needed <bookmark mark='q'/> and we can drop them.""")) as tracker:
            self.play(FadeIn(S3), run_time=0.5)
            self.wait_until_bookmark("o")
            pares = [C3[0][1], C3[0][8]]; antes = destaca(self, pares, factor=1.25)
            self.wait_until_bookmark("q")
            suelta(self, pares, antes, run_time=0.2)
            self.play(*baja(C3, C4, copias=tramo(2, 1, 6) + tramo(9, 7, 5)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> aplicar las dos transformaciones es multiplicar la matriz por las dos matrices elementales.""",
                                    """So <bookmark mark='x'/> applying the two operations is multiplying the matrix by the two elementary matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [C0, VGroup(*C4[0][1:])]; antes = destaca(self, extremos, factor=1.15)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        # una secuencia más larga
        with self.voiceover(text=tr("""Con una secuencia más larga ocurre lo mismo: <bookmark mark='s'/> cada transformación añade una matriz elemental al producto.""",
                                    """With a longer sequence the same happens: <bookmark mark='s'/> each operation adds one elementary matrix to the product.""")) as tracker:
            self.play(FadeIn(GK[0][:8]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(GK[0][8:]), run_time=0.6)
            self.play(Create(marco(GK)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V04_E04_Elementales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        fijos = list(self.mobjects)   # la marca de autoría
        cabecera = Tex(tr("Producto de matrices elementales", "A product of elementary matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        (a, i), (l, i2, j2) = OP_A, OP_B
        I3, f1, E1, f2, E = esquema_ejemplo(1.6, escala=0.65, font_size=52, primera=identidad(3), medio=E1_COLS, ultima=E_COLS)
        for M in (E1, E):
            M.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR)
        E.get_rows()[i2-1][j2-1].set_color(COLOR_ESCALAR)
        nE = colorea(tx(r"\TrC[" + t_pr(*OP_A) + t_su(*OP_B) + r"]{\Mat{I}}", font_size=44), {0: COLOR_TAU, **k_tau2(1), **k_tau(8)}, 17)
        nE.next_to(E, DOWN, buff=0.15)
        Ap, Ep, A2p, ig = matriz(A_COLS, 0.7), matriz(E_COLS, 0.7), matriz(A2_COLS, 0.7), tx("=")
        Ep.get_rows()[i-1][i-1].set_color(COLOR_ESCALAR); Ep.get_rows()[i2-1][j2-1].set_color(COLOR_ESCALAR)
        fila([Ap, Ep, ig, A2p], pegados=(0,), buff=0.3).move_to([-1.2, -2.0, 0])
        # con letras
        GK = colorea(tx(T_GK, font_size=48), K_GK, 23).move_to([0, 2.05, 0])
        I0, I1, I2 = cadena(T_IK, K_IK, N_IK, 52)
        apila([I1, I2], -1.4, [0.7, -0.45]); junta(I0, 0, I1, 1)
        SI = tx(r"\Mat{I}\Mat{A}=\Mat{A}", font_size=30).move_to([4.6, -0.45, 0])
        pe = rotulo("producto de matrices elementales", "a product of elementary matrices", 32, COLOR_TAU)
        pe.next_to(VGroup(*I2[0][1:]), DOWN, buff=0.25)
        R = regla_secuencia(font_size=60).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Apliquemos ahora la secuencia del ejemplo <bookmark mark='i'/> a las columnas de la matriz identidad de orden tres.""",
                                    """Now let us apply the sequence of the example <bookmark mark='i'/> to the columns of the identity matrix of order three.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.7)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""El primer paso <bookmark mark='a'/> da la matriz elemental de Tipo dos, <bookmark mark='b'/> y el segundo da esta matriz.""",
                                    """The first step <bookmark mark='a'/> gives the elementary matrix of Type two, <bookmark mark='b'/> and the second one gives this matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(f1), FadeIn(E1), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(f2), FadeIn(E), run_time=0.8)
            self.play(FadeIn(nE), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si multiplicamos por ella <bookmark mark='p'/> la matriz del ejemplo, <bookmark mark='r'/> obtenemos otra vez la matriz transformada.""",
                                    """If we multiply <bookmark mark='p'/> the matrix of the example by it, <bookmark mark='r'/> we get the transformed matrix again.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(Ap), TransformFromCopy(E, Ep), run_time=0.9)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ig), FadeIn(A2p), run_time=0.7)
        self.wait(1.5)
        
        # el ejemplo se va; con letras
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not cabecera and mob not in fijos], run_time=0.6)   # la marca de autoría se queda
        
        with self.voiceover(text=tr("""Hemos visto que aplicar una secuencia de transformaciones <bookmark mark='g'/> es multiplicar por las matrices elementales de la secuencia.""",
                                    """We have seen that applying a sequence of operations <bookmark mark='g'/> is multiplying by the elementary matrices of the sequence.""")) as tracker:
            self.play(FadeIn(GK[0][:8]), run_time=0.6)
            self.wait_until_bookmark("g")
            self.play(FadeIn(GK[0][8:]), run_time=0.6)
        self.wait(0.6)
        
        # con la identidad: el primer factor es la identidad, y se puede quitar
        with self.voiceover(text=tr("""Si la matriz es una identidad, <bookmark mark='i'/> el primer factor del producto es la identidad, <bookmark mark='q'/> y podemos quitarlo.""",
                                    """If the matrix is an identity, <bookmark mark='i'/> the first factor of the product is the identity, <bookmark mark='q'/> and we can drop it.""")) as tracker:
            self.play(*[TransformFromCopy(GK[0][d], I0[0][d]) for d in range(8)], run_time=0.8)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I1[0][0]), *[TransformFromCopy(GK[0][9 + d], I1[0][1 + d]) for d in range(14)], run_time=0.9)
            antes = destaca(self, [I1[0][1]], factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, [I1[0][1]], antes, run_time=0.2)
            self.play(FadeIn(SI), *baja(I1, I2, copias=tramo(2, 1, 13)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, la matriz identidad transformada con la secuencia <bookmark mark='x'/> es un producto de matrices elementales.""",
                                    """So the identity matrix transformed with the sequence <bookmark mark='x'/> is a product of elementary matrices.""")) as tracker:
            antes = destaca(self, [I0], factor=1.15)
            self.wait_until_bookmark("x")
            suelta(self, [I0], antes, run_time=0.2)
            der = [VGroup(*I2[0][1:])]; antes = destaca(self, der, factor=1.1)
            self.play(FadeIn(pe), run_time=0.5)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, der, antes)
        self.wait(0.8)
        
        # el recuadro del libro
        with self.voiceover(text=tr("""Por tanto, aplicar una secuencia de transformaciones elementales a una matriz <bookmark mark='s'/> es multiplicarla, por la derecha, <bookmark mark='m'/> por la matriz identidad transformada con esa secuencia.""",
                                    """Therefore, applying a sequence of elementary operations to a matrix <bookmark mark='s'/> is multiplying it, on the right, <bookmark mark='m'/> by the identity matrix transformed with that sequence.""")) as tracker:
            self.play(FadeIn(R[0][:8]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(R[0][8:10]), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(R[0][10:]), run_time=0.6)
            self.play(Create(marco(R)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V04_E05_Lineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un operador lineal", "A linear operator"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R = regla_secuencia(font_size=44).move_to([-1.5, 2.3, 0])
        lin = rotulo("operador lineal", "linear operator", 38, COLOR_ESCALAR).next_to(R, RIGHT, buff=1.0)
        ST1 = colorea(tx(T_S[0] + T_S[3], font_size=44), K_ST1, 30).move_to([0, 1.25, 0])
        ST2 = colorea(tx(T_E[0] + T_E[3], font_size=44), K_ST2, 23).move_to([0, 0.3, 0])
        ST2.shift([ST1[0][12].get_x() - ST2[0][11].get_x(), 0, 0])
        ys, x_ig, x_rot = [-0.95, -1.95, -2.95], -2.4, 4.9
        S0, S1, S2, S3 = cadena(T_S, K_S, N_S, 44)
        apila([S1, S2, S3], x_ig, ys); junta(S0, 0, S1, 1)
        rS = [regla_secuencia(28), regla_distributiva(28), regla_secuencia(28)]
        E0, E1, E2, E3 = cadena(T_E, K_E, N_E, 44)
        apila([E1, E2, E3], x_ig, ys); junta(E0, 0, E1, 1)
        rE = [regla_secuencia(28), regla_asociativa_escalar(28), regla_secuencia(28)]
        for rs in (rS, rE):
            for r, y in zip(rs, ys):
                r.move_to([x_rot, y, 0])
        
        with self.voiceover(text=tr("""Aplicar una secuencia de transformaciones elementales <bookmark mark='r'/> es multiplicar por una matriz. Y el producto de matrices es lineal en el primer factor.""",
                                    """Applying a sequence of elementary operations <bookmark mark='r'/> is multiplying by a matrix. And the product of matrices is linear in its first factor.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("r")
            self.play(FadeIn(R), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por eso aplicar una secuencia de transformaciones <bookmark mark='l'/> también es lineal.""",
                                    """That is why applying a sequence of operations <bookmark mark='l'/> is also linear.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(lin), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Transformar una suma de matrices <bookmark mark='a'/> da la suma de las matrices transformadas.""",
                                    """Transforming a sum of matrices <bookmark mark='a'/> gives the sum of the transformed matrices.""")) as tracker:
            self.play(FadeIn(ST1[0][:12]), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(ST1[0][12:]), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y transformar el producto de una matriz por un escalar <bookmark mark='b'/> da la matriz transformada, multiplicada por ese escalar.""",
                                    """And transforming the product of a matrix by a scalar <bookmark mark='b'/> gives the transformed matrix, multiplied by that scalar.""")) as tracker:
            self.play(FadeIn(ST2[0][:11]), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(ST2[0][11:]), run_time=0.6)
        self.wait(0.8)
        
        # la primera igualdad se propone como ejercicio: una pausa; las piezas están en pantalla y la voz las nombra
        m1 = marco(ST1)
        self.pausa_para_pensar(invitacion=tr("Demuestre la primera igualdad.", "Prove the first equality."),
                               invitacion_voz=tr("""Pause el vídeo e intente demostrar la primera igualdad. Necesitará la regla de arriba y la propiedad distributiva del producto de matrices.""",
                                                 """Pause the video and try to prove the first equality. You will need the rule at the top and the distributive property of the product of matrices."""),
                               al_invitar=lambda: self.play(Create(m1), run_time=0.6))
        self.wait(0.5)
        
        # primer paso: la regla (la secuencia viaja junto a la identidad)
        with self.voiceover(text=tr("""Empezamos por la suma de dos matrices, transformada. <bookmark mark='g'/> Aplicar la secuencia es multiplicar por la matriz identidad transformada, <bookmark mark='h'/> así que podemos escribir este producto.""",
                                    """We start from the sum of two matrices, transformed. <bookmark mark='g'/> Applying the sequence is multiplying by the transformed identity matrix, <bookmark mark='h'/> so we can write this product.""")) as tracker:
            self.play(*[TransformFromCopy(ST1[0][d], S0[0][d]) for d in range(12)], run_time=0.8)
            self.wait_until_bookmark("g")
            self.play(FadeIn(rS[0]), run_time=0.5)
            self.wait_until_bookmark("h")
            self.play(*baja(S0, S1, copias=tramo(0, 1, 5), viajan=tramo(5, 8, 7), aparecen=(6, 7, 15)), run_time=1.1)
        self.wait(0.6)
        
        # segundo paso: la propiedad distributiva (la identidad transformada se reparte entre los dos sumandos)
        with self.voiceover(text=tr("""El producto de matrices es distributivo respecto a la suma, <bookmark mark='k'/> así que podemos multiplicar cada sumando por separado.""",
                                    """The product of matrices distributes over addition, <bookmark mark='k'/> so we can multiply each term separately.""")) as tracker:
            self.play(FadeIn(rS[1]), run_time=0.5)
            self.wait_until_bookmark("k")
            self.play(*baja(S1, S2, copias=((2, 1), (3, 12), (4, 13)), viajan=tramo(6, 2, 10) + tramo(6, 14, 10)), run_time=1.2)
        self.wait(0.6)
        
        # tercer paso: la regla, de derecha a izquierda (las secuencias vuelven a ser subíndices)
        with self.voiceover(text=tr("""Y cada uno de esos productos <bookmark mark='q'/> es una matriz transformada.""",
                                    """And each of those products <bookmark mark='q'/> is a transformed matrix.""")) as tracker:
            self.play(FadeIn(rS[2]), run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(*baja(S2, S3, copias=((1, 1), (12, 9), (13, 10)), viajan=tramo(4, 2, 7) + tramo(16, 11, 7)), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='x'/> transformar una suma da la suma de las transformadas.""",
                                    """So <bookmark mark='x'/> transforming a sum gives the sum of the transformed matrices.""")) as tracker:
            self.wait_until_bookmark("x")
            extremos = [S0, VGroup(*S3[0][1:])]; antes = destaca(self, extremos, factor=1.12)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(1.0)
        
        # la cadena de la suma se va; la del escalar, en el mismo sitio y en una sola locución
        m2 = marco(ST2)
        self.play(*fuera([S0, S1, S2, S3]), *[FadeOut(r) for r in rS], ReplacementTransform(m1, m2), run_time=0.7)
        
        with self.voiceover(text=tr("""Con un escalar los pasos son parecidos. <bookmark mark='a'/> Escribimos la matriz transformada como un producto. <bookmark mark='b'/> Usamos que el producto de matrices es asociativo respecto al producto por un escalar. <bookmark mark='c'/> Y volvemos a escribir la matriz transformada.""",
                                    """With a scalar the steps are similar. <bookmark mark='a'/> We write the transformed matrix as a product. <bookmark mark='b'/> We use that the product of matrices is associative with respect to scalar multiplication. <bookmark mark='c'/> And we write the transformed matrix again.""")) as tracker:
            self.play(*[TransformFromCopy(ST2[0][d], E0[0][d]) for d in range(11)], run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(rE[0]), *baja(E0, E1, copias=tramo(0, 1, 4), viajan=tramo(4, 7, 7), aparecen=(5, 6, 14)), run_time=1.1)
            self.wait_until_bookmark("b")
            self.play(FadeIn(rE[1]), *baja(E1, E2, copias=((3, 3),) + tramo(5, 4, 10), viajan=((2, 1), (1, 2), (4, 14)), arco=-PI/3), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(FadeIn(rE[2]), *baja(E2, E3, copias=((1, 1), (2, 2), (3, 3), (14, 11)), viajan=tramo(6, 4, 7)), run_time=1.1)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V04_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        Esq = colorea(tx(r"\Mat{A}\xrightarrow{\OEg[1]}\TEC[1]{\Mat{A}}\xrightarrow{\OEg[2]}\cdots\xrightarrow{\OEg[k]}\SITEC{1}{k}{\Mat{A}}", font_size=52),
                      {0: COLOR_MA, 5: COLOR_MA, 19: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 6, 7, 8, 9, 15, 16)}, **k_sec(20)}, 27)
        Esq.move_to([0, 2.15, 0])
        GK = colorea(tx(T_GK, font_size=48), K_GK, 23).move_to([0, 0.95, 0])
        IK = colorea(tx(T_IK[0] + T_IK[2], font_size=48), K_IKL, 22).move_to([0, -0.2, 0])
        R = regla_secuencia(font_size=56).move_to([0, -1.55, 0])
        lin = rotulo("Aplicar una secuencia de transformaciones es un operador lineal",
                     "Applying a sequence of operations is a linear operator", 36, COLOR_ESCALAR).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""Resumamos. Una secuencia de transformaciones elementales <bookmark mark='e'/> se aplica paso a paso, y se escribe <bookmark mark='n'/> como subíndice a la derecha de la matriz.""",
                                    """Let us sum up. A sequence of elementary operations <bookmark mark='e'/> is applied step by step, and we write it <bookmark mark='n'/> as a subscript on the right of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(Esq[0][:19]), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Esq[0][19:]), run_time=0.6)
            sub = [VGroup(*Esq[0][20:])]; antes = destaca(self, sub, factor=1.3)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            suelta(self, sub, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicarla da lo mismo que multiplicar la matriz, por la derecha, <bookmark mark='p'/> por las matrices elementales de la secuencia, en el mismo orden.""",
                                    """Applying it gives the same as multiplying the matrix, on the right, <bookmark mark='p'/> by the elementary matrices of the sequence, in the same order.""")) as tracker:
            self.play(FadeIn(GK[0][:10]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(GK[0][10:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de esas matrices elementales <bookmark mark='i'/> es la matriz identidad transformada con la secuencia.""",
                                    """The product of those elementary matrices <bookmark mark='i'/> is the identity matrix transformed with the sequence.""")) as tracker:
            self.play(FadeIn(IK[0][9:]), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(IK[0][:9]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que aplicar la secuencia a una matriz <bookmark mark='m'/> es multiplicarla por la identidad transformada.""",
                                    """So applying the sequence to a matrix <bookmark mark='m'/> is multiplying it by the transformed identity.""")) as tracker:
            self.play(FadeIn(R[0][:8]), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(R[0][8:]), run_time=0.6)
            self.play(Create(marco(R)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como es un producto de matrices, <bookmark mark='l'/> es lineal.""",
                                    """And since it is a product of matrices, <bookmark mark='l'/> it is linear.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(lin), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos una secuencia de transformaciones elementales para intercambiar dos columnas.""",
                                    """In the next video we will use a sequence of elementary operations to interchange two columns.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
