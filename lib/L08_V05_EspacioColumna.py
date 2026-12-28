from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("El espacio columna de una matriz", "The column space of a matrix")

# --- Colores de la lección 6 (decididos en L06-V01) ---
VERDE_VIVO  = ManimColor("#57E05A")
COLOR_CONJ  = ManimColor("#F48FB1")   # conjuntos, espacios y subespacios: rosa claro
COLOR_CONJ2 = ManimColor("#DA5BE8")   # un segundo conjunto o subespacio en la misma pantalla: magenta
COLOR_V1, COLOR_V2, COLOR_V3 = COLOR_A, VERDE_VIVO, COLOR_B   # primer, segundo y tercer vector: azul, verde vivo, naranja

SUELTOS = set("+-=()0123456789,")     # símbolos que pueden ir en una pieza sin contar: un glifo cada uno


def formula(*piezas, font_size=40):
    """Una MathTex hecha de piezas. Cada pieza: una cadena de símbolos sueltos o una tupla (tex, glifos[, color[, papel]]);
    el color puede ser una lista, con un color (o None) por glifo. Comprueba la cuenta de glifos."""
    tex, trozos, n, igs = "", [], 0, []
    for p in piezas:
        if isinstance(p, str):
            assert set(p) <= SUELTOS, p
            igs += [n + i for i, ch in enumerate(p) if ch == "="]
            p = (p, len(p))
        t, k, c, papel = (*p, None, None)[:4]
        trozos.append((n, n + k, c, papel)); n += k
        tex += t + " "
    m = MathTex(tex, tex_template=myTemplate, font_size=font_size)
    assert len(m[0]) == n, (tex, len(m[0]), n)
    m.p, m.vec, m.esc, m.ig = [], [], [], igs
    for a, b, c, papel in trozos:
        g = m[0][a:b]
        if isinstance(c, (list, tuple)):
            for x, cc in zip(g, c):
                if cc is not None:
                    x.set_color(cc)
        elif c is not None:
            g.set_color(c)
        m.p.append(g)
        if papel == "v":
            m.vec.append(g)
        elif papel == "e":
            m.esc.append(g)
    return m


def vg(letra, color=WHITE):
    """Vector de un espacio cualquiera, con flecha: tres glifos (asta, punta y letra)."""
    return (rf"\vect{{{letra}}}", 3, color, "v")

def vn(letra, color=WHITE):
    """Vector de R^n, en negrita."""
    return (rf"\Vect{{{letra}}}", 1, color, "v")

def mt(letra, color=WHITE):
    """Matriz."""
    return (rf"\Mat{{{letra}}}", 1, color, "v")

def nu(letra, color=WHITE):
    """Número que hace de vector (en R o en R^+)."""
    return (letra, 1, color, "v")

def es(letra):
    """Escalar."""
    return (letra, 1, COLOR_ESCALAR, "e")

def elevado(a):
    """Exponente escalar: x^a se escribe nu("x", c), elevado("a")."""
    return (rf"^{{{a}}}", 1, COLOR_ESCALAR, "e")

EN, NOEN, CDOT = (r"\in", 1), (r"\notin", 2), (r"\cdot", 1)
EVV = (r"\EV{V}", 1, COLOR_CONJ)
RN, RMN = (r"\R[n]", 2, COLOR_CONJ), (r"\R[m\times n]", 4, COLOR_CONJ)
RR, RP = (r"\R", 1, COLOR_CONJ), (r"\R[+]", 2, COLOR_CONJ)
VX, VY, VZ, V0 = vg("x", COLOR_V1), vg("y", COLOR_V2), vg("z", COLOR_V3), vg("0")   # los vectores genéricos
EA, EB = es("a"), es("b")                                                           # y los escalares


def ocho(u, v, w, o, s, t, font_size=40):
    """Las ocho propiedades para los vectores u, v, w, el nulo o y los escalares s, t (piezas de formula)."""
    f = lambda *p: formula(*p, font_size=font_size)
    return [f(u, "+", v, "=", v, "+", u),
            f(u, "+(", v, "+", w, ")=(", u, "+", v, ")+", w),
            f(u, "+", o, "=", u),
            f(u, "+(-", u, ")=", o),
            f(s, "(", u, "+", v, ")=", s, u, "+", s, v),
            f("(", s, "+", t, ")", u, "=", s, u, "+", t, u),
            f(s, "(", t, u, ")=(", s, t, ")", u),
            f("1", u, "=", u)]


def numerada(f, k, x, y):
    """La fórmula f con su número k delante: el número empieza en x y el primer «=» queda a la altura y."""
    num = Tex(f"{k}.", font_size=f.font_size).set_color(GRAY_B)
    num.move_to([x, y, 0], aligned_edge=LEFT)
    f.next_to(num, RIGHT, buff=0.25)
    f.shift((y - f[0][f.ig[0]].get_y())*UP)
    num.set_y(y + 0.04)
    return VGroup(num, f)


def lista(props, x, y0, dy, desde=1):
    """Las fórmulas numeradas (desde `desde`), en columna: empiezan en x, la primera a la altura y0 y cada una dy más abajo."""
    return VGroup(*[numerada(f, desde + k, x, y0 - k*dy) for k, f in enumerate(props)])

EVW = (r"\EV{W}", 1, COLOR_CONJ2)     # el subespacio: segundo conjunto de la pantalla, en magenta
R2  = (r"\R[2]", 2, COLOR_CONJ)
SUB, SII, IMPL = (r"\subset", 1), (r"\Leftrightarrow", 1), (r"\Rightarrow", 1)
PUNTOS, BA, BC = (r"\cdots", 3), (r"\big(", 1), (r"\big)", 1)

def vgs(letra, sub, color=WHITE):
    """Vector con flecha y subíndice: cuatro glifos (asta, punta, letra y subíndice)."""
    return (rf"\vect[{sub}]{{{letra}}}", 4, color, "v")

def ess(letra, sub):
    """Escalar con subíndice: dos glifos."""
    return (rf"{letra}_{{{sub}}}", 2, COLOR_ESCALAR, "e")

def en(t):
    """Un número que hace de escalar (0, 1, 10, (-1)...): un glifo por carácter, en amarillo."""
    return (t, len(t), COLOR_ESCALAR, "e")

def lista_r2(t, color=WHITE):
    """Un vector numérico de R^2 en horizontal, como el libro: lista_r2("2,1") es (2, 1,). Un glifo por carácter, más los paréntesis y la coma final."""
    a, b = t.split(",")
    return (rf"({a},\,{b},)", len(a) + len(b) + 4, color, "v")


def nace_p(escena, origen, destino, pares, run_time=1.2):
    """La fórmula destino nace de la fórmula origen, pieza a pieza: cada par (i, j) copia la pieza i de origen en la
    pieza j de destino (dos piezas de origen pueden ir a la misma de destino); las demás piezas de destino aparecen."""
    hechos, anims, sobran = set(), [], []
    for i, j in pares:
        if j in hechos:
            tmp = destino.p[j].copy(); sobran.append(tmp)
            anims.append(TransformFromCopy(origen.p[i], tmp))
        else:
            hechos.add(j)
            anims.append(TransformFromCopy(origen.p[i], destino.p[j]))
    anims += [FadeIn(destino.p[j]) for j in range(len(destino.p)) if j not in hechos]
    escena.play(*anims, run_time=run_time)
    escena.remove(*sobran)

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

# ---- propio de L08-V04 ----
# El ejemplo: una matriz de tres filas y dos columnas, y la transformación que la pre-escalona
A4_COLS = [[1, 1, 0], [2, 3, 1]]                 # la matriz de coeficientes, por columnas
PASO4 = (-2, 1, 2)                               # a la segunda columna se le resta el doble de la primera
K4_COLS = transforma(A4_COLS, [PASO4])
SOL4 = [2, 1]                                    # una solución...
B4 = por(A4_COLS, SOL4)                          # ...con este lado derecho
NO4 = [1, 0, 0]                                  # un lado derecho sin solución

# lo que la voz afirma del ejemplo
assert K4_COLS == [[1, 1, 0], [0, 1, 1]] and es_preescalonada(K4_COLS)
assert B4 == [4, 5, 1] and K4_COLS[1] == [-2*a + b for a, b in zip(*A4_COLS)]
assert all(v[1] == v[0] + v[2] for v in K4_COLS + [B4]) and NO4[1] == 0 and NO4[0] + NO4[2] == 1

# piezas de formula (chunk «Colores y piezas de la lección 6»)
AM = mt("A", COLOR_MA)
XN, ZN, BN = vn("x", COLOR_X), vn("0"), vn("b", COLOR_LD)
COL  = (r"\cols{A}", 4, [COLOR_CONJ, None, COLOR_MA, None])       # el espacio columna: la ce, en el rosa de los conjuntos
NUL  = (r"\nulls{A}", 4, [COLOR_CONJ, None, COLOR_MA, None])
AT   = (r"\SITEC{1}{k}{\Mat{A}}", 8, [COLOR_MA] + 7*[COLOR_TAU])  # la matriz transformada
COLT = (r"\Cols{\SITEC{1}{k}{\Mat{A}}}", 11, [COLOR_CONJ, None, COLOR_MA] + 7*[COLOR_TAU] + [None])
ATJ  = (r"\elemRp{\SITEC{1}{k}{\Mat{A}}}{j}", 12, [None, COLOR_MA] + 7*[COLOR_TAU] + [None, None, None])
AIJ  = (r"\Mat{A}\VectCpE{I}{j}", 6, [COLOR_MA, None, None, None, None, None])
RM, R3 = (r"\R[m]", 2, COLOR_CONJ), (r"\R[3]", 2, COLOR_CONJ)
LLA, LLC, MID = (r"\{", 1), (r"\}", 1), (r"\;\mid\;", 1)
COMAS = (r",\;\ldots,\;", 5)
EXISTE = (tr(r"\text{existe }", r"\text{there is }"), tr(6, 7))
TALQUE = (tr(r"\text{ tal que }", r"\text{ such that }"), tr(6, 8))


def acol(j):
    """La columna j de A, con el selector: letra (naranja), barra e índice."""
    return (rf"\VectC{{A}}{{{j}}}", 3, [COLOR_MA, None, None])


def xs(j):
    """La incógnita x_j, en azul."""
    return (rf"x_{{{j}}}", 2, COLOR_X)


def lista_h(valores, color=WHITE):
    """Un vector en horizontal, como el libro: lista_h([4, 5, 1]) es (4, 5, 1,). Un glifo por carácter de cada
    componente, más los paréntesis y una coma tras cada componente."""
    comps = [str(v) for v in valores]
    return ("(" + r",\,".join(comps) + ",)", sum(len(c) for c in comps) + len(comps) + 2, color, "v")


def definicion(font_size=44):
    """C(A) = { b ∈ R^m | existe x ∈ R^n tal que b = Ax }. Piezas: 0 C(A), 1 =, 2 {, 3 b, 4 ∈, 5 R^m, 6 |, 7 existe,
    8 x, 9 ∈, 10 R^n, 11 tal que, 12 b, 13 =, 14 A, 15 x, 16 }."""
    return formula(COL, "=", LLA, BN, EN, RM, MID, EXISTE, XN, EN, RN, TALQUE, BN, "=", AM, XN, LLC, font_size=font_size)


def vector_sim(valores, color=WHITE, escala=0.8, v_buff=0.62):
    """Un vector en columna, entre paréntesis, cuyas componentes son fórmulas (b_1, p+q...)."""
    v = Matrix([[str(x)] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject_config={"tex_template": myTemplate})
    v.get_entries().set_color(color)
    return v.scale(escala)


def en_igual(f, x, y, k=0):
    """La fórmula f con su pieza k en el punto (x, y) (L07-V03)."""
    return f.shift(np.array([x, y, 0]) - f.p[k].get_center())


def frase(*trozos, font_size=34, color=GRAY_A):
    """Un rótulo hecho de trozos: una cadena es texto; una tupla (tex, color) es una fórmula de ese color (texto_mat de
    la lección 6)."""
    r = Tex(*[t if isinstance(t, str) else f"${t[0]}$" for t in trozos], tex_template=myTemplate, font_size=font_size).set_color(color)
    for k, t in enumerate(trozos):
        if not isinstance(t, str) and t[1] is not None:
            r[k].set_color(t[1])
    return r


def pinta_cols(g):
    r"""Colorea los cuatro glifos de un \cols{A} (o un \nulls{A}) que está dentro de un rótulo."""
    assert len(g) == 4, len(g)
    g.set_color(WHITE); g[0].set_color(COLOR_CONJ); g[2].set_color(COLOR_MA)
    return g


def combinacion_num(cols, nums, resultado, escala=0.7, color_num=COLOR_X, color_res=COLOR_LD):
    """Una combinación lineal numérica de columnas, con los números a la derecha de cada columna, como el libro:
    columna, número, +, columna, número, =, resultado. Devuelve (columnas, números, signos +, igual, resultado, fila)."""
    cs = [vector_col(c, WHITE, escala) for c in cols]
    ns = [tx(str(k), color_num, 40) for k in nums]
    ms = [tx("+", font_size=40) for _ in cols[1:]]
    ig, res = tx("=", font_size=44), resultado
    piezas = []
    for k in range(len(cols)):
        piezas += ([ms[k-1]] if k else []) + [cs[k], ns[k]]
    pegados = tuple(i for i, p in enumerate(piezas) if any(p is c for c in cs))
    return cs, ns, ms, ig, res, fila(piezas + [ig, res], pegados=pegados)

class L08_V05_EspacioColumna(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        ES = 0.7
        SIM = formula(AM, XN, "=", BN, font_size=52).move_to([-5.0, 2.15, 0])
        BR3 = formula(BN, EN, R3, font_size=44).move_to([-2.5, 2.15, 0])
        MA, VX, IG, VB = matriz(A4_COLS, escala=ES), vector_sim(["x_1", "x_2"], COLOR_X, ES), tx("=", font_size=44), vector_sim(["b_1", "b_2", "b_3"], COLOR_LD, ES)
        fila([MA, VX, IG, VB], pegados=(0,)).move_to([-3.9, 0.5, 0])
        inc = ["x_1", "x_2"]
        cols, xs_, mas, IG2, VB2, comb = combinacion_num(A4_COLS, inc, vector_sim(["b_1", "b_2", "b_3"], COLOR_LD, ES), ES)
        comb.move_to([3.2, 0.5, 0])
        MA2, VX2, IG3, VBN = matriz(A4_COLS, escala=ES), vector_sim(["x_1", "x_2"], COLOR_X, ES), tx("=", font_size=44), vector_col(B4, COLOR_LD, ES)
        fila([MA2, VX2, IG3, VBN], pegados=(0,)).move_to([-3.9, -1.75, 0])
        cn, ks, mas2, IG4, VBN2, comb2 = combinacion_num(A4_COLS, SOL4, vector_col(B4, COLOR_LD, ES), ES)
        comb2.move_to([3.2, -1.75, 0])
        SOL = formula(XN, "=", lista_h(SOL4, COLOR_X), font_size=40)
        r_s = rotulo("una solución:", "a solution:", 32)
        fila([r_s, SOL], buff=0.3).move_to([3.2, -3.15, 0])
        m_c = marco(VGroup(cols[0], xs_[0], mas[0], cols[1], xs_[1]), COLOR_CONJ, 0.15)
        r_c = rotulo("combinaciones lineales de las columnas", "linear combinations of the columns", 30, COLOR_CONJ).next_to(m_c, UP, buff=0.15)
        
        with self.voiceover(text=tr("""En este vídeo definiremos el espacio columna de una matriz: el conjunto de los vectores del lado derecho con los que un sistema de ecuaciones tiene solución.""",
                                    """In this video we will define the column space of a matrix: the set of right-hand side vectors for which a system of equations has a solution.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='m'/> esta matriz, y un sistema de ecuaciones <bookmark mark='s'/> que la tiene como matriz de coeficientes. El vector del lado derecho <bookmark mark='b'/> puede ser cualquier vector de R tres.""",
                                    """Let us take <bookmark mark='m'/> this matrix, and a system of equations <bookmark mark='s'/> that has it as its coefficient matrix. The right-hand side vector <bookmark mark='b'/> can be any vector of R three.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(MA), FadeIn(SIM.p[0]), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VX), FadeIn(IG), FadeIn(SIM.p[1]), FadeIn(SIM.p[2]), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(VB), FadeIn(SIM.p[3]), FadeIn(BR3), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El lado izquierdo <bookmark mark='c'/> es una combinación lineal de las columnas de la matriz: <bookmark mark='k'/> cada columna, multiplicada por una incógnita.""",
                                    """The left-hand side <bookmark mark='c'/> is a linear combination of the columns of the matrix: <bookmark mark='k'/> each column, multiplied by an unknown.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(MA.get_columns()[j], cols[j].get_entries()) for j in range(2)],
                      *[FadeIn(cols[j].get_brackets()) for j in range(2)],
                      *[TransformFromCopy(VX.get_entries()[j], xs_[j]) for j in range(2)],
                      FadeIn(mas[0]), FadeIn(IG2), TransformFromCopy(VB, VB2), run_time=1.3)
            self.wait_until_bookmark("k")
            antes = destaca(self, xs_, factor=1.4)
        self.wait(0.4)
        suelta(self, xs_, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con este lado derecho, <bookmark mark='v'/> por ejemplo, el sistema tiene solución. <bookmark mark='k'/> Si multiplicamos la primera columna por dos y la segunda por uno, la suma es ese vector. <bookmark mark='s'/> Así que estos dos números forman una solución.""",
                                    """With this right-hand side, <bookmark mark='v'/> for example, the system has a solution. <bookmark mark='k'/> If we multiply the first column by two and the second by one, the sum is that vector. <bookmark mark='s'/> So these two numbers form a solution.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(MA2), FadeIn(VX2), FadeIn(IG3), FadeIn(VBN), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(x) for x in cn], FadeIn(mas2[0]), FadeIn(IG4), TransformFromCopy(VBN, VBN2), run_time=0.8)
            self.play(*[FadeIn(x, scale=1.5) for x in ks], run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_s), *[TransformFromCopy(ks[j], SOL.p[2][1 + 2*j]) for j in range(2)],
                      FadeIn(SOL.p[0]), FadeIn(SOL.p[1]), FadeIn(VGroup(SOL.p[2][0], SOL.p[2][2], SOL.p[2][4], SOL.p[2][5])), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Al conjunto de todos los vectores <bookmark mark='r'/> que son combinación lineal de las columnas de una matriz le vamos a dar un nombre.""",
                                    """We are going to give a name to the set of all the vectors <bookmark mark='r'/> that are linear combinations of the columns of a matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(m_c), FadeIn(r_c), run_time=0.8)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El espacio columna", "The column space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ORD = formula(AM, EN, RMN, font_size=44).move_to([-4.0, 2.2, 0])
        CRM = formula(acol(1), COMAS, acol("n"), EN, RM, font_size=44).move_to([2.8, 2.2, 0])
        nombre = rotulo("espacio columna de la matriz", "column space of the matrix", 38, WHITE)
        CA = formula(COL, font_size=64)
        fila([nombre, CA], buff=0.5).move_to([0, 0.95, 0])
        COMB = formula(acol(1), xs(1), "+", PUNTOS, "+", acol("n"), xs("n"), "=", AM, XN, font_size=44)
        XRN = formula(XN, EN, RN, font_size=40)
        fila([COMB, XRN], buff=0.9).move_to([0, -0.45, 0])
        DEF = definicion(44).move_to([0, -2.0, 0])
        m_def = marco(DEF, COLOR_CONJ, 0.22)
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='o'/> de orden 'm' por 'n'. Sus columnas <bookmark mark='c'/> son vectores de R m: tienen una componente por cada fila de la matriz.""",
                                    """Let us take a matrix <bookmark mark='o'/> of order 'm' by 'n'. Its columns <bookmark mark='c'/> are vectors of R m: they have one component for each row of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(FadeIn(ORD), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(CRM), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""El conjunto de todas las combinaciones lineales de sus columnas se llama <bookmark mark='n'/> espacio columna de la matriz, <bookmark mark='s'/> y lo denotamos así.""",
                                    """The set of all linear combinations of its columns is called <bookmark mark='n'/> the column space of the matrix, <bookmark mark='s'/> and we denote it like this.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nombre), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(CA, scale=1.3), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Una combinación lineal de las columnas <bookmark mark='k'/> es el producto de la matriz <bookmark mark='p'/> por un vector de R n.""",
                                    """A linear combination of the columns <bookmark mark='k'/> is the product of the matrix <bookmark mark='p'/> by a vector of R n.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(COMB.p[k]) for k in range(7)], run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(COMB.p[k]) for k in range(7, 10)], FadeIn(XRN), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Así pues, el espacio columna <bookmark mark='a'/> es el conjunto <bookmark mark='b'/> de los vectores de R m <bookmark mark='e'/> que son el producto de la matriz por algún vector.""",
                                    """So the column space <bookmark mark='a'/> is the set <bookmark mark='b'/> of the vectors of R m <bookmark mark='e'/> that are the product of the matrix by some vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(CA.p[0], DEF.p[0]), FadeIn(DEF.p[1]), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(*[FadeIn(DEF.p[k]) for k in range(2, 6)], FadeIn(DEF.p[16]), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(DEF.p[k]) for k in range(6, 12)], run_time=0.6)
            self.play(*[TransformFromCopy(COMB.p[k], DEF.p[j]) for k, j in ((8, 14), (9, 15))], FadeIn(DEF.p[12]), FadeIn(DEF.p[13]), run_time=0.8)
        self.play(Create(m_def), run_time=0.7)
        self.wait(1.6)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Es un subespacio", "It is a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        rec = rotulo2(["las combinaciones lineales de una lista de vectores", "de un espacio vectorial forman un subespacio"],
                      ["the linear combinations of a list of vectors", "of a vector space form a subspace"], 34).move_to([0, 2.1, 0])
        CRM = formula(acol(1), COMAS, acol("n"), EN, RM, font_size=44).move_to([-3.7, 0.7, 0])
        r_k = frase((r"\cols{A}", None), tr(": todas sus combinaciones lineales", ": all their linear combinations"), font_size=36).move_to([2.9, 0.7, 0])
        pinta_cols(r_k[0])
        ENU = frase((r"\cols{A}", None), tr(" es un subespacio de ", " is a subspace of "), (r"\R[m]", COLOR_CONJ), font_size=46, color=WHITE).move_to([0, -0.7, 0])
        pinta_cols(ENU[0])
        m_enu = marco(ENU, buff=0.22)
        Z = formula(ZN, EN, COL, font_size=44).move_to([-4.9, -2.45, 0])
        CJ2 = formula(acol("j"), EN, COL, font_size=44).move_to([-0.9, -2.45, 0])
        CJ = formula(acol("j"), "=", AIJ, font_size=44).move_to([3.9, -2.45, 0])
        
        with self.voiceover(text=tr("""Ya vimos que las combinaciones lineales de una lista de vectores de un espacio vectorial <bookmark mark='r'/> forman un subespacio.""",
                                    """We already saw that the linear combinations of a list of vectors of a vector space <bookmark mark='r'/> form a subspace.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(rec), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las columnas de la matriz <bookmark mark='c'/> son vectores de R m, <bookmark mark='k'/> y el espacio columna es el conjunto de todas sus combinaciones lineales.""",
                                    """The columns of the matrix <bookmark mark='c'/> are vectors of R m, <bookmark mark='k'/> and the column space is the set of all their linear combinations.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(CRM), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(FadeIn(r_k), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, el espacio columna de una matriz de 'm' filas <bookmark mark='e'/> es un subespacio de R m.""",
                                    """Therefore, the column space of a matrix with 'm' rows <bookmark mark='e'/> is a subspace of R m.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ENU), run_time=0.7)
            self.play(Create(m_enu), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Como todo subespacio, contiene <bookmark mark='z'/> al vector nulo. Y contiene también <bookmark mark='p'/> a cada columna de la matriz, <bookmark mark='j'/> porque una columna es el producto de la matriz por una columna de la identidad.""",
                                    """Like every subspace, it contains <bookmark mark='z'/> the zero vector. And it also contains <bookmark mark='p'/> each column of the matrix, <bookmark mark='j'/> because a column is the product of the matrix by a column of the identity.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(CJ2), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(CJ), run_time=0.7)
        self.wait(1.6)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sistemas con solución", "Systems that have a solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.7
        DEF = definicion(40).move_to([0, 2.15, 0])
        m_cond = marco(VGroup(*DEF.p[7:16]), buff=0.1)
        S, t_s, sii, P = formula(AM, XN, "=", BN, font_size=48), rotulo("tiene solución", "has a solution", 40, WHITE), formula(SII, font_size=48), formula(BN, EN, COL, font_size=48)
        fila([S, t_s, sii, P], buff=0.35).move_to([0, 0.6, 0])
        m_e = marco(VGroup(S, t_s, sii, P), buff=0.22)
        ENf, CAf = formula(EN, font_size=48), formula(COL, font_size=48)
        cn, ks, mas2, IG4, VBN, comb = combinacion_num(A4_COLS, SOL4, vector_col(B4, COLOR_LD, ES), ES)
        fila([comb, ENf, CAf], buff=0.3).move_to([0, -1.45, 0])
        r_k = rotulo("los números que multiplican a las columnas son una solución del sistema",
                     "the numbers that multiply the columns are a solution of the system", 32).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Volvamos a los sistemas de ecuaciones. Un sistema <bookmark mark='s'/> tiene solución cuando existe un vector <bookmark mark='x'/> cuyo producto por la matriz de coeficientes es el vector del lado derecho.""",
                                    """Let us go back to systems of equations. A system <bookmark mark='s'/> has a solution when some vector, <bookmark mark='x'/> multiplied by the coefficient matrix, gives the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S), run_time=0.6)
            self.wait_until_bookmark("x")
            antes = destaca(self, [S.p[1]], factor=1.5)
        self.wait(0.3)
        suelta(self, [S.p[1]], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y eso es justo lo que pide <bookmark mark='d'/> la definición del espacio columna.""",
                                    """And that is exactly what <bookmark mark='d'/> the definition of the column space asks for.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.7)
            self.play(Create(m_cond), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, un sistema tiene solución <bookmark mark='t'/> si, y solo si, <bookmark mark='i'/> su lado derecho pertenece al espacio columna de la matriz de coeficientes.""",
                                    """So a system has a solution <bookmark mark='t'/> if, and only if, <bookmark mark='i'/> its right-hand side belongs to the column space of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_s), FadeOut(m_cond), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(sii), FadeIn(P), run_time=0.7)
        self.play(Create(m_e), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""En el ejemplo del principio, <bookmark mark='v'/> este vector pertenece al espacio columna, <bookmark mark='k'/> porque es una combinación lineal de las columnas.""",
                                    """In the example from the beginning, <bookmark mark='v'/> this vector belongs to the column space, <bookmark mark='k'/> because it is a linear combination of the columns.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(VBN), FadeIn(ENf), FadeIn(CAf), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(x) for x in cn], *[FadeIn(x) for x in ks], FadeIn(mas2[0]), FadeIn(IG4), run_time=0.8)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Y los números que multiplican a las columnas <bookmark mark='c'/> son una solución del sistema.""",
                                    """And the numbers that multiply the columns <bookmark mark='c'/> are a solution of the system.""")) as tracker:
            self.wait_until_bookmark("c")
            antes = destaca(self, ks, factor=1.5)
            self.play(FadeIn(r_k), run_time=0.6)
        self.wait(0.4)
        suelta(self, ks, antes)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El espacio columna y la eliminación", "The column space and elimination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.75
        MA, FL, MK = matriz(A4_COLS, escala=ES), flecha_su(*PASO4, font_size=52, nl=2), matriz(K4_COLS, escala=ES)
        esquema([MA, FL, MK], 1.65, buff=0.4)
        LA = formula(AM, font_size=40).next_to(MA, DOWN, buff=0.22)
        LK = colorea(tx(t_Msu(*PASO4), font_size=40), {0: COLOR_MA, **k_tau(1, 2)}, 11)
        LK.shift([MK.get_x() - LK[0][0].get_x(), LA.p[0].get_y() - LK[0][0].get_y(), 0])
        f_i, f_j, f_u, f_n = franja_columna(MA, 0), franja_columna(MA, 1, COLOR_TAU), franja_columna(MK, 0, GRAY_B), franja_columna(MK, 1, COLOR_TAU)
        cs, ns, ms, IG, k2, comb = combinacion_num(A4_COLS, ["(-2)", "1"], vector_col(K4_COLS[1], WHITE, 0.7), 0.7, color_num=COLOR_ESCALAR)
        # la columna nueva a la izquierda del igual: columna nueva = combinación de las columnas iniciales
        fila([k2, IG, cs[0], ns[0], ms[0], cs[1], ns[1]], pegados=(2, 5)).move_to([-3.5, -1.75, 0])
        PER = formula(lista_h(K4_COLS[0]), (r",\;\;", 1), lista_h(K4_COLS[1]), EN, COL, font_size=40).move_to([3.5, -1.75, 0])
        
        with self.voiceover(text=tr("""Veamos lo que le ocurre al espacio columna cuando aplicamos una transformación elemental a las columnas de la matriz.""",
                                    """Let us see what happens to the column space when we apply an elementary operation to the columns of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.play(FadeIn(MA), FadeIn(LA), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A la segunda columna de esta matriz <bookmark mark='t'/> le restamos el doble de la primera.""",
                                    """From the second column of this matrix <bookmark mark='t'/> we subtract twice the first.""")) as tracker:
            self.play(FadeIn(f_j), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(FadeIn(FL, shift=0.3*RIGHT), FadeIn(f_i), run_time=0.7)
            self.play(FadeIn(MK.get_brackets()), *[TransformFromCopy(MA.get_columns()[j], MK.get_columns()[j]) for j in range(2)], FadeIn(LK), run_time=1.1)
        self.play(FadeOut(f_i), FadeOut(f_j), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera columna <bookmark mark='u'/> no cambia. Y la nueva segunda columna <bookmark mark='n'/> es una combinación lineal de las columnas de la matriz inicial.""",
                                    """The first column <bookmark mark='u'/> does not change. And the new second column <bookmark mark='n'/> is a linear combination of the columns of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(f_u), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f_u), FadeIn(f_n), run_time=0.4)
            self.play(TransformFromCopy(MK.get_columns()[1], k2.get_entries()), FadeIn(k2.get_brackets()), FadeIn(IG), run_time=0.8)
            self.play(*[TransformFromCopy(MA.get_columns()[j], cs[j].get_entries()) for j in range(2)], *[FadeIn(cs[j].get_brackets()) for j in range(2)],
                      *[FadeIn(x) for x in ns], FadeIn(ms[0]), run_time=1.0)
        self.play(FadeOut(f_n), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que las dos columnas de la nueva matriz <bookmark mark='p'/> pertenecen al espacio columna de la matriz inicial.""",
                                    """So both columns of the new matrix <bookmark mark='p'/> belong to the column space of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(*[TransformFromCopy(MK.get_columns()[j], PER.p[2*j]) for j in range(2)], FadeIn(PER.p[1]), run_time=0.9)
            self.play(FadeIn(PER.p[3]), FadeIn(PER.p[4]), run_time=0.6)
        self.wait(1.6)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La eliminación no cambia el espacio columna", "Elimination does not change the column space"), font_size=42).set_color(COLOR_TITULO).to_edge(UP)
        EA, FS, ET = formula(AM, font_size=56), flecha_sec(52), formula(AT, font_size=56)
        esquema([EA, FS, ET], 2.15, buff=0.3, x=-3.7)
        vuelta = Arrow([FS.get_right()[0], 1.72, 0], [FS.get_left()[0], 1.72, 0], buff=0, color=COLOR_TAU, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        r_v = rotulo("transformaciones inversas", "inverse operations", 26, COLOR_TAU).next_to(vuelta, DOWN, buff=0.1)
        ENU = formula(COL, "=", COLT, font_size=52).move_to([3.4, 2.15, 0])
        m_enu = marco(ENU, buff=0.2)
        X0, YS = -6.2, [0.5, -0.45, -1.4, -2.35]
        L1, L2 = formula(acol("j"), EN, COL, font_size=44), formula(ATJ, EN, COL, font_size=44)
        L3, L4 = formula(COLT, SUB, COL, font_size=44), formula(COL, SUB, COLT, font_size=44)
        for L, y in zip((L1, L2, L3, L4), YS):
            L.next_to([X0, y, 0], RIGHT, buff=0)
        r1 = rotulo("las columnas de la matriz inicial", "the columns of the initial matrix", 30)
        r2 = rotulo2(["un subespacio es cerrado para la suma", "y para el producto por escalares"],
                     ["a subspace is closed under addition", "and under scalar multiplication"], 30)
        r3 = rotulo("y, con las columnas, sus combinaciones lineales", "and, with the columns, their linear combinations", 30)
        r4 = rotulo("por la misma razón, al deshacer la secuencia", "for the same reason, undoing the sequence", 30)
        for r, y in zip((r1, r2, r3, r4), YS):
            r.next_to([-1.2, y, 0], RIGHT, buff=0)
        r_fin = rotulo2(["todas las matrices que aparecen en la eliminación", "tienen el mismo espacio columna"],
                        ["all the matrices that appear during elimination", "have the same column space"], 32, WHITE).move_to([0, -3.35, 0])
        
        with self.voiceover(text=tr("""Ocurre lo mismo con cualquier matriz <bookmark mark='a'/> y con cualquier secuencia <bookmark mark='s'/> de transformaciones elementales de sus columnas. Vamos a demostrar que la matriz transformada <bookmark mark='e'/> tiene el mismo espacio columna que la matriz inicial.""",
                                    """The same happens with any matrix <bookmark mark='a'/> and with any sequence <bookmark mark='s'/> of elementary operations on its columns. We are going to prove that the transformed matrix <bookmark mark='e'/> has the same column space as the initial matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(EA), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(FS, shift=0.3*RIGHT), run_time=0.6)
            self.play(TransformFromCopy(EA.p[0], ET.p[0][0]), TransformFromCopy(FS.op, ET.p[0][1:]), run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ENU), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las columnas de la matriz inicial <bookmark mark='l'/> pertenecen a su espacio columna.""",
                                    """The columns of the initial matrix <bookmark mark='l'/> belong to its column space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(L1), FadeIn(r1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una transformación elemental suma a una columna un múltiplo de otra, o multiplica una columna por un número. Y el espacio columna es un subespacio: <bookmark mark='r'/> es cerrado para esas dos operaciones.""",
                                    """An elementary operation adds a multiple of one column to another, or multiplies a column by a number. And the column space is a subspace: <bookmark mark='r'/> it is closed under those two operations.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r2), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así que, tras cada transformación, las columnas de la matriz <bookmark mark='l'/> siguen en el espacio columna de la matriz inicial.""",
                                    """So, after each operation, the columns of the matrix <bookmark mark='l'/> are still in the column space of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(TransformFromCopy(L1.p[0][0], L2.p[0][1]), TransformFromCopy(L1.p[0][1:], L2.p[0][10:]), FadeIn(L2.p[0][0]), FadeIn(L2.p[0][2:10]),
                      TransformFromCopy(L1.p[1], L2.p[1]), TransformFromCopy(L1.p[2], L2.p[2]), run_time=1.1)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Y con ellas, todas sus combinaciones lineales. Es decir, el espacio columna de la matriz transformada <bookmark mark='l'/> está contenido en el de la matriz inicial.""",
                                    """And with them, all their linear combinations. That is, the column space of the transformed matrix <bookmark mark='l'/> is contained in that of the initial matrix.""")) as tracker:
            self.play(FadeIn(r3), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeIn(L3), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Pero toda transformación elemental se puede deshacer con otra. Así que hay una secuencia <bookmark mark='v'/> que nos devuelve de la matriz transformada a la inicial.""",
                                    """But every elementary operation can be undone by another one. So there is a sequence <bookmark mark='v'/> that takes us back from the transformed matrix to the initial one.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(GrowArrow(vuelta), FadeIn(r_v), run_time=0.9)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Por la misma razón, el espacio columna de la matriz inicial <bookmark mark='l'/> está contenido en el de la transformada.""",
                                    """For the same reason, the column space of the initial matrix <bookmark mark='l'/> is contained in that of the transformed one.""")) as tracker:
            self.play(FadeIn(r4), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(TransformFromCopy(L3.p[2], L4.p[0]), TransformFromCopy(L3.p[0], L4.p[2]), FadeIn(L4.p[1]), run_time=1.1)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Cada uno de los dos conjuntos está contenido en el otro: <bookmark mark='i'/> son el mismo conjunto.""",
                                    """Each of the two sets is contained in the other: <bookmark mark='i'/> they are the same set.""")) as tracker:
            antes = destaca(self, [L3.p[1], L4.p[1]], factor=1.5)
            self.wait_until_bookmark("i")
            suelta(self, [L3.p[1], L4.p[1]], antes)
            self.play(Create(m_enu), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Al aplicar la eliminación, <bookmark mark='m'/> todas las matrices que aparecen tienen el mismo espacio columna.""",
                                    """When we apply elimination, <bookmark mark='m'/> all the matrices that appear have the same column space.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(r_fin), run_time=0.7)
        self.wait(1.6)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("De vuelta al ejemplo", "Back to the example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.7
        MA, FL, MK = matriz(A4_COLS, escala=ES), flecha_su(*PASO4, font_size=48, nl=2), matriz(K4_COLS, escala=ES)
        esquema([MA, FL, MK], 2.0, buff=0.4, x=-3.3)
        r_m = rotulo2(["las dos matrices tienen", "el mismo espacio columna"], ["the two matrices have", "the same column space"], 34).move_to([3.5, 2.0, 0])
        VPQ = vector_sim(["p", "p+q", "q"], WHITE, ES)
        kc, pq, ms, IG, _, comb = combinacion_num(K4_COLS, ["p", "q"], VPQ, ES, color_num=COLOR_ESCALAR)
        comb.move_to([-3.3, 0.0, 0])
        r_pq = rotulo2(["la segunda componente", "es la suma de las otras dos"], ["the second component", "is the sum of the other two"], 34).move_to([3.5, 0.0, 0])
        SI = formula(lista_h(B4, COLOR_LD), EN, COL, font_size=44).move_to([-3.3, -1.65, 0])
        NO = formula(lista_h(NO4, COLOR_LD), NOEN, COL, font_size=44).move_to([3.5, -1.65, 0])
        SN = formula(AM, XN, "=", lista_h(NO4, COLOR_LD), font_size=40)
        t_no = rotulo("no tiene solución", "has no solution", 36, COLOR_NO)
        fila([SN, t_no], buff=0.3).move_to([3.5, -2.75, 0])
        
        with self.voiceover(text=tr("""Volvamos al ejemplo. Estas dos matrices <bookmark mark='m'/> tienen el mismo espacio columna. Y en la segunda es más fácil ver los vectores que contiene.""",
                                    """Let us go back to the example. These two matrices <bookmark mark='m'/> have the same column space. And in the second one it is easier to see the vectors it contains.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(FL), FadeIn(MK), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(r_m), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si multiplicamos sus columnas por dos números y las sumamos, <bookmark mark='c'/> obtenemos un vector como este: <bookmark mark='s'/> su segunda componente es la suma de las otras dos.""",
                                    """If we multiply its columns by two numbers and add them, <bookmark mark='c'/> we get a vector like this one: <bookmark mark='s'/> its second component is the sum of the other two.""")) as tracker:
            self.play(*[TransformFromCopy(MK.get_columns()[j], kc[j].get_entries()) for j in range(2)], *[FadeIn(kc[j].get_brackets()) for j in range(2)],
                      *[FadeIn(x) for x in pq], FadeIn(ms[0]), run_time=1.1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(IG), FadeIn(VPQ), run_time=0.7)
            self.wait_until_bookmark("s")
            medio = [VPQ.get_entries()[1]]
            antes = resalta(self, medio, factor=1.3)
            self.play(FadeIn(r_pq), run_time=0.6)
        self.wait(0.5)
        suelta(self, medio, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El vector del principio <bookmark mark='v'/> lo cumple: cinco es cuatro más uno. <bookmark mark='p'/> Pertenece al espacio columna, como ya sabíamos.""",
                                    """The vector from the beginning <bookmark mark='v'/> satisfies this: five is four plus one. <bookmark mark='p'/> It belongs to the column space, as we already knew.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(SI.p[0]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(SI.p[1]), FadeIn(SI.p[2]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veamos ahora <bookmark mark='w'/> este otro vector.""",
                                    """Now let us look at <bookmark mark='w'/> this other vector.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(FadeIn(NO.p[0]), run_time=0.6)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr(r"¿Pertenece este vector a $\cols{A}$?", r"Does this vector belong to $\cols{A}$?"),
                               invitacion_voz=tr("Pause el vídeo y decida si pertenece al espacio columna de la matriz.",
                                                 "Pause the video and decide whether it belongs to the column space of the matrix."))
        
        with self.voiceover(text=tr("""Su segunda componente <bookmark mark='d'/> es cero, y la suma de las otras dos es uno. Así que <bookmark mark='n'/> no pertenece al espacio columna, <bookmark mark='s'/> y el sistema que lo tiene como lado derecho no tiene solución.""",
                                    """Its second component <bookmark mark='d'/> is zero, and the sum of the other two is one. So <bookmark mark='n'/> it does not belong to the column space, <bookmark mark='s'/> and the system that has it as its right-hand side has no solution.""")) as tracker:
            self.wait_until_bookmark("d")
            cero = [NO.p[0][3]]
            antes = destaca(self, cero, factor=1.5)
            self.wait_until_bookmark("n")
            suelta(self, cero, antes)
            self.play(FadeIn(NO.p[1]), FadeIn(NO.p[2]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SN), FadeIn(t_no), run_time=0.7)
        self.wait(1.6)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = definicion(40).move_to([0, 2.2, 0])
        r_sub = frase((r"\cols{A}", None), tr(" es un subespacio de ", " is a subspace of "), (r"\R[m]", COLOR_CONJ), font_size=38, color=WHITE).move_to([0, 1.3, 0])
        pinta_cols(r_sub[0])
        S, t_s, sii, P = formula(AM, XN, "=", BN, font_size=44), rotulo("tiene solución", "has a solution", 38, WHITE), formula(SII, font_size=44), formula(BN, EN, COL, font_size=44)
        fila([S, t_s, sii, P], buff=0.35).move_to([0, 0.2, 0])
        ENU = formula(COL, "=", COLT, font_size=44)
        r_e = rotulo("las transformaciones elementales no lo cambian", "elementary operations do not change it", 32)
        fila([ENU, r_e], buff=0.6).move_to([0, -0.95, 0])
        PN, PC = formula(NUL, SUB, RN, font_size=46), formula(COL, SUB, RM, font_size=46)
        PN.move_to([-3.3, -2.25, 0]); PC.move_to([3.3, -2.25, 0])
        r_n = rotulo2(["las soluciones", "del sistema homogéneo"], ["the solutions", "of the homogeneous system"], 28).next_to(PN, DOWN, buff=0.2)
        r_c = rotulo2(["los lados derechos", "con los que hay solución"], ["the right-hand sides", "for which there is a solution"], 28).next_to(PC, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Resumamos. El espacio columna de una matriz <bookmark mark='d'/> es el conjunto de todas las combinaciones lineales de sus columnas. <bookmark mark='s'/> Es un subespacio de R m.""",
                                    """Let us sum up. The column space of a matrix <bookmark mark='d'/> is the set of all linear combinations of its columns. <bookmark mark='s'/> It is a subspace of R m.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sub), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un sistema de ecuaciones <bookmark mark='e'/> tiene solución si, y solo si, su lado derecho pertenece al espacio columna de la matriz de coeficientes.""",
                                    """A system of equations <bookmark mark='e'/> has a solution if, and only if, its right-hand side belongs to the column space of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(S), FadeIn(t_s), run_time=0.6)
            self.play(FadeIn(sii), FadeIn(P), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y las transformaciones elementales de las columnas <bookmark mark='t'/> no cambian el espacio columna.""",
                                    """And elementary operations on the columns <bookmark mark='t'/> do not change the column space.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ENU), FadeIn(r_e), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz tiene así dos subespacios asociados. Su espacio nulo <bookmark mark='n'/> contiene las soluciones del sistema homogéneo. Y su espacio columna <bookmark mark='c'/> contiene los lados derechos con los que el sistema tiene solución.""",
                                    """So a matrix has two associated subspaces. Its null space <bookmark mark='n'/> contains the solutions of the homogeneous system. And its column space <bookmark mark='c'/> contains the right-hand sides for which the system has a solution.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(PN), FadeIn(r_n), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(PC), FadeIn(r_c), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la lección ocho. En la próxima lección volveremos a los espacios vectoriales, y empezaremos por las combinaciones lineales de los vectores de un espacio vectorial cualquiera.""",
                                    """This video ends lecture eight. In the next lecture we will return to vector spaces, and we will begin with the linear combinations of the vectors of any vector space.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L08_V05_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L08_V05_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        ES = 0.7
        SIM = formula(AM, XN, "=", BN, font_size=52).move_to([-5.0, 2.15, 0])
        BR3 = formula(BN, EN, R3, font_size=44).move_to([-2.5, 2.15, 0])
        MA, VX, IG, VB = matriz(A4_COLS, escala=ES), vector_sim(["x_1", "x_2"], COLOR_X, ES), tx("=", font_size=44), vector_sim(["b_1", "b_2", "b_3"], COLOR_LD, ES)
        fila([MA, VX, IG, VB], pegados=(0,)).move_to([-3.9, 0.5, 0])
        inc = ["x_1", "x_2"]
        cols, xs_, mas, IG2, VB2, comb = combinacion_num(A4_COLS, inc, vector_sim(["b_1", "b_2", "b_3"], COLOR_LD, ES), ES)
        comb.move_to([3.2, 0.5, 0])
        MA2, VX2, IG3, VBN = matriz(A4_COLS, escala=ES), vector_sim(["x_1", "x_2"], COLOR_X, ES), tx("=", font_size=44), vector_col(B4, COLOR_LD, ES)
        fila([MA2, VX2, IG3, VBN], pegados=(0,)).move_to([-3.9, -1.75, 0])
        cn, ks, mas2, IG4, VBN2, comb2 = combinacion_num(A4_COLS, SOL4, vector_col(B4, COLOR_LD, ES), ES)
        comb2.move_to([3.2, -1.75, 0])
        SOL = formula(XN, "=", lista_h(SOL4, COLOR_X), font_size=40)
        r_s = rotulo("una solución:", "a solution:", 32)
        fila([r_s, SOL], buff=0.3).move_to([3.2, -3.15, 0])
        m_c = marco(VGroup(cols[0], xs_[0], mas[0], cols[1], xs_[1]), COLOR_CONJ, 0.15)
        r_c = rotulo("combinaciones lineales de las columnas", "linear combinations of the columns", 30, COLOR_CONJ).next_to(m_c, UP, buff=0.15)
        
        with self.voiceover(text=tr("""En este vídeo definiremos el espacio columna de una matriz: el conjunto de los vectores del lado derecho con los que un sistema de ecuaciones tiene solución.""",
                                    """In this video we will define the column space of a matrix: the set of right-hand side vectors for which a system of equations has a solution.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='m'/> esta matriz, y un sistema de ecuaciones <bookmark mark='s'/> que la tiene como matriz de coeficientes. El vector del lado derecho <bookmark mark='b'/> puede ser cualquier vector de R tres.""",
                                    """Let us take <bookmark mark='m'/> this matrix, and a system of equations <bookmark mark='s'/> that has it as its coefficient matrix. The right-hand side vector <bookmark mark='b'/> can be any vector of R three.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(MA), FadeIn(SIM.p[0]), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VX), FadeIn(IG), FadeIn(SIM.p[1]), FadeIn(SIM.p[2]), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(VB), FadeIn(SIM.p[3]), FadeIn(BR3), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El lado izquierdo <bookmark mark='c'/> es una combinación lineal de las columnas de la matriz: <bookmark mark='k'/> cada columna, multiplicada por una incógnita.""",
                                    """The left-hand side <bookmark mark='c'/> is a linear combination of the columns of the matrix: <bookmark mark='k'/> each column, multiplied by an unknown.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[TransformFromCopy(MA.get_columns()[j], cols[j].get_entries()) for j in range(2)],
                      *[FadeIn(cols[j].get_brackets()) for j in range(2)],
                      *[TransformFromCopy(VX.get_entries()[j], xs_[j]) for j in range(2)],
                      FadeIn(mas[0]), FadeIn(IG2), TransformFromCopy(VB, VB2), run_time=1.3)
            self.wait_until_bookmark("k")
            antes = destaca(self, xs_, factor=1.4)
        self.wait(0.4)
        suelta(self, xs_, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con este lado derecho, <bookmark mark='v'/> por ejemplo, el sistema tiene solución. <bookmark mark='k'/> Si multiplicamos la primera columna por dos y la segunda por uno, la suma es ese vector. <bookmark mark='s'/> Así que estos dos números forman una solución.""",
                                    """With this right-hand side, <bookmark mark='v'/> for example, the system has a solution. <bookmark mark='k'/> If we multiply the first column by two and the second by one, the sum is that vector. <bookmark mark='s'/> So these two numbers form a solution.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(MA2), FadeIn(VX2), FadeIn(IG3), FadeIn(VBN), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(x) for x in cn], FadeIn(mas2[0]), FadeIn(IG4), TransformFromCopy(VBN, VBN2), run_time=0.8)
            self.play(*[FadeIn(x, scale=1.5) for x in ks], run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_s), *[TransformFromCopy(ks[j], SOL.p[2][1 + 2*j]) for j in range(2)],
                      FadeIn(SOL.p[0]), FadeIn(SOL.p[1]), FadeIn(VGroup(SOL.p[2][0], SOL.p[2][2], SOL.p[2][4], SOL.p[2][5])), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Al conjunto de todos los vectores <bookmark mark='r'/> que son combinación lineal de las columnas de una matriz le vamos a dar un nombre.""",
                                    """We are going to give a name to the set of all the vectors <bookmark mark='r'/> that are linear combinations of the columns of a matrix.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(Create(m_c), FadeIn(r_c), run_time=0.8)
        self.wait(1.4)   # entre escenas

class L08_V05_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El espacio columna", "The column space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ORD = formula(AM, EN, RMN, font_size=44).move_to([-4.0, 2.2, 0])
        CRM = formula(acol(1), COMAS, acol("n"), EN, RM, font_size=44).move_to([2.8, 2.2, 0])
        nombre = rotulo("espacio columna de la matriz", "column space of the matrix", 38, WHITE)
        CA = formula(COL, font_size=64)
        fila([nombre, CA], buff=0.5).move_to([0, 0.95, 0])
        COMB = formula(acol(1), xs(1), "+", PUNTOS, "+", acol("n"), xs("n"), "=", AM, XN, font_size=44)
        XRN = formula(XN, EN, RN, font_size=40)
        fila([COMB, XRN], buff=0.9).move_to([0, -0.45, 0])
        DEF = definicion(44).move_to([0, -2.0, 0])
        m_def = marco(DEF, COLOR_CONJ, 0.22)
        
        with self.voiceover(text=tr("""Tomemos una matriz <bookmark mark='o'/> de orden 'm' por 'n'. Sus columnas <bookmark mark='c'/> son vectores de R m: tienen una componente por cada fila de la matriz.""",
                                    """Let us take a matrix <bookmark mark='o'/> of order 'm' by 'n'. Its columns <bookmark mark='c'/> are vectors of R m: they have one component for each row of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(FadeIn(ORD), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(CRM), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""El conjunto de todas las combinaciones lineales de sus columnas se llama <bookmark mark='n'/> espacio columna de la matriz, <bookmark mark='s'/> y lo denotamos así.""",
                                    """The set of all linear combinations of its columns is called <bookmark mark='n'/> the column space of the matrix, <bookmark mark='s'/> and we denote it like this.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(nombre), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(CA, scale=1.3), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Una combinación lineal de las columnas <bookmark mark='k'/> es el producto de la matriz <bookmark mark='p'/> por un vector de R n.""",
                                    """A linear combination of the columns <bookmark mark='k'/> is the product of the matrix <bookmark mark='p'/> by a vector of R n.""")) as tracker:
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(COMB.p[k]) for k in range(7)], run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(COMB.p[k]) for k in range(7, 10)], FadeIn(XRN), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Así pues, el espacio columna <bookmark mark='a'/> es el conjunto <bookmark mark='b'/> de los vectores de R m <bookmark mark='e'/> que son el producto de la matriz por algún vector.""",
                                    """So the column space <bookmark mark='a'/> is the set <bookmark mark='b'/> of the vectors of R m <bookmark mark='e'/> that are the product of the matrix by some vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(CA.p[0], DEF.p[0]), FadeIn(DEF.p[1]), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(*[FadeIn(DEF.p[k]) for k in range(2, 6)], FadeIn(DEF.p[16]), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(DEF.p[k]) for k in range(6, 12)], run_time=0.6)
            self.play(*[TransformFromCopy(COMB.p[k], DEF.p[j]) for k, j in ((8, 14), (9, 15))], FadeIn(DEF.p[12]), FadeIn(DEF.p[13]), run_time=0.8)
        self.play(Create(m_def), run_time=0.7)
        self.wait(1.6)   # entre escenas

class L08_V05_E03_EsUnSubespacio(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Es un subespacio", "It is a subspace"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        rec = rotulo2(["las combinaciones lineales de una lista de vectores", "de un espacio vectorial forman un subespacio"],
                      ["the linear combinations of a list of vectors", "of a vector space form a subspace"], 34).move_to([0, 2.1, 0])
        CRM = formula(acol(1), COMAS, acol("n"), EN, RM, font_size=44).move_to([-3.7, 0.7, 0])
        r_k = frase((r"\cols{A}", None), tr(": todas sus combinaciones lineales", ": all their linear combinations"), font_size=36).move_to([2.9, 0.7, 0])
        pinta_cols(r_k[0])
        ENU = frase((r"\cols{A}", None), tr(" es un subespacio de ", " is a subspace of "), (r"\R[m]", COLOR_CONJ), font_size=46, color=WHITE).move_to([0, -0.7, 0])
        pinta_cols(ENU[0])
        m_enu = marco(ENU, buff=0.22)
        Z = formula(ZN, EN, COL, font_size=44).move_to([-4.9, -2.45, 0])
        CJ2 = formula(acol("j"), EN, COL, font_size=44).move_to([-0.9, -2.45, 0])
        CJ = formula(acol("j"), "=", AIJ, font_size=44).move_to([3.9, -2.45, 0])
        
        with self.voiceover(text=tr("""Ya vimos que las combinaciones lineales de una lista de vectores de un espacio vectorial <bookmark mark='r'/> forman un subespacio.""",
                                    """We already saw that the linear combinations of a list of vectors of a vector space <bookmark mark='r'/> form a subspace.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(rec), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las columnas de la matriz <bookmark mark='c'/> son vectores de R m, <bookmark mark='k'/> y el espacio columna es el conjunto de todas sus combinaciones lineales.""",
                                    """The columns of the matrix <bookmark mark='c'/> are vectors of R m, <bookmark mark='k'/> and the column space is the set of all their linear combinations.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(CRM), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(FadeIn(r_k), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, el espacio columna de una matriz de 'm' filas <bookmark mark='e'/> es un subespacio de R m.""",
                                    """Therefore, the column space of a matrix with 'm' rows <bookmark mark='e'/> is a subspace of R m.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(ENU), run_time=0.7)
            self.play(Create(m_enu), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Como todo subespacio, contiene <bookmark mark='z'/> al vector nulo. Y contiene también <bookmark mark='p'/> a cada columna de la matriz, <bookmark mark='j'/> porque una columna es el producto de la matriz por una columna de la identidad.""",
                                    """Like every subspace, it contains <bookmark mark='z'/> the zero vector. And it also contains <bookmark mark='p'/> each column of the matrix, <bookmark mark='j'/> because a column is the product of the matrix by a column of the identity.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(Z), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(CJ2), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(CJ), run_time=0.7)
        self.wait(1.6)   # entre escenas

class L08_V05_E04_SistemasConSolucion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sistemas con solución", "Systems that have a solution"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.7
        DEF = definicion(40).move_to([0, 2.15, 0])
        m_cond = marco(VGroup(*DEF.p[7:16]), buff=0.1)
        S, t_s, sii, P = formula(AM, XN, "=", BN, font_size=48), rotulo("tiene solución", "has a solution", 40, WHITE), formula(SII, font_size=48), formula(BN, EN, COL, font_size=48)
        fila([S, t_s, sii, P], buff=0.35).move_to([0, 0.6, 0])
        m_e = marco(VGroup(S, t_s, sii, P), buff=0.22)
        ENf, CAf = formula(EN, font_size=48), formula(COL, font_size=48)
        cn, ks, mas2, IG4, VBN, comb = combinacion_num(A4_COLS, SOL4, vector_col(B4, COLOR_LD, ES), ES)
        fila([comb, ENf, CAf], buff=0.3).move_to([0, -1.45, 0])
        r_k = rotulo("los números que multiplican a las columnas son una solución del sistema",
                     "the numbers that multiply the columns are a solution of the system", 32).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Volvamos a los sistemas de ecuaciones. Un sistema <bookmark mark='s'/> tiene solución cuando existe un vector <bookmark mark='x'/> cuyo producto por la matriz de coeficientes es el vector del lado derecho.""",
                                    """Let us go back to systems of equations. A system <bookmark mark='s'/> has a solution when some vector, <bookmark mark='x'/> multiplied by the coefficient matrix, gives the right-hand side vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(FadeIn(S), run_time=0.6)
            self.wait_until_bookmark("x")
            antes = destaca(self, [S.p[1]], factor=1.5)
        self.wait(0.3)
        suelta(self, [S.p[1]], antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y eso es justo lo que pide <bookmark mark='d'/> la definición del espacio columna.""",
                                    """And that is exactly what <bookmark mark='d'/> the definition of the column space asks for.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.7)
            self.play(Create(m_cond), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, un sistema tiene solución <bookmark mark='t'/> si, y solo si, <bookmark mark='i'/> su lado derecho pertenece al espacio columna de la matriz de coeficientes.""",
                                    """So a system has a solution <bookmark mark='t'/> if, and only if, <bookmark mark='i'/> its right-hand side belongs to the column space of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(t_s), FadeOut(m_cond), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(sii), FadeIn(P), run_time=0.7)
        self.play(Create(m_e), run_time=0.7)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""En el ejemplo del principio, <bookmark mark='v'/> este vector pertenece al espacio columna, <bookmark mark='k'/> porque es una combinación lineal de las columnas.""",
                                    """In the example from the beginning, <bookmark mark='v'/> this vector belongs to the column space, <bookmark mark='k'/> because it is a linear combination of the columns.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(VBN), FadeIn(ENf), FadeIn(CAf), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(*[FadeIn(x) for x in cn], *[FadeIn(x) for x in ks], FadeIn(mas2[0]), FadeIn(IG4), run_time=0.8)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Y los números que multiplican a las columnas <bookmark mark='c'/> son una solución del sistema.""",
                                    """And the numbers that multiply the columns <bookmark mark='c'/> are a solution of the system.""")) as tracker:
            self.wait_until_bookmark("c")
            antes = destaca(self, ks, factor=1.5)
            self.play(FadeIn(r_k), run_time=0.6)
        self.wait(0.4)
        suelta(self, ks, antes)
        self.wait(1.4)   # entre escenas

class L08_V05_E05_UnaTransformacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El espacio columna y la eliminación", "The column space and elimination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.75
        MA, FL, MK = matriz(A4_COLS, escala=ES), flecha_su(*PASO4, font_size=52, nl=2), matriz(K4_COLS, escala=ES)
        esquema([MA, FL, MK], 1.65, buff=0.4)
        LA = formula(AM, font_size=40).next_to(MA, DOWN, buff=0.22)
        LK = colorea(tx(t_Msu(*PASO4), font_size=40), {0: COLOR_MA, **k_tau(1, 2)}, 11)
        LK.shift([MK.get_x() - LK[0][0].get_x(), LA.p[0].get_y() - LK[0][0].get_y(), 0])
        f_i, f_j, f_u, f_n = franja_columna(MA, 0), franja_columna(MA, 1, COLOR_TAU), franja_columna(MK, 0, GRAY_B), franja_columna(MK, 1, COLOR_TAU)
        cs, ns, ms, IG, k2, comb = combinacion_num(A4_COLS, ["(-2)", "1"], vector_col(K4_COLS[1], WHITE, 0.7), 0.7, color_num=COLOR_ESCALAR)
        # la columna nueva a la izquierda del igual: columna nueva = combinación de las columnas iniciales
        fila([k2, IG, cs[0], ns[0], ms[0], cs[1], ns[1]], pegados=(2, 5)).move_to([-3.5, -1.75, 0])
        PER = formula(lista_h(K4_COLS[0]), (r",\;\;", 1), lista_h(K4_COLS[1]), EN, COL, font_size=40).move_to([3.5, -1.75, 0])
        
        with self.voiceover(text=tr("""Veamos lo que le ocurre al espacio columna cuando aplicamos una transformación elemental a las columnas de la matriz.""",
                                    """Let us see what happens to the column space when we apply an elementary operation to the columns of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.play(FadeIn(MA), FadeIn(LA), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""A la segunda columna de esta matriz <bookmark mark='t'/> le restamos el doble de la primera.""",
                                    """From the second column of this matrix <bookmark mark='t'/> we subtract twice the first.""")) as tracker:
            self.play(FadeIn(f_j), run_time=0.4)
            self.wait_until_bookmark("t")
            self.play(FadeIn(FL, shift=0.3*RIGHT), FadeIn(f_i), run_time=0.7)
            self.play(FadeIn(MK.get_brackets()), *[TransformFromCopy(MA.get_columns()[j], MK.get_columns()[j]) for j in range(2)], FadeIn(LK), run_time=1.1)
        self.play(FadeOut(f_i), FadeOut(f_j), run_time=0.4)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera columna <bookmark mark='u'/> no cambia. Y la nueva segunda columna <bookmark mark='n'/> es una combinación lineal de las columnas de la matriz inicial.""",
                                    """The first column <bookmark mark='u'/> does not change. And the new second column <bookmark mark='n'/> is a linear combination of the columns of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(f_u), run_time=0.4)
            self.wait_until_bookmark("n")
            self.play(FadeOut(f_u), FadeIn(f_n), run_time=0.4)
            self.play(TransformFromCopy(MK.get_columns()[1], k2.get_entries()), FadeIn(k2.get_brackets()), FadeIn(IG), run_time=0.8)
            self.play(*[TransformFromCopy(MA.get_columns()[j], cs[j].get_entries()) for j in range(2)], *[FadeIn(cs[j].get_brackets()) for j in range(2)],
                      *[FadeIn(x) for x in ns], FadeIn(ms[0]), run_time=1.0)
        self.play(FadeOut(f_n), run_time=0.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que las dos columnas de la nueva matriz <bookmark mark='p'/> pertenecen al espacio columna de la matriz inicial.""",
                                    """So both columns of the new matrix <bookmark mark='p'/> belong to the column space of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(*[TransformFromCopy(MK.get_columns()[j], PER.p[2*j]) for j in range(2)], FadeIn(PER.p[1]), run_time=0.9)
            self.play(FadeIn(PER.p[3]), FadeIn(PER.p[4]), run_time=0.6)
        self.wait(1.6)   # entre escenas

class L08_V05_E06_Demostracion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La eliminación no cambia el espacio columna", "Elimination does not change the column space"), font_size=42).set_color(COLOR_TITULO).to_edge(UP)
        EA, FS, ET = formula(AM, font_size=56), flecha_sec(52), formula(AT, font_size=56)
        esquema([EA, FS, ET], 2.15, buff=0.3, x=-3.7)
        vuelta = Arrow([FS.get_right()[0], 1.72, 0], [FS.get_left()[0], 1.72, 0], buff=0, color=COLOR_TAU, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        r_v = rotulo("transformaciones inversas", "inverse operations", 26, COLOR_TAU).next_to(vuelta, DOWN, buff=0.1)
        ENU = formula(COL, "=", COLT, font_size=52).move_to([3.4, 2.15, 0])
        m_enu = marco(ENU, buff=0.2)
        X0, YS = -6.2, [0.5, -0.45, -1.4, -2.35]
        L1, L2 = formula(acol("j"), EN, COL, font_size=44), formula(ATJ, EN, COL, font_size=44)
        L3, L4 = formula(COLT, SUB, COL, font_size=44), formula(COL, SUB, COLT, font_size=44)
        for L, y in zip((L1, L2, L3, L4), YS):
            L.next_to([X0, y, 0], RIGHT, buff=0)
        r1 = rotulo("las columnas de la matriz inicial", "the columns of the initial matrix", 30)
        r2 = rotulo2(["un subespacio es cerrado para la suma", "y para el producto por escalares"],
                     ["a subspace is closed under addition", "and under scalar multiplication"], 30)
        r3 = rotulo("y, con las columnas, sus combinaciones lineales", "and, with the columns, their linear combinations", 30)
        r4 = rotulo("por la misma razón, al deshacer la secuencia", "for the same reason, undoing the sequence", 30)
        for r, y in zip((r1, r2, r3, r4), YS):
            r.next_to([-1.2, y, 0], RIGHT, buff=0)
        r_fin = rotulo2(["todas las matrices que aparecen en la eliminación", "tienen el mismo espacio columna"],
                        ["all the matrices that appear during elimination", "have the same column space"], 32, WHITE).move_to([0, -3.35, 0])
        
        with self.voiceover(text=tr("""Ocurre lo mismo con cualquier matriz <bookmark mark='a'/> y con cualquier secuencia <bookmark mark='s'/> de transformaciones elementales de sus columnas. Vamos a demostrar que la matriz transformada <bookmark mark='e'/> tiene el mismo espacio columna que la matriz inicial.""",
                                    """The same happens with any matrix <bookmark mark='a'/> and with any sequence <bookmark mark='s'/> of elementary operations on its columns. We are going to prove that the transformed matrix <bookmark mark='e'/> has the same column space as the initial matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(EA), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(FS, shift=0.3*RIGHT), run_time=0.6)
            self.play(TransformFromCopy(EA.p[0], ET.p[0][0]), TransformFromCopy(FS.op, ET.p[0][1:]), run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(ENU), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las columnas de la matriz inicial <bookmark mark='l'/> pertenecen a su espacio columna.""",
                                    """The columns of the initial matrix <bookmark mark='l'/> belong to its column space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(L1), FadeIn(r1), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una transformación elemental suma a una columna un múltiplo de otra, o multiplica una columna por un número. Y el espacio columna es un subespacio: <bookmark mark='r'/> es cerrado para esas dos operaciones.""",
                                    """An elementary operation adds a multiple of one column to another, or multiplies a column by a number. And the column space is a subspace: <bookmark mark='r'/> it is closed under those two operations.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(r2), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así que, tras cada transformación, las columnas de la matriz <bookmark mark='l'/> siguen en el espacio columna de la matriz inicial.""",
                                    """So, after each operation, the columns of the matrix <bookmark mark='l'/> are still in the column space of the initial matrix.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(TransformFromCopy(L1.p[0][0], L2.p[0][1]), TransformFromCopy(L1.p[0][1:], L2.p[0][10:]), FadeIn(L2.p[0][0]), FadeIn(L2.p[0][2:10]),
                      TransformFromCopy(L1.p[1], L2.p[1]), TransformFromCopy(L1.p[2], L2.p[2]), run_time=1.1)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Y con ellas, todas sus combinaciones lineales. Es decir, el espacio columna de la matriz transformada <bookmark mark='l'/> está contenido en el de la matriz inicial.""",
                                    """And with them, all their linear combinations. That is, the column space of the transformed matrix <bookmark mark='l'/> is contained in that of the initial matrix.""")) as tracker:
            self.play(FadeIn(r3), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeIn(L3), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Pero toda transformación elemental se puede deshacer con otra. Así que hay una secuencia <bookmark mark='v'/> que nos devuelve de la matriz transformada a la inicial.""",
                                    """But every elementary operation can be undone by another one. So there is a sequence <bookmark mark='v'/> that takes us back from the transformed matrix to the initial one.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(GrowArrow(vuelta), FadeIn(r_v), run_time=0.9)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Por la misma razón, el espacio columna de la matriz inicial <bookmark mark='l'/> está contenido en el de la transformada.""",
                                    """For the same reason, the column space of the initial matrix <bookmark mark='l'/> is contained in that of the transformed one.""")) as tracker:
            self.play(FadeIn(r4), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(TransformFromCopy(L3.p[2], L4.p[0]), TransformFromCopy(L3.p[0], L4.p[2]), FadeIn(L4.p[1]), run_time=1.1)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Cada uno de los dos conjuntos está contenido en el otro: <bookmark mark='i'/> son el mismo conjunto.""",
                                    """Each of the two sets is contained in the other: <bookmark mark='i'/> they are the same set.""")) as tracker:
            antes = destaca(self, [L3.p[1], L4.p[1]], factor=1.5)
            self.wait_until_bookmark("i")
            suelta(self, [L3.p[1], L4.p[1]], antes)
            self.play(Create(m_enu), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Al aplicar la eliminación, <bookmark mark='m'/> todas las matrices que aparecen tienen el mismo espacio columna.""",
                                    """When we apply elimination, <bookmark mark='m'/> all the matrices that appear have the same column space.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(r_fin), run_time=0.7)
        self.wait(1.6)   # entre escenas

class L08_V05_E07_DeVueltaAlEjemplo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("De vuelta al ejemplo", "Back to the example"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES = 0.7
        MA, FL, MK = matriz(A4_COLS, escala=ES), flecha_su(*PASO4, font_size=48, nl=2), matriz(K4_COLS, escala=ES)
        esquema([MA, FL, MK], 2.0, buff=0.4, x=-3.3)
        r_m = rotulo2(["las dos matrices tienen", "el mismo espacio columna"], ["the two matrices have", "the same column space"], 34).move_to([3.5, 2.0, 0])
        VPQ = vector_sim(["p", "p+q", "q"], WHITE, ES)
        kc, pq, ms, IG, _, comb = combinacion_num(K4_COLS, ["p", "q"], VPQ, ES, color_num=COLOR_ESCALAR)
        comb.move_to([-3.3, 0.0, 0])
        r_pq = rotulo2(["la segunda componente", "es la suma de las otras dos"], ["the second component", "is the sum of the other two"], 34).move_to([3.5, 0.0, 0])
        SI = formula(lista_h(B4, COLOR_LD), EN, COL, font_size=44).move_to([-3.3, -1.65, 0])
        NO = formula(lista_h(NO4, COLOR_LD), NOEN, COL, font_size=44).move_to([3.5, -1.65, 0])
        SN = formula(AM, XN, "=", lista_h(NO4, COLOR_LD), font_size=40)
        t_no = rotulo("no tiene solución", "has no solution", 36, COLOR_NO)
        fila([SN, t_no], buff=0.3).move_to([3.5, -2.75, 0])
        
        with self.voiceover(text=tr("""Volvamos al ejemplo. Estas dos matrices <bookmark mark='m'/> tienen el mismo espacio columna. Y en la segunda es más fácil ver los vectores que contiene.""",
                                    """Let us go back to the example. These two matrices <bookmark mark='m'/> have the same column space. And in the second one it is easier to see the vectors it contains.""")) as tracker:
            self.play(Write(cabecera), FadeIn(MA), FadeIn(FL), FadeIn(MK), run_time=0.9)
            self.wait_until_bookmark("m")
            self.play(FadeIn(r_m), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si multiplicamos sus columnas por dos números y las sumamos, <bookmark mark='c'/> obtenemos un vector como este: <bookmark mark='s'/> su segunda componente es la suma de las otras dos.""",
                                    """If we multiply its columns by two numbers and add them, <bookmark mark='c'/> we get a vector like this one: <bookmark mark='s'/> its second component is the sum of the other two.""")) as tracker:
            self.play(*[TransformFromCopy(MK.get_columns()[j], kc[j].get_entries()) for j in range(2)], *[FadeIn(kc[j].get_brackets()) for j in range(2)],
                      *[FadeIn(x) for x in pq], FadeIn(ms[0]), run_time=1.1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(IG), FadeIn(VPQ), run_time=0.7)
            self.wait_until_bookmark("s")
            medio = [VPQ.get_entries()[1]]
            antes = resalta(self, medio, factor=1.3)
            self.play(FadeIn(r_pq), run_time=0.6)
        self.wait(0.5)
        suelta(self, medio, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El vector del principio <bookmark mark='v'/> lo cumple: cinco es cuatro más uno. <bookmark mark='p'/> Pertenece al espacio columna, como ya sabíamos.""",
                                    """The vector from the beginning <bookmark mark='v'/> satisfies this: five is four plus one. <bookmark mark='p'/> It belongs to the column space, as we already knew.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(SI.p[0]), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(SI.p[1]), FadeIn(SI.p[2]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Veamos ahora <bookmark mark='w'/> este otro vector.""",
                                    """Now let us look at <bookmark mark='w'/> this other vector.""")) as tracker:
            self.wait_until_bookmark("w")
            self.play(FadeIn(NO.p[0]), run_time=0.6)
        self.wait(0.4)
        
        self.pausa_para_pensar(invitacion=tr(r"¿Pertenece este vector a $\cols{A}$?", r"Does this vector belong to $\cols{A}$?"),
                               invitacion_voz=tr("Pause el vídeo y decida si pertenece al espacio columna de la matriz.",
                                                 "Pause the video and decide whether it belongs to the column space of the matrix."))
        
        with self.voiceover(text=tr("""Su segunda componente <bookmark mark='d'/> es cero, y la suma de las otras dos es uno. Así que <bookmark mark='n'/> no pertenece al espacio columna, <bookmark mark='s'/> y el sistema que lo tiene como lado derecho no tiene solución.""",
                                    """Its second component <bookmark mark='d'/> is zero, and the sum of the other two is one. So <bookmark mark='n'/> it does not belong to the column space, <bookmark mark='s'/> and the system that has it as its right-hand side has no solution.""")) as tracker:
            self.wait_until_bookmark("d")
            cero = [NO.p[0][3]]
            antes = destaca(self, cero, factor=1.5)
            self.wait_until_bookmark("n")
            suelta(self, cero, antes)
            self.play(FadeIn(NO.p[1]), FadeIn(NO.p[2]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SN), FadeIn(t_no), run_time=0.7)
        self.wait(1.6)   # entre escenas

class L08_V05_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        DEF = definicion(40).move_to([0, 2.2, 0])
        r_sub = frase((r"\cols{A}", None), tr(" es un subespacio de ", " is a subspace of "), (r"\R[m]", COLOR_CONJ), font_size=38, color=WHITE).move_to([0, 1.3, 0])
        pinta_cols(r_sub[0])
        S, t_s, sii, P = formula(AM, XN, "=", BN, font_size=44), rotulo("tiene solución", "has a solution", 38, WHITE), formula(SII, font_size=44), formula(BN, EN, COL, font_size=44)
        fila([S, t_s, sii, P], buff=0.35).move_to([0, 0.2, 0])
        ENU = formula(COL, "=", COLT, font_size=44)
        r_e = rotulo("las transformaciones elementales no lo cambian", "elementary operations do not change it", 32)
        fila([ENU, r_e], buff=0.6).move_to([0, -0.95, 0])
        PN, PC = formula(NUL, SUB, RN, font_size=46), formula(COL, SUB, RM, font_size=46)
        PN.move_to([-3.3, -2.25, 0]); PC.move_to([3.3, -2.25, 0])
        r_n = rotulo2(["las soluciones", "del sistema homogéneo"], ["the solutions", "of the homogeneous system"], 28).next_to(PN, DOWN, buff=0.2)
        r_c = rotulo2(["los lados derechos", "con los que hay solución"], ["the right-hand sides", "for which there is a solution"], 28).next_to(PC, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Resumamos. El espacio columna de una matriz <bookmark mark='d'/> es el conjunto de todas las combinaciones lineales de sus columnas. <bookmark mark='s'/> Es un subespacio de R m.""",
                                    """Let us sum up. The column space of a matrix <bookmark mark='d'/> is the set of all linear combinations of its columns. <bookmark mark='s'/> It is a subspace of R m.""")) as tracker:
            self.play(Write(cabecera), run_time=0.9)
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.7)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sub), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Un sistema de ecuaciones <bookmark mark='e'/> tiene solución si, y solo si, su lado derecho pertenece al espacio columna de la matriz de coeficientes.""",
                                    """A system of equations <bookmark mark='e'/> has a solution if, and only if, its right-hand side belongs to the column space of the coefficient matrix.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(S), FadeIn(t_s), run_time=0.6)
            self.play(FadeIn(sii), FadeIn(P), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y las transformaciones elementales de las columnas <bookmark mark='t'/> no cambian el espacio columna.""",
                                    """And elementary operations on the columns <bookmark mark='t'/> do not change the column space.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(ENU), FadeIn(r_e), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz tiene así dos subespacios asociados. Su espacio nulo <bookmark mark='n'/> contiene las soluciones del sistema homogéneo. Y su espacio columna <bookmark mark='c'/> contiene los lados derechos con los que el sistema tiene solución.""",
                                    """So a matrix has two associated subspaces. Its null space <bookmark mark='n'/> contains the solutions of the homogeneous system. And its column space <bookmark mark='c'/> contains the right-hand sides for which the system has a solution.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(PN), FadeIn(r_n), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(PC), FadeIn(r_c), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con este vídeo termina la lección ocho. En la próxima lección volveremos a los espacios vectoriales, y empezaremos por las combinaciones lineales de los vectores de un espacio vectorial cualquiera.""",
                                    """This video ends lecture eight. In the next lecture we will return to vector spaces, and we will begin with the linear combinations of the vectors of any vector space.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
