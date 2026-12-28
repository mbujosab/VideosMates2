from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Sistemas de vectores", "Systems of vectors")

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

def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles (L02-V05)."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, colores=None, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    for col, c in zip(m.get_columns(), colores or []):
        col.set_color(c)
    return m.scale(escala)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:   # alineadas en altura por el centro
        p.set_y(piezas[0].get_y())
    return g


def marco(mob, color=COLOR_ESCALAR, buff=0.1):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=3)


def senala(escena, mobs, factor=1.2, run_time=0.25):
    """La indicación habitual (más grande y en amarillo, sin recuadro). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación de algo que ya tiene color (L02-V09): crece con su color, y lo de `atenua` se apaga mientras tanto.
    Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def rotulo(antes, conj, despues, font_size=36, color=GRAY_A):
    """Un rótulo con un símbolo de conjunto (en rosa) en medio: antes + $conj$ + despues."""
    r = Tex(antes, f"${conj}$", despues, tex_template=myTemplate, font_size=font_size).set_color(color)
    r[1].set_color(COLOR_CONJ)
    return r


# el ejemplo de la escena 1: dos vectores de R^2 y dos matrices de orden 2 (por columnas)
EJ_A, EJ_B = [1, 2], [3, 1]
EJ_MA, EJ_MB = [[1, 2], [0, 1]], [[0, 1], [1, 3]]
suma_v = lambda u, v: [x + y for x, y in zip(u, v)]
suma_m = lambda A, B: [suma_v(c, d) for c, d in zip(A, B)]

# --- Notación de la lección 9 (decidida en L09-V01): sistemas de vectores ---
COLOR_SIS, COLOR_SIS2 = COLOR_V1, COLOR_V2       # un sistema y sus vectores: azul; un segundo sistema: verde vivo
COLOR_COEF = COLOR_ESCALAR                       # el vector de coeficientes y sus componentes: amarillo
COLOR_COEF2, COLOR_COEF3 = COLOR_V3, PURPLE_A    # con dos vectores de coeficientes, o con uno y un escalar: naranja y morado

AC, CC, PYC = (r"\big[", 1), (r"\big]", 1), (";", 1)          # corchetes y punto y coma de un sistema
LDOTS, CDOTS = (r"\ldots", 3), (r"\cdots", 3)
LAMBDA = (r"\lambda", 1, COLOR_ESCALAR, "e")
R22 = (r"\R[2\times 2]", 4, COLOR_CONJ)
RM  = (r"\R[m]", 2, COLOR_CONJ)

def sv(letra="Z", color=COLOR_SIS):
    """La letra de un sistema de vectores: un glifo."""
    return (rf"\SV{{{letra}}}", 1, color, "v")

def zk(k, letra="z", color=COLOR_SIS):
    """El vector k-ésimo de un sistema, con su letra minúscula: cuatro glifos (asta, punta, letra y subíndice)."""
    return (rf"\vect[{k}]{{{letra}}}", 4, color, "v")

def sel(k, letra="Z", color=COLOR_SIS):
    """El vector k-ésimo de un sistema, con el selector: tres glifos (letra, barra e índice)."""
    return (rf"\elemR{{\SV{{{letra}}}}}{{{k}}}", 3, color, "v")

def colk(k, letra="A", color=COLOR_SIS):
    """La columna k-ésima de una matriz vista como sistema: tres glifos."""
    return (rf"\VectC{{{letra}}}{{{k}}}", 3, color, "v")

def vc(letra="a", color=COLOR_COEF):
    """Un vector de coeficientes (de R^n, en negrita): un glifo."""
    return (rf"\Vect{{{letra}}}", 1, color, "c")

def co(k, letra="a", color=COLOR_COEF):
    """La componente k-ésima de un vector de coeficientes: dos glifos."""
    return (f"{letra}_{{{k}}}", 2, color, "e")

def sis_vec(letra="z", color=COLOR_SIS, n="n", antes=None):
    """Las piezas de [z_1; ... z_n;]: corchete, vector, punto y coma, puntos, vector, punto y coma, corchete
    (siete; con `antes`, una pieza más delante de cada vector, y son nueve)."""
    a = [antes] if antes is not None else []
    return [AC, *a, zk(1, letra, color), PYC, LDOTS, *a, zk(n, letra, color), PYC, CC]

def comb(coef="a", color_coef=COLOR_COEF, letra="Z", color=COLOR_SIS, n="n"):
    """Las siete piezas de Z|1 a_1 + ... + Z|n a_n: vector, coeficiente, +, puntos, +, vector, coeficiente."""
    return [sel(1, letra, color), co(1, coef, color_coef), "+", CDOTS, "+", sel(n, letra, color), co(n, coef, color_coef)]

def corchete(lado, alto):
    """Un corchete alto («[» o «]») para un sistema de objetos numéricos."""
    return MathTex(r"\Bigg" + lado, tex_template=myTemplate).scale_to_fit_height(alto)

def sis_num(elementos, buff=0.16):
    """Un sistema de objetos numéricos: [ e1; e2; ... ]. Elementos en .el, puntos y coma en .pc y corchetes en .cor."""
    alto = max(e.height for e in elementos) + 0.15
    piezas, pcs = [corchete("[", alto)], []
    for e in elementos:
        pcs.append(tx(";")); piezas += [e, pcs[-1]]
    piezas.append(corchete("]", alto))
    g = fila(piezas, buff=buff)
    g.el, g.pc, g.cor = list(elementos), pcs, [piezas[0], piezas[-1]]
    return g

def _org(lo, i):
    return lo.p[i] if isinstance(i, int) else i


def nace(escena, lo, ld, fijos=(), moviles=(), marca=None, extra=(), t_fijos=0.8, t_moviles=1.0, tenue=True, con_moviles=()):
    """La línea ld nace de lo (como nace_l de L02-V07, por piezas de formula). fijos y moviles: pares (pieza de lo,
    pieza de ld); el origen puede ser también un objeto cualquiera. Primero baja lo que no cambia (fijos; atenuado si
    tenue); en la marca viaja lo que el paso mueve (moviles) y aparece todo lo demás (el igual incluido). Si dos
    orígenes van a la misma pieza, el segundo viaja como copia y se retira."""
    cubiertas = {j for _, j in fijos} | {j for _, j in moviles}
    assert cubiertas <= set(range(len(ld.p))), cubiertas
    assert len({j for _, j in fijos}) == len(fijos), fijos
    aparecen = [j for j in range(len(ld.p)) if j not in cubiertas]
    if tenue:
        for _, j in fijos:
            ld.p[j].set_opacity(0.3)
    antes_ = [*extra, *[TransformFromCopy(_org(lo, i), ld.p[j]) for i, j in fijos]]
    if antes_:
        escena.play(*antes_, run_time=t_fijos)
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:
            viajero = _org(lo, i).copy(); sobran.append(viajero)
            anims.append(Transform(viajero, ld.p[j].copy()))
        else:
            vistos.add(j); anims.append(TransformFromCopy(_org(lo, i), ld.p[j]))
    enciende = [ld.p[j].animate.set_opacity(1) for _, j in fijos] if tenue else []
    escena.play(*anims, *enciende, *con_moviles, *[FadeIn(ld.p[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)
    entera(escena, ld)


def entera(escena, f):
    """Tras nacer pieza a pieza, la fórmula vuelve a estar en la escena como un solo objeto."""
    escena.remove(*f.p); escena.add(f)


def surge(escena, f, piezas=None, run_time=0.6):
    """Aparecen unas piezas de la fórmula (todas, si no se dice), cada una en su sitio."""
    escena.play(*[FadeIn(f.p[j]) for j in (range(len(f.p)) if piezas is None else piezas)], run_time=run_time)


def grupo(f, a, b=None):
    """Las piezas a..b-1 de una fórmula (o las de la lista a), como un grupo."""
    return VGroup(*[f.p[j] for j in (a if b is None else range(a, b))])


def coloca_cadena(lineas, y_sup=0.1, salto=0.66, sangria=0.6, x_izq=-4.5):
    """Cadena de igualdades: la primera línea empieza en x_izq y las siguientes (que empiezan por «=»), sangradas."""
    for k, l in enumerate(lineas):
        l.move_to([0, y_sup - k*salto, 0]).align_to([x_izq + (sangria if k else 0), 0, 0], LEFT)


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m (L02-V09)."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def recorre(escena, franjas, pausa=0.12):
    """La franja recorre las columnas: aparece en la primera, pasa a las siguientes y se va (L02-V09). Cada elemento
    de `franjas` puede ser un grupo de franjas que se mueven a la vez."""
    actual = franjas[0]
    escena.play(FadeIn(actual), run_time=0.25)
    for nueva in franjas[1:]:
        escena.wait(pausa)
        escena.play(ReplacementTransform(actual, nueva), run_time=0.3)
        actual = nueva
    escena.wait(pausa)
    escena.play(FadeOut(actual), run_time=0.25)


def rotulo_paso(texto, linea, x=2.3):
    """El nombre de la regla que usa un paso, a la derecha de su línea de la cadena."""
    return Tex(texto, font_size=28).set_color(GRAY_B).move_to([x, linea.get_y(), 0], aligned_edge=LEFT)


# los ejemplos: una matriz por un vector (escena 1), tres matrices de orden 2 (escenas 2 y 4), dadas por columnas
EJ1_A, EJ1_X = [[1, 2], [3, 1]], [1, 2]                     # A(1,2,) = (1,2,)1 + (3,1,)2 = (7,4,)
EJ_M = [[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[1, 0], [1, 0]]]   # por columnas: I, la de intercambio y la de filas (1,1), (0,0)
EJ_A = [2, 1, 3]                                            # coeficientes: 2 M1 + 1 M2 + 3 M3
comb_m = lambda Ms, cs: [[sum(c*M[j][i] for M, c in zip(Ms, cs)) for i in range(2)] for j in range(2)]
B_, C_ = vc("b", COLOR_COEF2), vc("c", COLOR_COEF3)         # los dos vectores de coeficientes de las demostraciones
mat9 = lambda cols: matriz(cols, escala=0.7, h_buff=0.8)

class L09_V01_SistemasDeVectores(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A = matriz(EJ1_A)
        x = vector_col(EJ1_X, COLOR_COEF)
        c1, c2 = vector_col(EJ1_A[0]), vector_col(EJ1_A[1])
        k1, k2 = tx(str(EJ1_X[0]), COLOR_COEF), tx(str(EJ1_X[1]), COLOR_COEF)
        res = vector_col([EJ1_A[0][i]*EJ1_X[0] + EJ1_A[1][i]*EJ1_X[1] for i in range(2)])
        EJ = fila([A, x, tx("="), c1, k1, tx("+"), c2, k2, tx("="), res], pegados=(0, 3, 6)).move_to([0, 0.7, 0])
        r_lista = Tex(tr("una lista ordenada de vectores", "an ordered list of vectors"), font_size=36).set_color(GRAY_A)
        r_lista.next_to(A, DOWN, buff=0.45)
        r_sig = rotulo(tr("lo mismo, con vectores de cualquier espacio vectorial ", "the same, with vectors of any vector space "), r"\EV{V}", "",
                       font_size=38, color=WHITE).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos una forma compacta de escribir las combinaciones lineales de los vectores de cualquier espacio vectorial: el producto de un sistema de vectores por un vector de R n.""",
                                    """In this video we will see a compact way of writing the linear combinations of the vectors of any vector space: the product of a system of vectors by a vector of R n.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda lección definimos <bookmark mark='p'/> el producto de una matriz por un vector: <bookmark mark='e'/> la combinación lineal de las columnas de la matriz <bookmark mark='c'/> cuyos coeficientes son las componentes del vector.""",
                                    """In the second lecture we defined <bookmark mark='p'/> the product of a matrix by a vector: <bookmark mark='e'/> the linear combination of the columns of the matrix <bookmark mark='c'/> whose coefficients are the components of the vector.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(A), FadeIn(x), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJ[2]), TransformFromCopy(A.get_columns()[0], c1.get_entries()), TransformFromCopy(A.get_columns()[1], c2.get_entries()),
                      FadeIn(c1.get_brackets()), FadeIn(c2.get_brackets()), FadeIn(EJ[5]), run_time=0.9)
            self.add(c1, c2)
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(x.get_entries()[0], k1), TransformFromCopy(x.get_entries()[1], k2), run_time=0.8)
            self.play(FadeIn(EJ[8]), FadeIn(res), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz es <bookmark mark='l'/> una lista ordenada de vectores: <bookmark mark='c'/> sus columnas. <bookmark mark='d'/> Veremos que podemos hacer lo mismo con una lista ordenada de vectores de cualquier otro espacio vectorial.""",
                                    """A matrix is <bookmark mark='l'/> an ordered list of vectors: <bookmark mark='c'/> its columns. <bookmark mark='d'/> We will see that we can do the same with an ordered list of vectors of any other vector space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(r_lista), run_time=0.5)
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(A, j) for j in range(2)])
            self.wait_until_bookmark("d")
            self.play(FadeIn(r_sig), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sistemas de vectores", "Systems of vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sis_num([mat9(c) for c in EJ_M]).move_to([-2.6, 1.75, 0])
        r_esp = rotulo(tr("tres vectores de ", "three vectors of "), r"\R[2\times 2]", "").move_to([3.9, 2.1, 0])
        r_sis = Tex(tr("sistema de vectores", "system of vectors"), font_size=40).set_color(WHITE).move_to([3.9, 1.4, 0])
        ZG = formula(sv(), "=", *sis_vec(), (r",\quad", 1), zk("i"), EN, EVV, font_size=46).move_to([0, -0.1, 0])   # piezas: 0 Z, 1 =, 2-8 el sistema, 9 coma, 10 z_i, 11 en, 12 V
        SEL = formula(sel("j"), "=", zk("j"), font_size=46).move_to([0, -1.2, 0])                                  # piezas: 0 Z|j, 1 =, 2 z_j
        MA = formula(mt("A", COLOR_SIS), "=", AC, colk(1), PYC, LDOTS, colk("n"), PYC, CC, (r",\quad", 1), colk("j"), EN, RM, font_size=46)
        MA.move_to([0, -2.5, 0])                                                                                  # piezas: 0 A, 1 =, 2 [, 3 A|1, 4 ;, 5 ..., 6 A|n, 7 ;, 8 ], 9 coma, 10 A|j, 11 en, 12 R^m
        
        with self.voiceover(text=tr("""Tomemos estas tres matrices. <bookmark mark='e'/> Son tres vectores del espacio vectorial de las matrices de orden dos.""",
                                    """Take these three matrices. <bookmark mark='e'/> They are three vectors of the vector space of matrices of order two.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(m) for m in S.el], run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(r_esp), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para escribirlas como una lista ordenada <bookmark mark='c'/> las encerramos entre corchetes, <bookmark mark='p'/> con un punto y coma detrás de cada una. <bookmark mark='s'/> Una lista ordenada de vectores se llama sistema de vectores.""",
                                    """To write them as an ordered list <bookmark mark='c'/> we enclose them in square brackets, <bookmark mark='p'/> with a semicolon after each one. <bookmark mark='s'/> An ordered list of vectors is called a system of vectors.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(c) for c in S.cor], run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(p, scale=2.0) for p in S.pc], run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sis), Create(marco(S, color=COLOR_SIS, buff=0.15)), run_time=0.7)
        self.add(S)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Un sistema de vectores de un espacio vectorial <bookmark mark='f'/> es una lista ordenada de vectores de ese espacio. <bookmark mark='z'/> Lo denotamos con una letra como esta.""",
                                    """A system of vectors of a vector space <bookmark mark='f'/> is an ordered list of vectors of that space. <bookmark mark='z'/> We denote it by a letter like this one.""")) as tracker:
            self.wait_until_bookmark("f")
            surge(self, ZG, range(2, 13))
            self.wait_until_bookmark("z")
            surge(self, ZG, [0, 1])
            self.play(Indicate(ZG.p[0], color=COLOR_SIS, scale_factor=1.4), run_time=0.8)
        entera(self, ZG)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y con el selector <bookmark mark='j'/> indicamos el vector que ocupa una posición de la lista.""",
                                    """And with the selector <bookmark mark='j'/> we indicate the vector that occupies a given position in the list.""")) as tracker:
            self.wait_until_bookmark("j")
            surge(self, SEL)
        entera(self, SEL)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz es un caso particular: <bookmark mark='a'/> es un sistema de vectores de R m, <bookmark mark='c'/> sus columnas.""",
                                    """A matrix is a particular case: <bookmark mark='a'/> it is a system of vectors of R m, <bookmark mark='c'/> its columns.""")) as tracker:
            self.wait_until_bookmark("a")
            surge(self, MA)
            self.wait_until_bookmark("c")
            cols = [MA.p[3], MA.p[6], MA.p[10]]; antes = destaca(self, cols, factor=1.2)
        self.wait(0.4)
        suelta(self, cols, antes)
        entera(self, MA)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Suma y producto por un escalar", "Addition and scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B = matriz([[1, 2], [3, 1]]), matriz([[0, 1], [1, 1]])
        C = matriz([[1, 3], [4, 2]])
        EJ = fila([A, tx("+"), B, tx("="), C]).move_to([0, 1.7, 0])
        SUM = formula(*sis_vec("y", COLOR_SIS2), "+", *sis_vec(), "=",
                      AC, zk(1, "y", COLOR_SIS2), "+", zk(1), PYC, LDOTS, zk("n", "y", COLOR_SIS2), "+", zk("n"), PYC, CC, font_size=42)
        SUM.move_to([0, -0.4, 0])        # piezas: 0-6 el sistema de las y, 7 +, 8-14 el de las z, 15 =, 16-26 la suma
        PROD = formula(LAMBDA, *sis_vec(), "=", *sis_vec(antes=LAMBDA), font_size=42)
        PROD.move_to([0, -1.9, 0])       # piezas: 0 lambda, 1-7 el sistema, 8 =, 9-17 el producto
        
        with self.voiceover(text=tr("""Las matrices se suman columna a columna: <bookmark mark='c'/> cada columna de la suma es la suma de las columnas que ocupan esa posición.""",
                                    """Matrices are added column by column: <bookmark mark='c'/> each column of the sum is the sum of the columns in that position.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EJ), run_time=0.9)
            self.wait_until_bookmark("c")
            recorre(self, [VGroup(*[franja_columna(m, j) for m in (A, B, C)]) for j in range(2)], pausa=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los sistemas de vectores de cualquier espacio vectorial se suman igual. <bookmark mark='s'/> Si dos sistemas tienen el mismo número de vectores, <bookmark mark='r'/> su suma es el sistema formado por las sumas de los vectores que ocupan la misma posición.""",
                                    """Systems of vectors of any vector space are added in the same way. <bookmark mark='s'/> If two systems have the same number of vectors, <bookmark mark='r'/> their sum is the system formed by the sums of the vectors in the same position.""")) as tracker:
            self.wait_until_bookmark("s")
            surge(self, SUM, range(0, 15))
            self.wait_until_bookmark("r")
            surge(self, SUM, [15, 16, 20, 21, 25, 26], run_time=0.4)
            self.play(TransformFromCopy(SUM.p[1], SUM.p[17]), TransformFromCopy(SUM.p[9], SUM.p[19]), FadeIn(SUM.p[18]), run_time=0.8)
            self.play(TransformFromCopy(SUM.p[4], SUM.p[22]), TransformFromCopy(SUM.p[12], SUM.p[24]), FadeIn(SUM.p[23]), run_time=0.8)
        entera(self, SUM)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y para multiplicar un sistema por un escalar, <bookmark mark='p'/> multiplicamos por él cada uno de sus vectores.""",
                                    """And to multiply a system by a scalar, <bookmark mark='p'/> we multiply each of its vectors by it.""")) as tracker:
            surge(self, PROD, range(0, 8))
            self.wait_until_bookmark("p")
            surge(self, PROD, [8, 9, 11, 12, 13, 15, 16, 17], run_time=0.4)
            self.play(TransformFromCopy(PROD.p[0], PROD.p[10]), TransformFromCopy(PROD.p[0], PROD.p[14]), run_time=0.8)
        entera(self, PROD)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sistema por vector", "System times vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sis_num([mat9(c) for c in EJ_M])
        va = vector_col(EJ_A, COLOR_COEF, escala=0.7)
        P = fila([S, va], buff=0.15).move_to([0, 1.75, 0])
        ms = [mat9(c) for c in EJ_M]
        ks = [tx(str(k), COLOR_COEF) for k in EJ_A]
        R = mat9(comb_m(EJ_M, EJ_A))
        T = fila([tx("="), ms[0], ks[0], tx("+"), ms[1], ks[1], tx("+"), ms[2], ks[2], tx("="), R], pegados=(1, 4, 7)).move_to([-1.0, -0.25, 0])
        en_r = formula(EN, R22, font_size=44).next_to(R, RIGHT, buff=0.25)
        r_prod = Tex(tr("producto del sistema por el vector", "product of the system by the vector"), font_size=38).set_color(WHITE).move_to([0, -1.8, 0])
        # lo general
        ZG = formula(sv(), "=", *sis_vec(), (r",\quad", 1), zk("i"), EN, EVV, font_size=42).move_to([-2.8, 2.0, 0])   # piezas: 0 Z, 1 =, 2-8 el sistema (3 z_1, 6 z_n), 9 coma, 10 z_i, 11 en, 12 V
        AG = formula(vc(), EN, RN, font_size=42).move_to([4.2, 2.0, 0])                                              # piezas: 0 a, 1 en, 2 R^n
        DEF = formula(sv(), vc(), "=", *comb(), font_size=54).move_to([0, 0.65, 0])                                   # piezas: 0 Z, 1 a, 2 =, 3 Z|1, 4 a_1, 5 +, 6 puntos, 7 +, 8 Z|n, 9 a_n
        CONV = formula(vg("v", COLOR_SIS), es("a"), "=", es("a"), vg("v", COLOR_SIS), font_size=42).move_to([0, -0.7, 0])
        EN_V = formula(sv(), vc(), EN, EVV, font_size=46).move_to([0, -1.75, 0])                                       # piezas: 0 Z, 1 a, 2 en, 3 V
        MAT = formula(mt("A", COLOR_SIS), vc("b"), "=", *comb("b", COLOR_COEF, "A"), font_size=42).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Volvamos al sistema de las tres matrices, <bookmark mark='a'/> y tomemos un vector de R tres: tiene un número por cada matriz del sistema.""",
                                    """Let us go back to the system of the three matrices, <bookmark mark='a'/> and take a vector of R three: it has one number for each matrix of the system.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(va), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con ellos podemos formar una combinación lineal: <bookmark mark='m'/> multiplicamos cada matriz por el número que ocupa su misma posición <bookmark mark='s'/> y sumamos los resultados.""",
                                    """With them we can form a linear combination: <bookmark mark='m'/> we multiply each matrix by the number in the same position <bookmark mark='s'/> and add the results.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(T[0]), run_time=0.3)
            for k in range(3):
                cajas = VGroup(marco(S.el[k], buff=0.06), marco(va.get_entries()[k], buff=0.08))
                self.play(Create(cajas), TransformFromCopy(S.el[k], ms[k]), TransformFromCopy(va.get_entries()[k], ks[k]), run_time=0.7)
                self.play(FadeOut(cajas), run_time=0.25)
            self.wait_until_bookmark("s")
            self.play(FadeIn(T[3]), FadeIn(T[6]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El resultado <bookmark mark='r'/> es otra matriz: <bookmark mark='v'/> un vector del mismo espacio.""",
                                    """The result <bookmark mark='r'/> is another matrix: <bookmark mark='v'/> a vector of the same space.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(T[9]), FadeIn(R), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(FadeIn(en_r), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta operación es <bookmark mark='p'/> el producto del sistema por el vector.""",
                                    """This operation is <bookmark mark='p'/> the product of the system by the vector.""")) as tracker:
            self.wait_until_bookmark("p")
            caja_p = marco(P, color=COLOR_SIS, buff=0.12)
            self.play(Create(caja_p), FadeIn(r_prod), run_time=0.7)
        self.wait(1.2)
        self.play(*[FadeOut(mob) for mob in (P, T[0], *ms, *ks, T[3], T[6], T[9], R, en_r, caja_p, r_prod)], run_time=0.7)   # se va el ejemplo; quedan la cabecera y la marca de autoría
        
        with self.voiceover(text=tr("""Tomemos un sistema <bookmark mark='z'/> de 'n' vectores de un espacio vectorial <bookmark mark='a'/> y un vector de R n: un coeficiente por cada vector del sistema.""",
                                    """Take a system <bookmark mark='z'/> of 'n' vectors of a vector space <bookmark mark='a'/> and a vector of R n: one coefficient for each vector of the system.""")) as tracker:
            self.wait_until_bookmark("z")
            surge(self, ZG)
            self.wait_until_bookmark("a")
            surge(self, AG)
        entera(self, ZG); entera(self, AG)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto <bookmark mark='p'/> es la combinación lineal de los vectores del sistema <bookmark mark='c'/> cuyos coeficientes son las componentes del vector.""",
                                    """Their product <bookmark mark='p'/> is the linear combination of the vectors of the system <bookmark mark='c'/> whose coefficients are the components of the vector.""")) as tracker:
            self.play(TransformFromCopy(ZG.p[0], DEF.p[0]), TransformFromCopy(AG.p[0], DEF.p[1]), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(DEF.p[2]), TransformFromCopy(ZG.p[3], DEF.p[3]), TransformFromCopy(ZG.p[6], DEF.p[8]),
                      *[FadeIn(DEF.p[j]) for j in (5, 6, 7)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(AG.p[0], DEF.p[4]), TransformFromCopy(AG.p[0], DEF.p[9]), run_time=0.8)
        entera(self, DEF)
        self.wait(1.0)
        
        coef = [DEF.p[4], DEF.p[9]]; resto = [DEF.p[j] for j in (0, 2, 3, 5, 6, 7, 8)]
        with self.voiceover(text=tr("""Cada coeficiente va a la derecha de su vector, en el mismo orden que en el producto. <bookmark mark='e'/> Ya lo hicimos en R n: el escalar puede escribirse a cualquier lado del vector.""",
                                    """Each coefficient goes on the right of its vector, in the same order as in the product. <bookmark mark='e'/> We already did this in R n: the scalar can be written on either side of the vector.""")) as tracker:
            antes = destaca(self, [*coef, DEF.p[1]], atenua=resto, factor=1.25)
            self.wait_until_bookmark("e")
            suelta(self, [*coef, DEF.p[1], *resto], antes)
            self.play(FadeIn(CONV), run_time=0.6)
        self.add(DEF)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado <bookmark mark='v'/> es un vector del espacio. <bookmark mark='m'/> Y cuando el sistema es una matriz, este producto es el de una matriz por un vector.""",
                                    """The result <bookmark mark='v'/> is a vector of the space. <bookmark mark='m'/> And when the system is a matrix, this product is that of a matrix by a vector.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(EN_V), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(MAT), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos casos sencillos", "Two simple cases"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        CERO, UNO = ("0", 1, COLOR_ESCALAR, "e"), ("1", 1, COLOR_ESCALAR, "e")
        IJ = (r"\VectC{I}{j}", 3, COLOR_COEF, "c")
        C1 = formula(sv(), vc("0"), "=", sel(1), CERO, "+", CDOTS, "+", sel("n"), CERO, "=", V0, "+", CDOTS, "+", V0, "=", V0, font_size=44)
        C1.move_to([0, 2.05, 0])      # piezas: 0 Z, 1 cero de R^n, 2 =, 3 Z|1, 4 0, 5 +, 6 puntos, 7 +, 8 Z|n, 9 0, 10 =, 11 nulo, 12 +, 13 puntos, 14 +, 15 nulo, 16 =, 17 nulo
        R1 = formula(sv(), vc("0"), "=", V0, font_size=50).move_to([-2.6, 0.8, 0])
        N1 = formula(vc("0"), EN, RN, (r",\qquad", 1), V0, EN, EVV, font_size=36).move_to([2.6, 0.8, 0])
        C2 = formula(sv(), IJ, "=", sel(1), CERO, "+", CDOTS, "+", sel("j"), UNO, "+", CDOTS, "+", sel("n"), CERO, "=", sel("j"), font_size=44)
        C2.move_to([0, -1.1, 0])      # piezas: 0 Z, 1 I|j, 2 =, 3 Z|1, 4 0, 5 +, 6 puntos, 7 +, 8 Z|j, 9 1, 10 +, 11 puntos, 12 +, 13 Z|n, 14 0, 15 =, 16 Z|j
        R2 = formula(sv(), IJ, "=", sel("j"), font_size=50).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Veamos dos casos sencillos. En el primero, <bookmark mark='c'/> todos los coeficientes son cero.""",
                                    """Let us look at two simple cases. In the first one, <bookmark mark='c'/> all the coefficients are zero.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("c")
            surge(self, C1, range(0, 10))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya demostramos que el número cero por un vector da el vector nulo. <bookmark mark='n'/> Así que todos los sumandos son el vector nulo del espacio, <bookmark mark='s'/> y su suma también.""",
                                    """We have already proved that the number zero times a vector gives the zero vector. <bookmark mark='n'/> So all the terms are the zero vector of the space, <bookmark mark='s'/> and so is their sum.""")) as tracker:
            self.wait_until_bookmark("n")
            surge(self, C1, range(10, 16))
            self.wait_until_bookmark("s")
            surge(self, C1, [16, 17])
        entera(self, C1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, un sistema por el vector nulo de R n <bookmark mark='r'/> da el vector nulo del espacio.""",
                                    """So a system times the zero vector of R n <bookmark mark='r'/> gives the zero vector of the space.""")) as tracker:
            surge(self, R1, [0, 1])
            self.play(FadeIn(grupo(N1, 0, 3)), run_time=0.4)
            self.wait_until_bookmark("r")
            surge(self, R1, [2, 3])
            self.play(FadeIn(grupo(N1, 3, 7)), Create(marco(R1)), run_time=0.6)
        entera(self, R1); entera(self, N1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el segundo caso, el vector es <bookmark mark='i'/> una columna de la matriz identidad: <bookmark mark='u'/> tiene un uno en una posición y ceros en las demás.""",
                                    """In the second case, the vector is <bookmark mark='i'/> a column of the identity matrix: <bookmark mark='u'/> it has a one in one position and zeros in the others.""")) as tracker:
            self.wait_until_bookmark("i")
            surge(self, C2, [0, 1])
            self.wait_until_bookmark("u")
            surge(self, C2, range(2, 15))
        self.wait(0.8)
        
        ceros = [C2.p[j] for j in (3, 4, 5, 6, 7, 10, 11, 12, 13, 14)]; queda = [C2.p[8], C2.p[9]]
        with self.voiceover(text=tr("""Los sumandos multiplicados por cero son el vector nulo, <bookmark mark='q'/> así que solo queda el vector multiplicado por uno: <bookmark mark='r'/> el producto selecciona ese vector del sistema.""",
                                    """The terms multiplied by zero are the zero vector, <bookmark mark='q'/> so only the vector multiplied by one remains: <bookmark mark='r'/> the product selects that vector of the system.""")) as tracker:
            self.play(*[x.animate.set_opacity(0.3) for x in ceros], run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(*[x.animate.scale(1.25) for x in queda], run_time=0.3)
            self.wait_until_bookmark("r")
            self.play(*[x.animate.scale(1/1.25) for x in queda], FadeIn(C2.p[15]), TransformFromCopy(C2.p[8], C2.p[16]), run_time=0.7)
            self.play(FadeIn(R2), Create(marco(R2)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Linealidad: la suma", "Linearity: addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        b_ = lambda k: co(k, "b", COLOR_COEF2)
        c_ = lambda k: co(k, "c", COLOR_COEF3)
        E = formula(sv(), "(", B_, "+", C_, ")=", sv(), B_, "+", sv(), C_, font_size=46).move_to([0, 2.35, 0])   # piezas: 0 Z, 1 (, 2 b, 3 +, 4 c, 5 )=, 6 Z, 7 b, 8 +, 9 Z, 10 c
        L0 = formula(sv(), "(", B_, "+", C_, ")", font_size=38)                                                  # 0 Z, 1 (, 2 b, 3 +, 4 c, 5 )
        L1 = formula("=", sel(1), "(", b_(1), "+", c_(1), ")", "+", CDOTS, "+", sel("n"), "(", b_("n"), "+", c_("n"), ")", font_size=38)
        #   0 =, 1 Z|1, 2 (, 3 b_1, 4 +, 5 c_1, 6 ), 7 +, 8 puntos, 9 +, 10 Z|n, 11 (, 12 b_n, 13 +, 14 c_n, 15 )
        L2 = formula("=", sel(1), b_(1), "+", sel(1), c_(1), "+", CDOTS, "+", sel("n"), b_("n"), "+", sel("n"), c_("n"), font_size=38)
        #   0 =, 1 Z|1, 2 b_1, 3 +, 4 Z|1, 5 c_1, 6 +, 7 puntos, 8 +, 9 Z|n, 10 b_n, 11 +, 12 Z|n, 13 c_n
        L3 = formula("=", *comb("b", COLOR_COEF2), "+", *comb("c", COLOR_COEF3), font_size=38)
        #   0 =, 1 Z|1, 2 b_1, 3 +, 4 puntos, 5 +, 6 Z|n, 7 b_n, 8 +, 9 Z|1, 10 c_1, 11 +, 12 puntos, 13 +, 14 Z|n, 15 c_n
        L4 = formula("=", sv(), B_, "+", sv(), C_, font_size=38)                                                 # 0 =, 1 Z, 2 b, 3 +, 4 Z, 5 c
        coloca_cadena([L0, L1, L2, L3, L4], y_sup=1.25, salto=0.78, sangria=0.5, x_izq=-6.5)
        r_def = tr("definición", "definition")
        rot = [rotulo_paso(t, l) for t, l in zip((r_def, tr("distributiva (suma de escalares)", "distributive (scalar addition)"),
                                                  tr("conmutativa y asociativa", "commutative and associative"), r_def), (L1, L2, L3, L4))]
        
        with self.voiceover(text=tr("""Este producto tiene las dos propiedades de linealidad del producto de una matriz por un vector. <bookmark mark='e'/> La primera dice que es distributivo respecto a la suma de vectores de R n. Vamos a demostrarla.""",
                                    """This product has the two linearity properties of the product of a matrix by a vector. <bookmark mark='e'/> The first one says that it is distributive over the addition of vectors of R n. Let us prove it.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            surge(self, E)
        entera(self, E)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por el producto del sistema por la suma. <bookmark mark='d'/> Por definición, es una combinación lineal de los vectores del sistema, <bookmark mark='k'/> y sus coeficientes son las componentes de la suma.""",
                                    """We start with the product of the system by the sum. <bookmark mark='d'/> By definition, it is a linear combination of the vectors of the system, <bookmark mark='k'/> and its coefficients are the components of the sum.""")) as tracker:
            self.play(*[TransformFromCopy(E.p[i], L0.p[i]) for i in range(5)], FadeIn(L0.p[5]), run_time=0.8)
            entera(self, L0)
            nace(self, L0, L1, moviles=[(0, 1), (0, 10), (1, 2), (1, 11), (2, 3), (2, 12), (3, 4), (3, 13), (4, 5), (4, 14), (5, 6), (5, 15)],
                 marca="d", extra=[FadeIn(rot[0])])
            self.wait_until_bookmark("k")
            sumas = [grupo(L1, 2, 7), grupo(L1, 11, 16)]; antes = destaca(self, sumas, factor=1.15)
        self.wait(0.3)
        suelta(self, sumas, antes)
        self.add(L1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En todo espacio vectorial, el producto es distributivo respecto a la suma de escalares. <bookmark mark='m'/> Así que cada sumando se convierte en dos.""",
                                    """In every vector space, the product is distributive over the addition of scalars. <bookmark mark='m'/> So each term becomes two.""")) as tracker:
            nace(self, L1, L2, fijos=[(7, 6), (8, 7), (9, 8)],
                 moviles=[(1, 1), (3, 2), (4, 3), (1, 4), (5, 5), (10, 9), (12, 10), (13, 11), (10, 12), (14, 13)], marca="m", extra=[FadeIn(rot[1])])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como la suma de vectores es conmutativa y asociativa, <bookmark mark='m'/> podemos reordenar los sumandos: primero los de b, y después los de c.""",
                                    """Since vector addition is commutative and associative, <bookmark mark='m'/> we can reorder the terms: first those of b, and then those of c.""")) as tracker:
            nace(self, L2, L3, fijos=[(1, 1), (2, 2)],
                 moviles=[(9, 6), (10, 7), (4, 9), (5, 10), (12, 14), (13, 15), (7, 4), (7, 12)], marca="m", extra=[FadeIn(rot[2])], t_moviles=1.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada grupo es una combinación lineal de los vectores del sistema. <bookmark mark='b'/> Por definición, el primero es el producto del sistema por b, <bookmark mark='c'/> y el segundo, el producto por c.""",
                                    """Each group is a linear combination of the vectors of the system. <bookmark mark='b'/> By definition, the first one is the product of the system by b, <bookmark mark='c'/> and the second one, the product by c.""")) as tracker:
            self.play(FadeIn(rot[3]), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(FadeIn(L4.p[0]), TransformFromCopy(grupo(L3, [1, 6]), L4.p[1]), TransformFromCopy(grupo(L3, [2, 7]), L4.p[2]), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(L4.p[3]), TransformFromCopy(grupo(L3, [9, 14]), L4.p[4]), TransformFromCopy(grupo(L3, [10, 15]), L4.p[5]), run_time=0.9)
        entera(self, L4)
        self.wait(1.0)
        
        ext = [L0, grupo(L4, 1, 6)]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> el producto de un sistema por un vector es distributivo respecto a la suma.""",
                                    """So <bookmark mark='e'/> the product of a system by a vector is distributive over addition.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Linealidad: el producto por un escalar", "Linearity: scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        b_ = lambda k: co(k, "b", COLOR_COEF2)
        E = formula(sv(), "(", LAMBDA, B_, ")=", LAMBDA, "(", sv(), B_, ")", font_size=46).move_to([0, 2.35, 0])   # piezas: 0 Z, 1 (, 2 lambda, 3 b, 4 )=, 5 lambda, 6 (, 7 Z, 8 b, 9 )
        M0 = formula(sv(), "(", LAMBDA, B_, ")", font_size=40)                                                    # 0 Z, 1 (, 2 lambda, 3 b, 4 )
        M1 = formula("=", sel(1), "(", LAMBDA, b_(1), ")", "+", CDOTS, "+", sel("n"), "(", LAMBDA, b_("n"), ")", font_size=40)
        #   0 =, 1 Z|1, 2 (, 3 lambda, 4 b_1, 5 ), 6 +, 7 puntos, 8 +, 9 Z|n, 10 (, 11 lambda, 12 b_n, 13 )
        M2 = formula("=", LAMBDA, "(", sel(1), b_(1), ")", "+", CDOTS, "+", LAMBDA, "(", sel("n"), b_("n"), ")", font_size=40)
        #   0 =, 1 lambda, 2 (, 3 Z|1, 4 b_1, 5 ), 6 +, 7 puntos, 8 +, 9 lambda, 10 (, 11 Z|n, 12 b_n, 13 )
        M3 = formula("=", LAMBDA, "(", *comb("b", COLOR_COEF2), ")", font_size=40)
        #   0 =, 1 lambda, 2 (, 3 Z|1, 4 b_1, 5 +, 6 puntos, 7 +, 8 Z|n, 9 b_n, 10 )
        M4 = formula("=", LAMBDA, "(", sv(), B_, ")", font_size=40)                                               # 0 =, 1 lambda, 2 (, 3 Z, 4 b, 5 )
        coloca_cadena([M0, M1, M2, M3, M4], y_sup=1.25, salto=0.78, sangria=0.5, x_izq=-5.6)
        r_def = tr("definición", "definition")
        rot = [rotulo_paso(t, l, x=1.6) for t, l in zip((r_def, tr("asociativa (producto por escalares)", "associative (scalar multiplication)"),
                                                         tr("distributiva (suma de vectores)", "distributive (vector addition)"), r_def), (M1, M2, M3, M4))]
        
        with self.voiceover(text=tr("""La segunda propiedad de linealidad dice que <bookmark mark='e'/> el producto es asociativo respecto al producto por un escalar.""",
                                    """The second linearity property says that <bookmark mark='e'/> the product is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            surge(self, E)
        entera(self, E)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr("Pause el vídeo e intente demostrarla.", "Pause the video and try to prove it."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarla con pasos parecidos a los anteriores.",
                                                 "Pause the video and try to prove it with steps similar to the previous ones."))
        
        with self.voiceover(text=tr("""Empezamos por el producto del sistema por el múltiplo del vector. <bookmark mark='d'/> Por definición, es la combinación lineal cuyos coeficientes son las componentes de ese múltiplo.""",
                                    """We start with the product of the system by the multiple of the vector. <bookmark mark='d'/> By definition, it is the linear combination whose coefficients are the components of that multiple.""")) as tracker:
            self.play(*[TransformFromCopy(E.p[i], M0.p[i]) for i in range(4)], FadeIn(M0.p[4]), run_time=0.8)
            entera(self, M0)
            nace(self, M0, M1, moviles=[(0, 1), (0, 9), (1, 2), (1, 10), (2, 3), (2, 11), (3, 4), (3, 12), (4, 5), (4, 13)], marca="d", extra=[FadeIn(rot[0])])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa del producto por escalares, <bookmark mark='m'/> el escalar pasa delante de cada sumando.""",
                                    """By the associative property of scalar multiplication, <bookmark mark='m'/> the scalar moves to the front of each term.""")) as tracker:
            nace(self, M1, M2, fijos=[(6, 6), (7, 7), (8, 8)],
                 moviles=[(3, 1), (2, 2), (1, 3), (4, 4), (5, 5), (11, 9), (10, 10), (9, 11), (12, 12), (13, 13)], marca="m", extra=[FadeIn(rot[1])], t_moviles=1.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto es distributivo respecto a la suma de vectores, <bookmark mark='m'/> podemos sacar el escalar como factor común.""",
                                    """Since the product is distributive over vector addition, <bookmark mark='m'/> we can factor out the scalar.""")) as tracker:
            nace(self, M2, M3, fijos=[(3, 3), (4, 4), (7, 6), (11, 8), (12, 9)],
                 moviles=[(1, 1), (9, 1), (2, 2), (13, 10), (6, 5), (8, 7)], marca="m", extra=[FadeIn(rot[2])], t_moviles=1.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y entre los paréntesis ha quedado, por definición, <bookmark mark='m'/> el producto del sistema por el vector.""",
                                    """And inside the parentheses we now have, by definition, <bookmark mark='m'/> the product of the system by the vector.""")) as tracker:
            nace(self, M3, M4, fijos=[(1, 1), (2, 2), (10, 5)],
                 moviles=[(grupo(M3, [3, 8]), 3), (grupo(M3, [4, 9]), 4)], marca="m", extra=[FadeIn(rot[3])])
        self.wait(1.0)
        
        ext = [M0, grupo(M4, 1, 6)]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> el producto de un sistema por un vector también es asociativo respecto al producto por un escalar.""",
                                    """So <bookmark mark='e'/> the product of a system by a vector is also associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
        self.wait(1.5)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ZG = formula(sv(), "=", *sis_vec(), (r",\quad", 1), zk("i"), EN, EVV, font_size=44).move_to([0, 2.2, 0])
        DEF = formula(sv(), vc(), "=", *comb(), (r",\quad", 1), vc(), EN, RN, font_size=50).move_to([0, 0.75, 0])
        P1 = formula(sv(), "(", B_, "+", C_, ")=", sv(), B_, "+", sv(), C_, font_size=44).move_to([-3.3, -0.85, 0])
        P2 = formula(sv(), "(", LAMBDA, B_, ")=", LAMBDA, "(", sv(), B_, ")", font_size=44).move_to([3.5, -0.85, 0])
        
        with self.voiceover(text=tr("""Resumamos. Un sistema de vectores <bookmark mark='s'/> es una lista ordenada de vectores de un espacio vectorial.""",
                                    """Let us sum up. A system of vectors <bookmark mark='s'/> is an ordered list of vectors of a vector space.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(FadeIn(ZG), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de un sistema por un vector de R n <bookmark mark='d'/> es la combinación lineal de los vectores del sistema cuyos coeficientes son las componentes del vector.""",
                                    """The product of a system by a vector of R n <bookmark mark='d'/> is the linear combination of the vectors of the system whose coefficients are the components of the vector.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Este producto es lineal: <bookmark mark='a'/> es distributivo respecto a la suma <bookmark mark='b'/> y asociativo respecto al producto por un escalar.""",
                                    """This product is linear: <bookmark mark='a'/> it is distributive over addition <bookmark mark='b'/> and associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(P2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo multiplicaremos un sistema de vectores por una matriz.""",
                                    """In the next video we will multiply a system of vectors by a matrix.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L09_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L09_V01_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        A = matriz(EJ1_A)
        x = vector_col(EJ1_X, COLOR_COEF)
        c1, c2 = vector_col(EJ1_A[0]), vector_col(EJ1_A[1])
        k1, k2 = tx(str(EJ1_X[0]), COLOR_COEF), tx(str(EJ1_X[1]), COLOR_COEF)
        res = vector_col([EJ1_A[0][i]*EJ1_X[0] + EJ1_A[1][i]*EJ1_X[1] for i in range(2)])
        EJ = fila([A, x, tx("="), c1, k1, tx("+"), c2, k2, tx("="), res], pegados=(0, 3, 6)).move_to([0, 0.7, 0])
        r_lista = Tex(tr("una lista ordenada de vectores", "an ordered list of vectors"), font_size=36).set_color(GRAY_A)
        r_lista.next_to(A, DOWN, buff=0.45)
        r_sig = rotulo(tr("lo mismo, con vectores de cualquier espacio vectorial ", "the same, with vectors of any vector space "), r"\EV{V}", "",
                       font_size=38, color=WHITE).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos una forma compacta de escribir las combinaciones lineales de los vectores de cualquier espacio vectorial: el producto de un sistema de vectores por un vector de R n.""",
                                    """In this video we will see a compact way of writing the linear combinations of the vectors of any vector space: the product of a system of vectors by a vector of R n.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En la segunda lección definimos <bookmark mark='p'/> el producto de una matriz por un vector: <bookmark mark='e'/> la combinación lineal de las columnas de la matriz <bookmark mark='c'/> cuyos coeficientes son las componentes del vector.""",
                                    """In the second lecture we defined <bookmark mark='p'/> the product of a matrix by a vector: <bookmark mark='e'/> the linear combination of the columns of the matrix <bookmark mark='c'/> whose coefficients are the components of the vector.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(A), FadeIn(x), run_time=0.6)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJ[2]), TransformFromCopy(A.get_columns()[0], c1.get_entries()), TransformFromCopy(A.get_columns()[1], c2.get_entries()),
                      FadeIn(c1.get_brackets()), FadeIn(c2.get_brackets()), FadeIn(EJ[5]), run_time=0.9)
            self.add(c1, c2)
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(x.get_entries()[0], k1), TransformFromCopy(x.get_entries()[1], k2), run_time=0.8)
            self.play(FadeIn(EJ[8]), FadeIn(res), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz es <bookmark mark='l'/> una lista ordenada de vectores: <bookmark mark='c'/> sus columnas. <bookmark mark='d'/> Veremos que podemos hacer lo mismo con una lista ordenada de vectores de cualquier otro espacio vectorial.""",
                                    """A matrix is <bookmark mark='l'/> an ordered list of vectors: <bookmark mark='c'/> its columns. <bookmark mark='d'/> We will see that we can do the same with an ordered list of vectors of any other vector space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(r_lista), run_time=0.5)
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(A, j) for j in range(2)])
            self.wait_until_bookmark("d")
            self.play(FadeIn(r_sig), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L09_V01_E02_SistemasDeVectores(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sistemas de vectores", "Systems of vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sis_num([mat9(c) for c in EJ_M]).move_to([-2.6, 1.75, 0])
        r_esp = rotulo(tr("tres vectores de ", "three vectors of "), r"\R[2\times 2]", "").move_to([3.9, 2.1, 0])
        r_sis = Tex(tr("sistema de vectores", "system of vectors"), font_size=40).set_color(WHITE).move_to([3.9, 1.4, 0])
        ZG = formula(sv(), "=", *sis_vec(), (r",\quad", 1), zk("i"), EN, EVV, font_size=46).move_to([0, -0.1, 0])   # piezas: 0 Z, 1 =, 2-8 el sistema, 9 coma, 10 z_i, 11 en, 12 V
        SEL = formula(sel("j"), "=", zk("j"), font_size=46).move_to([0, -1.2, 0])                                  # piezas: 0 Z|j, 1 =, 2 z_j
        MA = formula(mt("A", COLOR_SIS), "=", AC, colk(1), PYC, LDOTS, colk("n"), PYC, CC, (r",\quad", 1), colk("j"), EN, RM, font_size=46)
        MA.move_to([0, -2.5, 0])                                                                                  # piezas: 0 A, 1 =, 2 [, 3 A|1, 4 ;, 5 ..., 6 A|n, 7 ;, 8 ], 9 coma, 10 A|j, 11 en, 12 R^m
        
        with self.voiceover(text=tr("""Tomemos estas tres matrices. <bookmark mark='e'/> Son tres vectores del espacio vectorial de las matrices de orden dos.""",
                                    """Take these three matrices. <bookmark mark='e'/> They are three vectors of the vector space of matrices of order two.""")) as tracker:
            self.play(Write(cabecera), *[FadeIn(m) for m in S.el], run_time=0.9)
            self.wait_until_bookmark("e")
            self.play(FadeIn(r_esp), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para escribirlas como una lista ordenada <bookmark mark='c'/> las encerramos entre corchetes, <bookmark mark='p'/> con un punto y coma detrás de cada una. <bookmark mark='s'/> Una lista ordenada de vectores se llama sistema de vectores.""",
                                    """To write them as an ordered list <bookmark mark='c'/> we enclose them in square brackets, <bookmark mark='p'/> with a semicolon after each one. <bookmark mark='s'/> An ordered list of vectors is called a system of vectors.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(c) for c in S.cor], run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(p, scale=2.0) for p in S.pc], run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(r_sis), Create(marco(S, color=COLOR_SIS, buff=0.15)), run_time=0.7)
        self.add(S)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Un sistema de vectores de un espacio vectorial <bookmark mark='f'/> es una lista ordenada de vectores de ese espacio. <bookmark mark='z'/> Lo denotamos con una letra como esta.""",
                                    """A system of vectors of a vector space <bookmark mark='f'/> is an ordered list of vectors of that space. <bookmark mark='z'/> We denote it by a letter like this one.""")) as tracker:
            self.wait_until_bookmark("f")
            surge(self, ZG, range(2, 13))
            self.wait_until_bookmark("z")
            surge(self, ZG, [0, 1])
            self.play(Indicate(ZG.p[0], color=COLOR_SIS, scale_factor=1.4), run_time=0.8)
        entera(self, ZG)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y con el selector <bookmark mark='j'/> indicamos el vector que ocupa una posición de la lista.""",
                                    """And with the selector <bookmark mark='j'/> we indicate the vector that occupies a given position in the list.""")) as tracker:
            self.wait_until_bookmark("j")
            surge(self, SEL)
        entera(self, SEL)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una matriz es un caso particular: <bookmark mark='a'/> es un sistema de vectores de R m, <bookmark mark='c'/> sus columnas.""",
                                    """A matrix is a particular case: <bookmark mark='a'/> it is a system of vectors of R m, <bookmark mark='c'/> its columns.""")) as tracker:
            self.wait_until_bookmark("a")
            surge(self, MA)
            self.wait_until_bookmark("c")
            cols = [MA.p[3], MA.p[6], MA.p[10]]; antes = destaca(self, cols, factor=1.2)
        self.wait(0.4)
        suelta(self, cols, antes)
        entera(self, MA)
        self.wait(1.3)   # entre escenas, 1,3 s

class L09_V01_E03_SumaYProductoPorEscalar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Suma y producto por un escalar", "Addition and scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A, B = matriz([[1, 2], [3, 1]]), matriz([[0, 1], [1, 1]])
        C = matriz([[1, 3], [4, 2]])
        EJ = fila([A, tx("+"), B, tx("="), C]).move_to([0, 1.7, 0])
        SUM = formula(*sis_vec("y", COLOR_SIS2), "+", *sis_vec(), "=",
                      AC, zk(1, "y", COLOR_SIS2), "+", zk(1), PYC, LDOTS, zk("n", "y", COLOR_SIS2), "+", zk("n"), PYC, CC, font_size=42)
        SUM.move_to([0, -0.4, 0])        # piezas: 0-6 el sistema de las y, 7 +, 8-14 el de las z, 15 =, 16-26 la suma
        PROD = formula(LAMBDA, *sis_vec(), "=", *sis_vec(antes=LAMBDA), font_size=42)
        PROD.move_to([0, -1.9, 0])       # piezas: 0 lambda, 1-7 el sistema, 8 =, 9-17 el producto
        
        with self.voiceover(text=tr("""Las matrices se suman columna a columna: <bookmark mark='c'/> cada columna de la suma es la suma de las columnas que ocupan esa posición.""",
                                    """Matrices are added column by column: <bookmark mark='c'/> each column of the sum is the sum of the columns in that position.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EJ), run_time=0.9)
            self.wait_until_bookmark("c")
            recorre(self, [VGroup(*[franja_columna(m, j) for m in (A, B, C)]) for j in range(2)], pausa=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los sistemas de vectores de cualquier espacio vectorial se suman igual. <bookmark mark='s'/> Si dos sistemas tienen el mismo número de vectores, <bookmark mark='r'/> su suma es el sistema formado por las sumas de los vectores que ocupan la misma posición.""",
                                    """Systems of vectors of any vector space are added in the same way. <bookmark mark='s'/> If two systems have the same number of vectors, <bookmark mark='r'/> their sum is the system formed by the sums of the vectors in the same position.""")) as tracker:
            self.wait_until_bookmark("s")
            surge(self, SUM, range(0, 15))
            self.wait_until_bookmark("r")
            surge(self, SUM, [15, 16, 20, 21, 25, 26], run_time=0.4)
            self.play(TransformFromCopy(SUM.p[1], SUM.p[17]), TransformFromCopy(SUM.p[9], SUM.p[19]), FadeIn(SUM.p[18]), run_time=0.8)
            self.play(TransformFromCopy(SUM.p[4], SUM.p[22]), TransformFromCopy(SUM.p[12], SUM.p[24]), FadeIn(SUM.p[23]), run_time=0.8)
        entera(self, SUM)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y para multiplicar un sistema por un escalar, <bookmark mark='p'/> multiplicamos por él cada uno de sus vectores.""",
                                    """And to multiply a system by a scalar, <bookmark mark='p'/> we multiply each of its vectors by it.""")) as tracker:
            surge(self, PROD, range(0, 8))
            self.wait_until_bookmark("p")
            surge(self, PROD, [8, 9, 11, 12, 13, 15, 16, 17], run_time=0.4)
            self.play(TransformFromCopy(PROD.p[0], PROD.p[10]), TransformFromCopy(PROD.p[0], PROD.p[14]), run_time=0.8)
        entera(self, PROD)
        self.wait(1.3)   # entre escenas, 1,3 s

class L09_V01_E04_SistemaPorVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sistema por vector", "System times vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        S = sis_num([mat9(c) for c in EJ_M])
        va = vector_col(EJ_A, COLOR_COEF, escala=0.7)
        P = fila([S, va], buff=0.15).move_to([0, 1.75, 0])
        ms = [mat9(c) for c in EJ_M]
        ks = [tx(str(k), COLOR_COEF) for k in EJ_A]
        R = mat9(comb_m(EJ_M, EJ_A))
        T = fila([tx("="), ms[0], ks[0], tx("+"), ms[1], ks[1], tx("+"), ms[2], ks[2], tx("="), R], pegados=(1, 4, 7)).move_to([-1.0, -0.25, 0])
        en_r = formula(EN, R22, font_size=44).next_to(R, RIGHT, buff=0.25)
        r_prod = Tex(tr("producto del sistema por el vector", "product of the system by the vector"), font_size=38).set_color(WHITE).move_to([0, -1.8, 0])
        # lo general
        ZG = formula(sv(), "=", *sis_vec(), (r",\quad", 1), zk("i"), EN, EVV, font_size=42).move_to([-2.8, 2.0, 0])   # piezas: 0 Z, 1 =, 2-8 el sistema (3 z_1, 6 z_n), 9 coma, 10 z_i, 11 en, 12 V
        AG = formula(vc(), EN, RN, font_size=42).move_to([4.2, 2.0, 0])                                              # piezas: 0 a, 1 en, 2 R^n
        DEF = formula(sv(), vc(), "=", *comb(), font_size=54).move_to([0, 0.65, 0])                                   # piezas: 0 Z, 1 a, 2 =, 3 Z|1, 4 a_1, 5 +, 6 puntos, 7 +, 8 Z|n, 9 a_n
        CONV = formula(vg("v", COLOR_SIS), es("a"), "=", es("a"), vg("v", COLOR_SIS), font_size=42).move_to([0, -0.7, 0])
        EN_V = formula(sv(), vc(), EN, EVV, font_size=46).move_to([0, -1.75, 0])                                       # piezas: 0 Z, 1 a, 2 en, 3 V
        MAT = formula(mt("A", COLOR_SIS), vc("b"), "=", *comb("b", COLOR_COEF, "A"), font_size=42).move_to([0, -2.85, 0])
        
        with self.voiceover(text=tr("""Volvamos al sistema de las tres matrices, <bookmark mark='a'/> y tomemos un vector de R tres: tiene un número por cada matriz del sistema.""",
                                    """Let us go back to the system of the three matrices, <bookmark mark='a'/> and take a vector of R three: it has one number for each matrix of the system.""")) as tracker:
            self.play(Write(cabecera), FadeIn(S), run_time=0.9)
            self.wait_until_bookmark("a")
            self.play(FadeIn(va), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con ellos podemos formar una combinación lineal: <bookmark mark='m'/> multiplicamos cada matriz por el número que ocupa su misma posición <bookmark mark='s'/> y sumamos los resultados.""",
                                    """With them we can form a linear combination: <bookmark mark='m'/> we multiply each matrix by the number in the same position <bookmark mark='s'/> and add the results.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(T[0]), run_time=0.3)
            for k in range(3):
                cajas = VGroup(marco(S.el[k], buff=0.06), marco(va.get_entries()[k], buff=0.08))
                self.play(Create(cajas), TransformFromCopy(S.el[k], ms[k]), TransformFromCopy(va.get_entries()[k], ks[k]), run_time=0.7)
                self.play(FadeOut(cajas), run_time=0.25)
            self.wait_until_bookmark("s")
            self.play(FadeIn(T[3]), FadeIn(T[6]), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El resultado <bookmark mark='r'/> es otra matriz: <bookmark mark='v'/> un vector del mismo espacio.""",
                                    """The result <bookmark mark='r'/> is another matrix: <bookmark mark='v'/> a vector of the same space.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeIn(T[9]), FadeIn(R), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(FadeIn(en_r), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esta operación es <bookmark mark='p'/> el producto del sistema por el vector.""",
                                    """This operation is <bookmark mark='p'/> the product of the system by the vector.""")) as tracker:
            self.wait_until_bookmark("p")
            caja_p = marco(P, color=COLOR_SIS, buff=0.12)
            self.play(Create(caja_p), FadeIn(r_prod), run_time=0.7)
        self.wait(1.2)
        self.play(*[FadeOut(mob) for mob in (P, T[0], *ms, *ks, T[3], T[6], T[9], R, en_r, caja_p, r_prod)], run_time=0.7)   # se va el ejemplo; quedan la cabecera y la marca de autoría
        
        with self.voiceover(text=tr("""Tomemos un sistema <bookmark mark='z'/> de 'n' vectores de un espacio vectorial <bookmark mark='a'/> y un vector de R n: un coeficiente por cada vector del sistema.""",
                                    """Take a system <bookmark mark='z'/> of 'n' vectors of a vector space <bookmark mark='a'/> and a vector of R n: one coefficient for each vector of the system.""")) as tracker:
            self.wait_until_bookmark("z")
            surge(self, ZG)
            self.wait_until_bookmark("a")
            surge(self, AG)
        entera(self, ZG); entera(self, AG)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Su producto <bookmark mark='p'/> es la combinación lineal de los vectores del sistema <bookmark mark='c'/> cuyos coeficientes son las componentes del vector.""",
                                    """Their product <bookmark mark='p'/> is the linear combination of the vectors of the system <bookmark mark='c'/> whose coefficients are the components of the vector.""")) as tracker:
            self.play(TransformFromCopy(ZG.p[0], DEF.p[0]), TransformFromCopy(AG.p[0], DEF.p[1]), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(DEF.p[2]), TransformFromCopy(ZG.p[3], DEF.p[3]), TransformFromCopy(ZG.p[6], DEF.p[8]),
                      *[FadeIn(DEF.p[j]) for j in (5, 6, 7)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(AG.p[0], DEF.p[4]), TransformFromCopy(AG.p[0], DEF.p[9]), run_time=0.8)
        entera(self, DEF)
        self.wait(1.0)
        
        coef = [DEF.p[4], DEF.p[9]]; resto = [DEF.p[j] for j in (0, 2, 3, 5, 6, 7, 8)]
        with self.voiceover(text=tr("""Cada coeficiente va a la derecha de su vector, en el mismo orden que en el producto. <bookmark mark='e'/> Ya lo hicimos en R n: el escalar puede escribirse a cualquier lado del vector.""",
                                    """Each coefficient goes on the right of its vector, in the same order as in the product. <bookmark mark='e'/> We already did this in R n: the scalar can be written on either side of the vector.""")) as tracker:
            antes = destaca(self, [*coef, DEF.p[1]], atenua=resto, factor=1.25)
            self.wait_until_bookmark("e")
            suelta(self, [*coef, DEF.p[1], *resto], antes)
            self.play(FadeIn(CONV), run_time=0.6)
        self.add(DEF)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El resultado <bookmark mark='v'/> es un vector del espacio. <bookmark mark='m'/> Y cuando el sistema es una matriz, este producto es el de una matriz por un vector.""",
                                    """The result <bookmark mark='v'/> is a vector of the space. <bookmark mark='m'/> And when the system is a matrix, this product is that of a matrix by a vector.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(EN_V), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(FadeIn(MAT), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L09_V01_E05_DosCasosSencillos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos casos sencillos", "Two simple cases"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        CERO, UNO = ("0", 1, COLOR_ESCALAR, "e"), ("1", 1, COLOR_ESCALAR, "e")
        IJ = (r"\VectC{I}{j}", 3, COLOR_COEF, "c")
        C1 = formula(sv(), vc("0"), "=", sel(1), CERO, "+", CDOTS, "+", sel("n"), CERO, "=", V0, "+", CDOTS, "+", V0, "=", V0, font_size=44)
        C1.move_to([0, 2.05, 0])      # piezas: 0 Z, 1 cero de R^n, 2 =, 3 Z|1, 4 0, 5 +, 6 puntos, 7 +, 8 Z|n, 9 0, 10 =, 11 nulo, 12 +, 13 puntos, 14 +, 15 nulo, 16 =, 17 nulo
        R1 = formula(sv(), vc("0"), "=", V0, font_size=50).move_to([-2.6, 0.8, 0])
        N1 = formula(vc("0"), EN, RN, (r",\qquad", 1), V0, EN, EVV, font_size=36).move_to([2.6, 0.8, 0])
        C2 = formula(sv(), IJ, "=", sel(1), CERO, "+", CDOTS, "+", sel("j"), UNO, "+", CDOTS, "+", sel("n"), CERO, "=", sel("j"), font_size=44)
        C2.move_to([0, -1.1, 0])      # piezas: 0 Z, 1 I|j, 2 =, 3 Z|1, 4 0, 5 +, 6 puntos, 7 +, 8 Z|j, 9 1, 10 +, 11 puntos, 12 +, 13 Z|n, 14 0, 15 =, 16 Z|j
        R2 = formula(sv(), IJ, "=", sel("j"), font_size=50).move_to([0, -2.4, 0])
        
        with self.voiceover(text=tr("""Veamos dos casos sencillos. En el primero, <bookmark mark='c'/> todos los coeficientes son cero.""",
                                    """Let us look at two simple cases. In the first one, <bookmark mark='c'/> all the coefficients are zero.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("c")
            surge(self, C1, range(0, 10))
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya demostramos que el número cero por un vector da el vector nulo. <bookmark mark='n'/> Así que todos los sumandos son el vector nulo del espacio, <bookmark mark='s'/> y su suma también.""",
                                    """We have already proved that the number zero times a vector gives the zero vector. <bookmark mark='n'/> So all the terms are the zero vector of the space, <bookmark mark='s'/> and so is their sum.""")) as tracker:
            self.wait_until_bookmark("n")
            surge(self, C1, range(10, 16))
            self.wait_until_bookmark("s")
            surge(self, C1, [16, 17])
        entera(self, C1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, un sistema por el vector nulo de R n <bookmark mark='r'/> da el vector nulo del espacio.""",
                                    """So a system times the zero vector of R n <bookmark mark='r'/> gives the zero vector of the space.""")) as tracker:
            surge(self, R1, [0, 1])
            self.play(FadeIn(grupo(N1, 0, 3)), run_time=0.4)
            self.wait_until_bookmark("r")
            surge(self, R1, [2, 3])
            self.play(FadeIn(grupo(N1, 3, 7)), Create(marco(R1)), run_time=0.6)
        entera(self, R1); entera(self, N1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el segundo caso, el vector es <bookmark mark='i'/> una columna de la matriz identidad: <bookmark mark='u'/> tiene un uno en una posición y ceros en las demás.""",
                                    """In the second case, the vector is <bookmark mark='i'/> a column of the identity matrix: <bookmark mark='u'/> it has a one in one position and zeros in the others.""")) as tracker:
            self.wait_until_bookmark("i")
            surge(self, C2, [0, 1])
            self.wait_until_bookmark("u")
            surge(self, C2, range(2, 15))
        self.wait(0.8)
        
        ceros = [C2.p[j] for j in (3, 4, 5, 6, 7, 10, 11, 12, 13, 14)]; queda = [C2.p[8], C2.p[9]]
        with self.voiceover(text=tr("""Los sumandos multiplicados por cero son el vector nulo, <bookmark mark='q'/> así que solo queda el vector multiplicado por uno: <bookmark mark='r'/> el producto selecciona ese vector del sistema.""",
                                    """The terms multiplied by zero are the zero vector, <bookmark mark='q'/> so only the vector multiplied by one remains: <bookmark mark='r'/> the product selects that vector of the system.""")) as tracker:
            self.play(*[x.animate.set_opacity(0.3) for x in ceros], run_time=0.5)
            self.wait_until_bookmark("q")
            self.play(*[x.animate.scale(1.25) for x in queda], run_time=0.3)
            self.wait_until_bookmark("r")
            self.play(*[x.animate.scale(1/1.25) for x in queda], FadeIn(C2.p[15]), TransformFromCopy(C2.p[8], C2.p[16]), run_time=0.7)
            self.play(FadeIn(R2), Create(marco(R2)), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L09_V01_E06_LinealidadSuma(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Linealidad: la suma", "Linearity: addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        b_ = lambda k: co(k, "b", COLOR_COEF2)
        c_ = lambda k: co(k, "c", COLOR_COEF3)
        E = formula(sv(), "(", B_, "+", C_, ")=", sv(), B_, "+", sv(), C_, font_size=46).move_to([0, 2.35, 0])   # piezas: 0 Z, 1 (, 2 b, 3 +, 4 c, 5 )=, 6 Z, 7 b, 8 +, 9 Z, 10 c
        L0 = formula(sv(), "(", B_, "+", C_, ")", font_size=38)                                                  # 0 Z, 1 (, 2 b, 3 +, 4 c, 5 )
        L1 = formula("=", sel(1), "(", b_(1), "+", c_(1), ")", "+", CDOTS, "+", sel("n"), "(", b_("n"), "+", c_("n"), ")", font_size=38)
        #   0 =, 1 Z|1, 2 (, 3 b_1, 4 +, 5 c_1, 6 ), 7 +, 8 puntos, 9 +, 10 Z|n, 11 (, 12 b_n, 13 +, 14 c_n, 15 )
        L2 = formula("=", sel(1), b_(1), "+", sel(1), c_(1), "+", CDOTS, "+", sel("n"), b_("n"), "+", sel("n"), c_("n"), font_size=38)
        #   0 =, 1 Z|1, 2 b_1, 3 +, 4 Z|1, 5 c_1, 6 +, 7 puntos, 8 +, 9 Z|n, 10 b_n, 11 +, 12 Z|n, 13 c_n
        L3 = formula("=", *comb("b", COLOR_COEF2), "+", *comb("c", COLOR_COEF3), font_size=38)
        #   0 =, 1 Z|1, 2 b_1, 3 +, 4 puntos, 5 +, 6 Z|n, 7 b_n, 8 +, 9 Z|1, 10 c_1, 11 +, 12 puntos, 13 +, 14 Z|n, 15 c_n
        L4 = formula("=", sv(), B_, "+", sv(), C_, font_size=38)                                                 # 0 =, 1 Z, 2 b, 3 +, 4 Z, 5 c
        coloca_cadena([L0, L1, L2, L3, L4], y_sup=1.25, salto=0.78, sangria=0.5, x_izq=-6.5)
        r_def = tr("definición", "definition")
        rot = [rotulo_paso(t, l) for t, l in zip((r_def, tr("distributiva (suma de escalares)", "distributive (scalar addition)"),
                                                  tr("conmutativa y asociativa", "commutative and associative"), r_def), (L1, L2, L3, L4))]
        
        with self.voiceover(text=tr("""Este producto tiene las dos propiedades de linealidad del producto de una matriz por un vector. <bookmark mark='e'/> La primera dice que es distributivo respecto a la suma de vectores de R n. Vamos a demostrarla.""",
                                    """This product has the two linearity properties of the product of a matrix by a vector. <bookmark mark='e'/> The first one says that it is distributive over the addition of vectors of R n. Let us prove it.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            surge(self, E)
        entera(self, E)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por el producto del sistema por la suma. <bookmark mark='d'/> Por definición, es una combinación lineal de los vectores del sistema, <bookmark mark='k'/> y sus coeficientes son las componentes de la suma.""",
                                    """We start with the product of the system by the sum. <bookmark mark='d'/> By definition, it is a linear combination of the vectors of the system, <bookmark mark='k'/> and its coefficients are the components of the sum.""")) as tracker:
            self.play(*[TransformFromCopy(E.p[i], L0.p[i]) for i in range(5)], FadeIn(L0.p[5]), run_time=0.8)
            entera(self, L0)
            nace(self, L0, L1, moviles=[(0, 1), (0, 10), (1, 2), (1, 11), (2, 3), (2, 12), (3, 4), (3, 13), (4, 5), (4, 14), (5, 6), (5, 15)],
                 marca="d", extra=[FadeIn(rot[0])])
            self.wait_until_bookmark("k")
            sumas = [grupo(L1, 2, 7), grupo(L1, 11, 16)]; antes = destaca(self, sumas, factor=1.15)
        self.wait(0.3)
        suelta(self, sumas, antes)
        self.add(L1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En todo espacio vectorial, el producto es distributivo respecto a la suma de escalares. <bookmark mark='m'/> Así que cada sumando se convierte en dos.""",
                                    """In every vector space, the product is distributive over the addition of scalars. <bookmark mark='m'/> So each term becomes two.""")) as tracker:
            nace(self, L1, L2, fijos=[(7, 6), (8, 7), (9, 8)],
                 moviles=[(1, 1), (3, 2), (4, 3), (1, 4), (5, 5), (10, 9), (12, 10), (13, 11), (10, 12), (14, 13)], marca="m", extra=[FadeIn(rot[1])])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como la suma de vectores es conmutativa y asociativa, <bookmark mark='m'/> podemos reordenar los sumandos: primero los de b, y después los de c.""",
                                    """Since vector addition is commutative and associative, <bookmark mark='m'/> we can reorder the terms: first those of b, and then those of c.""")) as tracker:
            nace(self, L2, L3, fijos=[(1, 1), (2, 2)],
                 moviles=[(9, 6), (10, 7), (4, 9), (5, 10), (12, 14), (13, 15), (7, 4), (7, 12)], marca="m", extra=[FadeIn(rot[2])], t_moviles=1.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada grupo es una combinación lineal de los vectores del sistema. <bookmark mark='b'/> Por definición, el primero es el producto del sistema por b, <bookmark mark='c'/> y el segundo, el producto por c.""",
                                    """Each group is a linear combination of the vectors of the system. <bookmark mark='b'/> By definition, the first one is the product of the system by b, <bookmark mark='c'/> and the second one, the product by c.""")) as tracker:
            self.play(FadeIn(rot[3]), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(FadeIn(L4.p[0]), TransformFromCopy(grupo(L3, [1, 6]), L4.p[1]), TransformFromCopy(grupo(L3, [2, 7]), L4.p[2]), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(L4.p[3]), TransformFromCopy(grupo(L3, [9, 14]), L4.p[4]), TransformFromCopy(grupo(L3, [10, 15]), L4.p[5]), run_time=0.9)
        entera(self, L4)
        self.wait(1.0)
        
        ext = [L0, grupo(L4, 1, 6)]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> el producto de un sistema por un vector es distributivo respecto a la suma.""",
                                    """So <bookmark mark='e'/> the product of a system by a vector is distributive over addition.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L09_V01_E07_LinealidadEscalar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Linealidad: el producto por un escalar", "Linearity: scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        b_ = lambda k: co(k, "b", COLOR_COEF2)
        E = formula(sv(), "(", LAMBDA, B_, ")=", LAMBDA, "(", sv(), B_, ")", font_size=46).move_to([0, 2.35, 0])   # piezas: 0 Z, 1 (, 2 lambda, 3 b, 4 )=, 5 lambda, 6 (, 7 Z, 8 b, 9 )
        M0 = formula(sv(), "(", LAMBDA, B_, ")", font_size=40)                                                    # 0 Z, 1 (, 2 lambda, 3 b, 4 )
        M1 = formula("=", sel(1), "(", LAMBDA, b_(1), ")", "+", CDOTS, "+", sel("n"), "(", LAMBDA, b_("n"), ")", font_size=40)
        #   0 =, 1 Z|1, 2 (, 3 lambda, 4 b_1, 5 ), 6 +, 7 puntos, 8 +, 9 Z|n, 10 (, 11 lambda, 12 b_n, 13 )
        M2 = formula("=", LAMBDA, "(", sel(1), b_(1), ")", "+", CDOTS, "+", LAMBDA, "(", sel("n"), b_("n"), ")", font_size=40)
        #   0 =, 1 lambda, 2 (, 3 Z|1, 4 b_1, 5 ), 6 +, 7 puntos, 8 +, 9 lambda, 10 (, 11 Z|n, 12 b_n, 13 )
        M3 = formula("=", LAMBDA, "(", *comb("b", COLOR_COEF2), ")", font_size=40)
        #   0 =, 1 lambda, 2 (, 3 Z|1, 4 b_1, 5 +, 6 puntos, 7 +, 8 Z|n, 9 b_n, 10 )
        M4 = formula("=", LAMBDA, "(", sv(), B_, ")", font_size=40)                                               # 0 =, 1 lambda, 2 (, 3 Z, 4 b, 5 )
        coloca_cadena([M0, M1, M2, M3, M4], y_sup=1.25, salto=0.78, sangria=0.5, x_izq=-5.6)
        r_def = tr("definición", "definition")
        rot = [rotulo_paso(t, l, x=1.6) for t, l in zip((r_def, tr("asociativa (producto por escalares)", "associative (scalar multiplication)"),
                                                         tr("distributiva (suma de vectores)", "distributive (vector addition)"), r_def), (M1, M2, M3, M4))]
        
        with self.voiceover(text=tr("""La segunda propiedad de linealidad dice que <bookmark mark='e'/> el producto es asociativo respecto al producto por un escalar.""",
                                    """The second linearity property says that <bookmark mark='e'/> the product is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            surge(self, E)
        entera(self, E)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr("Pause el vídeo e intente demostrarla.", "Pause the video and try to prove it."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarla con pasos parecidos a los anteriores.",
                                                 "Pause the video and try to prove it with steps similar to the previous ones."))
        
        with self.voiceover(text=tr("""Empezamos por el producto del sistema por el múltiplo del vector. <bookmark mark='d'/> Por definición, es la combinación lineal cuyos coeficientes son las componentes de ese múltiplo.""",
                                    """We start with the product of the system by the multiple of the vector. <bookmark mark='d'/> By definition, it is the linear combination whose coefficients are the components of that multiple.""")) as tracker:
            self.play(*[TransformFromCopy(E.p[i], M0.p[i]) for i in range(4)], FadeIn(M0.p[4]), run_time=0.8)
            entera(self, M0)
            nace(self, M0, M1, moviles=[(0, 1), (0, 9), (1, 2), (1, 10), (2, 3), (2, 11), (3, 4), (3, 12), (4, 5), (4, 13)], marca="d", extra=[FadeIn(rot[0])])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa del producto por escalares, <bookmark mark='m'/> el escalar pasa delante de cada sumando.""",
                                    """By the associative property of scalar multiplication, <bookmark mark='m'/> the scalar moves to the front of each term.""")) as tracker:
            nace(self, M1, M2, fijos=[(6, 6), (7, 7), (8, 8)],
                 moviles=[(3, 1), (2, 2), (1, 3), (4, 4), (5, 5), (11, 9), (10, 10), (9, 11), (12, 12), (13, 13)], marca="m", extra=[FadeIn(rot[1])], t_moviles=1.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto es distributivo respecto a la suma de vectores, <bookmark mark='m'/> podemos sacar el escalar como factor común.""",
                                    """Since the product is distributive over vector addition, <bookmark mark='m'/> we can factor out the scalar.""")) as tracker:
            nace(self, M2, M3, fijos=[(3, 3), (4, 4), (7, 6), (11, 8), (12, 9)],
                 moviles=[(1, 1), (9, 1), (2, 2), (13, 10), (6, 5), (8, 7)], marca="m", extra=[FadeIn(rot[2])], t_moviles=1.3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y entre los paréntesis ha quedado, por definición, <bookmark mark='m'/> el producto del sistema por el vector.""",
                                    """And inside the parentheses we now have, by definition, <bookmark mark='m'/> the product of the system by the vector.""")) as tracker:
            nace(self, M3, M4, fijos=[(1, 1), (2, 2), (10, 5)],
                 moviles=[(grupo(M3, [3, 8]), 3), (grupo(M3, [4, 9]), 4)], marca="m", extra=[FadeIn(rot[3])])
        self.wait(1.0)
        
        ext = [M0, grupo(M4, 1, 6)]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, <bookmark mark='e'/> el producto de un sistema por un vector también es asociativo respecto al producto por un escalar.""",
                                    """So <bookmark mark='e'/> the product of a system by a vector is also associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("e")
            suelta(self, ext, antes)
            self.play(Create(marco(E)), run_time=0.7)
        self.wait(1.5)   # antes del resumen

class L09_V01_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ZG = formula(sv(), "=", *sis_vec(), (r",\quad", 1), zk("i"), EN, EVV, font_size=44).move_to([0, 2.2, 0])
        DEF = formula(sv(), vc(), "=", *comb(), (r",\quad", 1), vc(), EN, RN, font_size=50).move_to([0, 0.75, 0])
        P1 = formula(sv(), "(", B_, "+", C_, ")=", sv(), B_, "+", sv(), C_, font_size=44).move_to([-3.3, -0.85, 0])
        P2 = formula(sv(), "(", LAMBDA, B_, ")=", LAMBDA, "(", sv(), B_, ")", font_size=44).move_to([3.5, -0.85, 0])
        
        with self.voiceover(text=tr("""Resumamos. Un sistema de vectores <bookmark mark='s'/> es una lista ordenada de vectores de un espacio vectorial.""",
                                    """Let us sum up. A system of vectors <bookmark mark='s'/> is an ordered list of vectors of a vector space.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("s")
            self.play(FadeIn(ZG), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El producto de un sistema por un vector de R n <bookmark mark='d'/> es la combinación lineal de los vectores del sistema cuyos coeficientes son las componentes del vector.""",
                                    """The product of a system by a vector of R n <bookmark mark='d'/> is the linear combination of the vectors of the system whose coefficients are the components of the vector.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(DEF), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Este producto es lineal: <bookmark mark='a'/> es distributivo respecto a la suma <bookmark mark='b'/> y asociativo respecto al producto por un escalar.""",
                                    """This product is linear: <bookmark mark='a'/> it is distributive over addition <bookmark mark='b'/> and associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(P2), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo multiplicaremos un sistema de vectores por una matriz.""",
                                    """In the next video we will multiply a system of vectors by a matrix.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
