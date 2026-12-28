from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Intercambios y permutaciones", "Interchanges and permutations")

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

COLOR_MA = COLOR_B                    # la matriz A, naranja (colores de la tanda de las lecciones 3 a 5)
COLOR_V1 = COLOR_A                    # la columna que empieza en la primera de las dos posiciones: azul
COLOR_V2 = ManimColor("#57E05A")      # la que empieza en la otra posición: verde vivo

A_COLS = [[1, 2], [3, 4], [5, 6]]     # la matriz del ejemplo, de orden 2 por 3 (todas las columnas distintas)
IN = (1, 3)                           # el intercambio del ejemplo: columnas primera y tercera

# el enunciado: intercambiar dos columnas de A es multiplicar A, por la derecha, por la matriz de intercambio
T_EIN = t_Min("i", "j") + r"=\Mat{A}" + t_Min("i", "j", "I", "pE")
K_EIN = {0: COLOR_MA, **k_tau3(1), 8: COLOR_MA, 10: COLOR_TAU, **k_tau3(11)}


def col_in(M, k, par="PE"):
    r"""LaTeX de la columna k de la matriz M con las columnas i y j intercambiadas: \elemR{\TEICPE{i}{j}{\Mat{M}}}{k}."""
    return rf"\elemR{{{t_Min('i', 'j', M, par)}}}{{{k}}}"


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


def pinta(m, colores):
    """Color de algunas columnas (desde 0) de una matriz numérica: {columna: color}."""
    for c, color in colores.items():
        m.get_columns()[c].set_color(color)
    return m


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def colorea(m, colores, n):
    """Colores de los glifos de una fórmula; n es el número de glifos que debe tener (contados con una lista numerada)."""
    assert len(m[0]) == n, (m.tex_string, len(m[0]), n)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m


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


def viaja_columna(M, c, N, d, arco=0):
    """La columna c (desde 0) de la matriz M viaja, copiada, a la columna d de la matriz N (en arco si se da)."""
    return [TransformFromCopy(a, b, path_arc=arco) for a, b in zip(M.get_columns()[c], N.get_columns()[d])]


def cambia_columna(escena, cur, br, M, c, run_time=0.8):
    """La matriz que va cambiando (escena 2): sus columnas en pantalla son las de la lista `cur` y sus corchetes, `br`.
    La columna c (desde 0) se funde en la de la matriz M (el estado siguiente, colocada en el mismo sitio) y los
    corchetes se ajustan a los de M. Nada se deforma: la columna vieja se desvanece mientras llega la nueva."""
    nueva = M.get_columns()[c]
    escena.play(FadeTransform(cur[c], nueva), Transform(br, M.get_brackets()), run_time=run_time)
    cur[c] = nueva


def paso_num(escena, op, M_antes, M_despues, cur, br, mult, camb, con=()):
    """Un paso de la secuencia de la escena 2, dentro de una locución con las marcas 'a' y 'b'. En 'a' aparece la
    transformación op (subíndice de la matriz original) y una franja amarilla señala la columna que se multiplica (mult, desde 0); en
    'b', una franja celeste señala la columna que cambia (camb) y la columna cambia. En el Tipo II (mult es None) solo
    hay una columna: la franja celeste llega en 'a' y el cambio en 'b'. `con`: lo que aparece a la vez que op."""
    escena.wait_until_bookmark("a")
    f2 = franja_columna(M_antes, camb, COLOR_TAU)
    if mult is None:
        escena.play(FadeIn(op), FadeIn(f2), *[FadeIn(x) for x in con], run_time=0.4)
        escena.wait_until_bookmark("b")
        cambia_columna(escena, cur, br, M_despues, camb)
        escena.play(FadeOut(f2), run_time=0.3)
        return
    f1 = franja_columna(M_antes, mult, COLOR_ESCALAR)
    escena.play(FadeIn(op), FadeIn(f1), *[FadeIn(x) for x in con], run_time=0.4)
    escena.wait_until_bookmark("b")
    escena.play(FadeIn(f2), run_time=0.25)
    cambia_columna(escena, cur, br, M_despues, camb, run_time=0.7)
    escena.play(FadeOut(f1), FadeOut(f2), run_time=0.2)


def celda(t, colores, n, x, y, font_size=44):
    """Una casilla de la tabla de la escena 3: la fórmula t (n glifos, con sus colores), centrada en (x, y)."""
    m = colorea(tx(t, font_size=font_size), colores, n)
    return m.move_to([x, y, 0])


def kv(k0, color):
    """Colores de los tres glifos de una columna A|i que empieza en el glifo k0."""
    return {k0: color, k0 + 1: color, k0 + 2: color}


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
    una copia del glifo a viaja hasta b y se desvanece allí."""
    return ([FadeIn(Ld[0][0])] + [TransformFromCopy(Lo[0][a], Ld[0][b]) for a, b in copias] +
            [TransformFromCopy(Lo[0][a], Ld[0][b], path_arc=arco) for a, b in viajan] +
            [FadeOut(Lo[0][a].copy(), target_position=Ld[0][b].get_center()) for a, b in funden] +
            [FadeIn(Ld[0][k]) for k in aparecen])


def enunciado_in(font_size=52):
    """A con el intercambio = A (I con el intercambio): 18 glifos; el lado izquierdo, 0-6; el igual, 7."""
    return colorea(tx(T_EIN, font_size=font_size), K_EIN, 18)


def regla_AI(font_size=34):
    """A(I|k) = A|k: una matriz por una columna de la identidad da la columna correspondiente de la matriz (L02-V05)."""
    return colorea(tx(r"\Mat{A}\VectCpE{I}{k}=\VectC{A}{k}", font_size=font_size), {0: COLOR_MA, 7: COLOR_MA}, 10)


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

class L04_V05_IntercambiosYPermutaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        i, j = IN
        A, T = matriz(A_COLS), matriz(intercambia(A_COLS, i, j))
        pinta(A, {i-1: COLOR_V1, j-1: COLOR_V2}); pinta(T, {i-1: COLOR_V2, j-1: COLOR_V1})
        op = tau_in(i, j, font_size=44); p = partes_tau3(op)
        ig, flecha = tx("="), tx(r"\longrightarrow")
        A.move_to([0, 0.9, 0]); subindice(A, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(A.get_y())
        T.next_to(ig, RIGHT, buff=0.35).set_y(A.get_y())
        VGroup(A, op, ig, T).set_x(0)
        flecha.move_to(ig)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        nombre = rotulo("Intercambio: dos columnas cambian de posición entre sí",
                        "Interchange: two columns trade places", 38, COLOR_TAU).move_to([0, -2.0, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos el intercambio de dos columnas de una matriz. Veremos que es una secuencia de transformaciones elementales, y conoceremos las matrices de intercambio y las matrices de permutación.""",
                                    """In this video we will see the interchange of two columns of a matrix. We will see that it is a sequence of elementary operations, and we will meet interchange matrices and permutation matrices.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz, <bookmark mark='p'/> e intercambiemos su primera columna <bookmark mark='t'/> y su tercera columna.""",
                                    """Take this matrix, <bookmark mark='p'/> and let us interchange its first column <bookmark mark='t'/> and its third column.""")) as tracker:
            self.play(FadeIn(A), FadeIn(lA), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(A, i-1, COLOR_V1)
            self.play(FadeIn(f1), run_time=0.3)
            self.wait_until_bookmark("t")
            f3 = franja_columna(A, j-1, COLOR_V2)
            self.play(FadeIn(f3), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La primera columna pasa al tercer lugar, <bookmark mark='b'/> la tercera pasa al primero, <bookmark mark='n'/> y la segunda no cambia.""",
                                    """The first column moves to third place, <bookmark mark='b'/> the third moves to first place, <bookmark mark='n'/> and the second does not change.""")) as tracker:
            self.play(FadeIn(flecha), FadeIn(T.get_brackets()), run_time=0.4)
            self.play(*viaja_columna(A, i-1, T, j-1, arco=-PI/4), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(*viaja_columna(A, j-1, T, i-1, arco=-PI/4), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1), FadeOut(f3), *viaja_columna(A, 1, T, 1), run_time=0.8)
        self.wait(0.8)
        
        # el nombre y la notación: tau y, debajo, los dos índices unidos por dos flechas
        with self.voiceover(text=tr("""Esta operación es un intercambio. <bookmark mark='s'/> Lo escribimos con la letra tau y, debajo, entre corchetes, <bookmark mark='c'/> los índices de las dos columnas, unidos por dos flechas.""",
                                    """This operation is an interchange. <bookmark mark='s'/> We write it with the letter tau and, below it, in square brackets, <bookmark mark='c'/> the indices of the two columns, joined by two arrows.""")) as tracker:
            self.play(FadeIn(nombre), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(p["tau"]), run_time=0.4)
            self.play(FadeIn(p["corchetes"]), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(FadeIn(p["i"]), FadeIn(p["j"]), run_time=0.4)
            self.play(FadeIn(p["flechas"]), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Como transforma las columnas, va como subíndice a la derecha de la matriz. <bookmark mark='e'/> Así, la matriz con su subíndice es igual a la matriz transformada.""",
                                    """Since it operates on the columns, it goes as a subscript on the right of the matrix. <bookmark mark='e'/> So the matrix with its subscript is equal to the transformed matrix.""")) as tracker:
            antes = destaca(self, [op], factor=1.3)
            self.wait_until_bookmark("e")
            suelta(self, [op], antes, run_time=0.2)
            self.play(FadeOut(flecha), FadeIn(ig), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Con cuatro transformaciones elementales", "With four elementary operations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        i, j = IN
        pasos = pasos_intercambio(i, j)
        estados = [A_COLS]
        for ps in pasos:
            estados.append(aplica(estados[-1], ps))
        assert estados[-1] == intercambia(A_COLS, i, j)   # los cuatro pasos hacen el intercambio
        y0 = 0.6
        A = pinta(matriz(A_COLS), {i-1: COLOR_V1, j-1: COLOR_V2}).move_to([0, y0, 0])
        ops = subindices(A, [tau_paso(ps, 40) for ps in pasos])
        ig = tx("=").next_to(ops[-1], RIGHT, buff=0.35).set_y(y0)
        Ms = [matriz(e) for e in estados]
        ancha = max(Ms, key=lambda M: M.width)
        ancha.next_to(ig, RIGHT, buff=0.35).set_y(y0)
        VGroup(A, *ops, ig, ancha).set_x(0)
        ancla = ancha.get_columns()[1].get_center()
        for M in Ms:   # la columna central no cambia: siempre en el mismo sitio
            M.shift(ancla - M.get_columns()[1].get_center())
        for M, colores in zip(Ms, ({i-1: COLOR_V1, j-1: COLOR_V2}, {i-1: COLOR_V1}, {}, {j-1: COLOR_V1}, {i-1: COLOR_V2, j-1: COLOR_V1})):
            pinta(M, colores)
        y_t = min(o.get_bottom()[1] for o in ops) - 0.35
        tipos = [rotulo("Tipo I", "Type I", 28).move_to([o.get_x(), y_t, 0]) for o in ops[:3]] + [
            rotulo("Tipo II", "Type II", 28).move_to([ops[3].get_x(), y_t, 0])]
        br = Ms[0].get_brackets().copy()
        cur = [c.copy() for c in Ms[0].get_columns()]   # las columnas en pantalla de la matriz que va cambiando
        
        with self.voiceover(text=tr("""El intercambio no es un tipo nuevo de transformación elemental. Podemos conseguirlo con cuatro transformaciones elementales, aplicadas una detrás de otra. Las escribiremos como subíndices de la matriz, <bookmark mark='c'/> y a su derecha veremos la matriz transformada.""",
                                    """The interchange is not a new type of elementary operation. We can get it with four elementary operations, applied one after another. We will write them as subscripts of the matrix, <bookmark mark='c'/> and on its right we will see the transformed matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(br), *[TransformFromCopy(a, b, path_arc=-PI/6) for a, b in zip(A.get_columns(), cur)], run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Primero sumamos <bookmark mark='a'/> la primera columna <bookmark mark='b'/> a la tercera.""",
                                    """First we add <bookmark mark='a'/> the first column <bookmark mark='b'/> to the third.""")) as tracker:
            paso_num(self, ops[0], Ms[0], Ms[1], cur, br, i-1, j-1, con=[ig])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Después restamos <bookmark mark='a'/> la tercera columna <bookmark mark='b'/> a la primera, que es sumarle menos una vez la tercera. <bookmark mark='c'/> Ahora la primera columna es el opuesto de la tercera columna original.""",
                                    """Then we subtract <bookmark mark='a'/> the third column <bookmark mark='b'/> from the first, which is adding minus one times the third. <bookmark mark='c'/> Now the first column is the opposite of the original third column.""")) as tracker:
            paso_num(self, ops[1], Ms[1], Ms[2], cur, br, j-1, i-1)
            self.wait_until_bookmark("c")
            senal = [cur[i-1], A.get_columns()[j-1]]; antes = destaca(self, senal, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, senal, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Volvemos a sumar <bookmark mark='a'/> la primera columna <bookmark mark='b'/> a la tercera. <bookmark mark='c'/> En el tercer lugar queda la primera columna original.""",
                                    """We add <bookmark mark='a'/> the first column <bookmark mark='b'/> to the third once more. <bookmark mark='c'/> The original first column is now in third place.""")) as tracker:
            paso_num(self, ops[2], Ms[2], Ms[3], cur, br, i-1, j-1)
            self.wait_until_bookmark("c")
            senal = [cur[j-1], A.get_columns()[i-1]]; antes = destaca(self, senal, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, senal, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por último, multiplicamos <bookmark mark='a'/> la primera columna <bookmark mark='b'/> por menos uno, <bookmark mark='c'/> y en el primer lugar queda la tercera columna original.""",
                                    """Finally, we multiply <bookmark mark='a'/> the first column <bookmark mark='b'/> by minus one, <bookmark mark='c'/> and the original third column ends up in first place.""")) as tracker:
            paso_num(self, ops[3], Ms[3], Ms[4], cur, br, None, i-1)
            self.wait_until_bookmark("c")
            senal = [cur[i-1], A.get_columns()[j-1]]; antes = destaca(self, senal, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, senal, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las dos columnas han intercambiado sus posiciones. <bookmark mark='t'/> Hemos usado tres transformaciones de Tipo uno <bookmark mark='u'/> y una de Tipo dos.""",
                                    """The two columns have traded places. <bookmark mark='t'/> We have used three operations of Type one <bookmark mark='u'/> and one of Type two.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(*[FadeIn(t) for t in tipos[:3]], run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(tipos[3]), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Con cualquier matriz", "With any matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        pasos = pasos_intercambio("i", "j")
        xo, xi, xj = -4.9, -1.0, 3.2
        ys = [1.75, 0.9, 0.05, -0.8, -1.65]
        hi = rotulo("columna $i$", "column $i$", 32).move_to([xi, 2.55, 0])
        hj = rotulo("columna $j$", "column $j$", 32).move_to([xj, 2.55, 0])
        ops = [tau_paso(ps, 36).move_to([xo, y, 0]) for ps, y in zip(pasos, ys[1:])]
        VI, VJ = r"\VectC{A}{i}", r"\VectC{A}{j}"
        ki, kj = lambda k0: kv(k0, COLOR_V1), lambda k0: kv(k0, COLOR_V2)
        R0i, R0j = celda(VI, ki(0), 3, xi, ys[0]), celda(VJ, kj(0), 3, xj, ys[0])
        R1i, R1j = celda(VI, ki(0), 3, xi, ys[1]), celda(VI + "+" + VJ, {**ki(0), **kj(4)}, 7, xj, ys[1])
        I2 = celda(VI + r"-\big(" + VI + "+" + VJ + r"\big)", {**ki(0), **ki(5), **kj(9)}, 13, xi, ys[2])   # la cuenta del paso 2
        R2i, R2j = celda("-" + VJ, kj(1), 4, xi, ys[2]), celda(VI + "+" + VJ, {**ki(0), **kj(4)}, 7, xj, ys[2])
        I3 = celda(VI + "+" + VJ + "-" + VJ, {**ki(0), **kj(4), **kj(8)}, 11, xj, ys[3])                    # la cuenta del paso 3
        R3i, R3j = celda("-" + VJ, kj(1), 4, xi, ys[3]), celda(VI, ki(0), 3, xj, ys[3])
        R4i, R4j = celda(VJ, kj(0), 3, xi, ys[4]), celda(VI, ki(0), 3, xj, ys[4])
        SEQ = colorea(tx(t_Min("i", "j") + r"=\TrC[" + "".join(t_su(*ps) if len(ps) == 3 else t_pr(*ps) for ps in pasos) + r"]{\Mat{A}}", font_size=52),
                      {0: COLOR_MA, **k_tau3(1), 8: COLOR_MA, **k_tau(9), **k_tau(18, 2), **k_tau(28), **k_tau2(37, 2)}, 45)
        SEQ.move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Estos cuatro pasos intercambian dos columnas de cualquier matriz. Para demostrarlo, sigamos las dos columnas que cambian: <bookmark mark='a'/> la columna i-ésima <bookmark mark='b'/> y la columna j-ésima.""",
                                    """These four steps interchange two columns of any matrix. To prove it, let us follow the two columns that change: <bookmark mark='a'/> the i-th column <bookmark mark='b'/> and the j-th column.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(hi), FadeIn(R0i), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(hj), FadeIn(R0j), run_time=0.5)
        self.wait(0.8)
        
        # paso 1: la columna de la izquierda se suma a la de la derecha
        with self.voiceover(text=tr("""Primero sumamos <bookmark mark='a'/> la columna de la izquierda a la de la derecha.""",
                                    """First we add <bookmark mark='a'/> the left one to the right one.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[0]), run_time=0.4)
            self.play(TransformFromCopy(R0i[0], R1i[0]), *[TransformFromCopy(R0j[0][k], R1j[0][4+k]) for k in range(3)], run_time=0.7)
            self.play(*[TransformFromCopy(R0i[0][k], R1j[0][k]) for k in range(3)], FadeIn(R1j[0][3]), run_time=0.8)
        self.wait(0.8)
        
        # paso 2: la cuenta y, cuando la voz lo dice, la columna i-ésima se cancela
        with self.voiceover(text=tr("""Después restamos <bookmark mark='a'/> la de la derecha a la de la izquierda. <bookmark mark='b'/> La columna i-ésima se cancela, y queda el opuesto de la columna j-ésima.""",
                                    """Then we subtract <bookmark mark='a'/> the right one from the left one. <bookmark mark='b'/> The i-th column cancels, and we are left with the opposite of the j-th column.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[1]), run_time=0.4)
            self.play(TransformFromCopy(R1j[0], R2j[0]), *[TransformFromCopy(R1i[0][k], I2[0][k]) for k in range(3)],
                      *[TransformFromCopy(R1j[0][k], I2[0][5+k]) for k in range(7)], *[FadeIn(I2[0][k]) for k in (3, 4, 12)], run_time=1.1)
            self.wait_until_bookmark("b")
            self.play(*[FadeOut(I2[0][k]) for k in (0, 1, 2, 4, 5, 6, 7, 8, 12)], run_time=0.6)
            self.play(ReplacementTransform(I2[0][3], R2i[0][0]), *[ReplacementTransform(I2[0][9+k], R2i[0][1+k]) for k in range(3)], run_time=0.6)
        self.wait(0.8)
        
        # paso 3: la cuenta y la cancelación de la columna j-ésima
        with self.voiceover(text=tr("""Volvemos a sumar <bookmark mark='a'/> la de la izquierda a la de la derecha. <bookmark mark='b'/> Ahora se cancela la columna j-ésima.""",
                                    """We add <bookmark mark='a'/> the left one to the right one once more. <bookmark mark='b'/> Now the j-th column cancels.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[2]), run_time=0.4)
            self.play(TransformFromCopy(R2i[0], R3i[0]), *[TransformFromCopy(R2j[0][k], I3[0][k]) for k in range(7)],
                      *[TransformFromCopy(R2i[0][k], I3[0][7+k]) for k in range(4)], run_time=1.1)
            self.wait_until_bookmark("b")
            self.play(*[FadeOut(I3[0][k]) for k in range(3, 11)], run_time=0.6)
            self.play(*[ReplacementTransform(I3[0][k], R3j[0][k]) for k in range(3)], run_time=0.6)
        self.wait(0.8)
        
        # paso 4: el signo menos desaparece
        with self.voiceover(text=tr("""Por último, multiplicamos <bookmark mark='a'/> la de la izquierda por menos uno.""",
                                    """Finally, we multiply <bookmark mark='a'/> the left one by minus one.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[3]), run_time=0.4)
            self.play(TransformFromCopy(R3j[0], R4j[0]), *[TransformFromCopy(R3i[0][1+k], R4i[0][k]) for k in range(3)], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos columnas han intercambiado sus posiciones, y las demás columnas de la matriz no han cambiado.""",
                                    """The two columns have traded places, and the other columns of the matrix have not changed.""")) as tracker:
            extremos = [R0i, R0j, R4i, R4j]; antes = destaca(self, extremos, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el intercambio <bookmark mark='s'/> es una secuencia de cuatro transformaciones elementales: tres de Tipo uno, y una de Tipo dos que multiplica por menos uno.""",
                                    """So the interchange <bookmark mark='s'/> is a sequence of four elementary operations: three of Type one, and one of Type two that multiplies by minus one.""")) as tracker:
            self.play(FadeIn(SEQ[0][:7]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SEQ[0][7:]), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matrices de intercambio", "Interchange matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p_, q_ = 1, 2
        I3, E = matriz(identidad(3), escala=0.7), matriz(intercambia(identidad(3), p_, q_), escala=0.7)
        op, ig = tau_in(p_, q_, font_size=40), tx("=")
        I3.move_to([0, 1.6, 0]); subindice(I3, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(I3.get_y())
        E.next_to(ig, RIGHT, buff=0.35).set_y(I3.get_y())
        VGroup(I3, op, ig, E).set_x(-1.3)
        G = elem_in("i", "j", font_size=72).move_to([5.3, 1.6, 0])
        defi = rotulo2(("Matriz de intercambio: la que se obtiene al intercambiar", "dos columnas de una matriz identidad"),
                       ("Interchange matrix: the one we get by interchanging", "two columns of an identity matrix"), 34, COLOR_TAU).move_to([0, -0.35, 0])
        SIM = colorea(tx(r"\Transp{\Mint{i}{j}}=\Mint{i}{j}", font_size=52), {1: COLOR_TAU, **k_tau3(2), 11: COLOR_TAU, **k_tau3(12)}, 18)
        SIM.move_to([0, -1.65, 0])
        ps = pasos_intercambio("i", "j")
        PROD = colorea(tx(r"\Mint{i}{j}=" + "".join(t_Msu(*x, "I", "pE") if len(x) == 3 else t_Mpr(*x, "I", "pE") for x in ps), font_size=44),
                       {0: COLOR_TAU, **k_tau3(1), 9: COLOR_TAU, **k_tau(10), 21: COLOR_TAU, **k_tau(22, 2), 34: COLOR_TAU, **k_tau(35),
                        46: COLOR_TAU, **k_tau2(47, 2)}, 56)
        PROD.move_to([0, -3.0, 0])
        u1, u2 = E.get_rows()[p_-1][q_-1], E.get_rows()[q_-1][p_-1]   # los dos unos de fuera de la diagonal
        d0, d1 = E.get_rows()[0][0].get_center(), E.get_rows()[2][2].get_center()
        diag = DashedLine(d0 + 0.35*(d0 - d1)/np.linalg.norm(d0 - d1), d1 + 0.35*(d1 - d0)/np.linalg.norm(d0 - d1), color=GRAY_B, stroke_width=2)
        
        with self.voiceover(text=tr("""Tomemos una matriz identidad, <bookmark mark='a'/> e intercambiemos sus dos primeras columnas.""",
                                    """Take an identity matrix, <bookmark mark='a'/> and let us interchange its first two columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I3), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(op), FadeIn(ig), FadeIn(E.get_brackets()), run_time=0.6)
            self.play(*viaja_columna(I3, p_-1, E, q_-1, arco=-PI/4), *viaja_columna(I3, q_-1, E, p_-1, arco=-PI/4),
                      *viaja_columna(I3, 2, E, 2), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es una matriz de intercambio. <bookmark mark='n'/> La escribimos con la letra de la identidad, y el intercambio como subíndice.""",
                                    """The result is an interchange matrix. <bookmark mark='n'/> We write it with the letter of the identity, and the interchange as a subscript.""")) as tracker:
            self.play(FadeIn(defi), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(G), run_time=0.6)
        self.wait(1.0)
        
        # simétrica: los dos unos de fuera de la diagonal están en posiciones simétricas
        with self.voiceover(text=tr("""Toda matriz de intercambio es simétrica. <bookmark mark='a'/> Fuera de la diagonal solo tiene dos unos, <bookmark mark='b'/> en posiciones simétricas. <bookmark mark='c'/> Al transponer la matriz, los dos unos intercambian sus posiciones, y la matriz no cambia.""",
                                    """Every interchange matrix is symmetric. <bookmark mark='a'/> Off the diagonal it has only two ones, <bookmark mark='b'/> in symmetric positions. <bookmark mark='c'/> When we transpose the matrix, the two ones trade places, and the matrix does not change.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(u1.animate.set_color(COLOR_ESCALAR).scale(1.3), u2.animate.set_color(COLOR_ESCALAR).scale(1.3), run_time=0.3)
            self.wait_until_bookmark("b")
            self.play(Create(diag), run_time=0.5)
            self.wait_until_bookmark("c")
            c1, c2 = u1.get_center(), u2.get_center()
            self.play(u1.animate(path_arc=PI/2).move_to(c2), u2.animate(path_arc=PI/2).move_to(c1), run_time=1.3)
            self.play(FadeIn(SIM), run_time=0.6)
        self.wait(1.0)
        
        # producto de cuatro matrices elementales
        with self.voiceover(text=tr("""El intercambio es una secuencia de cuatro transformaciones elementales, y aplicar una secuencia es multiplicar por sus matrices elementales, en el mismo orden. <bookmark mark='p'/> Por tanto, una matriz de intercambio es un producto de cuatro matrices elementales.""",
                                    """The interchange is a sequence of four elementary operations, and applying a sequence means multiplying by its elementary matrices, in the same order. <bookmark mark='p'/> Therefore, an interchange matrix is a product of four elementary matrices.""")) as tracker:
            self.play(FadeOut(diag), u1.animate.set_color(WHITE).scale(1/1.3), u2.animate.set_color(WHITE).scale(1/1.3), run_time=0.4)
            self.play(FadeIn(PROD[0][:7]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(PROD[0][7:]), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Intercambiar columnas es multiplicar", "Interchanging columns is multiplying"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        i, j = IN
        A = pinta(matriz(A_COLS, escala=0.7), {i-1: COLOR_V1, j-1: COLOR_V2})
        Em = matriz(intercambia(identidad(3), i, j), escala=0.7)
        T = pinta(matriz(intercambia(A_COLS, i, j), escala=0.7), {i-1: COLOR_V2, j-1: COLOR_V1})
        ig = tx("=")
        en_fila([A, Em, ig, T], 0.9, [0.25, 0.35, 0.35])
        lE = elem_in(i, j, font_size=44).next_to(Em, DOWN, buff=0.25)
        lA = tx(r"\Mat{A}", COLOR_MA, 44).next_to(A, DOWN, buff=0.25); lA.shift([0, lE[0][0].get_y() - lA.get_y(), 0])
        origen = [j-1, 1, i-1]   # la columna de la identidad (y de A) que hay en cada posición de la matriz de intercambio
        cI = [colorea(tx(rf"\VectC{{I}}{{{c+1}}}", font_size=32), {}, 3).set_color(COLOR_TAU).next_to(Em.get_columns()[k], UP, buff=0.3)
              for k, c in enumerate(origen)]
        # con letras
        EE = enunciado_in(56).move_to([-2.0, 2.0, 0])
        cond = colorea(tx(r"\Mat{A}\in\R[m\times n],\quad \Mat{I}\in\R[n\times n]", GRAY_A, 32), {0: COLOR_MA}, 13)
        cond.next_to(EE, RIGHT, buff=0.8)
        fs = 48
        K0 = colorea(tx(col_in("A", "i"), font_size=fs), {1: COLOR_MA, **k_tau3(2)}, 11)
        K1 = colorea(tx(r"=\VectC{A}{j}", font_size=fs), {1: COLOR_MA}, 4)
        K2 = colorea(tx(r"=\Mat{A}\VectCpE{I}{j}", font_size=fs), {1: COLOR_MA}, 7)
        K3 = colorea(tx(r"=\Mat{A}" + col_in("I", "i"), font_size=fs), {1: COLOR_MA, 3: COLOR_TAU, **k_tau3(4)}, 13)
        en_linea([K0, K1, K2, K3], y=0.2, buff=0.5)
        S1 = rotulo("intercambio", "interchange", 30).move_to([K1.get_x() + 0.2, -1.0, 0])
        S2 = regla_AI(30).move_to([K2.get_x() + 0.2, -1.0, 0])
        S3 = colorea(tx(col_in("I", "i") + r"=\VectC{I}{j}", font_size=30), {1: COLOR_TAU, **k_tau3(2)}, 15).move_to([K3.get_x() + 0.2, -1.0, 0])
        S4 = rotulo("definición del producto de matrices", "definition of the product of matrices").move_to([K3.get_x(), -2.2, 0])
        
        with self.voiceover(text=tr("""Multipliquemos la matriz del principio <bookmark mark='a'/> por la matriz de intercambio de las columnas primera y tercera.""",
                                    """Let us multiply the matrix from the beginning <bookmark mark='a'/> by the interchange matrix of the first and third columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(Em), FadeIn(lE), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(T.get_brackets()), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna del producto es la primera matriz por una columna de la segunda. Y las columnas de la matriz de intercambio son columnas de la identidad: <bookmark mark='b'/> la tercera, <bookmark mark='c'/> la segunda <bookmark mark='d'/> y la primera.""",
                                    """Each column of the product is the first matrix times a column of the second. And the columns of the interchange matrix are columns of the identity: <bookmark mark='b'/> the third, <bookmark mark='c'/> the second <bookmark mark='d'/> and the first.""")) as tracker:
            recorre(self, [VGroup(franja_columna(Em, c, COLOR_TAU), franja_columna(T, c, COLOR_TAU)) for c in range(3)], pausa=0.3)
            fr = None
            for k, marca in enumerate("bcd"):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(Em, k, COLOR_TAU)
                self.play(FadeIn(nueva) if fr is None else ReplacementTransform(fr, nueva), FadeIn(cI[k]), run_time=0.35)
                fr = nueva
            self.wait(max(0.5, tracker.get_remaining_duration()))
            self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz por una columna de la identidad da la columna correspondiente de la matriz. Así que el producto tiene <bookmark mark='b'/> la tercera columna de la matriz, <bookmark mark='c'/> la segunda <bookmark mark='d'/> y la primera: es la matriz con las dos columnas intercambiadas.""",
                                    """A matrix times a column of the identity gives the corresponding column of the matrix. So the product has <bookmark mark='b'/> the third column of the matrix, <bookmark mark='c'/> the second <bookmark mark='d'/> and the first: it is the matrix with the two columns interchanged.""")) as tracker:
            for k, marca in enumerate("bcd"):
                self.wait_until_bookmark(marca)
                fE, fA = franja_columna(Em, k, COLOR_TAU), franja_columna(A, origen[k], COLOR_TAU)
                self.play(FadeIn(fE), FadeIn(fA), run_time=0.25)
                self.play(*viaja_columna(A, origen[k], T, k), run_time=0.7)
                self.play(FadeOut(fE), FadeOut(fA), run_time=0.2)
        self.wait(1.2)
        
        # el ejemplo se va; el enunciado con letras
        self.play(*[FadeOut(x) for x in (A, lA, Em, lE, ig, T, *cI)], run_time=0.6)
        with self.voiceover(text=tr("""Intercambiar dos columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicarla, por la derecha, <bookmark mark='e'/> por la matriz de intercambio.""",
                                    """Interchanging two columns of a matrix <bookmark mark='i'/> gives the same as multiplying it, on the right, <bookmark mark='e'/> by the interchange matrix.""")) as tracker:
            self.play(FadeIn(EE[0][:7]), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EE[0][7:9]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][9:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        # primer paso: en la posición i, el intercambio pone la columna j (el índice j viaja desde los detalles)
        with self.voiceover(text=tr("""Vamos a demostrarlo, columna a columna. <bookmark mark='a'/> La columna i-ésima de la matriz transformada <bookmark mark='b'/> es la columna j-ésima de la matriz original.""",
                                    """Let us prove it, column by column. <bookmark mark='a'/> The i-th column of the transformed matrix <bookmark mark='b'/> is the j-th column of the original matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(K0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(*baja(K0, K1, copias=((1, 1), (9, 2)), viajan=((6, 3),)), FadeIn(S1), run_time=1.0)
        self.wait(0.6)
        
        # segundo paso: esa columna es A por una columna de la identidad
        with self.voiceover(text=tr("""Ya vimos que una matriz por una columna de la identidad da la columna correspondiente de la matriz. <bookmark mark='c'/> Así que podemos escribirla como uno de esos productos.""",
                                    """We already saw that a matrix times a column of the identity gives the corresponding column of the matrix. <bookmark mark='c'/> So we can write it as one of those products.""")) as tracker:
            self.play(FadeIn(S2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(K1, K2, copias=((1, 1), (2, 4), (3, 5)), aparecen=(2, 3, 6)), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: esa columna de la identidad es la columna i de la matriz de intercambio
        with self.voiceover(text=tr("""Y esa columna de la identidad <bookmark mark='d'/> es la columna i-ésima de la matriz de intercambio.""",
                                    """And that column of the identity <bookmark mark='d'/> is the i-th column of the interchange matrix.""")) as tracker:
            self.play(FadeIn(S3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(K2, K3, copias=((1, 1), (2, 2), (3, 3), (6, 10), (4, 11)), viajan=((5, 8),), aparecen=(4, 5, 6, 7, 9, 12)), run_time=1.1)
        self.wait(0.6)
        
        # cuarto paso, sin línea nueva: A por una columna de la matriz de intercambio es una columna del producto
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='g'/> hemos llegado a la columna i-ésima del producto.""",
                                    """By the definition of the product of matrices, <bookmark mark='g'/> we have reached the i-th column of the product.""")) as tracker:
            self.play(FadeIn(S4), run_time=0.5)
            self.wait_until_bookmark("g")
            prod, sel = VGroup(*K3[0][1:11]), VGroup(*K3[0][11:])
            antes = destaca(self, [prod], atenua=[sel], factor=1.12)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [prod, sel], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la columna j-ésima ocurre lo mismo, y las demás columnas no cambian. <bookmark mark='x'/> Así pues, las dos matrices son iguales columna a columna.""",
                                    """The same happens with the j-th column, and the other columns do not change. <bookmark mark='x'/> So the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(Create(marco(EE)), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos veces el mismo intercambio", "The same interchange twice"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p_, q_ = 1, 2
        E1, E2 = [matriz(intercambia(identidad(3), p_, q_), escala=0.7) for _ in range(2)]
        R, ig = matriz(identidad(3), escala=0.7), tx("=")
        en_fila([E1, E2, ig, R], 1.3, [0.25, 0.35, 0.35])
        CU = colorea(tx(t_Min("i", "j", "I", "pE")*2 + r"=\Mat{I}", font_size=64), {1: COLOR_TAU, **k_tau3(2), 10: COLOR_TAU, **k_tau3(11)}, 20)
        CU.move_to([0, -1.4, 0])
        
        with self.voiceover(text=tr("""Multipliquemos una matriz de intercambio <bookmark mark='a'/> por ella misma.""",
                                    """Let us multiply an interchange matrix <bookmark mark='a'/> by itself.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E1), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(E2), FadeIn(ig), FadeIn(R.get_brackets()), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Calcule este producto.", "Calculate this product."),
                               invitacion_voz=tr("Pause el vídeo e intente calcular este producto.",
                                                 "Pause the video and try to calculate this product."))
        
        with self.voiceover(text=tr("""Multiplicar por la derecha por una matriz de intercambio intercambia dos columnas. <bookmark mark='b'/> Así que las dos primeras columnas de la matriz de la izquierda vuelven a su sitio, <bookmark mark='c'/> y obtenemos la matriz identidad.""",
                                    """Multiplying on the right by an interchange matrix interchanges two columns. <bookmark mark='b'/> So the first two columns of the matrix on the left go back to their places, <bookmark mark='c'/> and we get the identity matrix.""")) as tracker:
            f1, f2 = franja_columna(E1, p_-1, COLOR_TAU), franja_columna(E1, q_-1, COLOR_TAU)
            self.play(FadeIn(f1), FadeIn(f2), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(*viaja_columna(E1, p_-1, R, q_-1, arco=-PI/4), *viaja_columna(E1, q_-1, R, p_-1, arco=-PI/4), run_time=1.3)
            self.wait_until_bookmark("c")
            self.play(FadeOut(f1), FadeOut(f2), *viaja_columna(E1, 2, R, 2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el cuadrado de una matriz de intercambio <bookmark mark='f'/> es la matriz identidad.""",
                                    """So the square of an interchange matrix <bookmark mark='f'/> is the identity matrix.""")) as tracker:
            self.play(FadeIn(CU[0][:18]), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(CU[0][18:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Permutaciones", "Permutations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        C3 = [COLOR_A, COLOR_B, COLOR_V2]       # un color por columna de la identidad
        orden = [[0, 1, 2], [2, 1, 0], [1, 2, 0]]   # la columna de la identidad que hay en cada posición, en cada estado
        e0 = identidad(3); e1 = intercambia(e0, 1, 3); e2 = intercambia(e1, 1, 2)
        assert e2 == [e0[k] for k in orden[2]]
        M0, M1, M2 = [pinta(matriz(e, escala=0.62, h_buff=1.0), {k: C3[c] for k, c in enumerate(o)}) for e, o in zip((e0, e1, e2), orden)]
        fl1, fl2 = flecha_tau(t_in(1, 3), k_tau3(0), 6, 52), flecha_tau(t_in(1, 2), k_tau3(0), 6, 52)
        esquema([M0, fl1, M1, fl2, M2], 1.6, buff=0.3)
        r1 = rotulo("Permutación: una secuencia de intercambios", "Permutation: a sequence of interchanges", 32, COLOR_TAU)
        r2 = rotulo("Matriz de permutación: la que resulta al aplicarla a una matriz identidad",
                    "Permutation matrix: the one we get by applying it to an identity matrix", 32, COLOR_TAU)
        VGroup(r1, r2).arrange(DOWN, buff=0.18).move_to([-0.9, 0.1, 0])
        MPn = elem_per(72).move_to([5.9, 0.1, 0])
        P = colorea(tx(r"\TrC[" + t_in(1, 3) + t_in(1, 2) + r"]{\Mat{I}}=" + t_Min(1, 3, "I", "pE") + t_Min(1, 2, "I", "pE"), font_size=52),
                    {0: COLOR_TAU, **k_tau3(1), **k_tau3(7), 15: COLOR_TAU, **k_tau3(16), 24: COLOR_TAU, **k_tau3(25)}, 32)
        P.move_to([0, -1.55, 0])
        PA = colorea(tx(r"\PC{\Mat{A}}=\Mat{A}\parentesis{\MP}", font_size=52),
                     {0: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 3, 4, 8, 9, 10, 11, 12)}, 6: COLOR_MA}, 14)
        PA.move_to([0, -3.0, 0])
        
        def viajan(Mo, Md, oo, od):
            """Cada columna de la matriz Mo viaja a su lugar en la matriz Md (en arco si cambia de lugar)."""
            return [x for k, c in enumerate(oo) for x in viaja_columna(Mo, k, Md, od.index(c), arco=0 if od.index(c) == k else -PI/4)]
        
        with self.voiceover(text=tr("""Con varios intercambios, uno detrás de otro, podemos reordenar las columnas de una matriz. <bookmark mark='a'/> En esta matriz identidad, <bookmark mark='b'/> intercambiamos las columnas primera y tercera, <bookmark mark='c'/> y después, las columnas primera y segunda.""",
                                    """With several interchanges, one after another, we can reorder the columns of a matrix. <bookmark mark='a'/> In this identity matrix, <bookmark mark='b'/> we interchange the first and third columns, <bookmark mark='c'/> and then the first and second columns.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fl1), FadeIn(M1.get_brackets()), run_time=0.5)
            self.play(*viajan(M0, M1, orden[0], orden[1]), run_time=1.1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(fl2), FadeIn(M2.get_brackets()), run_time=0.5)
            self.play(*viajan(M1, M2, orden[1], orden[2]), run_time=1.1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una secuencia de intercambios es una permutación. <bookmark mark='m'/> Y la matriz que resulta al aplicarla a una matriz identidad es una matriz de permutación.""",
                                    """A sequence of interchanges is a permutation. <bookmark mark='m'/> And the matrix we get by applying it to an identity matrix is a permutation matrix.""")) as tracker:
            self.play(FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("m")
            mm = marco(M2, COLOR_TAU)
            self.play(FadeIn(r2), Create(mm), run_time=0.7)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            self.play(FadeOut(mm), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La escribimos <bookmark mark='n'/> con una ese mayúscula gótica bajo la letra tau.""",
                                    """We write it <bookmark mark='n'/> with a capital Gothic S below the letter tau.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(MPn), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada intercambio equivale a multiplicar por una matriz de intercambio. <bookmark mark='p'/> Así que toda matriz de permutación es un producto de matrices de intercambio.""",
                                    """Each interchange amounts to multiplying by an interchange matrix. <bookmark mark='p'/> So every permutation matrix is a product of interchange matrices.""")) as tracker:
            self.play(FadeIn(P[0][:13]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(P[0][13:]), run_time=0.8)
        self.wait(1.0)
        
        # no es simétrica: un uno en la fila 1 y columna 3, un cero en la fila 3 y columna 1
        with self.voiceover(text=tr("""Las matrices de intercambio son simétricas, pero una matriz de permutación puede no serlo. <bookmark mark='a'/> Esta tiene un uno en la primera fila y la tercera columna, <bookmark mark='b'/> y un cero en la tercera fila y la primera columna.""",
                                    """Interchange matrices are symmetric, but a permutation matrix may not be. <bookmark mark='a'/> This one has a one in the first row and third column, <bookmark mark='b'/> and a zero in the third row and first column.""")) as tracker:
            self.wait_until_bookmark("a")
            m1 = marco(M2.get_rows()[0][2], buff=0.1)
            self.play(Create(m1), run_time=0.4)
            self.wait_until_bookmark("b")
            m2 = marco(M2.get_rows()[2][0], buff=0.1)
            self.play(Create(m2), run_time=0.4)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y multiplicar una matriz, por la derecha, por una matriz de permutación <bookmark mark='r'/> reordena sus columnas del mismo modo.""",
                                    """And multiplying a matrix, on the right, by a permutation matrix <bookmark mark='r'/> reorders its columns in the same way.""")) as tracker:
            self.play(FadeOut(m1), FadeOut(m2), FadeIn(PA[0][6:]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(PA[0][:6]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        O = tau_in("i", "j", font_size=72)
        t1 = rotulo("Intercambio: tres transformaciones de Tipo I y una de Tipo II", "Interchange: three operations of Type I and one of Type II", 34)
        fila([O, t1], buff=0.6).move_to([0, 2.2, 0])
        Mi = elem_in("i", "j", font_size=64)
        t2 = rotulo("Matriz de intercambio: simétrica; su cuadrado es la identidad", "Interchange matrix: symmetric; its square is the identity", 34)
        fila([Mi, t2], buff=0.6).move_to([0, 0.75, 0])
        EE = enunciado_in(60).move_to([0, -0.8, 0])
        MPm = elem_per(64)
        t4 = rotulo("Matriz de permutación: producto de matrices de intercambio", "Permutation matrix: a product of interchange matrices", 34)
        fila([MPm, t4], buff=0.6).move_to([0, -2.5, 0])
        
        with self.voiceover(text=tr("""Resumamos. El intercambio de dos columnas <bookmark mark='t'/> es una secuencia de tres transformaciones elementales de Tipo uno y una de Tipo dos.""",
                                    """Let us sum up. The interchange of two columns <bookmark mark='t'/> is a sequence of three elementary operations of Type one and one of Type two.""")) as tracker:
            self.play(Write(cabecera), FadeIn(O), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarlo a una matriz identidad <bookmark mark='m'/> obtenemos una matriz de intercambio. Es simétrica, y su cuadrado es la matriz identidad.""",
                                    """When we apply it to an identity matrix <bookmark mark='m'/> we get an interchange matrix. It is symmetric, and its square is the identity matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(Mi), FadeIn(t2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Intercambiar dos columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por la matriz de intercambio.""",
                                    """Interchanging two columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by the interchange matrix.""")) as tracker:
            self.play(FadeIn(EE[0][:7]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][7:]), run_time=0.6)
            self.play(Create(marco(EE)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una secuencia de intercambios es una permutación. <bookmark mark='p'/> Su matriz de permutación es un producto de matrices de intercambio.""",
                                    """And a sequence of interchanges is a permutation. <bookmark mark='p'/> Its permutation matrix is a product of interchange matrices.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(MPm), FadeIn(t4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos las transformaciones elementales para simplificar una matriz, con el método de eliminación.""",
                                    """In the next video we will use elementary operations to simplify a matrix, with the method of elimination.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L04_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L04_V05_E01_Intercambio(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        i, j = IN
        A, T = matriz(A_COLS), matriz(intercambia(A_COLS, i, j))
        pinta(A, {i-1: COLOR_V1, j-1: COLOR_V2}); pinta(T, {i-1: COLOR_V2, j-1: COLOR_V1})
        op = tau_in(i, j, font_size=44); p = partes_tau3(op)
        ig, flecha = tx("="), tx(r"\longrightarrow")
        A.move_to([0, 0.9, 0]); subindice(A, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(A.get_y())
        T.next_to(ig, RIGHT, buff=0.35).set_y(A.get_y())
        VGroup(A, op, ig, T).set_x(0)
        flecha.move_to(ig)
        lA = tx(r"\Mat{A}", COLOR_MA, 40).next_to(A, DOWN, buff=0.22)
        nombre = rotulo("Intercambio: dos columnas cambian de posición entre sí",
                        "Interchange: two columns trade places", 38, COLOR_TAU).move_to([0, -2.0, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos el intercambio de dos columnas de una matriz. Veremos que es una secuencia de transformaciones elementales, y conoceremos las matrices de intercambio y las matrices de permutación.""",
                                    """In this video we will see the interchange of two columns of a matrix. We will see that it is a sequence of elementary operations, and we will meet interchange matrices and permutation matrices.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos esta matriz, <bookmark mark='p'/> e intercambiemos su primera columna <bookmark mark='t'/> y su tercera columna.""",
                                    """Take this matrix, <bookmark mark='p'/> and let us interchange its first column <bookmark mark='t'/> and its third column.""")) as tracker:
            self.play(FadeIn(A), FadeIn(lA), run_time=0.8)
            self.wait_until_bookmark("p")
            f1 = franja_columna(A, i-1, COLOR_V1)
            self.play(FadeIn(f1), run_time=0.3)
            self.wait_until_bookmark("t")
            f3 = franja_columna(A, j-1, COLOR_V2)
            self.play(FadeIn(f3), run_time=0.3)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""La primera columna pasa al tercer lugar, <bookmark mark='b'/> la tercera pasa al primero, <bookmark mark='n'/> y la segunda no cambia.""",
                                    """The first column moves to third place, <bookmark mark='b'/> the third moves to first place, <bookmark mark='n'/> and the second does not change.""")) as tracker:
            self.play(FadeIn(flecha), FadeIn(T.get_brackets()), run_time=0.4)
            self.play(*viaja_columna(A, i-1, T, j-1, arco=-PI/4), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(*viaja_columna(A, j-1, T, i-1, arco=-PI/4), run_time=1.0)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f1), FadeOut(f3), *viaja_columna(A, 1, T, 1), run_time=0.8)
        self.wait(0.8)
        
        # el nombre y la notación: tau y, debajo, los dos índices unidos por dos flechas
        with self.voiceover(text=tr("""Esta operación es un intercambio. <bookmark mark='s'/> Lo escribimos con la letra tau y, debajo, entre corchetes, <bookmark mark='c'/> los índices de las dos columnas, unidos por dos flechas.""",
                                    """This operation is an interchange. <bookmark mark='s'/> We write it with the letter tau and, below it, in square brackets, <bookmark mark='c'/> the indices of the two columns, joined by two arrows.""")) as tracker:
            self.play(FadeIn(nombre), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(p["tau"]), run_time=0.4)
            self.play(FadeIn(p["corchetes"]), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(FadeIn(p["i"]), FadeIn(p["j"]), run_time=0.4)
            self.play(FadeIn(p["flechas"]), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Como transforma las columnas, va como subíndice a la derecha de la matriz. <bookmark mark='e'/> Así, la matriz con su subíndice es igual a la matriz transformada.""",
                                    """Since it operates on the columns, it goes as a subscript on the right of the matrix. <bookmark mark='e'/> So the matrix with its subscript is equal to the transformed matrix.""")) as tracker:
            antes = destaca(self, [op], factor=1.3)
            self.wait_until_bookmark("e")
            suelta(self, [op], antes, run_time=0.2)
            self.play(FadeOut(flecha), FadeIn(ig), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E02_SecuenciaNumeros(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con cuatro transformaciones elementales", "With four elementary operations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        i, j = IN
        pasos = pasos_intercambio(i, j)
        estados = [A_COLS]
        for ps in pasos:
            estados.append(aplica(estados[-1], ps))
        assert estados[-1] == intercambia(A_COLS, i, j)   # los cuatro pasos hacen el intercambio
        y0 = 0.6
        A = pinta(matriz(A_COLS), {i-1: COLOR_V1, j-1: COLOR_V2}).move_to([0, y0, 0])
        ops = subindices(A, [tau_paso(ps, 40) for ps in pasos])
        ig = tx("=").next_to(ops[-1], RIGHT, buff=0.35).set_y(y0)
        Ms = [matriz(e) for e in estados]
        ancha = max(Ms, key=lambda M: M.width)
        ancha.next_to(ig, RIGHT, buff=0.35).set_y(y0)
        VGroup(A, *ops, ig, ancha).set_x(0)
        ancla = ancha.get_columns()[1].get_center()
        for M in Ms:   # la columna central no cambia: siempre en el mismo sitio
            M.shift(ancla - M.get_columns()[1].get_center())
        for M, colores in zip(Ms, ({i-1: COLOR_V1, j-1: COLOR_V2}, {i-1: COLOR_V1}, {}, {j-1: COLOR_V1}, {i-1: COLOR_V2, j-1: COLOR_V1})):
            pinta(M, colores)
        y_t = min(o.get_bottom()[1] for o in ops) - 0.35
        tipos = [rotulo("Tipo I", "Type I", 28).move_to([o.get_x(), y_t, 0]) for o in ops[:3]] + [
            rotulo("Tipo II", "Type II", 28).move_to([ops[3].get_x(), y_t, 0])]
        br = Ms[0].get_brackets().copy()
        cur = [c.copy() for c in Ms[0].get_columns()]   # las columnas en pantalla de la matriz que va cambiando
        
        with self.voiceover(text=tr("""El intercambio no es un tipo nuevo de transformación elemental. Podemos conseguirlo con cuatro transformaciones elementales, aplicadas una detrás de otra. Las escribiremos como subíndices de la matriz, <bookmark mark='c'/> y a su derecha veremos la matriz transformada.""",
                                    """The interchange is not a new type of elementary operation. We can get it with four elementary operations, applied one after another. We will write them as subscripts of the matrix, <bookmark mark='c'/> and on its right we will see the transformed matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(br), *[TransformFromCopy(a, b, path_arc=-PI/6) for a, b in zip(A.get_columns(), cur)], run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Primero sumamos <bookmark mark='a'/> la primera columna <bookmark mark='b'/> a la tercera.""",
                                    """First we add <bookmark mark='a'/> the first column <bookmark mark='b'/> to the third.""")) as tracker:
            paso_num(self, ops[0], Ms[0], Ms[1], cur, br, i-1, j-1, con=[ig])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Después restamos <bookmark mark='a'/> la tercera columna <bookmark mark='b'/> a la primera, que es sumarle menos una vez la tercera. <bookmark mark='c'/> Ahora la primera columna es el opuesto de la tercera columna original.""",
                                    """Then we subtract <bookmark mark='a'/> the third column <bookmark mark='b'/> from the first, which is adding minus one times the third. <bookmark mark='c'/> Now the first column is the opposite of the original third column.""")) as tracker:
            paso_num(self, ops[1], Ms[1], Ms[2], cur, br, j-1, i-1)
            self.wait_until_bookmark("c")
            senal = [cur[i-1], A.get_columns()[j-1]]; antes = destaca(self, senal, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, senal, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Volvemos a sumar <bookmark mark='a'/> la primera columna <bookmark mark='b'/> a la tercera. <bookmark mark='c'/> En el tercer lugar queda la primera columna original.""",
                                    """We add <bookmark mark='a'/> the first column <bookmark mark='b'/> to the third once more. <bookmark mark='c'/> The original first column is now in third place.""")) as tracker:
            paso_num(self, ops[2], Ms[2], Ms[3], cur, br, i-1, j-1)
            self.wait_until_bookmark("c")
            senal = [cur[j-1], A.get_columns()[i-1]]; antes = destaca(self, senal, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, senal, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por último, multiplicamos <bookmark mark='a'/> la primera columna <bookmark mark='b'/> por menos uno, <bookmark mark='c'/> y en el primer lugar queda la tercera columna original.""",
                                    """Finally, we multiply <bookmark mark='a'/> the first column <bookmark mark='b'/> by minus one, <bookmark mark='c'/> and the original third column ends up in first place.""")) as tracker:
            paso_num(self, ops[3], Ms[3], Ms[4], cur, br, None, i-1)
            self.wait_until_bookmark("c")
            senal = [cur[i-1], A.get_columns()[j-1]]; antes = destaca(self, senal, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, senal, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las dos columnas han intercambiado sus posiciones. <bookmark mark='t'/> Hemos usado tres transformaciones de Tipo uno <bookmark mark='u'/> y una de Tipo dos.""",
                                    """The two columns have traded places. <bookmark mark='t'/> We have used three operations of Type one <bookmark mark='u'/> and one of Type two.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(*[FadeIn(t) for t in tipos[:3]], run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(tipos[3]), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E03_SecuenciaLetras(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Con cualquier matriz", "With any matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        pasos = pasos_intercambio("i", "j")
        xo, xi, xj = -4.9, -1.0, 3.2
        ys = [1.75, 0.9, 0.05, -0.8, -1.65]
        hi = rotulo("columna $i$", "column $i$", 32).move_to([xi, 2.55, 0])
        hj = rotulo("columna $j$", "column $j$", 32).move_to([xj, 2.55, 0])
        ops = [tau_paso(ps, 36).move_to([xo, y, 0]) for ps, y in zip(pasos, ys[1:])]
        VI, VJ = r"\VectC{A}{i}", r"\VectC{A}{j}"
        ki, kj = lambda k0: kv(k0, COLOR_V1), lambda k0: kv(k0, COLOR_V2)
        R0i, R0j = celda(VI, ki(0), 3, xi, ys[0]), celda(VJ, kj(0), 3, xj, ys[0])
        R1i, R1j = celda(VI, ki(0), 3, xi, ys[1]), celda(VI + "+" + VJ, {**ki(0), **kj(4)}, 7, xj, ys[1])
        I2 = celda(VI + r"-\big(" + VI + "+" + VJ + r"\big)", {**ki(0), **ki(5), **kj(9)}, 13, xi, ys[2])   # la cuenta del paso 2
        R2i, R2j = celda("-" + VJ, kj(1), 4, xi, ys[2]), celda(VI + "+" + VJ, {**ki(0), **kj(4)}, 7, xj, ys[2])
        I3 = celda(VI + "+" + VJ + "-" + VJ, {**ki(0), **kj(4), **kj(8)}, 11, xj, ys[3])                    # la cuenta del paso 3
        R3i, R3j = celda("-" + VJ, kj(1), 4, xi, ys[3]), celda(VI, ki(0), 3, xj, ys[3])
        R4i, R4j = celda(VJ, kj(0), 3, xi, ys[4]), celda(VI, ki(0), 3, xj, ys[4])
        SEQ = colorea(tx(t_Min("i", "j") + r"=\TrC[" + "".join(t_su(*ps) if len(ps) == 3 else t_pr(*ps) for ps in pasos) + r"]{\Mat{A}}", font_size=52),
                      {0: COLOR_MA, **k_tau3(1), 8: COLOR_MA, **k_tau(9), **k_tau(18, 2), **k_tau(28), **k_tau2(37, 2)}, 45)
        SEQ.move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Estos cuatro pasos intercambian dos columnas de cualquier matriz. Para demostrarlo, sigamos las dos columnas que cambian: <bookmark mark='a'/> la columna i-ésima <bookmark mark='b'/> y la columna j-ésima.""",
                                    """These four steps interchange two columns of any matrix. To prove it, let us follow the two columns that change: <bookmark mark='a'/> the i-th column <bookmark mark='b'/> and the j-th column.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(hi), FadeIn(R0i), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(hj), FadeIn(R0j), run_time=0.5)
        self.wait(0.8)
        
        # paso 1: la columna de la izquierda se suma a la de la derecha
        with self.voiceover(text=tr("""Primero sumamos <bookmark mark='a'/> la columna de la izquierda a la de la derecha.""",
                                    """First we add <bookmark mark='a'/> the left one to the right one.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[0]), run_time=0.4)
            self.play(TransformFromCopy(R0i[0], R1i[0]), *[TransformFromCopy(R0j[0][k], R1j[0][4+k]) for k in range(3)], run_time=0.7)
            self.play(*[TransformFromCopy(R0i[0][k], R1j[0][k]) for k in range(3)], FadeIn(R1j[0][3]), run_time=0.8)
        self.wait(0.8)
        
        # paso 2: la cuenta y, cuando la voz lo dice, la columna i-ésima se cancela
        with self.voiceover(text=tr("""Después restamos <bookmark mark='a'/> la de la derecha a la de la izquierda. <bookmark mark='b'/> La columna i-ésima se cancela, y queda el opuesto de la columna j-ésima.""",
                                    """Then we subtract <bookmark mark='a'/> the right one from the left one. <bookmark mark='b'/> The i-th column cancels, and we are left with the opposite of the j-th column.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[1]), run_time=0.4)
            self.play(TransformFromCopy(R1j[0], R2j[0]), *[TransformFromCopy(R1i[0][k], I2[0][k]) for k in range(3)],
                      *[TransformFromCopy(R1j[0][k], I2[0][5+k]) for k in range(7)], *[FadeIn(I2[0][k]) for k in (3, 4, 12)], run_time=1.1)
            self.wait_until_bookmark("b")
            self.play(*[FadeOut(I2[0][k]) for k in (0, 1, 2, 4, 5, 6, 7, 8, 12)], run_time=0.6)
            self.play(ReplacementTransform(I2[0][3], R2i[0][0]), *[ReplacementTransform(I2[0][9+k], R2i[0][1+k]) for k in range(3)], run_time=0.6)
        self.wait(0.8)
        
        # paso 3: la cuenta y la cancelación de la columna j-ésima
        with self.voiceover(text=tr("""Volvemos a sumar <bookmark mark='a'/> la de la izquierda a la de la derecha. <bookmark mark='b'/> Ahora se cancela la columna j-ésima.""",
                                    """We add <bookmark mark='a'/> the left one to the right one once more. <bookmark mark='b'/> Now the j-th column cancels.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[2]), run_time=0.4)
            self.play(TransformFromCopy(R2i[0], R3i[0]), *[TransformFromCopy(R2j[0][k], I3[0][k]) for k in range(7)],
                      *[TransformFromCopy(R2i[0][k], I3[0][7+k]) for k in range(4)], run_time=1.1)
            self.wait_until_bookmark("b")
            self.play(*[FadeOut(I3[0][k]) for k in range(3, 11)], run_time=0.6)
            self.play(*[ReplacementTransform(I3[0][k], R3j[0][k]) for k in range(3)], run_time=0.6)
        self.wait(0.8)
        
        # paso 4: el signo menos desaparece
        with self.voiceover(text=tr("""Por último, multiplicamos <bookmark mark='a'/> la de la izquierda por menos uno.""",
                                    """Finally, we multiply <bookmark mark='a'/> the left one by minus one.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ops[3]), run_time=0.4)
            self.play(TransformFromCopy(R3j[0], R4j[0]), *[TransformFromCopy(R3i[0][1+k], R4i[0][k]) for k in range(3)], run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos columnas han intercambiado sus posiciones, y las demás columnas de la matriz no han cambiado.""",
                                    """The two columns have traded places, and the other columns of the matrix have not changed.""")) as tracker:
            extremos = [R0i, R0j, R4i, R4j]; antes = destaca(self, extremos, factor=1.25)
            self.wait(max(0.8, tracker.get_remaining_duration()))
            suelta(self, extremos, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el intercambio <bookmark mark='s'/> es una secuencia de cuatro transformaciones elementales: tres de Tipo uno, y una de Tipo dos que multiplica por menos uno.""",
                                    """So the interchange <bookmark mark='s'/> is a sequence of four elementary operations: three of Type one, and one of Type two that multiplies by minus one.""")) as tracker:
            self.play(FadeIn(SEQ[0][:7]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SEQ[0][7:]), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E04_MatrizDeIntercambio(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matrices de intercambio", "Interchange matrices"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p_, q_ = 1, 2
        I3, E = matriz(identidad(3), escala=0.7), matriz(intercambia(identidad(3), p_, q_), escala=0.7)
        op, ig = tau_in(p_, q_, font_size=40), tx("=")
        I3.move_to([0, 1.6, 0]); subindice(I3, op)
        ig.next_to(op, RIGHT, buff=0.35).set_y(I3.get_y())
        E.next_to(ig, RIGHT, buff=0.35).set_y(I3.get_y())
        VGroup(I3, op, ig, E).set_x(-1.3)
        G = elem_in("i", "j", font_size=72).move_to([5.3, 1.6, 0])
        defi = rotulo2(("Matriz de intercambio: la que se obtiene al intercambiar", "dos columnas de una matriz identidad"),
                       ("Interchange matrix: the one we get by interchanging", "two columns of an identity matrix"), 34, COLOR_TAU).move_to([0, -0.35, 0])
        SIM = colorea(tx(r"\Transp{\Mint{i}{j}}=\Mint{i}{j}", font_size=52), {1: COLOR_TAU, **k_tau3(2), 11: COLOR_TAU, **k_tau3(12)}, 18)
        SIM.move_to([0, -1.65, 0])
        ps = pasos_intercambio("i", "j")
        PROD = colorea(tx(r"\Mint{i}{j}=" + "".join(t_Msu(*x, "I", "pE") if len(x) == 3 else t_Mpr(*x, "I", "pE") for x in ps), font_size=44),
                       {0: COLOR_TAU, **k_tau3(1), 9: COLOR_TAU, **k_tau(10), 21: COLOR_TAU, **k_tau(22, 2), 34: COLOR_TAU, **k_tau(35),
                        46: COLOR_TAU, **k_tau2(47, 2)}, 56)
        PROD.move_to([0, -3.0, 0])
        u1, u2 = E.get_rows()[p_-1][q_-1], E.get_rows()[q_-1][p_-1]   # los dos unos de fuera de la diagonal
        d0, d1 = E.get_rows()[0][0].get_center(), E.get_rows()[2][2].get_center()
        diag = DashedLine(d0 + 0.35*(d0 - d1)/np.linalg.norm(d0 - d1), d1 + 0.35*(d1 - d0)/np.linalg.norm(d0 - d1), color=GRAY_B, stroke_width=2)
        
        with self.voiceover(text=tr("""Tomemos una matriz identidad, <bookmark mark='a'/> e intercambiemos sus dos primeras columnas.""",
                                    """Take an identity matrix, <bookmark mark='a'/> and let us interchange its first two columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(I3), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(op), FadeIn(ig), FadeIn(E.get_brackets()), run_time=0.6)
            self.play(*viaja_columna(I3, p_-1, E, q_-1, arco=-PI/4), *viaja_columna(I3, q_-1, E, p_-1, arco=-PI/4),
                      *viaja_columna(I3, 2, E, 2), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado es una matriz de intercambio. <bookmark mark='n'/> La escribimos con la letra de la identidad, y el intercambio como subíndice.""",
                                    """The result is an interchange matrix. <bookmark mark='n'/> We write it with the letter of the identity, and the interchange as a subscript.""")) as tracker:
            self.play(FadeIn(defi), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(G), run_time=0.6)
        self.wait(1.0)
        
        # simétrica: los dos unos de fuera de la diagonal están en posiciones simétricas
        with self.voiceover(text=tr("""Toda matriz de intercambio es simétrica. <bookmark mark='a'/> Fuera de la diagonal solo tiene dos unos, <bookmark mark='b'/> en posiciones simétricas. <bookmark mark='c'/> Al transponer la matriz, los dos unos intercambian sus posiciones, y la matriz no cambia.""",
                                    """Every interchange matrix is symmetric. <bookmark mark='a'/> Off the diagonal it has only two ones, <bookmark mark='b'/> in symmetric positions. <bookmark mark='c'/> When we transpose the matrix, the two ones trade places, and the matrix does not change.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(u1.animate.set_color(COLOR_ESCALAR).scale(1.3), u2.animate.set_color(COLOR_ESCALAR).scale(1.3), run_time=0.3)
            self.wait_until_bookmark("b")
            self.play(Create(diag), run_time=0.5)
            self.wait_until_bookmark("c")
            c1, c2 = u1.get_center(), u2.get_center()
            self.play(u1.animate(path_arc=PI/2).move_to(c2), u2.animate(path_arc=PI/2).move_to(c1), run_time=1.3)
            self.play(FadeIn(SIM), run_time=0.6)
        self.wait(1.0)
        
        # producto de cuatro matrices elementales
        with self.voiceover(text=tr("""El intercambio es una secuencia de cuatro transformaciones elementales, y aplicar una secuencia es multiplicar por sus matrices elementales, en el mismo orden. <bookmark mark='p'/> Por tanto, una matriz de intercambio es un producto de cuatro matrices elementales.""",
                                    """The interchange is a sequence of four elementary operations, and applying a sequence means multiplying by its elementary matrices, in the same order. <bookmark mark='p'/> Therefore, an interchange matrix is a product of four elementary matrices.""")) as tracker:
            self.play(FadeOut(diag), u1.animate.set_color(WHITE).scale(1/1.3), u2.animate.set_color(WHITE).scale(1/1.3), run_time=0.4)
            self.play(FadeIn(PROD[0][:7]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(PROD[0][7:]), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E05_Producto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Intercambiar columnas es multiplicar", "Interchanging columns is multiplying"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        i, j = IN
        A = pinta(matriz(A_COLS, escala=0.7), {i-1: COLOR_V1, j-1: COLOR_V2})
        Em = matriz(intercambia(identidad(3), i, j), escala=0.7)
        T = pinta(matriz(intercambia(A_COLS, i, j), escala=0.7), {i-1: COLOR_V2, j-1: COLOR_V1})
        ig = tx("=")
        en_fila([A, Em, ig, T], 0.9, [0.25, 0.35, 0.35])
        lE = elem_in(i, j, font_size=44).next_to(Em, DOWN, buff=0.25)
        lA = tx(r"\Mat{A}", COLOR_MA, 44).next_to(A, DOWN, buff=0.25); lA.shift([0, lE[0][0].get_y() - lA.get_y(), 0])
        origen = [j-1, 1, i-1]   # la columna de la identidad (y de A) que hay en cada posición de la matriz de intercambio
        cI = [colorea(tx(rf"\VectC{{I}}{{{c+1}}}", font_size=32), {}, 3).set_color(COLOR_TAU).next_to(Em.get_columns()[k], UP, buff=0.3)
              for k, c in enumerate(origen)]
        # con letras
        EE = enunciado_in(56).move_to([-2.0, 2.0, 0])
        cond = colorea(tx(r"\Mat{A}\in\R[m\times n],\quad \Mat{I}\in\R[n\times n]", GRAY_A, 32), {0: COLOR_MA}, 13)
        cond.next_to(EE, RIGHT, buff=0.8)
        fs = 48
        K0 = colorea(tx(col_in("A", "i"), font_size=fs), {1: COLOR_MA, **k_tau3(2)}, 11)
        K1 = colorea(tx(r"=\VectC{A}{j}", font_size=fs), {1: COLOR_MA}, 4)
        K2 = colorea(tx(r"=\Mat{A}\VectCpE{I}{j}", font_size=fs), {1: COLOR_MA}, 7)
        K3 = colorea(tx(r"=\Mat{A}" + col_in("I", "i"), font_size=fs), {1: COLOR_MA, 3: COLOR_TAU, **k_tau3(4)}, 13)
        en_linea([K0, K1, K2, K3], y=0.2, buff=0.5)
        S1 = rotulo("intercambio", "interchange", 30).move_to([K1.get_x() + 0.2, -1.0, 0])
        S2 = regla_AI(30).move_to([K2.get_x() + 0.2, -1.0, 0])
        S3 = colorea(tx(col_in("I", "i") + r"=\VectC{I}{j}", font_size=30), {1: COLOR_TAU, **k_tau3(2)}, 15).move_to([K3.get_x() + 0.2, -1.0, 0])
        S4 = rotulo("definición del producto de matrices", "definition of the product of matrices").move_to([K3.get_x(), -2.2, 0])
        
        with self.voiceover(text=tr("""Multipliquemos la matriz del principio <bookmark mark='a'/> por la matriz de intercambio de las columnas primera y tercera.""",
                                    """Let us multiply the matrix from the beginning <bookmark mark='a'/> by the interchange matrix of the first and third columns.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(lA), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(Em), FadeIn(lE), run_time=0.6)
            self.play(FadeIn(ig), FadeIn(T.get_brackets()), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna del producto es la primera matriz por una columna de la segunda. Y las columnas de la matriz de intercambio son columnas de la identidad: <bookmark mark='b'/> la tercera, <bookmark mark='c'/> la segunda <bookmark mark='d'/> y la primera.""",
                                    """Each column of the product is the first matrix times a column of the second. And the columns of the interchange matrix are columns of the identity: <bookmark mark='b'/> the third, <bookmark mark='c'/> the second <bookmark mark='d'/> and the first.""")) as tracker:
            recorre(self, [VGroup(franja_columna(Em, c, COLOR_TAU), franja_columna(T, c, COLOR_TAU)) for c in range(3)], pausa=0.3)
            fr = None
            for k, marca in enumerate("bcd"):
                self.wait_until_bookmark(marca)
                nueva = franja_columna(Em, k, COLOR_TAU)
                self.play(FadeIn(nueva) if fr is None else ReplacementTransform(fr, nueva), FadeIn(cI[k]), run_time=0.35)
                fr = nueva
            self.wait(max(0.5, tracker.get_remaining_duration()))
            self.play(FadeOut(fr), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz por una columna de la identidad da la columna correspondiente de la matriz. Así que el producto tiene <bookmark mark='b'/> la tercera columna de la matriz, <bookmark mark='c'/> la segunda <bookmark mark='d'/> y la primera: es la matriz con las dos columnas intercambiadas.""",
                                    """A matrix times a column of the identity gives the corresponding column of the matrix. So the product has <bookmark mark='b'/> the third column of the matrix, <bookmark mark='c'/> the second <bookmark mark='d'/> and the first: it is the matrix with the two columns interchanged.""")) as tracker:
            for k, marca in enumerate("bcd"):
                self.wait_until_bookmark(marca)
                fE, fA = franja_columna(Em, k, COLOR_TAU), franja_columna(A, origen[k], COLOR_TAU)
                self.play(FadeIn(fE), FadeIn(fA), run_time=0.25)
                self.play(*viaja_columna(A, origen[k], T, k), run_time=0.7)
                self.play(FadeOut(fE), FadeOut(fA), run_time=0.2)
        self.wait(1.2)
        
        # el ejemplo se va; el enunciado con letras
        self.play(*[FadeOut(x) for x in (A, lA, Em, lE, ig, T, *cI)], run_time=0.6)
        with self.voiceover(text=tr("""Intercambiar dos columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicarla, por la derecha, <bookmark mark='e'/> por la matriz de intercambio.""",
                                    """Interchanging two columns of a matrix <bookmark mark='i'/> gives the same as multiplying it, on the right, <bookmark mark='e'/> by the interchange matrix.""")) as tracker:
            self.play(FadeIn(EE[0][:7]), run_time=0.6)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EE[0][7:9]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][9:]), run_time=0.6)
        self.play(FadeIn(cond), run_time=0.5)
        self.wait(1.0)
        
        # primer paso: en la posición i, el intercambio pone la columna j (el índice j viaja desde los detalles)
        with self.voiceover(text=tr("""Vamos a demostrarlo, columna a columna. <bookmark mark='a'/> La columna i-ésima de la matriz transformada <bookmark mark='b'/> es la columna j-ésima de la matriz original.""",
                                    """Let us prove it, column by column. <bookmark mark='a'/> The i-th column of the transformed matrix <bookmark mark='b'/> is the j-th column of the original matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(K0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(*baja(K0, K1, copias=((1, 1), (9, 2)), viajan=((6, 3),)), FadeIn(S1), run_time=1.0)
        self.wait(0.6)
        
        # segundo paso: esa columna es A por una columna de la identidad
        with self.voiceover(text=tr("""Ya vimos que una matriz por una columna de la identidad da la columna correspondiente de la matriz. <bookmark mark='c'/> Así que podemos escribirla como uno de esos productos.""",
                                    """We already saw that a matrix times a column of the identity gives the corresponding column of the matrix. <bookmark mark='c'/> So we can write it as one of those products.""")) as tracker:
            self.play(FadeIn(S2), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(*baja(K1, K2, copias=((1, 1), (2, 4), (3, 5)), aparecen=(2, 3, 6)), run_time=1.0)
        self.wait(0.6)
        
        # tercer paso: esa columna de la identidad es la columna i de la matriz de intercambio
        with self.voiceover(text=tr("""Y esa columna de la identidad <bookmark mark='d'/> es la columna i-ésima de la matriz de intercambio.""",
                                    """And that column of the identity <bookmark mark='d'/> is the i-th column of the interchange matrix.""")) as tracker:
            self.play(FadeIn(S3), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(*baja(K2, K3, copias=((1, 1), (2, 2), (3, 3), (6, 10), (4, 11)), viajan=((5, 8),), aparecen=(4, 5, 6, 7, 9, 12)), run_time=1.1)
        self.wait(0.6)
        
        # cuarto paso, sin línea nueva: A por una columna de la matriz de intercambio es una columna del producto
        with self.voiceover(text=tr("""Por la definición del producto de matrices, <bookmark mark='g'/> hemos llegado a la columna i-ésima del producto.""",
                                    """By the definition of the product of matrices, <bookmark mark='g'/> we have reached the i-th column of the product.""")) as tracker:
            self.play(FadeIn(S4), run_time=0.5)
            self.wait_until_bookmark("g")
            prod, sel = VGroup(*K3[0][1:11]), VGroup(*K3[0][11:])
            antes = destaca(self, [prod], atenua=[sel], factor=1.12)
            self.wait(max(1.0, tracker.get_remaining_duration()))
            suelta(self, [prod, sel], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con la columna j-ésima ocurre lo mismo, y las demás columnas no cambian. <bookmark mark='x'/> Así pues, las dos matrices son iguales columna a columna.""",
                                    """The same happens with the j-th column, and the other columns do not change. <bookmark mark='x'/> So the two matrices are equal column by column.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(Create(marco(EE)), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E06_Cuadrado(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos veces el mismo intercambio", "The same interchange twice"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        p_, q_ = 1, 2
        E1, E2 = [matriz(intercambia(identidad(3), p_, q_), escala=0.7) for _ in range(2)]
        R, ig = matriz(identidad(3), escala=0.7), tx("=")
        en_fila([E1, E2, ig, R], 1.3, [0.25, 0.35, 0.35])
        CU = colorea(tx(t_Min("i", "j", "I", "pE")*2 + r"=\Mat{I}", font_size=64), {1: COLOR_TAU, **k_tau3(2), 10: COLOR_TAU, **k_tau3(11)}, 20)
        CU.move_to([0, -1.4, 0])
        
        with self.voiceover(text=tr("""Multipliquemos una matriz de intercambio <bookmark mark='a'/> por ella misma.""",
                                    """Let us multiply an interchange matrix <bookmark mark='a'/> by itself.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E1), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(E2), FadeIn(ig), FadeIn(R.get_brackets()), run_time=0.6)
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr("Calcule este producto.", "Calculate this product."),
                               invitacion_voz=tr("Pause el vídeo e intente calcular este producto.",
                                                 "Pause the video and try to calculate this product."))
        
        with self.voiceover(text=tr("""Multiplicar por la derecha por una matriz de intercambio intercambia dos columnas. <bookmark mark='b'/> Así que las dos primeras columnas de la matriz de la izquierda vuelven a su sitio, <bookmark mark='c'/> y obtenemos la matriz identidad.""",
                                    """Multiplying on the right by an interchange matrix interchanges two columns. <bookmark mark='b'/> So the first two columns of the matrix on the left go back to their places, <bookmark mark='c'/> and we get the identity matrix.""")) as tracker:
            f1, f2 = franja_columna(E1, p_-1, COLOR_TAU), franja_columna(E1, q_-1, COLOR_TAU)
            self.play(FadeIn(f1), FadeIn(f2), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(*viaja_columna(E1, p_-1, R, q_-1, arco=-PI/4), *viaja_columna(E1, q_-1, R, p_-1, arco=-PI/4), run_time=1.3)
            self.wait_until_bookmark("c")
            self.play(FadeOut(f1), FadeOut(f2), *viaja_columna(E1, 2, R, 2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el cuadrado de una matriz de intercambio <bookmark mark='f'/> es la matriz identidad.""",
                                    """So the square of an interchange matrix <bookmark mark='f'/> is the identity matrix.""")) as tracker:
            self.play(FadeIn(CU[0][:18]), run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(CU[0][18:]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E07_Permutaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Permutaciones", "Permutations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        C3 = [COLOR_A, COLOR_B, COLOR_V2]       # un color por columna de la identidad
        orden = [[0, 1, 2], [2, 1, 0], [1, 2, 0]]   # la columna de la identidad que hay en cada posición, en cada estado
        e0 = identidad(3); e1 = intercambia(e0, 1, 3); e2 = intercambia(e1, 1, 2)
        assert e2 == [e0[k] for k in orden[2]]
        M0, M1, M2 = [pinta(matriz(e, escala=0.62, h_buff=1.0), {k: C3[c] for k, c in enumerate(o)}) for e, o in zip((e0, e1, e2), orden)]
        fl1, fl2 = flecha_tau(t_in(1, 3), k_tau3(0), 6, 52), flecha_tau(t_in(1, 2), k_tau3(0), 6, 52)
        esquema([M0, fl1, M1, fl2, M2], 1.6, buff=0.3)
        r1 = rotulo("Permutación: una secuencia de intercambios", "Permutation: a sequence of interchanges", 32, COLOR_TAU)
        r2 = rotulo("Matriz de permutación: la que resulta al aplicarla a una matriz identidad",
                    "Permutation matrix: the one we get by applying it to an identity matrix", 32, COLOR_TAU)
        VGroup(r1, r2).arrange(DOWN, buff=0.18).move_to([-0.9, 0.1, 0])
        MPn = elem_per(72).move_to([5.9, 0.1, 0])
        P = colorea(tx(r"\TrC[" + t_in(1, 3) + t_in(1, 2) + r"]{\Mat{I}}=" + t_Min(1, 3, "I", "pE") + t_Min(1, 2, "I", "pE"), font_size=52),
                    {0: COLOR_TAU, **k_tau3(1), **k_tau3(7), 15: COLOR_TAU, **k_tau3(16), 24: COLOR_TAU, **k_tau3(25)}, 32)
        P.move_to([0, -1.55, 0])
        PA = colorea(tx(r"\PC{\Mat{A}}=\Mat{A}\parentesis{\MP}", font_size=52),
                     {0: COLOR_MA, **{k: COLOR_TAU for k in (1, 2, 3, 4, 8, 9, 10, 11, 12)}, 6: COLOR_MA}, 14)
        PA.move_to([0, -3.0, 0])
        
        def viajan(Mo, Md, oo, od):
            """Cada columna de la matriz Mo viaja a su lugar en la matriz Md (en arco si cambia de lugar)."""
            return [x for k, c in enumerate(oo) for x in viaja_columna(Mo, k, Md, od.index(c), arco=0 if od.index(c) == k else -PI/4)]
        
        with self.voiceover(text=tr("""Con varios intercambios, uno detrás de otro, podemos reordenar las columnas de una matriz. <bookmark mark='a'/> En esta matriz identidad, <bookmark mark='b'/> intercambiamos las columnas primera y tercera, <bookmark mark='c'/> y después, las columnas primera y segunda.""",
                                    """With several interchanges, one after another, we can reorder the columns of a matrix. <bookmark mark='a'/> In this identity matrix, <bookmark mark='b'/> we interchange the first and third columns, <bookmark mark='c'/> and then the first and second columns.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(fl1), FadeIn(M1.get_brackets()), run_time=0.5)
            self.play(*viajan(M0, M1, orden[0], orden[1]), run_time=1.1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(fl2), FadeIn(M2.get_brackets()), run_time=0.5)
            self.play(*viajan(M1, M2, orden[1], orden[2]), run_time=1.1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una secuencia de intercambios es una permutación. <bookmark mark='m'/> Y la matriz que resulta al aplicarla a una matriz identidad es una matriz de permutación.""",
                                    """A sequence of interchanges is a permutation. <bookmark mark='m'/> And the matrix we get by applying it to an identity matrix is a permutation matrix.""")) as tracker:
            self.play(FadeIn(r1), run_time=0.6)
            self.wait_until_bookmark("m")
            mm = marco(M2, COLOR_TAU)
            self.play(FadeIn(r2), Create(mm), run_time=0.7)
            self.wait(max(0.5, tracker.get_remaining_duration()))
            self.play(FadeOut(mm), run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La escribimos <bookmark mark='n'/> con una ese mayúscula gótica bajo la letra tau.""",
                                    """We write it <bookmark mark='n'/> with a capital Gothic S below the letter tau.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(MPn), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada intercambio equivale a multiplicar por una matriz de intercambio. <bookmark mark='p'/> Así que toda matriz de permutación es un producto de matrices de intercambio.""",
                                    """Each interchange amounts to multiplying by an interchange matrix. <bookmark mark='p'/> So every permutation matrix is a product of interchange matrices.""")) as tracker:
            self.play(FadeIn(P[0][:13]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(P[0][13:]), run_time=0.8)
        self.wait(1.0)
        
        # no es simétrica: un uno en la fila 1 y columna 3, un cero en la fila 3 y columna 1
        with self.voiceover(text=tr("""Las matrices de intercambio son simétricas, pero una matriz de permutación puede no serlo. <bookmark mark='a'/> Esta tiene un uno en la primera fila y la tercera columna, <bookmark mark='b'/> y un cero en la tercera fila y la primera columna.""",
                                    """Interchange matrices are symmetric, but a permutation matrix may not be. <bookmark mark='a'/> This one has a one in the first row and third column, <bookmark mark='b'/> and a zero in the third row and first column.""")) as tracker:
            self.wait_until_bookmark("a")
            m1 = marco(M2.get_rows()[0][2], buff=0.1)
            self.play(Create(m1), run_time=0.4)
            self.wait_until_bookmark("b")
            m2 = marco(M2.get_rows()[2][0], buff=0.1)
            self.play(Create(m2), run_time=0.4)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Y multiplicar una matriz, por la derecha, por una matriz de permutación <bookmark mark='r'/> reordena sus columnas del mismo modo.""",
                                    """And multiplying a matrix, on the right, by a permutation matrix <bookmark mark='r'/> reorders its columns in the same way.""")) as tracker:
            self.play(FadeOut(m1), FadeOut(m2), FadeIn(PA[0][6:]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(PA[0][:6]), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L04_V05_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        O = tau_in("i", "j", font_size=72)
        t1 = rotulo("Intercambio: tres transformaciones de Tipo I y una de Tipo II", "Interchange: three operations of Type I and one of Type II", 34)
        fila([O, t1], buff=0.6).move_to([0, 2.2, 0])
        Mi = elem_in("i", "j", font_size=64)
        t2 = rotulo("Matriz de intercambio: simétrica; su cuadrado es la identidad", "Interchange matrix: symmetric; its square is the identity", 34)
        fila([Mi, t2], buff=0.6).move_to([0, 0.75, 0])
        EE = enunciado_in(60).move_to([0, -0.8, 0])
        MPm = elem_per(64)
        t4 = rotulo("Matriz de permutación: producto de matrices de intercambio", "Permutation matrix: a product of interchange matrices", 34)
        fila([MPm, t4], buff=0.6).move_to([0, -2.5, 0])
        
        with self.voiceover(text=tr("""Resumamos. El intercambio de dos columnas <bookmark mark='t'/> es una secuencia de tres transformaciones elementales de Tipo uno y una de Tipo dos.""",
                                    """Let us sum up. The interchange of two columns <bookmark mark='t'/> is a sequence of three elementary operations of Type one and one of Type two.""")) as tracker:
            self.play(Write(cabecera), FadeIn(O), run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Al aplicarlo a una matriz identidad <bookmark mark='m'/> obtenemos una matriz de intercambio. Es simétrica, y su cuadrado es la matriz identidad.""",
                                    """When we apply it to an identity matrix <bookmark mark='m'/> we get an interchange matrix. It is symmetric, and its square is the identity matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(Mi), FadeIn(t2), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Intercambiar dos columnas de una matriz <bookmark mark='e'/> da lo mismo que multiplicarla, por la derecha, por la matriz de intercambio.""",
                                    """Interchanging two columns of a matrix <bookmark mark='e'/> gives the same as multiplying it, on the right, by the interchange matrix.""")) as tracker:
            self.play(FadeIn(EE[0][:7]), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EE[0][7:]), run_time=0.6)
            self.play(Create(marco(EE)), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y una secuencia de intercambios es una permutación. <bookmark mark='p'/> Su matriz de permutación es un producto de matrices de intercambio.""",
                                    """And a sequence of interchanges is a permutation. <bookmark mark='p'/> Its permutation matrix is a product of interchange matrices.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(MPm), FadeIn(t4), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo usaremos las transformaciones elementales para simplificar una matriz, con el método de eliminación.""",
                                    """In the next video we will use elementary operations to simplify a matrix, with the method of elimination.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
