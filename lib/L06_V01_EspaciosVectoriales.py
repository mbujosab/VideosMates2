from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Espacios vectoriales", "Vector spaces")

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

class L06_V01_EspaciosVectoriales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        r_vec = Tex(tr("Vectores", "Vectors"), font_size=36).set_color(GRAY_B).move_to([-3.8, 2.35, 0])
        r_mat = Tex("Matrices", font_size=36).set_color(GRAY_B).move_to([3.2, 2.35, 0])
        va, vb, vs = vector_col(EJ_A), vector_col(EJ_B), vector_col(suma_v(EJ_A, EJ_B))
        SV = fila([va, tx("+"), vb, tx("="), vs]).move_to([-3.8, 1.05, 0])
        vc, vp = vector_col(EJ_A), vector_col([2*x for x in EJ_A])
        PV = fila([tx("2", COLOR_ESCALAR), vc, tx("="), vp], pegados=(0,)).move_to([-3.8, -0.95, 0])
        ma, mb, ms = matriz(EJ_MA), matriz(EJ_MB), matriz(suma_m(EJ_MA, EJ_MB))
        SM = fila([ma, tx("+"), mb, tx("="), ms]).move_to([3.2, 1.05, 0])
        mc, mp = matriz(EJ_MA), matriz([[2*x for x in c] for c in EJ_MA])
        PM = fila([tx("2", COLOR_ESCALAR), mc, tx("="), mp], pegados=(0,)).move_to([3.2, -0.95, 0])
        t_vec = rotulo(tr("otro vector de ", "another vector of "), r"\R[2]", "").move_to([-3.8, -2.55, 0])
        t_mat = rotulo(tr("otra matriz de ", "another matrix of "), r"\R[2\times 2]", "").move_to([3.2, -2.55, 0])
        
        with self.voiceover(text=tr("""Con este vídeo empezamos una lección nueva. En él definiremos los espacios vectoriales.""",
                                    """With this video we begin a new lecture. In it we will define vector spaces.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con los vectores hemos hecho dos operaciones: <bookmark mark='s'/> los hemos sumado <bookmark mark='p'/> y los hemos multiplicado por escalares.""",
                                    """With vectors we have performed two operations: <bookmark mark='s'/> we have added them <bookmark mark='p'/> and we have multiplied them by scalars.""")) as tracker:
            self.play(FadeIn(r_vec), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SV), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(PV), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y con las matrices <bookmark mark='s'/> hemos hecho las mismas dos operaciones.""",
                                    """And with matrices <bookmark mark='s'/> we have performed the same two operations.""")) as tracker:
            self.play(FadeIn(r_mat), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SM), run_time=0.7)
            self.play(FadeIn(PM), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En los dos casos el resultado es un objeto del mismo tipo: <bookmark mark='v'/> otro vector con el mismo número de componentes, <bookmark mark='m'/> u otra matriz del mismo orden.""",
                                    """In both cases the result is an object of the same kind: <bookmark mark='v'/> another vector with the same number of components, <bookmark mark='m'/> or another matrix of the same order.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(Create(marco(vs)), Create(marco(vp)), FadeIn(t_vec), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(Create(marco(ms)), Create(marco(mp)), FadeIn(t_mat), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Las mismas ocho propiedades", "The same eight properties"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        LAM, PHI = es(r"\lambda"), es(r"\varphi")
        PV = ocho(vn("a", COLOR_V1), vn("b", COLOR_V2), vn("c", COLOR_V3), vn("0"), LAM, PHI, font_size=34)
        PM = ocho(mt("A", COLOR_V1), mt("B", COLOR_V2), mt("C", COLOR_V3), mt("0"), LAM, PHI, font_size=34)
        LV, LM = lista(PV, -6.0, 1.95, 0.6), lista(PM, 0.9, 1.95, 0.6)
        r_vec = Tex(tr("Vectores", "Vectors"), font_size=36).set_color(GRAY_B).move_to([-3.9, 2.65, 0])
        r_mat = Tex("Matrices", font_size=36).set_color(GRAY_B).move_to([3.0, 2.65, 0])
        nota = Tex(tr("lo que se deduzca de las ocho propiedades vale para los dos",
                      "whatever follows from the eight properties holds for both"), font_size=36).set_color(GRAY_A).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""En la primera lección demostramos que las operaciones con vectores cumplen ocho propiedades: <bookmark mark='s'/> cuatro de la suma <bookmark mark='p'/> y cuatro del producto por escalares.""",
                                    """In the first lecture we proved that vector operations satisfy eight properties: <bookmark mark='s'/> four for addition <bookmark mark='p'/> and four for scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), FadeIn(r_vec), run_time=1)
            self.wait_until_bookmark("s")
            self.play(FadeIn(LV[:4]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(LV[4:]), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Después vimos que las operaciones con matrices <bookmark mark='m'/> cumplen las mismas ocho.""",
                                    """Later we saw that matrix operations <bookmark mark='m'/> satisfy the same eight.""")) as tracker:
            self.play(FadeIn(r_mat), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(*[TransformFromCopy(v, m) for v, m in zip(LV, LM)], run_time=2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos listas dicen lo mismo. Solo cambian las letras: <bookmark mark='u'/> minúsculas para los vectores <bookmark mark='M'/> y mayúsculas para las matrices.""",
                                    """The two lists say the same thing. Only the letters change: <bookmark mark='u'/> lowercase for vectors <bookmark mark='M'/> and uppercase for matrices.""")) as tracker:
            self.wait_until_bookmark("u")
            letras = [g for f in PV for g in f.vec]; antes = destaca(self, letras, factor=1.25)
            self.wait_until_bookmark("M")
            suelta(self, letras, antes)
            letras = [g for f in PM for g in f.vec]; antes = destaca(self, letras, factor=1.25)
        self.wait(0.5)
        suelta(self, letras, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que todo lo que se deduzca solo de estas ocho propiedades <bookmark mark='v'/> valdrá igual para los vectores y para las matrices. Y también para cualquier otro conjunto de objetos cuyas operaciones las cumplan.""",
                                    """So anything that follows from these eight properties alone <bookmark mark='v'/> will hold equally for vectors and for matrices. And also for any other set of objects whose operations satisfy them.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(nota), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L1 = formula(VX, ",", VY, ",", VZ, ",", (r"\ldots", 3), EN, EVV, font_size=48).move_to([0, 2.4, 0])
        r_vec = Tex(tr("vectores", "vectors"), font_size=36).set_color(GRAY_A).next_to(L1, LEFT, buff=0.6)
        r_con = Tex(tr("conjunto", "set"), font_size=36).set_color(GRAY_A).next_to(L1, RIGHT, buff=0.6)
        FS = formula(VX, "+", VY, EN, EVV, font_size=44)
        HS = VGroup(Tex(tr("Suma:", "Addition:"), font_size=36).set_color(GRAY_B), FS).arrange(RIGHT, buff=0.35).move_to([-3.5, 1.35, 0])
        FP = formula(EA, VX, EN, EVV, font_size=44)
        HP = VGroup(Tex(tr("Producto por escalares:", "Scalar multiplication:"), font_size=36).set_color(GRAY_B), FP).arrange(RIGHT, buff=0.35).move_to([3.3, 1.35, 0])
        P = ocho(VX, VY, VZ, V0, EA, EB, font_size=40)
        LS, LP = lista(P[:4], -6.3, 0.45, 0.75), lista(P[4:], 0.7, 0.45, 0.75, desde=5)
        cerrado = rotulo("", r"\EV{V}", tr(" es cerrado para la suma y para el producto por escalares",
                                           " is closed under addition and under scalar multiplication")).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""Un espacio vectorial es <bookmark mark='c'/> un conjunto de objetos, <bookmark mark='v'/> a los que llamamos vectores, junto con dos operaciones.""",
                                    """A vector space is <bookmark mark='c'/> a set of objects, <bookmark mark='v'/> which we call vectors, together with two operations.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(L1.p[-1]), FadeIn(r_con), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(*[FadeIn(g) for g in L1.p[:-1]], FadeIn(r_vec), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Escribimos estos vectores <bookmark mark='f'/> con una flecha encima.""",
                                    """We write these vectors <bookmark mark='f'/> with an arrow on top.""")) as tracker:
            self.wait_until_bookmark("f")
            flechas = [g[0:2] for g in L1.vec]; antes = senala(self, flechas, factor=1.3)
        self.wait(0.5)
        suelta(self, flechas, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La primera operación es la suma: <bookmark mark='s'/> la suma de dos vectores del conjunto debe ser otro vector del conjunto.""",
                                    """The first operation is addition: <bookmark mark='s'/> the sum of two vectors of the set must be another vector of the set.""")) as tracker:
            self.play(FadeIn(HS[0]), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(FS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La suma debe cumplir cuatro propiedades. <bookmark mark='a'/> Debe ser conmutativa <bookmark mark='b'/> y asociativa. <bookmark mark='c'/> Debe existir un vector nulo: un vector que, al sumarlo a cualquier otro, no lo cambia. <bookmark mark='d'/> Y cada vector debe tener un opuesto: sumar un vector y su opuesto da el vector nulo.""",
                                    """Addition must satisfy four properties. <bookmark mark='a'/> It must be commutative <bookmark mark='b'/> and associative. <bookmark mark='c'/> There must be a zero vector: a vector that, added to any other, leaves it unchanged. <bookmark mark='d'/> And each vector must have an opposite: adding a vector and its opposite gives the zero vector.""")) as tracker:
            for k, marca in enumerate("abcd"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(LS[k]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La segunda operación es el producto por escalares: <bookmark mark='p'/> un número real por un vector del conjunto debe dar otro vector del conjunto.""",
                                    """The second operation is scalar multiplication: <bookmark mark='p'/> a real number times a vector of the set must give another vector of the set.""")) as tracker:
            self.play(FadeIn(HP[0]), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeIn(FP), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También debe cumplir cuatro propiedades. <bookmark mark='a'/> Debe ser distributivo respecto a la suma de vectores <bookmark mark='b'/> y respecto a la suma de escalares. <bookmark mark='c'/> Debe ser asociativo. <bookmark mark='d'/> Y multiplicar por uno no debe cambiar el vector.""",
                                    """It must also satisfy four properties. <bookmark mark='a'/> It must be distributive over vector addition <bookmark mark='b'/> and over scalar addition. <bookmark mark='c'/> It must be associative. <bookmark mark='d'/> And multiplying by one must not change the vector.""")) as tracker:
            for k, marca in enumerate("abcd"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(LP[k]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Como las dos operaciones dan siempre vectores del conjunto, <bookmark mark='k'/> decimos que el conjunto es cerrado para la suma y para el producto por escalares.""",
                                    """Since both operations always give vectors of the set, <bookmark mark='k'/> we say that the set is closed under addition and under scalar multiplication.""")) as tracker:
            self.play(Create(marco(VGroup(*FS.p[3:5]))), Create(marco(VGroup(*FP.p[2:4]))), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(FadeIn(cerrado), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Ejemplos y notación", "Examples and notation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ys = [1.65, 0.75, -0.15, -1.05]
        conj = [formula(c, font_size=50) for c in (EVV, RN, RMN, RR)]
        desc = [Tex(t, tex_template=myTemplate, font_size=36).set_color(GRAY_A) for t in (
            tr("un espacio vectorial cualquiera", "any vector space"),
            tr("listas de $n$ números", "lists of $n$ numbers"),
            tr(r"matrices de orden $m\times n$", r"matrices of order $m\times n$"),
            tr("números reales", "real numbers"))]
        vecs = [formula(u, ",", v, ",", o, font_size=48) for u, v, o in (
            (VX, VY, V0), (vn("a", COLOR_V1), vn("b", COLOR_V2), vn("0")),
            (mt("A", COLOR_V1), mt("B", COLOR_V2), mt("0")), (nu("a", COLOR_V1), nu("b", COLOR_V2), nu("0")))]
        for y, c, d, v in zip(ys, conj, desc, vecs):
            c.move_to([-5.5, y, 0]); d.move_to([-4.3, y, 0], aligned_edge=LEFT); v.move_to([3.8, y, 0])
        filas = [VGroup(c, d, v) for c, d, v in zip(conj, desc, vecs)]
        r_con = Tex(tr("conjunto", "set"), font_size=34).set_color(GRAY_B).move_to([-5.5, 2.5, 0])
        r_vec = Tex(tr("sus vectores", "its vectors"), font_size=34).set_color(GRAY_B).move_to([3.8, 2.5, 0])
        solo = Tex(tr("la definición solo pide las ocho propiedades", "the definition only asks for the eight properties"),
                   font_size=36).set_color(GRAY_A).move_to([0, -2.05, 0])
        dar = VGroup(*[Tex(t, font_size=38) for t in (tr("1. los vectores", "1. the vectors"), tr("2. la suma", "2. the addition"),
                                                      tr("3. el producto por escalares", "3. the scalar multiplication"))])
        dar.arrange(RIGHT, buff=0.9).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Ya conocemos tres espacios vectoriales. <bookmark mark='n'/> Los vectores con el mismo número de componentes forman uno. <bookmark mark='m'/> Las matrices del mismo orden forman otro. <bookmark mark='r'/> Y los números reales, otro más.""",
                                    """We already know three vector spaces. <bookmark mark='n'/> Vectors with the same number of components form one. <bookmark mark='m'/> Matrices of the same order form another. <bookmark mark='r'/> And the real numbers form a third.""")) as tracker:
            self.play(Write(cabecera), FadeIn(r_con), FadeIn(r_vec), run_time=1)
            for k, marca in enumerate("nmr"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(filas[k+1]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que un vector no tiene por qué ser una lista de números. <bookmark mark='m'/> En el segundo ejemplo los vectores son matrices, <bookmark mark='r'/> y en el tercero son números.""",
                                    """So a vector need not be a list of numbers. <bookmark mark='m'/> In the second example the vectors are matrices, <bookmark mark='r'/> and in the third they are numbers.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = list(vecs[2].vec); antes = destaca(self, letras, factor=1.3)
            self.wait_until_bookmark("r")
            suelta(self, letras, antes)
            letras = list(vecs[3].vec); antes = destaca(self, letras, factor=1.3)
        self.wait(0.5)
        suelta(self, letras, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso usamos una notación para cada caso. <bookmark mark='f'/> La flecha es para los vectores de un espacio vectorial cualquiera. <bookmark mark='b'/> Con negrita minúscula escribimos las listas de números, <bookmark mark='M'/> y con negrita mayúscula, las matrices.""",
                                    """That is why we use a notation for each case. <bookmark mark='f'/> The arrow is for the vectors of any vector space. <bookmark mark='b'/> We write lists of numbers in lowercase boldface, <bookmark mark='M'/> and matrices in uppercase boldface.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(filas[0]), run_time=0.7)
            self.wait_until_bookmark("b")
            letras = list(vecs[1].vec); antes = destaca(self, letras, factor=1.3)
            self.wait_until_bookmark("M")
            suelta(self, letras, antes)
            letras = list(vecs[2].vec); antes = destaca(self, letras, factor=1.3)
        self.wait(0.5)
        suelta(self, letras, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La definición no fija los objetos del conjunto ni la manera de operar con ellos: <bookmark mark='s'/> solo pide las ocho propiedades.""",
                                    """The definition fixes neither the objects of the set nor the way to operate with them: <bookmark mark='s'/> it only asks for the eight properties.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(solo), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para dar un espacio vectorial concreto debemos indicar tres cosas: <bookmark mark='v'/> sus vectores, <bookmark mark='s'/> la definición de su suma <bookmark mark='p'/> y la de su producto por escalares.""",
                                    """To give a specific vector space we must state three things: <bookmark mark='v'/> its vectors, <bookmark mark='s'/> the definition of its addition <bookmark mark='p'/> and that of its scalar multiplication.""")) as tracker:
            for k, marca in enumerate("vsp"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(dar[k]), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Otro espacio vectorial", "Another vector space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        NX, NY = nu("x", COLOR_V1), nu("y", COLOR_V2)
        FX = (r"\frac{1}{x}", 3, [None, None, COLOR_V1])
        conj = VGroup(formula(RP, font_size=54), Tex(tr(": los números reales positivos", ": the positive real numbers"), font_size=40))
        conj.arrange(RIGHT, buff=0.15).move_to([0, 2.45, 0])
        NO = formula("(-1)", CDOT, "2", "=-2", NOEN, RP, font_size=42)
        no = VGroup(Tex(tr("con las operaciones habituales:", "with the usual operations:"), font_size=34).set_color(GRAY_A), NO)
        no.arrange(RIGHT, buff=0.4).move_to([0, 1.5, 0])
        DS = formula(VX, "+", VY, "=", NX, NY, font_size=48).move_to([-3.4, 0.45, 0])
        DP = formula(EA, VX, "=", NX, elevado("a"), font_size=48).move_to([3.4, 0.45, 0])
        EJ = formula(VX, "=", ("2", 1, COLOR_V1), ",", (r"\quad", 0), VY, "=", ("3", 1, COLOR_V2), ",", (r"\quad", 0), EA, "=", ("3", 1, COLOR_ESCALAR),
                     font_size=40).move_to([0, -0.5, 0])
        E1 = formula(VX, "+", VY, "=", ("2", 1, COLOR_V1), CDOT, ("3", 1, COLOR_V2), "=6", font_size=44).move_to([-3.4, -1.35, 0])
        E2 = formula(EA, VX, "=", ("2", 1, COLOR_V1), elevado("3"), "=8", font_size=44).move_to([3.4, -1.35, 0])
        cerr = rotulo(tr("resultados positivos: ", "positive results: "), r"\R[+]",
                      tr(" es cerrado para las dos operaciones", " is closed under both operations")).move_to([0, -2.1, 0])
        # las tres propiedades que se demuestran, cada una con su número (el de la definición)
        C3 = numerada(formula(VX, "+", V0, "=", NX, CDOT, "1", "=", NX, "=", VX, font_size=40), 3, -6.3, -0.65)
        C4 = numerada(formula(VX, "+(-", VX, ")", "=", NX, CDOT, FX, "=1", "=", V0, font_size=40), 4, -6.3, -1.7)
        C5 = numerada(formula(EA, "(", VX, "+", VY, ")", "=", "(", NX, NY, ")", elevado("a"), "=", NX, elevado("a"), NY, elevado("a"),
                              "=", EA, VX, "+", EA, VY, font_size=40), 5, -6.3, -2.7)
        N0 = formula(V0, "=1", font_size=44).move_to([4.9, -0.65, 0])
        OP = formula("-", VX, "=", FX, font_size=44).move_to([4.9, -1.7, 0])
        fin = rotulo("", r"\R[+]", tr(", con estas dos operaciones, es un espacio vectorial", ", with these two operations, is a vector space"),
                     color=WHITE).move_to([0, -3.5, 0])
        
        with self.voiceover(text=tr("""Veamos un ejemplo muy distinto. <bookmark mark='c'/> Ahora los vectores serán los números positivos.""",
                                    """Let us look at a very different example. <bookmark mark='c'/> Now the vectors will be the positive numbers.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(conj), run_time=0.7)
        self.wait(0.6)
        
        # Contraejemplo (no está en el libro). Locución aparte: si sobra, se quita este bloque y el grupo `no`
        with self.voiceover(text=tr("""Con las operaciones habituales no forman un espacio vectorial. <bookmark mark='e'/> Al multiplicar un número positivo por menos uno <bookmark mark='r'/> obtenemos un número negativo, que no está en el conjunto.""",
                                    """With the usual operations they do not form a vector space. <bookmark mark='e'/> When we multiply a positive number by minus one <bookmark mark='r'/> we get a negative number, which is not in the set.""")) as tracker:
            self.play(FadeIn(no[0]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(g) for g in NO.p[:3]], run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in NO.p[3:]], run_time=0.6)
            self.play(NO.p[4].animate.set_color(RED), run_time=0.3)
        self.wait(0.8)
        self.play(no.animate.set_opacity(0.35), run_time=0.4)
        
        with self.voiceover(text=tr("""Pero podemos definir otras dos operaciones. <bookmark mark='s'/> La suma de dos vectores será el producto de los dos números. <bookmark mark='p'/> Y el producto de un escalar por un vector será el número elevado a ese escalar.""",
                                    """But we can define two other operations. <bookmark mark='s'/> The sum of two vectors will be the product of the two numbers. <bookmark mark='p'/> And the product of a scalar by a vector will be the number raised to that scalar.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in DS.p[:3]], run_time=0.6)
            self.play(*[FadeIn(g) for g in DS.p[3:]], run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in DP.p[:2]], run_time=0.6)
            self.play(*[FadeIn(g) for g in DP.p[2:]], run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='j'/> si los vectores son el dos y el tres, <bookmark mark='s'/> su suma es seis. <bookmark mark='p'/> Y el producto del escalar tres por el vector dos es dos al cubo, es decir, ocho.""",
                                    """For example, <bookmark mark='j'/> if the vectors are two and three, <bookmark mark='s'/> their sum is six. <bookmark mark='p'/> And the product of the scalar three by the vector two is two cubed, that is, eight.""")) as tracker:
            self.wait_until_bookmark("j")
            self.play(FadeIn(EJ), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(E1), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(E2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con estas operaciones el resultado siempre es un número positivo: <bookmark mark='k'/> el conjunto es cerrado para las dos.""",
                                    """With these operations the result is always a positive number: <bookmark mark='k'/> the set is closed under both.""")) as tracker:
            res = [E1.p[-1][1:], E2.p[-1][1:]]; antes = senala(self, res, factor=1.3)
            self.wait_until_bookmark("k")
            suelta(self, res, antes)
            self.play(FadeIn(cerr), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"¿Cuál es el vector nulo, $\vect{0}$?", r"Which one is the zero vector, $\vect{0}$?"),
                               invitacion_voz=tr("Pause el vídeo y busque el vector nulo de este espacio: el vector que, al sumarlo, no cambia a ningún otro.",
                                                 "Pause the video and look for the zero vector of this space: the vector that, when added, leaves every other vector unchanged."))
        
        self.play(FadeOut(EJ), FadeOut(E1), FadeOut(E2), FadeOut(cerr), run_time=0.6)
        
        with self.voiceover(text=tr("""Aquí sumar dos vectores es multiplicar los números. Así que el vector nulo <bookmark mark='u'/> es el número uno, <bookmark mark='c'/> porque multiplicar por uno no cambia nada.""",
                                    """Here adding two vectors means multiplying the numbers. So the zero vector <bookmark mark='u'/> is the number one, <bookmark mark='c'/> because multiplying by one changes nothing.""")) as tracker:
            antes = destaca(self, [DS], factor=1.12)
            self.wait_until_bookmark("u")
            suelta(self, [DS], antes)
            caja0 = marco(N0)
            self.play(FadeIn(N0), Create(caja0), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(C3), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El opuesto de un vector <bookmark mark='o'/> es el inverso del número: <bookmark mark='c'/> un número por su inverso da uno, que es el vector nulo.""",
                                    """The opposite of a vector <bookmark mark='o'/> is the inverse of the number: <bookmark mark='c'/> a number times its inverse gives one, which is the zero vector.""")) as tracker:
            self.wait_until_bookmark("o")
            cajao = marco(OP)
            self.play(FadeIn(OP), Create(cajao), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(C4), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las demás propiedades se deducen de las propiedades del producto y de las potencias. <bookmark mark='d'/> La distributiva respecto a la suma de vectores, por ejemplo, <bookmark mark='q'/> dice aquí que la potencia de un producto es el producto de las potencias.""",
                                    """The remaining properties follow from the properties of products and powers. <bookmark mark='d'/> Distributivity over vector addition, for example, <bookmark mark='q'/> says here that the power of a product is the product of the powers.""")) as tracker:
            f5 = C5[1]
            self.wait_until_bookmark("d")
            self.play(FadeIn(C5[0]), *[FadeIn(g) for g in f5.p[:6]], run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(*[FadeIn(g) for g in f5.p[6:17]], run_time=0.8)
            self.play(*[FadeIn(g) for g in f5.p[17:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Se cumplen las ocho. Así pues, <bookmark mark='f'/> los números positivos, con estas dos operaciones, forman un espacio vectorial.""",
                                    """All eight hold. So <bookmark mark='f'/> the positive numbers, with these two operations, form a vector space.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El vector nulo es único", "The zero vector is unique"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        P3 = formula(VX, "+", V0, "=", VX, font_size=46).move_to([-3.4, 2.3, 0])
        HZ = formula(VZ, "+", VX, "=", VX, font_size=46).move_to([3.4, 2.3, 0])
        r_p3 = Tex(tr(r"propiedad 3, para todo $\vect{x}$", r"property 3, for every $\vect{x}$"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(P3, DOWN, buff=0.25)
        r_hz = Tex(tr(r"otro vector, $\vect{z}$, para todo $\vect{x}$", r"another vector, $\vect{z}$, for every $\vect{x}$"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(HZ, DOWN, buff=0.25)
        P3z = formula(VZ, "+", V0, "=", VZ, font_size=46).move_to([-3.4, 0.45, 0])
        HZ0 = formula(VZ, "+", V0, "=", V0, font_size=46).move_to([3.4, 0.45, 0])
        s_p3 = Tex(tr(r"con $\vect{x}=\vect{z}$:", r"with $\vect{x}=\vect{z}$:"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(P3z, LEFT, buff=0.35)
        s_hz = Tex(tr(r"con $\vect{x}=\vect{0}$:", r"with $\vect{x}=\vect{0}$:"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(HZ0, LEFT, buff=0.35)
        U = formula(VZ, "=", VZ, "+", V0, "=", V0, font_size=54).move_to([0, -1.0, 0])   # piezas: z, =, z, +, 0, =, 0
        RESTA = formula(VX, "-", VY, "=", VX, "+(-", VY, ")", font_size=44).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""La definición pide que exista un vector nulo: <bookmark mark='n'/> un vector que no cambia a ningún otro al sumarlo. De las ocho propiedades se deduce que solo hay uno.""",
                                    """The definition asks for a zero vector to exist: <bookmark mark='n'/> a vector that leaves every other vector unchanged when added to it. From the eight properties it follows that there is only one.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(P3), FadeIn(r_p3), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Supongamos que hay otro vector <bookmark mark='z'/> con esa misma propiedad.""",
                                    """Suppose there is another vector <bookmark mark='z'/> with that same property.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(HZ), FadeIn(r_hz), run_time=0.7)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\vect{z}=\vect{0}$.", r"Prove that $\vect{z}=\vect{0}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que ese vector es el vector nulo.",
                                                 "Pause the video and try to prove that this vector is the zero vector."),
                               pista=tr(r"sume $\vect{z}$ y $\vect{0}$.", r"add $\vect{z}$ and $\vect{0}$."),
                               pista_voz=tr("sume ese vector y el vector nulo.", "add that vector and the zero vector."))
        
        with self.voiceover(text=tr("""Sumemos los dos vectores. <bookmark mark='a'/> Como el vector nulo no cambia nada, <bookmark mark='p'/> la suma es el otro vector. <bookmark mark='b'/> Y como el otro vector tampoco cambia nada, <bookmark mark='q'/> la suma es el vector nulo.""",
                                    """Let us add the two vectors. <bookmark mark='a'/> Since the zero vector changes nothing, <bookmark mark='p'/> the sum is the other vector. <bookmark mark='b'/> And since the other vector changes nothing either, <bookmark mark='q'/> the sum is the zero vector.""")) as tracker:
            self.play(TransformFromCopy(HZ.p[0], U.p[2]), TransformFromCopy(P3.p[2], U.p[4]), FadeIn(U.p[3]), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(s_p3), *[TransformFromCopy(a, b) for a, b in zip(P3.p, P3z.p)], run_time=0.9)
            self.wait_until_bookmark("p")
            self.play(TransformFromCopy(P3z.p[4], U.p[0]), FadeIn(U.p[1]), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(s_hz), *[TransformFromCopy(a, b) for a, b in zip(HZ.p, HZ0.p)], run_time=0.9)
            self.wait_until_bookmark("q")
            self.play(TransformFromCopy(HZ0.p[4], U.p[6]), FadeIn(U.p[5]), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='c'/> los dos son el mismo vector: el vector nulo es único.""",
                                    """So <bookmark mark='c'/> the two are the same vector: the zero vector is unique.""")) as tracker:
            self.wait_until_bookmark("c")
            extremos, medio = [U.p[0], U.p[6]], [U.p[2], U.p[3], U.p[4]]
            antes = destaca(self, extremos, atenua=medio, factor=1.3)
        self.wait(0.8)
        suelta(self, [*extremos, *medio], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""De forma parecida se demuestra que cada vector tiene un solo opuesto. <bookmark mark='r'/> Y, como siempre, restar un vector es sumar su opuesto.""",
                                    """In a similar way one proves that each vector has only one opposite. <bookmark mark='r'/> And, as always, subtracting a vector means adding its opposite.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in RESTA.p[:3]], run_time=0.5)
            self.play(*[FadeIn(g) for g in RESTA.p[3:]], run_time=0.6)
        self.wait(1.5)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPS = VGroup(formula(VX, "+", VY, EN, EVV, font_size=46), formula(EA, VX, EN, EVV, font_size=46)).arrange(RIGHT, buff=1.8).move_to([0, 2.45, 0])
        P = ocho(VX, VY, VZ, V0, EA, EB, font_size=34)
        LS, LP = lista(P[:4], -5.6, 1.45, 0.62), lista(P[4:], 1.0, 1.45, 0.62, desde=5)
        EJS = VGroup(*[formula(c, font_size=54) for c in (RN, RMN, RR, RP)]).arrange(RIGHT, buff=1.3).move_to([0, -1.75, 0])
        otras = Tex(tr("con otras operaciones", "with other operations"), font_size=30).set_color(GRAY_A).next_to(EJS[3], DOWN, buff=0.3)
        
        with self.voiceover(text=tr("""Resumamos. Un espacio vectorial es un conjunto de objetos, llamados vectores, <bookmark mark='o'/> con una suma y un producto por escalares <bookmark mark='p'/> que cumplen ocho propiedades.""",
                                    """Let us sum up. A vector space is a set of objects, called vectors, <bookmark mark='o'/> with an addition and a scalar multiplication <bookmark mark='p'/> that satisfy eight properties.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(FadeIn(OPS), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(LS), FadeIn(LP), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Son espacios vectoriales <bookmark mark='n'/> los vectores con el mismo número de componentes, <bookmark mark='m'/> las matrices del mismo orden <bookmark mark='r'/> y los números reales. <bookmark mark='x'/> Y también los números positivos, con otras operaciones.""",
                                    """Vectors with the same number of components <bookmark mark='n'/> form a vector space, <bookmark mark='m'/> and so do matrices of the same order <bookmark mark='r'/> and the real numbers. <bookmark mark='x'/> And also the positive numbers, with other operations.""")) as tracker:
            for k, marca in enumerate("nmr"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(EJS[k]), run_time=0.5)
            self.wait_until_bookmark("x")
            self.play(FadeIn(EJS[3]), FadeIn(otras), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos otras propiedades que se deducen de estas ocho, y que por tanto se cumplen en cualquier espacio vectorial.""",
                                    """In the next video we will see other properties that follow from these eight, and that therefore hold in any vector space.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L06_V01_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L06_V01_E01_DosOperaciones(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        r_vec = Tex(tr("Vectores", "Vectors"), font_size=36).set_color(GRAY_B).move_to([-3.8, 2.35, 0])
        r_mat = Tex("Matrices", font_size=36).set_color(GRAY_B).move_to([3.2, 2.35, 0])
        va, vb, vs = vector_col(EJ_A), vector_col(EJ_B), vector_col(suma_v(EJ_A, EJ_B))
        SV = fila([va, tx("+"), vb, tx("="), vs]).move_to([-3.8, 1.05, 0])
        vc, vp = vector_col(EJ_A), vector_col([2*x for x in EJ_A])
        PV = fila([tx("2", COLOR_ESCALAR), vc, tx("="), vp], pegados=(0,)).move_to([-3.8, -0.95, 0])
        ma, mb, ms = matriz(EJ_MA), matriz(EJ_MB), matriz(suma_m(EJ_MA, EJ_MB))
        SM = fila([ma, tx("+"), mb, tx("="), ms]).move_to([3.2, 1.05, 0])
        mc, mp = matriz(EJ_MA), matriz([[2*x for x in c] for c in EJ_MA])
        PM = fila([tx("2", COLOR_ESCALAR), mc, tx("="), mp], pegados=(0,)).move_to([3.2, -0.95, 0])
        t_vec = rotulo(tr("otro vector de ", "another vector of "), r"\R[2]", "").move_to([-3.8, -2.55, 0])
        t_mat = rotulo(tr("otra matriz de ", "another matrix of "), r"\R[2\times 2]", "").move_to([3.2, -2.55, 0])
        
        with self.voiceover(text=tr("""Con este vídeo empezamos una lección nueva. En él definiremos los espacios vectoriales.""",
                                    """With this video we begin a new lecture. In it we will define vector spaces.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con los vectores hemos hecho dos operaciones: <bookmark mark='s'/> los hemos sumado <bookmark mark='p'/> y los hemos multiplicado por escalares.""",
                                    """With vectors we have performed two operations: <bookmark mark='s'/> we have added them <bookmark mark='p'/> and we have multiplied them by scalars.""")) as tracker:
            self.play(FadeIn(r_vec), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SV), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(PV), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y con las matrices <bookmark mark='s'/> hemos hecho las mismas dos operaciones.""",
                                    """And with matrices <bookmark mark='s'/> we have performed the same two operations.""")) as tracker:
            self.play(FadeIn(r_mat), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(SM), run_time=0.7)
            self.play(FadeIn(PM), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En los dos casos el resultado es un objeto del mismo tipo: <bookmark mark='v'/> otro vector con el mismo número de componentes, <bookmark mark='m'/> u otra matriz del mismo orden.""",
                                    """In both cases the result is an object of the same kind: <bookmark mark='v'/> another vector with the same number of components, <bookmark mark='m'/> or another matrix of the same order.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(Create(marco(vs)), Create(marco(vp)), FadeIn(t_vec), run_time=0.6)
            self.wait_until_bookmark("m")
            self.play(Create(marco(ms)), Create(marco(mp)), FadeIn(t_mat), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V01_E02_OchoPropiedades(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Las mismas ocho propiedades", "The same eight properties"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        LAM, PHI = es(r"\lambda"), es(r"\varphi")
        PV = ocho(vn("a", COLOR_V1), vn("b", COLOR_V2), vn("c", COLOR_V3), vn("0"), LAM, PHI, font_size=34)
        PM = ocho(mt("A", COLOR_V1), mt("B", COLOR_V2), mt("C", COLOR_V3), mt("0"), LAM, PHI, font_size=34)
        LV, LM = lista(PV, -6.0, 1.95, 0.6), lista(PM, 0.9, 1.95, 0.6)
        r_vec = Tex(tr("Vectores", "Vectors"), font_size=36).set_color(GRAY_B).move_to([-3.9, 2.65, 0])
        r_mat = Tex("Matrices", font_size=36).set_color(GRAY_B).move_to([3.0, 2.65, 0])
        nota = Tex(tr("lo que se deduzca de las ocho propiedades vale para los dos",
                      "whatever follows from the eight properties holds for both"), font_size=36).set_color(GRAY_A).move_to([0, -3.2, 0])
        
        with self.voiceover(text=tr("""En la primera lección demostramos que las operaciones con vectores cumplen ocho propiedades: <bookmark mark='s'/> cuatro de la suma <bookmark mark='p'/> y cuatro del producto por escalares.""",
                                    """In the first lecture we proved that vector operations satisfy eight properties: <bookmark mark='s'/> four for addition <bookmark mark='p'/> and four for scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), FadeIn(r_vec), run_time=1)
            self.wait_until_bookmark("s")
            self.play(FadeIn(LV[:4]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(LV[4:]), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Después vimos que las operaciones con matrices <bookmark mark='m'/> cumplen las mismas ocho.""",
                                    """Later we saw that matrix operations <bookmark mark='m'/> satisfy the same eight.""")) as tracker:
            self.play(FadeIn(r_mat), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(*[TransformFromCopy(v, m) for v, m in zip(LV, LM)], run_time=2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos listas dicen lo mismo. Solo cambian las letras: <bookmark mark='u'/> minúsculas para los vectores <bookmark mark='M'/> y mayúsculas para las matrices.""",
                                    """The two lists say the same thing. Only the letters change: <bookmark mark='u'/> lowercase for vectors <bookmark mark='M'/> and uppercase for matrices.""")) as tracker:
            self.wait_until_bookmark("u")
            letras = [g for f in PV for g in f.vec]; antes = destaca(self, letras, factor=1.25)
            self.wait_until_bookmark("M")
            suelta(self, letras, antes)
            letras = [g for f in PM for g in f.vec]; antes = destaca(self, letras, factor=1.25)
        self.wait(0.5)
        suelta(self, letras, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que todo lo que se deduzca solo de estas ocho propiedades <bookmark mark='v'/> valdrá igual para los vectores y para las matrices. Y también para cualquier otro conjunto de objetos cuyas operaciones las cumplan.""",
                                    """So anything that follows from these eight properties alone <bookmark mark='v'/> will hold equally for vectors and for matrices. And also for any other set of objects whose operations satisfy them.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeIn(nota), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V01_E03_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        L1 = formula(VX, ",", VY, ",", VZ, ",", (r"\ldots", 3), EN, EVV, font_size=48).move_to([0, 2.4, 0])
        r_vec = Tex(tr("vectores", "vectors"), font_size=36).set_color(GRAY_A).next_to(L1, LEFT, buff=0.6)
        r_con = Tex(tr("conjunto", "set"), font_size=36).set_color(GRAY_A).next_to(L1, RIGHT, buff=0.6)
        FS = formula(VX, "+", VY, EN, EVV, font_size=44)
        HS = VGroup(Tex(tr("Suma:", "Addition:"), font_size=36).set_color(GRAY_B), FS).arrange(RIGHT, buff=0.35).move_to([-3.5, 1.35, 0])
        FP = formula(EA, VX, EN, EVV, font_size=44)
        HP = VGroup(Tex(tr("Producto por escalares:", "Scalar multiplication:"), font_size=36).set_color(GRAY_B), FP).arrange(RIGHT, buff=0.35).move_to([3.3, 1.35, 0])
        P = ocho(VX, VY, VZ, V0, EA, EB, font_size=40)
        LS, LP = lista(P[:4], -6.3, 0.45, 0.75), lista(P[4:], 0.7, 0.45, 0.75, desde=5)
        cerrado = rotulo("", r"\EV{V}", tr(" es cerrado para la suma y para el producto por escalares",
                                           " is closed under addition and under scalar multiplication")).move_to([0, -2.95, 0])
        
        with self.voiceover(text=tr("""Un espacio vectorial es <bookmark mark='c'/> un conjunto de objetos, <bookmark mark='v'/> a los que llamamos vectores, junto con dos operaciones.""",
                                    """A vector space is <bookmark mark='c'/> a set of objects, <bookmark mark='v'/> which we call vectors, together with two operations.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(L1.p[-1]), FadeIn(r_con), run_time=0.6)
            self.wait_until_bookmark("v")
            self.play(*[FadeIn(g) for g in L1.p[:-1]], FadeIn(r_vec), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Escribimos estos vectores <bookmark mark='f'/> con una flecha encima.""",
                                    """We write these vectors <bookmark mark='f'/> with an arrow on top.""")) as tracker:
            self.wait_until_bookmark("f")
            flechas = [g[0:2] for g in L1.vec]; antes = senala(self, flechas, factor=1.3)
        self.wait(0.5)
        suelta(self, flechas, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La primera operación es la suma: <bookmark mark='s'/> la suma de dos vectores del conjunto debe ser otro vector del conjunto.""",
                                    """The first operation is addition: <bookmark mark='s'/> the sum of two vectors of the set must be another vector of the set.""")) as tracker:
            self.play(FadeIn(HS[0]), run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(FadeIn(FS), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La suma debe cumplir cuatro propiedades. <bookmark mark='a'/> Debe ser conmutativa <bookmark mark='b'/> y asociativa. <bookmark mark='c'/> Debe existir un vector nulo: un vector que, al sumarlo a cualquier otro, no lo cambia. <bookmark mark='d'/> Y cada vector debe tener un opuesto: sumar un vector y su opuesto da el vector nulo.""",
                                    """Addition must satisfy four properties. <bookmark mark='a'/> It must be commutative <bookmark mark='b'/> and associative. <bookmark mark='c'/> There must be a zero vector: a vector that, added to any other, leaves it unchanged. <bookmark mark='d'/> And each vector must have an opposite: adding a vector and its opposite gives the zero vector.""")) as tracker:
            for k, marca in enumerate("abcd"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(LS[k]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La segunda operación es el producto por escalares: <bookmark mark='p'/> un número real por un vector del conjunto debe dar otro vector del conjunto.""",
                                    """The second operation is scalar multiplication: <bookmark mark='p'/> a real number times a vector of the set must give another vector of the set.""")) as tracker:
            self.play(FadeIn(HP[0]), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeIn(FP), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También debe cumplir cuatro propiedades. <bookmark mark='a'/> Debe ser distributivo respecto a la suma de vectores <bookmark mark='b'/> y respecto a la suma de escalares. <bookmark mark='c'/> Debe ser asociativo. <bookmark mark='d'/> Y multiplicar por uno no debe cambiar el vector.""",
                                    """It must also satisfy four properties. <bookmark mark='a'/> It must be distributive over vector addition <bookmark mark='b'/> and over scalar addition. <bookmark mark='c'/> It must be associative. <bookmark mark='d'/> And multiplying by one must not change the vector.""")) as tracker:
            for k, marca in enumerate("abcd"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(LP[k]), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Como las dos operaciones dan siempre vectores del conjunto, <bookmark mark='k'/> decimos que el conjunto es cerrado para la suma y para el producto por escalares.""",
                                    """Since both operations always give vectors of the set, <bookmark mark='k'/> we say that the set is closed under addition and under scalar multiplication.""")) as tracker:
            self.play(Create(marco(VGroup(*FS.p[3:5]))), Create(marco(VGroup(*FP.p[2:4]))), run_time=0.6)
            self.wait_until_bookmark("k")
            self.play(FadeIn(cerrado), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V01_E04_Ejemplos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Ejemplos y notación", "Examples and notation"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ys = [1.65, 0.75, -0.15, -1.05]
        conj = [formula(c, font_size=50) for c in (EVV, RN, RMN, RR)]
        desc = [Tex(t, tex_template=myTemplate, font_size=36).set_color(GRAY_A) for t in (
            tr("un espacio vectorial cualquiera", "any vector space"),
            tr("listas de $n$ números", "lists of $n$ numbers"),
            tr(r"matrices de orden $m\times n$", r"matrices of order $m\times n$"),
            tr("números reales", "real numbers"))]
        vecs = [formula(u, ",", v, ",", o, font_size=48) for u, v, o in (
            (VX, VY, V0), (vn("a", COLOR_V1), vn("b", COLOR_V2), vn("0")),
            (mt("A", COLOR_V1), mt("B", COLOR_V2), mt("0")), (nu("a", COLOR_V1), nu("b", COLOR_V2), nu("0")))]
        for y, c, d, v in zip(ys, conj, desc, vecs):
            c.move_to([-5.5, y, 0]); d.move_to([-4.3, y, 0], aligned_edge=LEFT); v.move_to([3.8, y, 0])
        filas = [VGroup(c, d, v) for c, d, v in zip(conj, desc, vecs)]
        r_con = Tex(tr("conjunto", "set"), font_size=34).set_color(GRAY_B).move_to([-5.5, 2.5, 0])
        r_vec = Tex(tr("sus vectores", "its vectors"), font_size=34).set_color(GRAY_B).move_to([3.8, 2.5, 0])
        solo = Tex(tr("la definición solo pide las ocho propiedades", "the definition only asks for the eight properties"),
                   font_size=36).set_color(GRAY_A).move_to([0, -2.05, 0])
        dar = VGroup(*[Tex(t, font_size=38) for t in (tr("1. los vectores", "1. the vectors"), tr("2. la suma", "2. the addition"),
                                                      tr("3. el producto por escalares", "3. the scalar multiplication"))])
        dar.arrange(RIGHT, buff=0.9).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""Ya conocemos tres espacios vectoriales. <bookmark mark='n'/> Los vectores con el mismo número de componentes forman uno. <bookmark mark='m'/> Las matrices del mismo orden forman otro. <bookmark mark='r'/> Y los números reales, otro más.""",
                                    """We already know three vector spaces. <bookmark mark='n'/> Vectors with the same number of components form one. <bookmark mark='m'/> Matrices of the same order form another. <bookmark mark='r'/> And the real numbers form a third.""")) as tracker:
            self.play(Write(cabecera), FadeIn(r_con), FadeIn(r_vec), run_time=1)
            for k, marca in enumerate("nmr"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(filas[k+1]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que un vector no tiene por qué ser una lista de números. <bookmark mark='m'/> En el segundo ejemplo los vectores son matrices, <bookmark mark='r'/> y en el tercero son números.""",
                                    """So a vector need not be a list of numbers. <bookmark mark='m'/> In the second example the vectors are matrices, <bookmark mark='r'/> and in the third they are numbers.""")) as tracker:
            self.wait_until_bookmark("m")
            letras = list(vecs[2].vec); antes = destaca(self, letras, factor=1.3)
            self.wait_until_bookmark("r")
            suelta(self, letras, antes)
            letras = list(vecs[3].vec); antes = destaca(self, letras, factor=1.3)
        self.wait(0.5)
        suelta(self, letras, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso usamos una notación para cada caso. <bookmark mark='f'/> La flecha es para los vectores de un espacio vectorial cualquiera. <bookmark mark='b'/> Con negrita minúscula escribimos las listas de números, <bookmark mark='M'/> y con negrita mayúscula, las matrices.""",
                                    """That is why we use a notation for each case. <bookmark mark='f'/> The arrow is for the vectors of any vector space. <bookmark mark='b'/> We write lists of numbers in lowercase boldface, <bookmark mark='M'/> and matrices in uppercase boldface.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(filas[0]), run_time=0.7)
            self.wait_until_bookmark("b")
            letras = list(vecs[1].vec); antes = destaca(self, letras, factor=1.3)
            self.wait_until_bookmark("M")
            suelta(self, letras, antes)
            letras = list(vecs[2].vec); antes = destaca(self, letras, factor=1.3)
        self.wait(0.5)
        suelta(self, letras, antes)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La definición no fija los objetos del conjunto ni la manera de operar con ellos: <bookmark mark='s'/> solo pide las ocho propiedades.""",
                                    """The definition fixes neither the objects of the set nor the way to operate with them: <bookmark mark='s'/> it only asks for the eight properties.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(solo), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para dar un espacio vectorial concreto debemos indicar tres cosas: <bookmark mark='v'/> sus vectores, <bookmark mark='s'/> la definición de su suma <bookmark mark='p'/> y la de su producto por escalares.""",
                                    """To give a specific vector space we must state three things: <bookmark mark='v'/> its vectors, <bookmark mark='s'/> the definition of its addition <bookmark mark='p'/> and that of its scalar multiplication.""")) as tracker:
            for k, marca in enumerate("vsp"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(dar[k]), run_time=0.5)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V01_E05_Positivos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Otro espacio vectorial", "Another vector space"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        NX, NY = nu("x", COLOR_V1), nu("y", COLOR_V2)
        FX = (r"\frac{1}{x}", 3, [None, None, COLOR_V1])
        conj = VGroup(formula(RP, font_size=54), Tex(tr(": los números reales positivos", ": the positive real numbers"), font_size=40))
        conj.arrange(RIGHT, buff=0.15).move_to([0, 2.45, 0])
        NO = formula("(-1)", CDOT, "2", "=-2", NOEN, RP, font_size=42)
        no = VGroup(Tex(tr("con las operaciones habituales:", "with the usual operations:"), font_size=34).set_color(GRAY_A), NO)
        no.arrange(RIGHT, buff=0.4).move_to([0, 1.5, 0])
        DS = formula(VX, "+", VY, "=", NX, NY, font_size=48).move_to([-3.4, 0.45, 0])
        DP = formula(EA, VX, "=", NX, elevado("a"), font_size=48).move_to([3.4, 0.45, 0])
        EJ = formula(VX, "=", ("2", 1, COLOR_V1), ",", (r"\quad", 0), VY, "=", ("3", 1, COLOR_V2), ",", (r"\quad", 0), EA, "=", ("3", 1, COLOR_ESCALAR),
                     font_size=40).move_to([0, -0.5, 0])
        E1 = formula(VX, "+", VY, "=", ("2", 1, COLOR_V1), CDOT, ("3", 1, COLOR_V2), "=6", font_size=44).move_to([-3.4, -1.35, 0])
        E2 = formula(EA, VX, "=", ("2", 1, COLOR_V1), elevado("3"), "=8", font_size=44).move_to([3.4, -1.35, 0])
        cerr = rotulo(tr("resultados positivos: ", "positive results: "), r"\R[+]",
                      tr(" es cerrado para las dos operaciones", " is closed under both operations")).move_to([0, -2.1, 0])
        # las tres propiedades que se demuestran, cada una con su número (el de la definición)
        C3 = numerada(formula(VX, "+", V0, "=", NX, CDOT, "1", "=", NX, "=", VX, font_size=40), 3, -6.3, -0.65)
        C4 = numerada(formula(VX, "+(-", VX, ")", "=", NX, CDOT, FX, "=1", "=", V0, font_size=40), 4, -6.3, -1.7)
        C5 = numerada(formula(EA, "(", VX, "+", VY, ")", "=", "(", NX, NY, ")", elevado("a"), "=", NX, elevado("a"), NY, elevado("a"),
                              "=", EA, VX, "+", EA, VY, font_size=40), 5, -6.3, -2.7)
        N0 = formula(V0, "=1", font_size=44).move_to([4.9, -0.65, 0])
        OP = formula("-", VX, "=", FX, font_size=44).move_to([4.9, -1.7, 0])
        fin = rotulo("", r"\R[+]", tr(", con estas dos operaciones, es un espacio vectorial", ", with these two operations, is a vector space"),
                     color=WHITE).move_to([0, -3.5, 0])
        
        with self.voiceover(text=tr("""Veamos un ejemplo muy distinto. <bookmark mark='c'/> Ahora los vectores serán los números positivos.""",
                                    """Let us look at a very different example. <bookmark mark='c'/> Now the vectors will be the positive numbers.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(conj), run_time=0.7)
        self.wait(0.6)
        
        # Contraejemplo (no está en el libro). Locución aparte: si sobra, se quita este bloque y el grupo `no`
        with self.voiceover(text=tr("""Con las operaciones habituales no forman un espacio vectorial. <bookmark mark='e'/> Al multiplicar un número positivo por menos uno <bookmark mark='r'/> obtenemos un número negativo, que no está en el conjunto.""",
                                    """With the usual operations they do not form a vector space. <bookmark mark='e'/> When we multiply a positive number by minus one <bookmark mark='r'/> we get a negative number, which is not in the set.""")) as tracker:
            self.play(FadeIn(no[0]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(g) for g in NO.p[:3]], run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in NO.p[3:]], run_time=0.6)
            self.play(NO.p[4].animate.set_color(RED), run_time=0.3)
        self.wait(0.8)
        self.play(no.animate.set_opacity(0.35), run_time=0.4)
        
        with self.voiceover(text=tr("""Pero podemos definir otras dos operaciones. <bookmark mark='s'/> La suma de dos vectores será el producto de los dos números. <bookmark mark='p'/> Y el producto de un escalar por un vector será el número elevado a ese escalar.""",
                                    """But we can define two other operations. <bookmark mark='s'/> The sum of two vectors will be the product of the two numbers. <bookmark mark='p'/> And the product of a scalar by a vector will be the number raised to that scalar.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(*[FadeIn(g) for g in DS.p[:3]], run_time=0.6)
            self.play(*[FadeIn(g) for g in DS.p[3:]], run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(*[FadeIn(g) for g in DP.p[:2]], run_time=0.6)
            self.play(*[FadeIn(g) for g in DP.p[2:]], run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por ejemplo, <bookmark mark='j'/> si los vectores son el dos y el tres, <bookmark mark='s'/> su suma es seis. <bookmark mark='p'/> Y el producto del escalar tres por el vector dos es dos al cubo, es decir, ocho.""",
                                    """For example, <bookmark mark='j'/> if the vectors are two and three, <bookmark mark='s'/> their sum is six. <bookmark mark='p'/> And the product of the scalar three by the vector two is two cubed, that is, eight.""")) as tracker:
            self.wait_until_bookmark("j")
            self.play(FadeIn(EJ), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(E1), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(E2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con estas operaciones el resultado siempre es un número positivo: <bookmark mark='k'/> el conjunto es cerrado para las dos.""",
                                    """With these operations the result is always a positive number: <bookmark mark='k'/> the set is closed under both.""")) as tracker:
            res = [E1.p[-1][1:], E2.p[-1][1:]]; antes = senala(self, res, factor=1.3)
            self.wait_until_bookmark("k")
            suelta(self, res, antes)
            self.play(FadeIn(cerr), run_time=0.6)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"¿Cuál es el vector nulo, $\vect{0}$?", r"Which one is the zero vector, $\vect{0}$?"),
                               invitacion_voz=tr("Pause el vídeo y busque el vector nulo de este espacio: el vector que, al sumarlo, no cambia a ningún otro.",
                                                 "Pause the video and look for the zero vector of this space: the vector that, when added, leaves every other vector unchanged."))
        
        self.play(FadeOut(EJ), FadeOut(E1), FadeOut(E2), FadeOut(cerr), run_time=0.6)
        
        with self.voiceover(text=tr("""Aquí sumar dos vectores es multiplicar los números. Así que el vector nulo <bookmark mark='u'/> es el número uno, <bookmark mark='c'/> porque multiplicar por uno no cambia nada.""",
                                    """Here adding two vectors means multiplying the numbers. So the zero vector <bookmark mark='u'/> is the number one, <bookmark mark='c'/> because multiplying by one changes nothing.""")) as tracker:
            antes = destaca(self, [DS], factor=1.12)
            self.wait_until_bookmark("u")
            suelta(self, [DS], antes)
            caja0 = marco(N0)
            self.play(FadeIn(N0), Create(caja0), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(C3), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El opuesto de un vector <bookmark mark='o'/> es el inverso del número: <bookmark mark='c'/> un número por su inverso da uno, que es el vector nulo.""",
                                    """The opposite of a vector <bookmark mark='o'/> is the inverse of the number: <bookmark mark='c'/> a number times its inverse gives one, which is the zero vector.""")) as tracker:
            self.wait_until_bookmark("o")
            cajao = marco(OP)
            self.play(FadeIn(OP), Create(cajao), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(C4), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Las demás propiedades se deducen de las propiedades del producto y de las potencias. <bookmark mark='d'/> La distributiva respecto a la suma de vectores, por ejemplo, <bookmark mark='q'/> dice aquí que la potencia de un producto es el producto de las potencias.""",
                                    """The remaining properties follow from the properties of products and powers. <bookmark mark='d'/> Distributivity over vector addition, for example, <bookmark mark='q'/> says here that the power of a product is the product of the powers.""")) as tracker:
            f5 = C5[1]
            self.wait_until_bookmark("d")
            self.play(FadeIn(C5[0]), *[FadeIn(g) for g in f5.p[:6]], run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(*[FadeIn(g) for g in f5.p[6:17]], run_time=0.8)
            self.play(*[FadeIn(g) for g in f5.p[17:]], run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Se cumplen las ocho. Así pues, <bookmark mark='f'/> los números positivos, con estas dos operaciones, forman un espacio vectorial.""",
                                    """All eight hold. So <bookmark mark='f'/> the positive numbers, with these two operations, form a vector space.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(fin), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V01_E06_NuloUnico(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El vector nulo es único", "The zero vector is unique"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        P3 = formula(VX, "+", V0, "=", VX, font_size=46).move_to([-3.4, 2.3, 0])
        HZ = formula(VZ, "+", VX, "=", VX, font_size=46).move_to([3.4, 2.3, 0])
        r_p3 = Tex(tr(r"propiedad 3, para todo $\vect{x}$", r"property 3, for every $\vect{x}$"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(P3, DOWN, buff=0.25)
        r_hz = Tex(tr(r"otro vector, $\vect{z}$, para todo $\vect{x}$", r"another vector, $\vect{z}$, for every $\vect{x}$"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(HZ, DOWN, buff=0.25)
        P3z = formula(VZ, "+", V0, "=", VZ, font_size=46).move_to([-3.4, 0.45, 0])
        HZ0 = formula(VZ, "+", V0, "=", V0, font_size=46).move_to([3.4, 0.45, 0])
        s_p3 = Tex(tr(r"con $\vect{x}=\vect{z}$:", r"with $\vect{x}=\vect{z}$:"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(P3z, LEFT, buff=0.35)
        s_hz = Tex(tr(r"con $\vect{x}=\vect{0}$:", r"with $\vect{x}=\vect{0}$:"), tex_template=myTemplate, font_size=32).set_color(GRAY_A).next_to(HZ0, LEFT, buff=0.35)
        U = formula(VZ, "=", VZ, "+", V0, "=", V0, font_size=54).move_to([0, -1.0, 0])   # piezas: z, =, z, +, 0, =, 0
        RESTA = formula(VX, "-", VY, "=", VX, "+(-", VY, ")", font_size=44).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""La definición pide que exista un vector nulo: <bookmark mark='n'/> un vector que no cambia a ningún otro al sumarlo. De las ocho propiedades se deduce que solo hay uno.""",
                                    """The definition asks for a zero vector to exist: <bookmark mark='n'/> a vector that leaves every other vector unchanged when added to it. From the eight properties it follows that there is only one.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("n")
            self.play(FadeIn(P3), FadeIn(r_p3), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Supongamos que hay otro vector <bookmark mark='z'/> con esa misma propiedad.""",
                                    """Suppose there is another vector <bookmark mark='z'/> with that same property.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(FadeIn(HZ), FadeIn(r_hz), run_time=0.7)
        self.wait(0.6)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\vect{z}=\vect{0}$.", r"Prove that $\vect{z}=\vect{0}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que ese vector es el vector nulo.",
                                                 "Pause the video and try to prove that this vector is the zero vector."),
                               pista=tr(r"sume $\vect{z}$ y $\vect{0}$.", r"add $\vect{z}$ and $\vect{0}$."),
                               pista_voz=tr("sume ese vector y el vector nulo.", "add that vector and the zero vector."))
        
        with self.voiceover(text=tr("""Sumemos los dos vectores. <bookmark mark='a'/> Como el vector nulo no cambia nada, <bookmark mark='p'/> la suma es el otro vector. <bookmark mark='b'/> Y como el otro vector tampoco cambia nada, <bookmark mark='q'/> la suma es el vector nulo.""",
                                    """Let us add the two vectors. <bookmark mark='a'/> Since the zero vector changes nothing, <bookmark mark='p'/> the sum is the other vector. <bookmark mark='b'/> And since the other vector changes nothing either, <bookmark mark='q'/> the sum is the zero vector.""")) as tracker:
            self.play(TransformFromCopy(HZ.p[0], U.p[2]), TransformFromCopy(P3.p[2], U.p[4]), FadeIn(U.p[3]), run_time=1.0)
            self.wait_until_bookmark("a")
            self.play(FadeIn(s_p3), *[TransformFromCopy(a, b) for a, b in zip(P3.p, P3z.p)], run_time=0.9)
            self.wait_until_bookmark("p")
            self.play(TransformFromCopy(P3z.p[4], U.p[0]), FadeIn(U.p[1]), run_time=0.8)
            self.wait_until_bookmark("b")
            self.play(FadeIn(s_hz), *[TransformFromCopy(a, b) for a, b in zip(HZ.p, HZ0.p)], run_time=0.9)
            self.wait_until_bookmark("q")
            self.play(TransformFromCopy(HZ0.p[4], U.p[6]), FadeIn(U.p[5]), run_time=0.8)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='c'/> los dos son el mismo vector: el vector nulo es único.""",
                                    """So <bookmark mark='c'/> the two are the same vector: the zero vector is unique.""")) as tracker:
            self.wait_until_bookmark("c")
            extremos, medio = [U.p[0], U.p[6]], [U.p[2], U.p[3], U.p[4]]
            antes = destaca(self, extremos, atenua=medio, factor=1.3)
        self.wait(0.8)
        suelta(self, [*extremos, *medio], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""De forma parecida se demuestra que cada vector tiene un solo opuesto. <bookmark mark='r'/> Y, como siempre, restar un vector es sumar su opuesto.""",
                                    """In a similar way one proves that each vector has only one opposite. <bookmark mark='r'/> And, as always, subtracting a vector means adding its opposite.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(*[FadeIn(g) for g in RESTA.p[:3]], run_time=0.5)
            self.play(*[FadeIn(g) for g in RESTA.p[3:]], run_time=0.6)
        self.wait(1.5)   # antes del resumen

class L06_V01_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        OPS = VGroup(formula(VX, "+", VY, EN, EVV, font_size=46), formula(EA, VX, EN, EVV, font_size=46)).arrange(RIGHT, buff=1.8).move_to([0, 2.45, 0])
        P = ocho(VX, VY, VZ, V0, EA, EB, font_size=34)
        LS, LP = lista(P[:4], -5.6, 1.45, 0.62), lista(P[4:], 1.0, 1.45, 0.62, desde=5)
        EJS = VGroup(*[formula(c, font_size=54) for c in (RN, RMN, RR, RP)]).arrange(RIGHT, buff=1.3).move_to([0, -1.75, 0])
        otras = Tex(tr("con otras operaciones", "with other operations"), font_size=30).set_color(GRAY_A).next_to(EJS[3], DOWN, buff=0.3)
        
        with self.voiceover(text=tr("""Resumamos. Un espacio vectorial es un conjunto de objetos, llamados vectores, <bookmark mark='o'/> con una suma y un producto por escalares <bookmark mark='p'/> que cumplen ocho propiedades.""",
                                    """Let us sum up. A vector space is a set of objects, called vectors, <bookmark mark='o'/> with an addition and a scalar multiplication <bookmark mark='p'/> that satisfy eight properties.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(FadeIn(OPS), run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(LS), FadeIn(LP), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Son espacios vectoriales <bookmark mark='n'/> los vectores con el mismo número de componentes, <bookmark mark='m'/> las matrices del mismo orden <bookmark mark='r'/> y los números reales. <bookmark mark='x'/> Y también los números positivos, con otras operaciones.""",
                                    """Vectors with the same number of components <bookmark mark='n'/> form a vector space, <bookmark mark='m'/> and so do matrices of the same order <bookmark mark='r'/> and the real numbers. <bookmark mark='x'/> And also the positive numbers, with other operations.""")) as tracker:
            for k, marca in enumerate("nmr"):
                self.wait_until_bookmark(marca)
                self.play(FadeIn(EJS[k]), run_time=0.5)
            self.wait_until_bookmark("x")
            self.play(FadeIn(EJS[3]), FadeIn(otras), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos otras propiedades que se deducen de estas ocho, y que por tanto se cumplen en cualquier espacio vectorial.""",
                                    """In the next video we will see other properties that follow from these eight, and that therefore hold in any vector space.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
