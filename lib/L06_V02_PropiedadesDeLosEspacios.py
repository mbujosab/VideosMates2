from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Propiedades de un espacio vectorial", "Properties of a vector space")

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

CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador
XH = 0.5                                             # centro del hueco entre las dos columnas del panel

# piezas de este vídeo (para formula): los números que hacen de escalar van en amarillo, como los demás escalares
Z      = ("0", 1, COLOR_ESCALAR, "e")                # el número cero (el vector nulo es V0: blanco y con flecha)
UNO    = ("1", 1, COLOR_ESCALAR, "e")
MENOS1 = ("-1", 2, COLOR_ESCALAR, "e")               # dentro de sus paréntesis, que son piezas aparte
AINV   = ("a^{-1}", 3, COLOR_ESCALAR, "e")           # el inverso del escalar: tres glifos (a, -, 1)
IMPLICA = (r"\;\Longrightarrow\;", 2)
O_ = (tr(r"\ \text{ o }\ ", r"\ \text{ or }\ "), tr(1, 2), GRAY_A)   # la «o» del cuarto enunciado

def vk(k):
    """El vector k-ésimo de una lista de vectores de un espacio cualquiera: cuatro glifos (asta, punta, letra y subíndice)."""
    return (rf"\vect[{k}]{{v}}", 4, COLOR_V1, "v")

def ak(k):
    """El coeficiente k-ésimo: dos glifos."""
    return (f"a_{k}", 2, COLOR_ESCALAR, "e")

# los cuatro enunciados del teorema
def t_cero(fs=40):   return formula(Z, VX, "=", V0, font_size=fs)                          # 0x = 0
def t_nulo(fs=40):   return formula(EA, V0, "=", V0, font_size=fs)                         # a0 = 0
def t_menos(fs=40):  return formula("(", MENOS1, ")", VX, "=", "-", VX, font_size=fs)      # (-1)x = -x
def t_lema(fs=40):   return formula(VZ, "=", VZ, "+", VZ, IMPLICA, VZ, "=", V0, font_size=fs)   # z = z + z  =>  z = 0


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


def coloca_por_igual(lineas, x_igual=-1.0, y_sup=0.1, salto=0.6):
    """Ecuaciones con dos lados, una debajo de otra: los signos «=» quedan en columna."""
    for k, l in enumerate(lineas):
        ig = l[0][l.ig[0]]
        l.shift([x_igual - ig.get_x(), y_sup - k*salto - ig.get_y(), 0])


class Panel:
    """Panel de herramientas: las ocho propiedades de la definición (las de L06-V01, con sus números y colores) y lo
    ya demostrado en el vídeo. Cada uso se cuenta con una insignia y la campanita (como en L01-V06 y L02-V07)."""
    X_IZQ, X_DER, Y_TIT, Y_1, DY = -6.85, 2.95, 2.88, 2.4, 0.47

    def __init__(self, escena, demostrado=(), font_size=28):
        self.escena, self.usos, self.contadores, self.cajas = escena, {}, {}, {}
        P = ocho(VX, VY, VZ, V0, EA, EB, font_size=font_size)
        P[7].p[0].set_color(COLOR_ESCALAR)            # el uno de la propiedad 8 es un escalar
        rot = lambda t, y, x: Tex(t, font_size=28).set_color(GRAY_B).move_to([x, y, 0], aligned_edge=LEFT)
        ls, lp = lista(P[:4], self.X_IZQ, self.Y_1, self.DY), lista(P[4:], self.X_DER, self.Y_1, self.DY, desde=5)
        self.piezas = {k + 1: g for k, g in enumerate([*ls, *lp])}
        self.izq = VGroup(rot(tr("Suma", "Addition"), self.Y_TIT, self.X_IZQ), ls)
        self.der = VGroup(rot(tr("Producto por escalares", "Scalar multiplication"), self.Y_TIT, self.X_DER), lp)
        self.dem = VGroup()
        if demostrado:
            y = self.Y_1 - 4*self.DY - 0.12
            self.dem.add(rot(tr("Ya demostrado", "Already proved"), y, self.X_DER))
            for k, (clave, f) in enumerate(demostrado):
                f.move_to([self.X_DER, y - 0.48 - k*self.DY, 0], aligned_edge=LEFT)
                self.piezas[clave] = f; self.dem.add(f)
        self.todo = VGroup(self.izq, self.der, self.dem)

    def sostiene(self, claves, factor=1.12, run_time=0.25):
        """Las piezas que la voz nombra crecen con sus colores (desde su borde izquierdo) y las demás se atenúan.
        Devuelve copias del estado anterior de todas, para `suelta`."""
        antes = {c: p.copy() for c, p in self.piezas.items()}
        self.escena.play(*[p.animate.scale(factor, about_edge=LEFT) if c in claves else p.animate.set_opacity(0.35)
                           for c, p in self.piezas.items()], run_time=run_time)
        return antes

    def suelta(self, antes, run_time=0.25):
        self.escena.play(*[Transform(self.piezas[c], a) for c, a in antes.items()], run_time=run_time)

    def pista(self, *claves):
        """Las piezas que hacen falta se recuadran (en amarillo)."""
        for c in claves:
            self.cajas[c] = marco(self.piezas[c], buff=0.07)
        self.escena.play(*[Create(self.cajas[c]) for c in claves], run_time=0.8)

    def quita_pista(self):
        self.escena.play(*[FadeOut(b) for b in self.cajas.values()], run_time=0.5)
        self.cajas = {}

    def cuenta(self, clave, run_time=0.5):
        """Después del paso: sube el contador de usos de la pieza, con la campanita (insignia de L01-V06)."""
        pieza = self.piezas[clave]
        self.usos[clave] = self.usos.get(clave, 0) + 1
        disco = Circle(radius=0.17, fill_color=COLOR_TITULO, fill_opacity=1, stroke_width=0)
        numero = Tex(f"\\textbf{{{self.usos[clave]}}}", font_size=24).set_color(WHITE).move_to(disco)
        nuevo = VGroup(disco, numero).move_to([pieza.get_right()[0] + 0.3 + 0.17, pieza.get_y(), 0])
        self.escena.add_sound(CAMPANITA)
        if clave in self.contadores:
            self.escena.play(ReplacementTransform(self.contadores[clave], nuevo), run_time=run_time)
        else:
            self.escena.play(FadeIn(nuevo, scale=0.5), run_time=run_time)
        self.contadores[clave] = nuevo


def paso(escena, panel, claves, lo, ld, fijos=(), moviles=(), marca=None, t_moviles=1.1, tenue=True, hasta=None, reales=None):
    """Un paso de una demostración (como el de L02-V07). Las piezas del panel que usa (claves) quedan señaladas todo
    el tiempo que la voz habla de ellas: desde ya hasta que acaba la locución (o hasta la marca `hasta`, si la
    locución sigue con otro paso); entonces vuelven y suben sus contadores con la campanita. Si el paso solo usa una
    cuenta con números reales, `reales` es esa cuenta: se escribe en COLOR_REGLA a la derecha de la línea, al
    empezar, y se queda."""
    antes = panel.sostiene(claves) if claves else None
    extra = []
    if reales is not None:
        nota = MathTex(reales, tex_template=myTemplate, font_size=32).set_color(COLOR_REGLA).next_to(ld, RIGHT, buff=0.7)
        extra = [FadeIn(nota)]
    nace(escena, lo, ld, fijos, moviles, marca=marca, extra=extra, t_moviles=t_moviles, tenue=tenue)
    if hasta is not None:
        escena.wait_until_bookmark(hasta)
    else:
        escena.wait(max(0.1, escena.current_tracker.get_remaining_duration()))
    if claves:
        panel.suelta(antes)
        for c in claves:
            panel.cuenta(c)

class L06_V02_PropiedadesDeLosEspacios(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        XS = [-5.15, -0.75, 4.55]
        conj = [formula(c, font_size=46).move_to([x, 2.3, 0]) for c, x in zip((RN, RMN, RP), XS)]
        r1 = vector_col([0, 0, 0])
        EJ1 = fila([tx("0", COLOR_ESCALAR), vector_col([2, 1, 3]), tx("="), r1], pegados=(0,)).move_to([XS[0], 0.55, 0])
        r2 = matriz([[0, 0], [0, 0]], h_buff=0.8)
        EJ2 = fila([tx("0", COLOR_ESCALAR), matriz([[1, 0], [2, 1]], h_buff=0.8), tx("="), r2], pegados=(0,)).move_to([XS[1], 0.55, 0])
        NX, NY = nu("x", COLOR_V1), nu("y", COLOR_V2)
        DS = formula(VX, "+", VY, "=", NX, NY, font_size=36).move_to([XS[2], 1.55, 0])
        DP = formula(EA, VX, "=", NX, elevado("a"), font_size=36).move_to([XS[2], 1.0, 0])
        D0 = formula(V0, "=", "1", font_size=36).move_to([XS[2], 0.45, 0])
        EJ3 = formula(Z, VX, "=", NX, elevado("0"), "=", "1", "=", V0, font_size=44).move_to([XS[2], -0.6, 0])   # piezas: 0, x, =, x, ^0, =, 1, =, nulo
        GEN = formula(Z, VX, "=", V0, font_size=56).move_to([-3.0, -2.55, 0])
        r_gen = rotulo(tr("en cualquier espacio vectorial ", "in any vector space "), r"\EV{V}", "", font_size=38).next_to(GEN, RIGHT, buff=0.6)
        
        with self.voiceover(text=tr("""En este vídeo veremos cuatro propiedades que se cumplen en todos los espacios vectoriales, y definiremos las combinaciones lineales de sus vectores.""",
                                    """In this video we will see four properties that hold in every vector space, and we will define the linear combinations of its vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las listas de números, <bookmark mark='e'/> al multiplicar un vector por el número cero <bookmark mark='r'/> obtenemos el vector nulo.""",
                                    """With lists of numbers, <bookmark mark='e'/> when we multiply a vector by the number zero <bookmark mark='r'/> we get the zero vector.""")) as tracker:
            self.play(FadeIn(conj[0]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJ1[0]), FadeIn(EJ1[1]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(EJ1[2]), FadeIn(EJ1[3]), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con las matrices <bookmark mark='e'/> ocurre lo mismo.""",
                                    """With matrices <bookmark mark='e'/> the same thing happens.""")) as tracker:
            self.play(FadeIn(conj[1]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJ2), run_time=0.7)
        self.wait(0.8)
        
        # El espacio de los números positivos de L06-V01. Locución aparte: si sobra, se quitan este bloque y la tercera columna
        with self.voiceover(text=tr("""En el vídeo anterior vimos otro espacio vectorial: el de los números positivos. <bookmark mark='s'/> En él, sumar dos vectores es multiplicar los números, <bookmark mark='p'/> multiplicar por un escalar es elevar a ese escalar, <bookmark mark='n'/> y el vector nulo es el número uno.""",
                                    """In the previous video we saw another vector space: the positive numbers. <bookmark mark='s'/> There, adding two vectors means multiplying the numbers, <bookmark mark='p'/> multiplying by a scalar means raising to that scalar, <bookmark mark='n'/> and the zero vector is the number one.""")) as tracker:
            self.play(FadeIn(conj[2]), run_time=0.5)
            for marca_, d in (("s", DS), ("p", DP), ("n", D0)):
                self.wait_until_bookmark(marca_)
                self.play(FadeIn(d), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Allí, el número cero por un vector <bookmark mark='e'/> es el número elevado a cero. <bookmark mark='r'/> Da uno, que es el vector nulo de ese espacio.""",
                                    """There, the number zero times a vector <bookmark mark='e'/> is the number raised to zero. <bookmark mark='r'/> It gives one, which is the zero vector of that space.""")) as tracker:
            surge(self, EJ3, [0, 1])
            self.wait_until_bookmark("e")
            surge(self, EJ3, [2, 3, 4])
            self.wait_until_bookmark("r")
            surge(self, EJ3, [5, 6])
            surge(self, EJ3, [7, 8])
        entera(self, EJ3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En los tres casos, el número cero por un vector <bookmark mark='n'/> da el vector nulo. <bookmark mark='q'/> Veremos que eso se deduce de las ocho propiedades de la definición, y que por tanto se cumple en cualquier espacio vectorial.""",
                                    """In all three cases, the number zero times a vector <bookmark mark='n'/> gives the zero vector. <bookmark mark='q'/> We will see that this follows from the eight properties of the definition, and therefore holds in any vector space.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(Create(marco(r1)), Create(marco(r2)), Create(marco(EJ3.p[8])), run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(FadeIn(GEN), FadeIn(r_gen), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El número cero por un vector", "The number zero times a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = t_cero(46).move_to([XH, 1.9, 0])                # piezas: 0, x, =, nulo
        A0 = formula(Z, VX)                                 # 0 x
        A1 = formula("=", "(", Z, "+", Z, ")", VX)          # = ( 0 + 0 ) x
        A2 = formula("=", Z, VX, "+", Z, VX)                # = 0 x + 0 x
        coloca_cadena([A0, A1, A2], y_sup=0.0, salto=0.75, x_izq=-3.4)
        R = formula(Z, VX, "=", Z, VX, "+", Z, VX, font_size=48).move_to([-0.6, -2.75, 0])   # 0 x = 0 x + 0 x
        
        with self.voiceover(text=tr("""Queremos demostrar que, en cualquier espacio vectorial, <bookmark mark='e'/> el número cero por un vector da el vector nulo.""",
                                    """We want to prove that, in any vector space, <bookmark mark='e'/> the number zero times a vector gives the zero vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora los vectores no tienen por qué tener componentes. Solo podemos usar las ocho propiedades de la definición: <bookmark mark='s'/> las cuatro de la suma <bookmark mark='p'/> y las cuatro del producto por escalares.""",
                                    """Now the vectors need not have components. We can only use the eight properties of the definition: <bookmark mark='s'/> the four for addition <bookmark mark='p'/> and the four for scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(panel.izq), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.der), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Empezamos por el producto del número cero por un vector. <bookmark mark='k'/> Como cero más cero es cero, <bookmark mark='m'/> podemos escribir el número cero como una suma.""",
                                    """We start with the product of the number zero and a vector. <bookmark mark='k'/> Since zero plus zero is zero, <bookmark mark='m'/> we can write the number zero as a sum.""")) as tracker:
            self.play(TransformFromCopy(E.p[0], A0.p[0]), TransformFromCopy(E.p[1], A0.p[1]), run_time=0.9)
            entera(self, A0)
            self.wait_until_bookmark("k")
            paso(self, panel, [], A0, A1, fijos=[(1, 6)], moviles=[(0, 2), (0, 4)], marca="m", reales="0+0=0")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como el producto es distributivo respecto a la suma de escalares, <bookmark mark='m'/> obtenemos la suma de dos vectores iguales.""",
                                    """And since the product is distributive over scalar addition, <bookmark mark='m'/> we get the sum of two equal vectors.""")) as tracker:
            paso(self, panel, [6], A1, A2, moviles=[(2, 1), (6, 2), (3, 3), (4, 4), (6, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='a'/> al sumar este vector consigo mismo <bookmark mark='b'/> obtenemos el mismo vector.""",
                                    """So <bookmark mark='a'/> when we add this vector to itself <bookmark mark='b'/> we get the same vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(grupo(A2, 1, 6), grupo(R, 3, 8)), run_time=0.9)
            self.wait_until_bookmark("b")
            self.play(TransformFromCopy(A0, grupo(R, 0, 2)), FadeIn(R.p[2]), run_time=0.9)
            entera(self, R)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Veamos ahora que el único vector que cumple eso es el vector nulo.""",
                                    """Let us now see that the only vector that does this is the zero vector.""")) as tracker:
            self.play(Create(marco(R)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sumamos el opuesto a los dos lados", "Adding the opposite to both sides"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        LEMA = t_lema(38).move_to([XH, 1.9, 0])             # piezas: z, =, z, +, z, =>, z, =, nulo
        RT = formula(Z, VX, "=", Z, VX, "+", Z, VX, IMPLICA, Z, VX, "=", V0, font_size=42)   # 0x = 0x + 0x  =>  0x = nulo (piezas 0-7, 8, 9-12)
        RT.move_to([-1.0, 0.38, 0])
        B0 = formula(VZ, "=", VZ, "+", VZ)                                                                     # z = z + z
        B1 = formula(VZ, "+", "(", "-", VZ, ")", "=", "(", VZ, "+", VZ, ")", "+", "(", "-", VZ, ")")           # z + (-z) = (z + z) + (-z)
        B2 = formula(V0, "=", "(", VZ, "+", VZ, ")", "+", "(", "-", VZ, ")")                                   # nulo = (z + z) + (-z)
        B3 = formula(V0, "=", VZ, "+", "(", VZ, "+", "(", "-", VZ, ")", ")")                                   # nulo = z + (z + (-z))
        B4 = formula(V0, "=", VZ, "+", V0)                                                                     # nulo = z + nulo
        B5 = formula(V0, "=", VZ)                                                                              # nulo = z
        coloca_por_igual([B0, B1, B2, B3, B4, B5], x_igual=-1.6, y_sup=-0.38, salto=0.6)
        
        with self.voiceover(text=tr("""Hemos visto que, al sumar consigo mismo el producto del número cero por un vector, <bookmark mark='r'/> obtenemos el mismo vector.""",
                                    """We have seen that, when we add the product of the number zero and a vector to itself, <bookmark mark='r'/> we get the same vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            surge(self, RT, [3, 4, 5, 6, 7])
            self.wait_until_bookmark("r")
            surge(self, RT, [0, 1, 2])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos un vector cualquiera <bookmark mark='z'/> que cumpla eso. Vamos a demostrar <bookmark mark='e'/> que tiene que ser el vector nulo.""",
                                    """Let us take any vector <bookmark mark='z'/> that does this. We are going to prove <bookmark mark='e'/> that it must be the zero vector.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(TransformFromCopy(grupo(RT, 0, 2), B0.p[0]), TransformFromCopy(RT.p[2], B0.p[1]), TransformFromCopy(grupo(RT, 3, 5), B0.p[2]),
                      TransformFromCopy(RT.p[5], B0.p[3]), TransformFromCopy(grupo(RT, 6, 8), B0.p[4]), run_time=1.0)
            entera(self, B0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(LEMA), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sumamos su opuesto <bookmark mark='m'/> a los dos lados de la igualdad.""",
                                    """We add its opposite <bookmark mark='m'/> to both sides of the equality.""")) as tracker:
            nace(self, B0, B1, fijos=[(0, 0), (1, 6), (2, 8), (3, 9), (4, 10)], marca="m", tenue=False)
        self.wait(0.8)
        
        # la izquierda: un vector y su opuesto (propiedad 4)
        with self.voiceover(text=tr("""A la izquierda hemos sumado un vector y su opuesto, <bookmark mark='m'/> así que queda el vector nulo.""",
                                    """On the left we have added a vector and its opposite, <bookmark mark='m'/> so what remains is the zero vector.""")) as tracker:
            paso(self, panel, [4], B1, B2, fijos=[(k, k - 5) for k in range(7, 17)], moviles=[(k, 0) for k in range(6)], marca="m")
        self.wait(0.8)
        
        # la derecha: asociativa (propiedad 2), los paréntesis pasan a encerrar los dos últimos sumandos
        with self.voiceover(text=tr("""A la derecha, por la propiedad asociativa <bookmark mark='m'/> podemos desplazar los paréntesis.""",
                                    """On the right, by the associative property <bookmark mark='m'/> we can move the parentheses.""")) as tracker:
            paso(self, panel, [2], B2, B3, fijos=[(0, 0), (3, 2), (4, 3), (5, 5), (7, 6), (8, 7), (9, 8), (10, 9), (11, 10)],
                 moviles=[(2, 4), (6, 11)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora los paréntesis encierran la suma de un vector y su opuesto, <bookmark mark='m'/> que es el vector nulo.""",
                                    """Now the parentheses enclose the sum of a vector and its opposite, <bookmark mark='m'/> which is the zero vector.""")) as tracker:
            paso(self, panel, [4], B3, B4, fijos=[(0, 0), (2, 2), (3, 3)], moviles=[(k, 4) for k in range(4, 12)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y sumar el vector nulo <bookmark mark='m'/> no cambia el vector.""",
                                    """And adding the zero vector <bookmark mark='m'/> does not change the vector.""")) as tracker:
            paso(self, panel, [3], B4, B5, fijos=[(0, 0)], moviles=[(2, 2), (3, 2), (4, 2)], marca="m")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, si al sumar un vector consigo mismo obtenemos el mismo vector, <bookmark mark='e'/> ese vector es el vector nulo.""",
                                    """So if adding a vector to itself gives the same vector, <bookmark mark='e'/> that vector is the zero vector.""")) as tracker:
            antes = destaca(self, [B0], factor=1.15)
            self.wait_until_bookmark("e")
            suelta(self, [B0], antes)
            antes = destaca(self, [B5], factor=1.15)
            self.play(Create(marco(LEMA)), run_time=0.6)
        self.wait(0.4)
        suelta(self, [B5], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Eso es lo que le ocurre al producto del número cero por un vector. <bookmark mark='r'/> Por tanto, ese producto es el vector nulo.""",
                                    """That is what happens to the product of the number zero and a vector. <bookmark mark='r'/> Therefore, that product is the zero vector.""")) as tracker:
            ant = [grupo(RT, 0, 8)]; antes = destaca(self, ant, factor=1.1)
            self.wait_until_bookmark("r")
            suelta(self, ant, antes)
            surge(self, RT, [8, 9, 10, 11, 12])
            self.play(Create(marco(grupo(RT, 9, 13))), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Un número por el vector nulo", "A number times the zero vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, demostrado=[("lema", t_lema(28)), ("cero", t_cero(28))])
        E = t_nulo(46).move_to([XH, 1.9, 0])                # piezas: a, nulo, =, nulo
        C0 = formula(EA, V0)                                # a nulo
        C1 = formula("=", EA, "(", V0, "+", V0, ")")        # = a ( nulo + nulo )
        C2 = formula("=", EA, V0, "+", EA, V0)              # = a nulo + a nulo
        coloca_cadena([C0, C1, C2], y_sup=0.0, salto=0.75, x_izq=-4.2)
        RT = formula(EA, V0, "=", EA, V0, "+", EA, V0, IMPLICA, EA, V0, "=", V0, font_size=42).move_to([-1.2, -2.6, 0])   # piezas 0-7, 8, 9-12
        
        with self.voiceover(text=tr("""La segunda propiedad dice que <bookmark mark='e'/> cualquier número por el vector nulo da el vector nulo.""",
                                    """The second property says that <bookmark mark='e'/> any number times the zero vector gives the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.7)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $a\vect{0}=\vect{0}$.", r"Prove that $a\vect{0}=\vect{0}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarla con pasos parecidos a los anteriores.",
                                                 "Pause the video and try to prove it with steps similar to the previous ones."),
                               al_invitar=lambda: panel.pista(3, 5, "lema"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Empezamos por el producto. <bookmark mark='k'/> Sumar el vector nulo no cambia nada, <bookmark mark='m'/> así que el vector nulo es la suma de dos vectores nulos.""",
                                    """We start with the product. <bookmark mark='k'/> Adding the zero vector changes nothing, <bookmark mark='m'/> so the zero vector is the sum of two zero vectors.""")) as tracker:
            self.play(TransformFromCopy(E.p[0], C0.p[0]), TransformFromCopy(E.p[1], C0.p[1]), run_time=0.9)
            entera(self, C0)
            self.wait_until_bookmark("k")
            paso(self, panel, [3], C0, C1, fijos=[(0, 1)], moviles=[(1, 3), (1, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto es distributivo respecto a la suma de vectores, <bookmark mark='m'/> obtenemos otra vez la suma de dos vectores iguales.""",
                                    """Since the product is distributive over vector addition, <bookmark mark='m'/> we get once again the sum of two equal vectors.""")) as tracker:
            paso(self, panel, [5], C1, C2, moviles=[(1, 1), (3, 2), (4, 3), (1, 4), (5, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También aquí, al sumar el vector consigo mismo, <bookmark mark='i'/> obtenemos el mismo vector. <bookmark mark='r'/> Por tanto, es el vector nulo.""",
                                    """Here too, when we add the vector to itself, <bookmark mark='i'/> we get the same vector. <bookmark mark='r'/> Therefore, it is the zero vector.""")) as tracker:
            self.play(TransformFromCopy(grupo(C2, 1, 6), grupo(RT, 3, 8)), run_time=0.9)
            self.wait_until_bookmark("i")
            self.play(TransformFromCopy(C0, grupo(RT, 0, 2)), FadeIn(RT.p[2]), run_time=0.8)
            self.wait_until_bookmark("r")
            antes = panel.sostiene(["lema"])
            surge(self, RT, [8, 9, 10, 11, 12])
            self.play(Create(marco(grupo(RT, 9, 13))), run_time=0.6)
        self.wait(0.4)
        panel.suelta(antes)
        panel.cuenta("lema")
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Menos uno por un vector", "Minus one times a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, demostrado=[("cero", t_cero(28)), ("nulo", t_nulo(28))])
        E = t_menos(46).move_to([XH, 1.9, 0])                              # piezas: (, -1, ), x, =, -, x
        D0 = formula(VX, "+", "(", MENOS1, ")", VX)                        # x + ( -1 ) x
        D1 = formula("=", UNO, VX, "+", "(", MENOS1, ")", VX)              # = 1 x + ( -1 ) x
        D2 = formula("=", "(", UNO, MENOS1, ")", VX)                       # = ( 1 -1 ) x
        D3 = formula("=", Z, VX)                                           # = 0 x
        D4 = formula("=", V0)                                              # = nulo
        coloca_cadena([D0, D1, D2, D3, D4], y_sup=0.1, salto=0.66, x_izq=-4.6)
        unico = Tex(tr("cada vector tiene un solo opuesto", "each vector has only one opposite"), font_size=34).set_color(GRAY_A).move_to([-2.6, -3.3, 0])
        
        with self.voiceover(text=tr("""La tercera propiedad dice que <bookmark mark='e'/> menos uno por un vector da el opuesto de ese vector.""",
                                    """The third property says that <bookmark mark='e'/> minus one times a vector gives the opposite of that vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarla sumamos <bookmark mark='x'/> un vector <bookmark mark='k'/> y el producto de menos uno por ese vector.""",
                                    """To prove it we add <bookmark mark='x'/> a vector <bookmark mark='k'/> and the product of minus one and that vector.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(TransformFromCopy(E.p[3], D0.p[0]), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(FadeIn(D0.p[1]), *[TransformFromCopy(E.p[k], D0.p[k + 2]) for k in range(4)], run_time=0.9)
            entera(self, D0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por uno no cambia el vector, <bookmark mark='m'/> así que podemos escribir un uno delante del primero.""",
                                    """Multiplying by one does not change the vector, <bookmark mark='m'/> so we can write a one in front of the first.""")) as tracker:
            paso(self, panel, [8], D0, D1, fijos=[(0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 7)], marca="m")
        self.wait(0.8)
        
        # propiedad 6, de derecha a izquierda: los dos vectores se reúnen en uno, fuera de los paréntesis
        with self.voiceover(text=tr("""Por la propiedad distributiva respecto a la suma de escalares <bookmark mark='m'/> podemos sacar el vector como factor común.""",
                                    """By the distributive property over scalar addition <bookmark mark='m'/> we can factor out the vector.""")) as tracker:
            paso(self, panel, [6], D1, D2, moviles=[(1, 2), (5, 3), (4, 1), (6, 4), (2, 5), (7, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como uno menos uno es cero, <bookmark mark='m'/> queda el número cero por el vector. <bookmark mark='n'/> Y ya hemos demostrado <bookmark mark='p'/> que ese producto es el vector nulo.""",
                                    """Since one minus one is zero, <bookmark mark='m'/> what remains is the number zero times the vector. <bookmark mark='n'/> And we have already proved <bookmark mark='p'/> that this product is the zero vector.""")) as tracker:
            paso(self, panel, [], D2, D3, fijos=[(5, 2)], moviles=[(1, 1), (2, 1), (3, 1), (4, 1)], marca="m", reales="1-1=0", hasta="n")
            paso(self, panel, ["cero"], D3, D4, moviles=[(1, 1), (2, 1)], marca="p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, al sumar estos dos vectores <bookmark mark='x'/> obtenemos el vector nulo. <bookmark mark='o'/> Eso es lo que hace el opuesto. <bookmark mark='u'/> Y como cada vector tiene un solo opuesto, <bookmark mark='e'/> menos uno por un vector es su opuesto.""",
                                    """So when we add these two vectors <bookmark mark='x'/> we get the zero vector. <bookmark mark='o'/> That is what the opposite does. <bookmark mark='u'/> And since each vector has only one opposite, <bookmark mark='e'/> minus one times a vector is its opposite.""")) as tracker:
            antes = destaca(self, [D0], factor=1.15)
            self.wait_until_bookmark("x")
            antes2 = destaca(self, [D4.p[1]], factor=1.3)
            self.wait_until_bookmark("o")
            suelta(self, [D0, D4.p[1]], [*antes, *antes2])
            antes_p = panel.sostiene([4])
            self.wait_until_bookmark("u")
            self.play(FadeIn(unico), run_time=0.5)
            self.wait_until_bookmark("e")
            panel.suelta(antes_p)
            self.play(Indicate(E, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        panel.cuenta(4)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cuando el producto es el vector nulo", "When the product is the zero vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, demostrado=[("nulo", t_nulo(28))])
        E1 = formula(EA, VX, "=", V0, IMPLICA, font_size=40).move_to([XH, 2.2, 0])                 # a, x, =, nulo, =>
        E2 = formula(EA, "=", Z, O_, VX, "=", V0, font_size=40).move_to([XH, 1.6, 0])              # a, =, 0, o, x, =, nulo
        SUP = formula(EA, (r"\neq", 2), Z, font_size=40).move_to([-5.6, -0.1, 0])                  # a distinto de 0
        INV = MathTex(r"a^{-1}a=1", tex_template=myTemplate, font_size=40).set_color(COLOR_REGLA).move_to([-5.6, -0.9, 0])
        X0 = formula(VX)                                    # x
        X1 = formula("=", UNO, VX)                          # = 1 x
        X2 = formula("=", "(", AINV, EA, ")", VX)           # = ( a^-1 a ) x
        X3 = formula("=", AINV, "(", EA, VX, ")")           # = a^-1 ( a x )
        X4 = formula("=", AINV, V0)                         # = a^-1 nulo
        X5 = formula("=", V0)                               # = nulo
        coloca_cadena([X0, X1, X2, X3, X4, X5], y_sup=0.15, salto=0.62, x_izq=-2.2)
        
        with self.voiceover(text=tr("""La cuarta propiedad dice que, <bookmark mark='e'/> si un número por un vector da el vector nulo, <bookmark mark='c'/> entonces el número es cero <bookmark mark='d'/> o el vector es el vector nulo.""",
                                    """The fourth property says that, <bookmark mark='e'/> if a number times a vector gives the zero vector, <bookmark mark='c'/> then the number is zero <bookmark mark='d'/> or the vector is the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            self.wait_until_bookmark("e")
            surge(self, E1, [0, 1, 2, 3])
            self.wait_until_bookmark("c")
            self.play(FadeIn(E1.p[4]), *[FadeIn(E2.p[k]) for k in (0, 1, 2)], run_time=0.6)
            self.wait_until_bookmark("d")
            surge(self, E2, [3, 4, 5, 6])
        entera(self, E1); entera(self, E2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Supongamos que el número <bookmark mark='i'/> no es cero. Entonces tiene inverso: <bookmark mark='j'/> el producto del inverso por el número es uno.""",
                                    """Suppose the number <bookmark mark='i'/> is not zero. Then it has an inverse: <bookmark mark='j'/> the product of the inverse and the number is one.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(SUP), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(INV), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por el vector. <bookmark mark='k'/> Multiplicar por uno no lo cambia, <bookmark mark='m'/> así que podemos escribir un uno delante.""",
                                    """We start with the vector. <bookmark mark='k'/> Multiplying by one does not change it, <bookmark mark='m'/> so we can write a one in front of it.""")) as tracker:
            self.play(TransformFromCopy(E1.p[1], X0.p[0]), run_time=0.8)
            entera(self, X0)
            self.wait_until_bookmark("k")
            paso(self, panel, [8], X0, X1, fijos=[(0, 2)], marca="m")
        self.wait(0.8)
        
        # el uno es el producto del inverso por el número (números reales: se señala la cuenta de la izquierda)
        with self.voiceover(text=tr("""Ese uno es <bookmark mark='m'/> el producto del inverso por el número.""",
                                    """That one is <bookmark mark='m'/> the product of the inverse and the number.""")) as tracker:
            antes = destaca(self, [INV], factor=1.2)
            paso(self, panel, [], X1, X2, fijos=[(2, 5)], moviles=[(1, 2), (1, 3)], marca="m")
        suelta(self, [INV], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa <bookmark mark='m'/> podemos desplazar los paréntesis.""",
                                    """By the associative property <bookmark mark='m'/> we can move the parentheses.""")) as tracker:
            paso(self, panel, [7], X2, X3, fijos=[(2, 1), (3, 3), (5, 4)], moviles=[(1, 2), (4, 5)], marca="m")
        self.wait(0.8)
        
        # la hipótesis: se señala en el enunciado
        with self.voiceover(text=tr("""Dentro de los paréntesis ha quedado el producto del número por el vector, <bookmark mark='m'/> que según la hipótesis es el vector nulo.""",
                                    """Inside the parentheses we now have the product of the number and the vector, <bookmark mark='m'/> which by hypothesis is the zero vector.""")) as tracker:
            hip = [grupo(E1, 0, 4)]; antes = destaca(self, hip, factor=1.15)
            paso(self, panel, [], X3, X4, fijos=[(1, 1)], moviles=[(2, 2), (3, 2), (4, 2), (5, 2)], marca="m")
        suelta(self, hip, antes)
        self.add(E1)   # el enunciado vuelve a ser un solo objeto en la escena
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y ya hemos demostrado <bookmark mark='m'/> que un número por el vector nulo da el vector nulo.""",
                                    """And we have already proved <bookmark mark='m'/> that a number times the zero vector gives the zero vector.""")) as tracker:
            paso(self, panel, ["nulo"], X4, X5, moviles=[(1, 1), (2, 1)], marca="m")
        self.wait(1.0)
        
        ext = [X0, X5.p[1]]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, si el número no es cero, <bookmark mark='e'/> el vector es el vector nulo.""",
                                    """So if the number is not zero, <bookmark mark='e'/> the vector is the zero vector.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(grupo(E2, 4, 7), color=COLOR_ESCALAR, scale_factor=1.15), Create(marco(VGroup(E1, E2))), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Combinaciones lineales", "Linear combinations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EJV = fila([tx("2", COLOR_ESCALAR), vector_col([1, 0]), tx("+"), tx("3", COLOR_ESCALAR), vector_col([1, 1]), tx("="), vector_col([5, 3])],
                   pegados=(0, 3)).move_to([-4.2, 1.75, 0])
        EJM = fila([tx("2", COLOR_ESCALAR), matriz([[1, 0], [0, 1]], escala=0.7, h_buff=0.8), tx("+"), tx("3", COLOR_ESCALAR),
                    matriz([[0, 1], [1, 0]], escala=0.7, h_buff=0.8), tx("="), matriz([[2, 3], [3, 2]], escala=0.7, h_buff=0.8)],
                   pegados=(0, 3)).move_to([3.0, 1.75, 0])
        LV = formula(vk(1), ",", vk(2), ",", (r"\ldots", 3), ",", vk("n"), EN, EVV, font_size=46).move_to([0, 0.05, 0])     # piezas: v1 , v2 , ... , vn en V
        CL = formula(ak(1), vk(1), "+", ak(2), vk(2), "+", (r"\cdots", 3), "+", ak("n"), vk("n"), EN, EVV, font_size=52)   # piezas 0-9, y 10-11 (en V)
        CL.move_to([0, -1.35, 0])
        r_coef = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).move_to([grupo(CL, 0, 10).get_x(), -2.2, 0])
        cerr = rotulo(tr("una combinación lineal de vectores de ", "a linear combination of vectors of "), r"\EV{V}",
                      tr(" es otro vector de ", " is another vector of "), color=WHITE)
        cerr = VGroup(cerr, MathTex(r"\EV{V}", tex_template=myTemplate, font_size=36).set_color(COLOR_CONJ)).arrange(RIGHT, buff=0.12).move_to([0, -3.1, 0])
        
        with self.voiceover(text=tr("""En la segunda lección llamamos combinación lineal <bookmark mark='e'/> a una suma de múltiplos de vectores.""",
                                    """In the second lecture we gave the name linear combination <bookmark mark='e'/> to a sum of multiples of vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJV), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para escribirla solo hacen falta la suma y el producto por escalares. <bookmark mark='m'/> Así que también hay combinaciones lineales de matrices, <bookmark mark='d'/> y de los vectores de cualquier espacio vectorial.""",
                                    """To write it we only need addition and scalar multiplication. <bookmark mark='m'/> So there are also linear combinations of matrices, <bookmark mark='d'/> and of the vectors of any vector space.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(EJM), run_time=0.8)
            self.wait_until_bookmark("d")
            surge(self, LV)
        entera(self, LV)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una combinación lineal <bookmark mark='v'/> de estos vectores <bookmark mark='c'/> es cualquier suma de múltiplos suyos. <bookmark mark='k'/> Los números que multiplican a los vectores son los coeficientes.""",
                                    """A linear combination <bookmark mark='v'/> of these vectors <bookmark mark='c'/> is any sum of multiples of them. <bookmark mark='k'/> The numbers that multiply the vectors are the coefficients.""")) as tracker:
            self.wait_until_bookmark("v")
            vs = [LV.p[0], LV.p[2], LV.p[6]]; antes = destaca(self, vs, factor=1.2)
            self.wait_until_bookmark("c")
            suelta(self, vs, antes)
            self.play(*[TransformFromCopy(LV.p[i], CL.p[j]) for i, j in ((0, 1), (2, 4), (6, 9))], run_time=0.9)
            surge(self, CL, [0, 2, 3, 5, 6, 7, 8])
            self.wait_until_bookmark("k")
            coef = [CL.p[0], CL.p[3], CL.p[8]]; resto = [CL.p[j] for j in (1, 2, 4, 5, 6, 7, 9)]
            antes = destaca(self, coef, atenua=resto, factor=1.3)
            self.play(FadeIn(r_coef), run_time=0.5)
        self.wait(0.5)
        suelta(self, [*coef, *resto], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el conjunto es cerrado para la suma y para el producto por escalares, <bookmark mark='v'/> cualquier combinación lineal de vectores del espacio es otro vector del espacio.""",
                                    """Since the set is closed under addition and under scalar multiplication, <bookmark mark='v'/> any linear combination of vectors of the space is another vector of the space.""")) as tracker:
            self.wait_until_bookmark("v")
            surge(self, CL, [10, 11])
            self.play(FadeIn(cerr), run_time=0.6)
        entera(self, CL)
        self.wait(1.5)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r_ev = rotulo(tr("En cualquier espacio vectorial ", "In any vector space "), r"\EV{V}", ":", font_size=38).move_to([0, 2.55, 0])
        T = [t_cero(46), t_nulo(46), t_menos(46), formula(EA, VX, "=", V0, IMPLICA, EA, "=", Z, O_, VX, "=", V0, font_size=46)]
        for f, (x, y) in zip(T, [(-3.6, 1.6), (3.0, 1.6), (-3.6, 0.55), (3.0, 0.55)]):
            f.move_to([x, y, 0])
        r_cl = Tex(tr("Combinación lineal:", "Linear combination:"), font_size=38).set_color(GRAY_A)
        CL = formula(ak(1), vk(1), "+", ak(2), vk(2), "+", (r"\cdots", 3), "+", ak("n"), vk("n"), font_size=48)
        VGroup(r_cl, CL).arrange(RIGHT, buff=0.5).move_to([0, -1.6, 0])
        
        with self.voiceover(text=tr("""Resumamos. De las ocho propiedades de la definición se deduce que, en cualquier espacio vectorial, <bookmark mark='a'/> el número cero por un vector da el vector nulo. <bookmark mark='b'/> Un número por el vector nulo también lo da. <bookmark mark='c'/> Menos uno por un vector da su opuesto. <bookmark mark='d'/> Y si un producto da el vector nulo, el número es cero o el vector es el vector nulo.""",
                                    """Let us sum up. From the eight properties of the definition it follows that, in any vector space, <bookmark mark='a'/> the number zero times a vector gives the zero vector. <bookmark mark='b'/> A number times the zero vector gives it too. <bookmark mark='c'/> Minus one times a vector gives its opposite. <bookmark mark='d'/> And if a product gives the zero vector, the number is zero or the vector is the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(r_ev), run_time=0.9)
            for k, marca_ in enumerate("abcd"):
                self.wait_until_bookmark(marca_)
                self.play(FadeIn(T[k]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Además, hemos definido las combinaciones lineales de vectores de un espacio cualquiera: <bookmark mark='c'/> las sumas de múltiplos de esos vectores.""",
                                    """We have also defined the linear combinations of vectors of any space: <bookmark mark='c'/> the sums of multiples of those vectors.""")) as tracker:
            self.play(FadeIn(r_cl), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(CL), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos los subespacios: los subconjuntos de un espacio vectorial que también son espacios vectoriales.""",
                                    """In the next video we will see subspaces: the subsets of a vector space that are also vector spaces.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L06_V02_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L06_V02_E01_TresEjemplos(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        XS = [-5.15, -0.75, 4.55]
        conj = [formula(c, font_size=46).move_to([x, 2.3, 0]) for c, x in zip((RN, RMN, RP), XS)]
        r1 = vector_col([0, 0, 0])
        EJ1 = fila([tx("0", COLOR_ESCALAR), vector_col([2, 1, 3]), tx("="), r1], pegados=(0,)).move_to([XS[0], 0.55, 0])
        r2 = matriz([[0, 0], [0, 0]], h_buff=0.8)
        EJ2 = fila([tx("0", COLOR_ESCALAR), matriz([[1, 0], [2, 1]], h_buff=0.8), tx("="), r2], pegados=(0,)).move_to([XS[1], 0.55, 0])
        NX, NY = nu("x", COLOR_V1), nu("y", COLOR_V2)
        DS = formula(VX, "+", VY, "=", NX, NY, font_size=36).move_to([XS[2], 1.55, 0])
        DP = formula(EA, VX, "=", NX, elevado("a"), font_size=36).move_to([XS[2], 1.0, 0])
        D0 = formula(V0, "=", "1", font_size=36).move_to([XS[2], 0.45, 0])
        EJ3 = formula(Z, VX, "=", NX, elevado("0"), "=", "1", "=", V0, font_size=44).move_to([XS[2], -0.6, 0])   # piezas: 0, x, =, x, ^0, =, 1, =, nulo
        GEN = formula(Z, VX, "=", V0, font_size=56).move_to([-3.0, -2.55, 0])
        r_gen = rotulo(tr("en cualquier espacio vectorial ", "in any vector space "), r"\EV{V}", "", font_size=38).next_to(GEN, RIGHT, buff=0.6)
        
        with self.voiceover(text=tr("""En este vídeo veremos cuatro propiedades que se cumplen en todos los espacios vectoriales, y definiremos las combinaciones lineales de sus vectores.""",
                                    """In this video we will see four properties that hold in every vector space, and we will define the linear combinations of its vectors.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con las listas de números, <bookmark mark='e'/> al multiplicar un vector por el número cero <bookmark mark='r'/> obtenemos el vector nulo.""",
                                    """With lists of numbers, <bookmark mark='e'/> when we multiply a vector by the number zero <bookmark mark='r'/> we get the zero vector.""")) as tracker:
            self.play(FadeIn(conj[0]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJ1[0]), FadeIn(EJ1[1]), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(EJ1[2]), FadeIn(EJ1[3]), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con las matrices <bookmark mark='e'/> ocurre lo mismo.""",
                                    """With matrices <bookmark mark='e'/> the same thing happens.""")) as tracker:
            self.play(FadeIn(conj[1]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJ2), run_time=0.7)
        self.wait(0.8)
        
        # El espacio de los números positivos de L06-V01. Locución aparte: si sobra, se quitan este bloque y la tercera columna
        with self.voiceover(text=tr("""En el vídeo anterior vimos otro espacio vectorial: el de los números positivos. <bookmark mark='s'/> En él, sumar dos vectores es multiplicar los números, <bookmark mark='p'/> multiplicar por un escalar es elevar a ese escalar, <bookmark mark='n'/> y el vector nulo es el número uno.""",
                                    """In the previous video we saw another vector space: the positive numbers. <bookmark mark='s'/> There, adding two vectors means multiplying the numbers, <bookmark mark='p'/> multiplying by a scalar means raising to that scalar, <bookmark mark='n'/> and the zero vector is the number one.""")) as tracker:
            self.play(FadeIn(conj[2]), run_time=0.5)
            for marca_, d in (("s", DS), ("p", DP), ("n", D0)):
                self.wait_until_bookmark(marca_)
                self.play(FadeIn(d), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Allí, el número cero por un vector <bookmark mark='e'/> es el número elevado a cero. <bookmark mark='r'/> Da uno, que es el vector nulo de ese espacio.""",
                                    """There, the number zero times a vector <bookmark mark='e'/> is the number raised to zero. <bookmark mark='r'/> It gives one, which is the zero vector of that space.""")) as tracker:
            surge(self, EJ3, [0, 1])
            self.wait_until_bookmark("e")
            surge(self, EJ3, [2, 3, 4])
            self.wait_until_bookmark("r")
            surge(self, EJ3, [5, 6])
            surge(self, EJ3, [7, 8])
        entera(self, EJ3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En los tres casos, el número cero por un vector <bookmark mark='n'/> da el vector nulo. <bookmark mark='q'/> Veremos que eso se deduce de las ocho propiedades de la definición, y que por tanto se cumple en cualquier espacio vectorial.""",
                                    """In all three cases, the number zero times a vector <bookmark mark='n'/> gives the zero vector. <bookmark mark='q'/> We will see that this follows from the eight properties of the definition, and therefore holds in any vector space.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(Create(marco(r1)), Create(marco(r2)), Create(marco(EJ3.p[8])), run_time=0.7)
            self.wait_until_bookmark("q")
            self.play(FadeIn(GEN), FadeIn(r_gen), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V02_E02_CeroPorUnVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El número cero por un vector", "The number zero times a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        E = t_cero(46).move_to([XH, 1.9, 0])                # piezas: 0, x, =, nulo
        A0 = formula(Z, VX)                                 # 0 x
        A1 = formula("=", "(", Z, "+", Z, ")", VX)          # = ( 0 + 0 ) x
        A2 = formula("=", Z, VX, "+", Z, VX)                # = 0 x + 0 x
        coloca_cadena([A0, A1, A2], y_sup=0.0, salto=0.75, x_izq=-3.4)
        R = formula(Z, VX, "=", Z, VX, "+", Z, VX, font_size=48).move_to([-0.6, -2.75, 0])   # 0 x = 0 x + 0 x
        
        with self.voiceover(text=tr("""Queremos demostrar que, en cualquier espacio vectorial, <bookmark mark='e'/> el número cero por un vector da el vector nulo.""",
                                    """We want to prove that, in any vector space, <bookmark mark='e'/> the number zero times a vector gives the zero vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora los vectores no tienen por qué tener componentes. Solo podemos usar las ocho propiedades de la definición: <bookmark mark='s'/> las cuatro de la suma <bookmark mark='p'/> y las cuatro del producto por escalares.""",
                                    """Now the vectors need not have components. We can only use the eight properties of the definition: <bookmark mark='s'/> the four for addition <bookmark mark='p'/> and the four for scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("s")
            self.play(FadeIn(panel.izq), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.der), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Empezamos por el producto del número cero por un vector. <bookmark mark='k'/> Como cero más cero es cero, <bookmark mark='m'/> podemos escribir el número cero como una suma.""",
                                    """We start with the product of the number zero and a vector. <bookmark mark='k'/> Since zero plus zero is zero, <bookmark mark='m'/> we can write the number zero as a sum.""")) as tracker:
            self.play(TransformFromCopy(E.p[0], A0.p[0]), TransformFromCopy(E.p[1], A0.p[1]), run_time=0.9)
            entera(self, A0)
            self.wait_until_bookmark("k")
            paso(self, panel, [], A0, A1, fijos=[(1, 6)], moviles=[(0, 2), (0, 4)], marca="m", reales="0+0=0")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como el producto es distributivo respecto a la suma de escalares, <bookmark mark='m'/> obtenemos la suma de dos vectores iguales.""",
                                    """And since the product is distributive over scalar addition, <bookmark mark='m'/> we get the sum of two equal vectors.""")) as tracker:
            paso(self, panel, [6], A1, A2, moviles=[(2, 1), (6, 2), (3, 3), (4, 4), (6, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='a'/> al sumar este vector consigo mismo <bookmark mark='b'/> obtenemos el mismo vector.""",
                                    """So <bookmark mark='a'/> when we add this vector to itself <bookmark mark='b'/> we get the same vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(TransformFromCopy(grupo(A2, 1, 6), grupo(R, 3, 8)), run_time=0.9)
            self.wait_until_bookmark("b")
            self.play(TransformFromCopy(A0, grupo(R, 0, 2)), FadeIn(R.p[2]), run_time=0.9)
            entera(self, R)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Veamos ahora que el único vector que cumple eso es el vector nulo.""",
                                    """Let us now see that the only vector that does this is the zero vector.""")) as tracker:
            self.play(Create(marco(R)), run_time=0.7)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V02_E03_SumarElOpuesto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sumamos el opuesto a los dos lados", "Adding the opposite to both sides"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self)
        LEMA = t_lema(38).move_to([XH, 1.9, 0])             # piezas: z, =, z, +, z, =>, z, =, nulo
        RT = formula(Z, VX, "=", Z, VX, "+", Z, VX, IMPLICA, Z, VX, "=", V0, font_size=42)   # 0x = 0x + 0x  =>  0x = nulo (piezas 0-7, 8, 9-12)
        RT.move_to([-1.0, 0.38, 0])
        B0 = formula(VZ, "=", VZ, "+", VZ)                                                                     # z = z + z
        B1 = formula(VZ, "+", "(", "-", VZ, ")", "=", "(", VZ, "+", VZ, ")", "+", "(", "-", VZ, ")")           # z + (-z) = (z + z) + (-z)
        B2 = formula(V0, "=", "(", VZ, "+", VZ, ")", "+", "(", "-", VZ, ")")                                   # nulo = (z + z) + (-z)
        B3 = formula(V0, "=", VZ, "+", "(", VZ, "+", "(", "-", VZ, ")", ")")                                   # nulo = z + (z + (-z))
        B4 = formula(V0, "=", VZ, "+", V0)                                                                     # nulo = z + nulo
        B5 = formula(V0, "=", VZ)                                                                              # nulo = z
        coloca_por_igual([B0, B1, B2, B3, B4, B5], x_igual=-1.6, y_sup=-0.38, salto=0.6)
        
        with self.voiceover(text=tr("""Hemos visto que, al sumar consigo mismo el producto del número cero por un vector, <bookmark mark='r'/> obtenemos el mismo vector.""",
                                    """We have seen that, when we add the product of the number zero and a vector to itself, <bookmark mark='r'/> we get the same vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            surge(self, RT, [3, 4, 5, 6, 7])
            self.wait_until_bookmark("r")
            surge(self, RT, [0, 1, 2])
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos un vector cualquiera <bookmark mark='z'/> que cumpla eso. Vamos a demostrar <bookmark mark='e'/> que tiene que ser el vector nulo.""",
                                    """Let us take any vector <bookmark mark='z'/> that does this. We are going to prove <bookmark mark='e'/> that it must be the zero vector.""")) as tracker:
            self.wait_until_bookmark("z")
            self.play(TransformFromCopy(grupo(RT, 0, 2), B0.p[0]), TransformFromCopy(RT.p[2], B0.p[1]), TransformFromCopy(grupo(RT, 3, 5), B0.p[2]),
                      TransformFromCopy(RT.p[5], B0.p[3]), TransformFromCopy(grupo(RT, 6, 8), B0.p[4]), run_time=1.0)
            entera(self, B0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(LEMA), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sumamos su opuesto <bookmark mark='m'/> a los dos lados de la igualdad.""",
                                    """We add its opposite <bookmark mark='m'/> to both sides of the equality.""")) as tracker:
            nace(self, B0, B1, fijos=[(0, 0), (1, 6), (2, 8), (3, 9), (4, 10)], marca="m", tenue=False)
        self.wait(0.8)
        
        # la izquierda: un vector y su opuesto (propiedad 4)
        with self.voiceover(text=tr("""A la izquierda hemos sumado un vector y su opuesto, <bookmark mark='m'/> así que queda el vector nulo.""",
                                    """On the left we have added a vector and its opposite, <bookmark mark='m'/> so what remains is the zero vector.""")) as tracker:
            paso(self, panel, [4], B1, B2, fijos=[(k, k - 5) for k in range(7, 17)], moviles=[(k, 0) for k in range(6)], marca="m")
        self.wait(0.8)
        
        # la derecha: asociativa (propiedad 2), los paréntesis pasan a encerrar los dos últimos sumandos
        with self.voiceover(text=tr("""A la derecha, por la propiedad asociativa <bookmark mark='m'/> podemos desplazar los paréntesis.""",
                                    """On the right, by the associative property <bookmark mark='m'/> we can move the parentheses.""")) as tracker:
            paso(self, panel, [2], B2, B3, fijos=[(0, 0), (3, 2), (4, 3), (5, 5), (7, 6), (8, 7), (9, 8), (10, 9), (11, 10)],
                 moviles=[(2, 4), (6, 11)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora los paréntesis encierran la suma de un vector y su opuesto, <bookmark mark='m'/> que es el vector nulo.""",
                                    """Now the parentheses enclose the sum of a vector and its opposite, <bookmark mark='m'/> which is the zero vector.""")) as tracker:
            paso(self, panel, [4], B3, B4, fijos=[(0, 0), (2, 2), (3, 3)], moviles=[(k, 4) for k in range(4, 12)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y sumar el vector nulo <bookmark mark='m'/> no cambia el vector.""",
                                    """And adding the zero vector <bookmark mark='m'/> does not change the vector.""")) as tracker:
            paso(self, panel, [3], B4, B5, fijos=[(0, 0)], moviles=[(2, 2), (3, 2), (4, 2)], marca="m")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, si al sumar un vector consigo mismo obtenemos el mismo vector, <bookmark mark='e'/> ese vector es el vector nulo.""",
                                    """So if adding a vector to itself gives the same vector, <bookmark mark='e'/> that vector is the zero vector.""")) as tracker:
            antes = destaca(self, [B0], factor=1.15)
            self.wait_until_bookmark("e")
            suelta(self, [B0], antes)
            antes = destaca(self, [B5], factor=1.15)
            self.play(Create(marco(LEMA)), run_time=0.6)
        self.wait(0.4)
        suelta(self, [B5], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Eso es lo que le ocurre al producto del número cero por un vector. <bookmark mark='r'/> Por tanto, ese producto es el vector nulo.""",
                                    """That is what happens to the product of the number zero and a vector. <bookmark mark='r'/> Therefore, that product is the zero vector.""")) as tracker:
            ant = [grupo(RT, 0, 8)]; antes = destaca(self, ant, factor=1.1)
            self.wait_until_bookmark("r")
            suelta(self, ant, antes)
            surge(self, RT, [8, 9, 10, 11, 12])
            self.play(Create(marco(grupo(RT, 9, 13))), run_time=0.6)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V02_E04_PorElVectorNulo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Un número por el vector nulo", "A number times the zero vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, demostrado=[("lema", t_lema(28)), ("cero", t_cero(28))])
        E = t_nulo(46).move_to([XH, 1.9, 0])                # piezas: a, nulo, =, nulo
        C0 = formula(EA, V0)                                # a nulo
        C1 = formula("=", EA, "(", V0, "+", V0, ")")        # = a ( nulo + nulo )
        C2 = formula("=", EA, V0, "+", EA, V0)              # = a nulo + a nulo
        coloca_cadena([C0, C1, C2], y_sup=0.0, salto=0.75, x_izq=-4.2)
        RT = formula(EA, V0, "=", EA, V0, "+", EA, V0, IMPLICA, EA, V0, "=", V0, font_size=42).move_to([-1.2, -2.6, 0])   # piezas 0-7, 8, 9-12
        
        with self.voiceover(text=tr("""La segunda propiedad dice que <bookmark mark='e'/> cualquier número por el vector nulo da el vector nulo.""",
                                    """The second property says that <bookmark mark='e'/> any number times the zero vector gives the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.7)
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $a\vect{0}=\vect{0}$.", r"Prove that $a\vect{0}=\vect{0}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrarla con pasos parecidos a los anteriores.",
                                                 "Pause the video and try to prove it with steps similar to the previous ones."),
                               al_invitar=lambda: panel.pista(3, 5, "lema"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Empezamos por el producto. <bookmark mark='k'/> Sumar el vector nulo no cambia nada, <bookmark mark='m'/> así que el vector nulo es la suma de dos vectores nulos.""",
                                    """We start with the product. <bookmark mark='k'/> Adding the zero vector changes nothing, <bookmark mark='m'/> so the zero vector is the sum of two zero vectors.""")) as tracker:
            self.play(TransformFromCopy(E.p[0], C0.p[0]), TransformFromCopy(E.p[1], C0.p[1]), run_time=0.9)
            entera(self, C0)
            self.wait_until_bookmark("k")
            paso(self, panel, [3], C0, C1, fijos=[(0, 1)], moviles=[(1, 3), (1, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto es distributivo respecto a la suma de vectores, <bookmark mark='m'/> obtenemos otra vez la suma de dos vectores iguales.""",
                                    """Since the product is distributive over vector addition, <bookmark mark='m'/> we get once again the sum of two equal vectors.""")) as tracker:
            paso(self, panel, [5], C1, C2, moviles=[(1, 1), (3, 2), (4, 3), (1, 4), (5, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También aquí, al sumar el vector consigo mismo, <bookmark mark='i'/> obtenemos el mismo vector. <bookmark mark='r'/> Por tanto, es el vector nulo.""",
                                    """Here too, when we add the vector to itself, <bookmark mark='i'/> we get the same vector. <bookmark mark='r'/> Therefore, it is the zero vector.""")) as tracker:
            self.play(TransformFromCopy(grupo(C2, 1, 6), grupo(RT, 3, 8)), run_time=0.9)
            self.wait_until_bookmark("i")
            self.play(TransformFromCopy(C0, grupo(RT, 0, 2)), FadeIn(RT.p[2]), run_time=0.8)
            self.wait_until_bookmark("r")
            antes = panel.sostiene(["lema"])
            surge(self, RT, [8, 9, 10, 11, 12])
            self.play(Create(marco(grupo(RT, 9, 13))), run_time=0.6)
        self.wait(0.4)
        panel.suelta(antes)
        panel.cuenta("lema")
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V02_E05_MenosUno(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Menos uno por un vector", "Minus one times a vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, demostrado=[("cero", t_cero(28)), ("nulo", t_nulo(28))])
        E = t_menos(46).move_to([XH, 1.9, 0])                              # piezas: (, -1, ), x, =, -, x
        D0 = formula(VX, "+", "(", MENOS1, ")", VX)                        # x + ( -1 ) x
        D1 = formula("=", UNO, VX, "+", "(", MENOS1, ")", VX)              # = 1 x + ( -1 ) x
        D2 = formula("=", "(", UNO, MENOS1, ")", VX)                       # = ( 1 -1 ) x
        D3 = formula("=", Z, VX)                                           # = 0 x
        D4 = formula("=", V0)                                              # = nulo
        coloca_cadena([D0, D1, D2, D3, D4], y_sup=0.1, salto=0.66, x_izq=-4.6)
        unico = Tex(tr("cada vector tiene un solo opuesto", "each vector has only one opposite"), font_size=34).set_color(GRAY_A).move_to([-2.6, -3.3, 0])
        
        with self.voiceover(text=tr("""La tercera propiedad dice que <bookmark mark='e'/> menos uno por un vector da el opuesto de ese vector.""",
                                    """The third property says that <bookmark mark='e'/> minus one times a vector gives the opposite of that vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarla sumamos <bookmark mark='x'/> un vector <bookmark mark='k'/> y el producto de menos uno por ese vector.""",
                                    """To prove it we add <bookmark mark='x'/> a vector <bookmark mark='k'/> and the product of minus one and that vector.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(TransformFromCopy(E.p[3], D0.p[0]), run_time=0.7)
            self.wait_until_bookmark("k")
            self.play(FadeIn(D0.p[1]), *[TransformFromCopy(E.p[k], D0.p[k + 2]) for k in range(4)], run_time=0.9)
            entera(self, D0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Multiplicar por uno no cambia el vector, <bookmark mark='m'/> así que podemos escribir un uno delante del primero.""",
                                    """Multiplying by one does not change the vector, <bookmark mark='m'/> so we can write a one in front of the first.""")) as tracker:
            paso(self, panel, [8], D0, D1, fijos=[(0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 7)], marca="m")
        self.wait(0.8)
        
        # propiedad 6, de derecha a izquierda: los dos vectores se reúnen en uno, fuera de los paréntesis
        with self.voiceover(text=tr("""Por la propiedad distributiva respecto a la suma de escalares <bookmark mark='m'/> podemos sacar el vector como factor común.""",
                                    """By the distributive property over scalar addition <bookmark mark='m'/> we can factor out the vector.""")) as tracker:
            paso(self, panel, [6], D1, D2, moviles=[(1, 2), (5, 3), (4, 1), (6, 4), (2, 5), (7, 5)], marca="m")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como uno menos uno es cero, <bookmark mark='m'/> queda el número cero por el vector. <bookmark mark='n'/> Y ya hemos demostrado <bookmark mark='p'/> que ese producto es el vector nulo.""",
                                    """Since one minus one is zero, <bookmark mark='m'/> what remains is the number zero times the vector. <bookmark mark='n'/> And we have already proved <bookmark mark='p'/> that this product is the zero vector.""")) as tracker:
            paso(self, panel, [], D2, D3, fijos=[(5, 2)], moviles=[(1, 1), (2, 1), (3, 1), (4, 1)], marca="m", reales="1-1=0", hasta="n")
            paso(self, panel, ["cero"], D3, D4, moviles=[(1, 1), (2, 1)], marca="p")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, al sumar estos dos vectores <bookmark mark='x'/> obtenemos el vector nulo. <bookmark mark='o'/> Eso es lo que hace el opuesto. <bookmark mark='u'/> Y como cada vector tiene un solo opuesto, <bookmark mark='e'/> menos uno por un vector es su opuesto.""",
                                    """So when we add these two vectors <bookmark mark='x'/> we get the zero vector. <bookmark mark='o'/> That is what the opposite does. <bookmark mark='u'/> And since each vector has only one opposite, <bookmark mark='e'/> minus one times a vector is its opposite.""")) as tracker:
            antes = destaca(self, [D0], factor=1.15)
            self.wait_until_bookmark("x")
            antes2 = destaca(self, [D4.p[1]], factor=1.3)
            self.wait_until_bookmark("o")
            suelta(self, [D0, D4.p[1]], [*antes, *antes2])
            antes_p = panel.sostiene([4])
            self.wait_until_bookmark("u")
            self.play(FadeIn(unico), run_time=0.5)
            self.wait_until_bookmark("e")
            panel.suelta(antes_p)
            self.play(Indicate(E, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E)), run_time=1.0)
        panel.cuenta(4)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V02_E06_ProductoNulo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cuando el producto es el vector nulo", "When the product is the zero vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, demostrado=[("nulo", t_nulo(28))])
        E1 = formula(EA, VX, "=", V0, IMPLICA, font_size=40).move_to([XH, 2.2, 0])                 # a, x, =, nulo, =>
        E2 = formula(EA, "=", Z, O_, VX, "=", V0, font_size=40).move_to([XH, 1.6, 0])              # a, =, 0, o, x, =, nulo
        SUP = formula(EA, (r"\neq", 2), Z, font_size=40).move_to([-5.6, -0.1, 0])                  # a distinto de 0
        INV = MathTex(r"a^{-1}a=1", tex_template=myTemplate, font_size=40).set_color(COLOR_REGLA).move_to([-5.6, -0.9, 0])
        X0 = formula(VX)                                    # x
        X1 = formula("=", UNO, VX)                          # = 1 x
        X2 = formula("=", "(", AINV, EA, ")", VX)           # = ( a^-1 a ) x
        X3 = formula("=", AINV, "(", EA, VX, ")")           # = a^-1 ( a x )
        X4 = formula("=", AINV, V0)                         # = a^-1 nulo
        X5 = formula("=", V0)                               # = nulo
        coloca_cadena([X0, X1, X2, X3, X4, X5], y_sup=0.15, salto=0.62, x_izq=-2.2)
        
        with self.voiceover(text=tr("""La cuarta propiedad dice que, <bookmark mark='e'/> si un número por un vector da el vector nulo, <bookmark mark='c'/> entonces el número es cero <bookmark mark='d'/> o el vector es el vector nulo.""",
                                    """The fourth property says that, <bookmark mark='e'/> if a number times a vector gives the zero vector, <bookmark mark='c'/> then the number is zero <bookmark mark='d'/> or the vector is the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(panel.todo), run_time=1.0)
            self.wait_until_bookmark("e")
            surge(self, E1, [0, 1, 2, 3])
            self.wait_until_bookmark("c")
            self.play(FadeIn(E1.p[4]), *[FadeIn(E2.p[k]) for k in (0, 1, 2)], run_time=0.6)
            self.wait_until_bookmark("d")
            surge(self, E2, [3, 4, 5, 6])
        entera(self, E1); entera(self, E2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Supongamos que el número <bookmark mark='i'/> no es cero. Entonces tiene inverso: <bookmark mark='j'/> el producto del inverso por el número es uno.""",
                                    """Suppose the number <bookmark mark='i'/> is not zero. Then it has an inverse: <bookmark mark='j'/> the product of the inverse and the number is one.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(SUP), run_time=0.6)
            self.wait_until_bookmark("j")
            self.play(FadeIn(INV), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por el vector. <bookmark mark='k'/> Multiplicar por uno no lo cambia, <bookmark mark='m'/> así que podemos escribir un uno delante.""",
                                    """We start with the vector. <bookmark mark='k'/> Multiplying by one does not change it, <bookmark mark='m'/> so we can write a one in front of it.""")) as tracker:
            self.play(TransformFromCopy(E1.p[1], X0.p[0]), run_time=0.8)
            entera(self, X0)
            self.wait_until_bookmark("k")
            paso(self, panel, [8], X0, X1, fijos=[(0, 2)], marca="m")
        self.wait(0.8)
        
        # el uno es el producto del inverso por el número (números reales: se señala la cuenta de la izquierda)
        with self.voiceover(text=tr("""Ese uno es <bookmark mark='m'/> el producto del inverso por el número.""",
                                    """That one is <bookmark mark='m'/> the product of the inverse and the number.""")) as tracker:
            antes = destaca(self, [INV], factor=1.2)
            paso(self, panel, [], X1, X2, fijos=[(2, 5)], moviles=[(1, 2), (1, 3)], marca="m")
        suelta(self, [INV], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad asociativa <bookmark mark='m'/> podemos desplazar los paréntesis.""",
                                    """By the associative property <bookmark mark='m'/> we can move the parentheses.""")) as tracker:
            paso(self, panel, [7], X2, X3, fijos=[(2, 1), (3, 3), (5, 4)], moviles=[(1, 2), (4, 5)], marca="m")
        self.wait(0.8)
        
        # la hipótesis: se señala en el enunciado
        with self.voiceover(text=tr("""Dentro de los paréntesis ha quedado el producto del número por el vector, <bookmark mark='m'/> que según la hipótesis es el vector nulo.""",
                                    """Inside the parentheses we now have the product of the number and the vector, <bookmark mark='m'/> which by hypothesis is the zero vector.""")) as tracker:
            hip = [grupo(E1, 0, 4)]; antes = destaca(self, hip, factor=1.15)
            paso(self, panel, [], X3, X4, fijos=[(1, 1)], moviles=[(2, 2), (3, 2), (4, 2), (5, 2)], marca="m")
        suelta(self, hip, antes)
        self.add(E1)   # el enunciado vuelve a ser un solo objeto en la escena
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y ya hemos demostrado <bookmark mark='m'/> que un número por el vector nulo da el vector nulo.""",
                                    """And we have already proved <bookmark mark='m'/> that a number times the zero vector gives the zero vector.""")) as tracker:
            paso(self, panel, ["nulo"], X4, X5, moviles=[(1, 1), (2, 1)], marca="m")
        self.wait(1.0)
        
        ext = [X0, X5.p[1]]
        antes = destaca(self, ext, factor=1.2)
        with self.voiceover(text=tr("""Así pues, si el número no es cero, <bookmark mark='e'/> el vector es el vector nulo.""",
                                    """So if the number is not zero, <bookmark mark='e'/> the vector is the zero vector.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")
            self.play(Indicate(grupo(E2, 4, 7), color=COLOR_ESCALAR, scale_factor=1.15), Create(marco(VGroup(E1, E2))), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s

class L06_V02_E07_CombinacionesLineales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Combinaciones lineales", "Linear combinations"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EJV = fila([tx("2", COLOR_ESCALAR), vector_col([1, 0]), tx("+"), tx("3", COLOR_ESCALAR), vector_col([1, 1]), tx("="), vector_col([5, 3])],
                   pegados=(0, 3)).move_to([-4.2, 1.75, 0])
        EJM = fila([tx("2", COLOR_ESCALAR), matriz([[1, 0], [0, 1]], escala=0.7, h_buff=0.8), tx("+"), tx("3", COLOR_ESCALAR),
                    matriz([[0, 1], [1, 0]], escala=0.7, h_buff=0.8), tx("="), matriz([[2, 3], [3, 2]], escala=0.7, h_buff=0.8)],
                   pegados=(0, 3)).move_to([3.0, 1.75, 0])
        LV = formula(vk(1), ",", vk(2), ",", (r"\ldots", 3), ",", vk("n"), EN, EVV, font_size=46).move_to([0, 0.05, 0])     # piezas: v1 , v2 , ... , vn en V
        CL = formula(ak(1), vk(1), "+", ak(2), vk(2), "+", (r"\cdots", 3), "+", ak("n"), vk("n"), EN, EVV, font_size=52)   # piezas 0-9, y 10-11 (en V)
        CL.move_to([0, -1.35, 0])
        r_coef = Tex(tr("coeficientes", "coefficients"), font_size=36).set_color(COLOR_ESCALAR).move_to([grupo(CL, 0, 10).get_x(), -2.2, 0])
        cerr = rotulo(tr("una combinación lineal de vectores de ", "a linear combination of vectors of "), r"\EV{V}",
                      tr(" es otro vector de ", " is another vector of "), color=WHITE)
        cerr = VGroup(cerr, MathTex(r"\EV{V}", tex_template=myTemplate, font_size=36).set_color(COLOR_CONJ)).arrange(RIGHT, buff=0.12).move_to([0, -3.1, 0])
        
        with self.voiceover(text=tr("""En la segunda lección llamamos combinación lineal <bookmark mark='e'/> a una suma de múltiplos de vectores.""",
                                    """In the second lecture we gave the name linear combination <bookmark mark='e'/> to a sum of multiples of vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(EJV), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para escribirla solo hacen falta la suma y el producto por escalares. <bookmark mark='m'/> Así que también hay combinaciones lineales de matrices, <bookmark mark='d'/> y de los vectores de cualquier espacio vectorial.""",
                                    """To write it we only need addition and scalar multiplication. <bookmark mark='m'/> So there are also linear combinations of matrices, <bookmark mark='d'/> and of the vectors of any vector space.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(EJM), run_time=0.8)
            self.wait_until_bookmark("d")
            surge(self, LV)
        entera(self, LV)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Una combinación lineal <bookmark mark='v'/> de estos vectores <bookmark mark='c'/> es cualquier suma de múltiplos suyos. <bookmark mark='k'/> Los números que multiplican a los vectores son los coeficientes.""",
                                    """A linear combination <bookmark mark='v'/> of these vectors <bookmark mark='c'/> is any sum of multiples of them. <bookmark mark='k'/> The numbers that multiply the vectors are the coefficients.""")) as tracker:
            self.wait_until_bookmark("v")
            vs = [LV.p[0], LV.p[2], LV.p[6]]; antes = destaca(self, vs, factor=1.2)
            self.wait_until_bookmark("c")
            suelta(self, vs, antes)
            self.play(*[TransformFromCopy(LV.p[i], CL.p[j]) for i, j in ((0, 1), (2, 4), (6, 9))], run_time=0.9)
            surge(self, CL, [0, 2, 3, 5, 6, 7, 8])
            self.wait_until_bookmark("k")
            coef = [CL.p[0], CL.p[3], CL.p[8]]; resto = [CL.p[j] for j in (1, 2, 4, 5, 6, 7, 9)]
            antes = destaca(self, coef, atenua=resto, factor=1.3)
            self.play(FadeIn(r_coef), run_time=0.5)
        self.wait(0.5)
        suelta(self, [*coef, *resto], antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el conjunto es cerrado para la suma y para el producto por escalares, <bookmark mark='v'/> cualquier combinación lineal de vectores del espacio es otro vector del espacio.""",
                                    """Since the set is closed under addition and under scalar multiplication, <bookmark mark='v'/> any linear combination of vectors of the space is another vector of the space.""")) as tracker:
            self.wait_until_bookmark("v")
            surge(self, CL, [10, 11])
            self.play(FadeIn(cerr), run_time=0.6)
        entera(self, CL)
        self.wait(1.5)   # antes del resumen

class L06_V02_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r_ev = rotulo(tr("En cualquier espacio vectorial ", "In any vector space "), r"\EV{V}", ":", font_size=38).move_to([0, 2.55, 0])
        T = [t_cero(46), t_nulo(46), t_menos(46), formula(EA, VX, "=", V0, IMPLICA, EA, "=", Z, O_, VX, "=", V0, font_size=46)]
        for f, (x, y) in zip(T, [(-3.6, 1.6), (3.0, 1.6), (-3.6, 0.55), (3.0, 0.55)]):
            f.move_to([x, y, 0])
        r_cl = Tex(tr("Combinación lineal:", "Linear combination:"), font_size=38).set_color(GRAY_A)
        CL = formula(ak(1), vk(1), "+", ak(2), vk(2), "+", (r"\cdots", 3), "+", ak("n"), vk("n"), font_size=48)
        VGroup(r_cl, CL).arrange(RIGHT, buff=0.5).move_to([0, -1.6, 0])
        
        with self.voiceover(text=tr("""Resumamos. De las ocho propiedades de la definición se deduce que, en cualquier espacio vectorial, <bookmark mark='a'/> el número cero por un vector da el vector nulo. <bookmark mark='b'/> Un número por el vector nulo también lo da. <bookmark mark='c'/> Menos uno por un vector da su opuesto. <bookmark mark='d'/> Y si un producto da el vector nulo, el número es cero o el vector es el vector nulo.""",
                                    """Let us sum up. From the eight properties of the definition it follows that, in any vector space, <bookmark mark='a'/> the number zero times a vector gives the zero vector. <bookmark mark='b'/> A number times the zero vector gives it too. <bookmark mark='c'/> Minus one times a vector gives its opposite. <bookmark mark='d'/> And if a product gives the zero vector, the number is zero or the vector is the zero vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(r_ev), run_time=0.9)
            for k, marca_ in enumerate("abcd"):
                self.wait_until_bookmark(marca_)
                self.play(FadeIn(T[k]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Además, hemos definido las combinaciones lineales de vectores de un espacio cualquiera: <bookmark mark='c'/> las sumas de múltiplos de esos vectores.""",
                                    """We have also defined the linear combinations of vectors of any space: <bookmark mark='c'/> the sums of multiples of those vectors.""")) as tracker:
            self.play(FadeIn(r_cl), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(CL), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos los subespacios: los subconjuntos de un espacio vectorial que también son espacios vectoriales.""",
                                    """In the next video we will see subspaces: the subsets of a vector space that are also vector spaces.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
