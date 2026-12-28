from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Propiedades de las funciones lineales", "Properties of linear functions")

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

# Los colores de la lección 6 (COLOR_CONJ, COLOR_V1, COLOR_V2...) vienen del chunk «Colores y piezas de la lección 6».
# colores de la tanda para los factores de un producto: A naranja, B morado; transformaciones elementales, celeste
COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A
COLOR_TAU = ManimColor("#4FC3F7")
COLOR_HUECO = GRAY_B                     # el guion que marca el sitio del argumento

EJ_COLS = [[1, 0, 1], [2, 1, 0]]         # la matriz del ejemplo, por columnas: A = [1 2; 0 1; 1 0]
EX, EY = [1, 2], [3, 1]                  # los dos vectores del ejemplo
ES, ED = [a + b for a, b in zip(EX, EY)], [2*a for a in EX]   # su suma y el doble del primero


def por(A_cols, v):
    """La matriz de columnas A_cols por el vector v: la combinación lineal de las columnas."""
    return [sum(col[i]*k for col, k in zip(A_cols, v)) for i in range(len(A_cols[0]))]


# la función del ejemplo es lineal en estos dos casos (lo que la escena 1 enseña)
assert por(EJ_COLS, ES) == [a + b for a, b in zip(por(EJ_COLS, EX), por(EJ_COLS, EY))]
assert por(EJ_COLS, ED) == [2*a for a in por(EJ_COLS, EX)]


def matriz(columnas, escala=0.8, h_buff=0.95, v_buff=0.62):
    """Una matriz numérica dada por sus columnas, entre corchetes (L02-V05)."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    return m.scale(escala)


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
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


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


def vh(valores):
    """Un vector numérico en horizontal, con la coma final del libro: (1,2,)."""
    return "(" + "".join(f"{v}," for v in valores) + ")"


def componentes(m, k0, valores):
    """Los glifos de cada número de un vector horizontal de la fórmula m; k0 es el índice del primer número."""
    grupos, k = [], k0
    for v in valores:
        n = len(str(v))
        grupos.append(m[0][k:k+n]); k += n + 1     # tras cada número, su coma
    return grupos


def sin(m, grupos):
    """Los glifos de la fórmula m que no están en `grupos` (lo que aparece mientras los números nacen de otros)."""
    dentro = {id(g) for grupo in grupos for g in grupo}
    return VGroup(*[g for g in m[0] if id(g) not in dentro])


def renglon(tex, colores, k_igual, x, y, font_size=44):
    """Una fórmula con su signo igual (el glifo k_igual) en el punto (x, y): los iguales, unos bajo otros."""
    m = tx(tex, font_size=font_size)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m.shift(np.array([x, y, 0]) - m[0][k_igual].get_center())


def tras(m, anterior, k_igual, buff=0.22):
    """La fórmula m (que empieza por un igual) a continuación de `anterior`, con su igual a la altura del de ella
    (el glifo k_igual de `anterior`)."""
    m.next_to(anterior, RIGHT, buff=buff)
    return m.shift((anterior[0][k_igual].get_y() - m[0][0].get_y())*UP)


def nombre(texto, font_size=32):
    """El nombre de una propiedad, en gris."""
    return Tex(texto, font_size=font_size).set_color(GRAY_A)


def copia(origen, destino, pares, **kw):
    """Los glifos de `destino` que nacen de glifos de `origen`: pares (desde, hasta) de origen y de destino."""
    return [TransformFromCopy(origen[0][a[0]:a[1]], destino[0][b[0]:b[1]], **kw) for a, b in pares]

# --- piezas de L06-V06 (para formula) ---
FF, GG = ("f", 1), ("g", 1)                          # las letras de las funciones, en blanco (como en L06-V05)
CIRC, CA, CC = (r"\circ", 1), ("[", 1), ("]", 1)     # [g∘f]: corchete, g, círculo, f, corchete
FINV = ("f^{-1}", 3)                                 # la función inversa: tres glifos (f, -, 1)
BA, BC, GA, GC = (r"\big(", 1), (r"\big)", 1), (r"\Big(", 1), (r"\Big)", 1)
ALFA = (r"\alpha", 1, COLOR_ESCALAR, "e")            # el escalar de la definición de función lineal (L06-V05)
Z = ("0", 1, COLOR_ESCALAR, "e")                     # el número cero (como en L06-V02); el vector nulo es V0

# ejemplo de la composición: f multiplica por B (la matriz del ejemplo de L06-V05) y g por A
CB_COLS = EJ_COLS                                    # B = [1 2; 0 1; 1 0], de R^2 a R^3
CA_COLS = [[1, 0], [0, 1], [1, 2]]                   # A = [1 0 1; 0 1 2], de R^3 a R^2
CX = [1, 2]
CFX = por(CB_COLS, CX); CGX = por(CA_COLS, CFX)
assert CFX == [5, 2, 1] and CGX == [6, 4]
# ejemplo de la inversa: f multiplica por una matriz invertible, y su inversa por la matriz inversa
IA_COLS, IAI_COLS = [[1, 1], [1, 2]], [[2, -1], [-1, 1]]     # A = [1 1; 1 2] y su inversa [2 -1; -1 1]
IX = [1, 2]
IFX = por(IA_COLS, IX)
assert IFX == [3, 5] and por(IAI_COLS, IFX) == IX
assert [por(IA_COLS, c) for c in IAI_COLS] == [[1, 0], [0, 1]]


def _org(lo, i):
    return lo.p[i] if isinstance(i, int) else i


def nace(escena, lo, ld, fijos=(), moviles=(), marca=None, extra=(), t_fijos=0.8, t_moviles=1.0, tenue=True, con_moviles=()):
    """La línea ld nace de lo (como nace_l de L02-V07, por piezas de formula; copia de la de L06-V02). fijos y
    moviles: pares (pieza de lo, pieza de ld); el origen puede ser también un objeto cualquiera. Primero baja lo que
    no cambia (fijos; atenuado si tenue); en la marca viaja lo que el paso mueve (moviles) y aparece todo lo demás
    (el igual incluido). Si dos orígenes van a la misma pieza, el segundo viaja como copia y se retira."""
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


def grupo(f, a, b=None):
    """Las piezas a..b-1 de una fórmula (o las de la lista a), como un grupo."""
    return VGroup(*[f.p[j] for j in (a if b is None else range(a, b))])


def coloca_cadena(lineas, y_sup=0.1, salto=0.66, sangria=0.6, x_izq=-4.5):
    """Cadena de igualdades: la primera línea empieza en x_izq y las siguientes (que empiezan por «=»), sangradas."""
    for k, l in enumerate(lineas):
        l.move_to([0, y_sup - k*salto, 0]).align_to([x_izq + (sangria if k else 0), 0, 0], LEFT)


def regla(texto, font_size=32):
    """El rótulo de la regla de un paso, en gris (texto con fórmulas entre dólares)."""
    return Tex(texto, tex_template=myTemplate, font_size=font_size).set_color(GRAY_A)


def rotulos(lineas, rots, x):
    """Cada rótulo, a la altura de su línea (la k-ésima línea tiene el rótulo k-1) y empezando en x."""
    for l, r in zip(lineas[1:], rots):
        r.move_to([x, l.get_y(), 0], aligned_edge=LEFT)
    return rots


def paso(escena, voz, lo, ld, rot, fijos=(), moviles=(), usa=None, espera=0.8):
    """Un paso de una cadena con rótulos. Al empezar la frase aparece el rótulo de la regla; si el paso usa una
    igualdad que está en pantalla, usa = (la igualdad, [las demás]), la igualdad crece con sus colores y las demás se
    atenúan hasta que acaba la frase (indicación sostenida; Marcos, 2026-12-14). Lo que no cambia baja atenuado y, en
    la marca 'm', viaja lo que el paso mueve."""
    with escena.voiceover(text=voz) as tracker:
        if usa is not None:
            antes = destaca(escena, [usa[0]], atenua=list(usa[1]), factor=1.15)
        escena.play(FadeIn(rot), run_time=0.4)
        nace(escena, lo, ld, fijos, moviles, marca="m")
    if usa is not None:
        suelta(escena, [usa[0], *usa[1]], antes)
    escena.wait(espera)


def extremos(escena, voz, primero, ultimo, medio, espera=0.8):
    """Al acabar una cadena se señalan sus dos extremos en la marca 'c' (crecen con sus colores y lo de en medio se
    atenúa) mientras la voz dice lo demostrado."""
    with escena.voiceover(text=voz) as tracker:
        escena.wait_until_bookmark("c")
        mobs = [primero, ultimo, *medio]
        antes = [x.copy() for x in mobs]
        # crecen desde su borde izquierdo, para no pisar el signo igual que tienen delante
        escena.play(*[x.animate.scale(1.15, about_edge=LEFT) for x in (primero, ultimo)],
                    *[x.animate.set_opacity(0.3) for x in medio], run_time=0.25)
    escena.wait(espera)
    suelta(escena, mobs, antes)


def flecha_fun(a, b, etiqueta, buff=0.3):
    """Una flecha del objeto a al objeto b (a su misma altura) con el nombre de la función encima."""
    fl = Arrow(a.get_right(), b.get_left(), buff=buff, stroke_width=4, max_tip_length_to_length_ratio=0.1, color=GRAY_B)
    etiqueta.next_to(fl, UP, buff=0.12)
    return VGroup(fl, etiqueta)


def definicion(x_ig, y1, y2, font_size=54):
    """Las dos propiedades de la definición de función lineal, como en L06-V05 (iguales en columna, en x_ig)."""
    P1 = colorea(tx(r"f(\vect{x}+\vect{y})=f(\vect{x})+f(\vect{y})", font_size=font_size),
                 {(2, 5): COLOR_V1, (6, 9): COLOR_V2, (13, 16): COLOR_V1, (20, 23): COLOR_V2}, 24)
    P1.shift(np.array([x_ig, y1, 0]) - P1[0][10].get_center())
    P2 = colorea(tx(r"f(\alpha\vect{x})=\alpha f(\vect{x})", font_size=font_size),
                 {2: COLOR_ESCALAR, (3, 6): COLOR_V1, 8: COLOR_ESCALAR, (11, 14): COLOR_V1}, 15)
    P2.shift(np.array([x_ig, y2, 0]) - P2[0][7].get_center())
    return P1, P2

class L06_V06_PropiedadesFuncionesLineales(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        t1 = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(r" es \textbf{lineal} si", r" is \textbf{linear} if"),
                 tex_template=myTemplate, font_size=44).move_to([0, 1.55, 0])
        assert len(t1[0]) == 5
        t1[0][2].set_color(COLOR_CONJ); t1[0][4].set_color(COLOR_CONJ)
        P1, P2 = definicion(-2.6, 0.2, -1.4)
        n1 = nombre(tr("distributiva respecto a la suma", "distributive over addition"))
        n1.move_to([1.5, P1[0][10].get_y(), 0], aligned_edge=LEFT)
        n2 = VGroup(nombre(tr("asociativa respecto al", "associative with respect to")),
                    nombre(tr("producto por escalares", "scalar multiplication"))).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        n2.move_to([1.5, P2[0][7].get_y(), 0], aligned_edge=LEFT)
        
        with self.voiceover(text=tr("""En este vídeo veremos tres propiedades de las funciones lineales. Hablaremos de la composición de dos funciones, de la función inversa, y de lo que una función lineal asigna al vector nulo.""",
                                    """In this video we will see three properties of linear functions. We will talk about the composition of two functions, about the inverse function, and about what a linear function assigns to the zero vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Recordemos que una función entre dos espacios vectoriales <bookmark mark='f'/> es lineal <bookmark mark='a'/> si es distributiva respecto a la suma, <bookmark mark='b'/> y asociativa respecto al producto por escalares.""",
                                    """Recall that a function between two vector spaces <bookmark mark='f'/> is linear <bookmark mark='a'/> if it is distributive over addition, <bookmark mark='b'/> and associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(t1), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1), FadeIn(n1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(P2), FadeIn(n2), run_time=0.6)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Componer dos funciones", "Composing two functions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MB_, MA_ = matriz(CB_COLS, escala=0.5), matriz(CA_COLS, escala=0.5)
        lf = colorea(tx(r"f(\Vect{x})=\MV{B}{x}", font_size=42), {2: COLOR_V1, 5: COLOR_MB, 6: COLOR_V1}, 7)
        eB = colorea(tx(r"\Mat{B}=", font_size=42), {0: COLOR_MB}, 2)
        lg = colorea(tx(r"g(\Vect{y})=\MV{A}{y}", font_size=42), {2: COLOR_V2, 5: COLOR_MA, 6: COLOR_V2}, 7)
        eA = colorea(tx(r"\Mat{A}=", font_size=42), {0: COLOR_MA}, 2)
        bf = fila([lf, eB, MB_], pegados=(1,), buff=0.55).move_to([-3.7, 1.95, 0])
        bg = fila([lg, eA, MA_], pegados=(1,), buff=0.55).move_to([3.5, 1.95, 0])
        v0, v1, v2 = [tx(vh(v), font_size=44) for v in (CX, CFX, CGX)]
        v0.move_to([-4.4, 0.1, 0]); v1.move_to([0, 0.1, 0]); v2.move_to([4.4, 0.1, 0])
        af, ag = flecha_fun(v0, v1, tx("f", font_size=40)), flecha_fun(v1, v2, tx("g", font_size=40))
        esp = [tx(t, COLOR_CONJ, 36).next_to(v, DOWN, buff=0.22) for t, v in ((r"\R[2]", v0), (r"\R[3]", v1), (r"\R[2]", v2))]
        arco = CurvedArrow(v0.get_bottom() + 0.95*DOWN, v2.get_bottom() + 0.95*DOWN, angle=PI/4, color=GRAY_B, stroke_width=4, tip_length=0.22)
        r_arco = tx(r"g\circ f", font_size=40).move_to([0, arco.get_bottom()[1] + 0.55, 0])
        xc = vn("x", COLOR_V1)
        C = formula(CA, GG, CIRC, FF, CC, "(", xc, ")", "=", GG, BA, FF, "(", xc, ")", BC,
                    "=", mt("A", COLOR_MA), "(", mt("B", COLOR_MB), xc, ")", "=", mt("A", COLOR_MA), mt("B", COLOR_MB), xc,
                    font_size=44).move_to([0, -2.75, 0])
        # piezas de C: 0-4 [g∘f], 5-7 (x), 8 =, 9 g, 10 (, 11 f, 12-14 (x), 15 ), 16 =, 17 A, 18 (, 19 B, 20 x, 21 ), 22 =, 23 A, 24 B, 25 x
        
        with self.voiceover(text=tr("""Componer dos funciones es aplicar una de ellas, y después aplicar la otra al resultado. Veámoslo en este ejemplo.""",
                                    """Composing two functions means applying one of them, and then applying the other one to the result. Let us see it in this example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera función <bookmark mark='f'/> multiplica cada vector de R dos por esta matriz, <bookmark mark='g'/> y la segunda multiplica cada vector de R tres por esta otra.""",
                                    """The first function <bookmark mark='f'/> multiplies each vector of R two by this matrix, <bookmark mark='g'/> and the second one multiplies each vector of R three by this other matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(bf), run_time=0.7)
            self.wait_until_bookmark("g")
            self.play(FadeIn(bg), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='x'/> este vector. La primera función <bookmark mark='a'/> le asigna este vector de R tres, <bookmark mark='b'/> y la segunda asigna a ese resultado este vector de R dos.""",
                                    """Take <bookmark mark='x'/> this vector. The first function <bookmark mark='a'/> assigns to it this vector of R three, <bookmark mark='b'/> and the second one assigns to that result this vector of R two.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(v0), FadeIn(esp[0]), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(GrowArrow(af[0]), FadeIn(af[1]), run_time=0.5)
            self.play(FadeIn(v1), FadeIn(esp[1]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(GrowArrow(ag[0]), FadeIn(ag[1]), run_time=0.5)
            self.play(FadeIn(v2), FadeIn(esp[2]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La función que da los dos pasos seguidos <bookmark mark='c'/> se llama composición de las dos, <bookmark mark='n'/> y se escribe con un círculo entre sus letras.""",
                                    """The function that takes the two steps in a row <bookmark mark='c'/> is called the composition of the two, <bookmark mark='n'/> and it is written with a small circle between their letters.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(arco), run_time=0.9)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_arco), *[FadeIn(C.p[k]) for k in range(0, 8)], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La función que se aplica primero se escribe a la derecha: <bookmark mark='d'/> es la que queda junto al vector.""",
                                    """The function that is applied first is written on the right: <bookmark mark='d'/> it is the one next to the vector.""")) as tracker:
            primera = [C.p[3]]; antes = destaca(self, primera, factor=1.4)      # la f de dentro de los corchetes
            self.wait_until_bookmark("d")
            suelta(self, primera, antes)
            self.play(FadeIn(C.p[8]), TransformFromCopy(C.p[1], C.p[9]), FadeIn(C.p[10]), TransformFromCopy(C.p[3], C.p[11]),
                      *[TransformFromCopy(C.p[a], C.p[b]) for a, b in ((5, 12), (6, 13), (7, 14))], FadeIn(C.p[15]), run_time=1.1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En este ejemplo, componer es multiplicar por una matriz <bookmark mark='a'/> y después por la otra. <bookmark mark='p'/> Eso es multiplicar por el producto de las dos matrices.""",
                                    """In this example, composing means multiplying by one matrix <bookmark mark='a'/> and then by the other one. <bookmark mark='p'/> That is the same as multiplying by the product of the two matrices.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(*[FadeIn(C.p[k]) for k in range(16, 22)], run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(C.p[22]), *[TransformFromCopy(C.p[a], C.p[b]) for a, b in ((17, 23), (19, 24), (20, 25))], run_time=0.9)
        entera(self, C)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que esta composición vuelve a ser una función lineal.""",
                                    """So this composition is again a linear function.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La composición de funciones lineales", "The composition of linear functions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" y ", " and "), r"$\mifun{g}{\EV{V}}{\EV{W}}$", tr(" lineales", " linear"),
                  r"$\ \Longrightarrow\ $", r"$\mifun{[g\circ f]}{\EV{D}}{\EV{W}}$", tr(" lineal", " linear"),
                  tex_template=myTemplate, font_size=40).move_to([0, 2.5, 0])
        assert len(EN_[0]) == 5 and len(EN_[2]) == 5 and len(EN_[5]) == 9
        for a, b in ((0, 2), (0, 4), (2, 2), (2, 4), (5, 6), (5, 8)):
            EN_[a][b].set_color(COLOR_CONJ)
        F = lambda *p: formula(*p, font_size=42)
        # cadena de la suma (piezas numeradas desde 0)
        L0 = F(CA, GG, CIRC, FF, CC, "(", VX, "+", VY, ")")                                         # [g∘f](x+y)
        L1 = F("=", GG, BA, FF, "(", VX, "+", VY, ")", BC)                                          # = g(f(x+y))
        L2 = F("=", GG, BA, FF, "(", VX, ")", "+", FF, "(", VY, ")", BC)                            # = g(f(x)+f(y))
        L3 = F("=", GG, BA, FF, "(", VX, ")", BC, "+", GG, BA, FF, "(", VY, ")", BC)                # = g(f(x))+g(f(y))
        L4 = F("=", CA, GG, CIRC, FF, CC, "(", VX, ")", "+", CA, GG, CIRC, FF, CC, "(", VY, ")")    # = [g∘f](x)+[g∘f](y)
        LS = [L0, L1, L2, L3, L4]
        coloca_cadena(LS, y_sup=1.45, salto=0.74, x_izq=-5.9)
        textos = lambda: [regla(tr("definición de composición", "definition of composition")), regla(tr("$f$ es lineal", "$f$ is linear")),
                          regla(tr("$g$ es lineal", "$g$ is linear")), regla(tr("definición de composición", "definition of composition"))]
        RS = rotulos(LS, textos(), 1.7)
        # cadena del producto por un escalar
        M0 = F(CA, GG, CIRC, FF, CC, "(", ALFA, VX, ")")                    # [g∘f](αx)
        M1 = F("=", GG, BA, FF, "(", ALFA, VX, ")", BC)                     # = g(f(αx))
        M2 = F("=", GG, BA, ALFA, FF, "(", VX, ")", BC)                     # = g(αf(x))
        M3 = F("=", ALFA, GG, BA, FF, "(", VX, ")", BC)                     # = αg(f(x))
        M4 = F("=", ALFA, CA, GG, CIRC, FF, CC, "(", VX, ")")               # = α[g∘f](x)
        MS = [M0, M1, M2, M3, M4]
        coloca_cadena(MS, y_sup=1.45, salto=0.74, x_izq=-5.9)
        RM = rotulos(MS, textos(), 1.7)
        
        with self.voiceover(text=tr("""Tomemos dos funciones lineales. <bookmark mark='f'/> La primera va de un espacio vectorial a otro, <bookmark mark='g'/> y la segunda va de ese segundo espacio a un tercero. <bookmark mark='c'/> Vamos a demostrar que su composición también es lineal.""",
                                    """Take two linear functions. <bookmark mark='f'/> The first one goes from one vector space to another, <bookmark mark='g'/> and the second one goes from that second space to a third one. <bookmark mark='c'/> We are going to prove that their composition is also linear.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(EN_[0]), run_time=0.5)
            self.wait_until_bookmark("g")
            self.play(FadeIn(EN_[1:4]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(EN_[4:]), run_time=0.6)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Empezamos por la suma. <bookmark mark='l'/> Aplicamos la composición a una suma de dos vectores del primer espacio.""",
                                    """We start with addition. <bookmark mark='l'/> We apply the composition to a sum of two vectors of the first space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(L0), run_time=0.6)
        self.wait(0.6)
        
        paso(self, tr("""Por la definición de composición, <bookmark mark='m'/> aplicamos la primera función a la suma, y la segunda a su resultado.""",
                      """By the definition of composition, <bookmark mark='m'/> we apply the first function to the sum, and the second one to its result."""),
             L0, L1, RS[0], fijos=[(5, 4), (6, 5), (7, 6), (8, 7), (9, 8)], moviles=[(1, 1), (3, 3)])
        paso(self, tr("""Como la primera función es distributiva respecto a la suma, <bookmark mark='m'/> podemos distribuirla entre los dos sumandos.""",
                      """Since the first function is distributive over addition, <bookmark mark='m'/> we can distribute it over the two terms."""),
             L1, L2, RS[1], fijos=[(1, 1), (2, 2), (5, 5), (6, 7), (7, 10), (9, 12)],
             moviles=[(3, 3), (3, 8), (4, 4), (4, 9), (8, 6), (8, 11)])
        paso(self, tr("""La segunda función también es distributiva, <bookmark mark='m'/> y la distribuimos entre sus dos sumandos.""",
                      """The second function is also distributive, <bookmark mark='m'/> and we distribute it over its two terms."""),
             L2, L3, RS[2], fijos=[(3, 3), (4, 4), (5, 5), (6, 6), (7, 8), (8, 11), (9, 12), (10, 13), (11, 14)],
             moviles=[(1, 1), (1, 9), (2, 2), (2, 10), (12, 7), (12, 15)])
        paso(self, tr("""Y por la definición de composición, <bookmark mark='m'/> cada sumando es la composición aplicada a uno de los vectores.""",
                      """And by the definition of composition, <bookmark mark='m'/> each term is the composition applied to one of the vectors."""),
             L3, L4, RS[3], fijos=[(5, 7), (8, 9), (13, 16)],
             moviles=[(1, 2), (3, 4), (4, 6), (6, 8), (9, 11), (11, 13), (12, 15), (14, 17)])
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> la composición es distributiva respecto a la suma.""",
                          """So <bookmark mark='c'/> the composition is distributive over addition."""),
                 L0, grupo(L4, 1, 18), [L1, L2, L3])
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $[g\circ f](\alpha\vect{x})=\alpha\,[g\circ f](\vect{x})$.",
                                             r"Prove that $[g\circ f](\alpha\vect{x})=\alpha\,[g\circ f](\vect{x})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la composición también es asociativa respecto al producto por escalares.",
                                                 "Pause the video and try to prove that the composition is also associative with respect to scalar multiplication."))
        
        # se retira la cadena de la suma (no todo: quedan la cabecera, el enunciado y la marca de autoría)
        self.play(*[FadeOut(m) for m in (*LS, *RS)], run_time=0.6)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='l'/> Aplicamos la composición al producto de un vector por un escalar.""",
                                    """The steps are similar. <bookmark mark='l'/> We apply the composition to the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(M0), run_time=0.6)
        self.wait(0.5)
        
        paso(self, tr("""Por la definición de composición <bookmark mark='m'/> aplicamos una función y después la otra.""",
                      """By the definition of composition <bookmark mark='m'/> we apply one function and then the other one."""),
             M0, M1, RM[0], fijos=[(5, 4), (6, 5), (7, 6), (8, 7)], moviles=[(1, 1), (3, 3)], espera=0.6)
        paso(self, tr("""Como la primera función es asociativa respecto al producto por escalares, <bookmark mark='m'/> el escalar pasa delante de ella.""",
                      """Since the first function is associative with respect to scalar multiplication, <bookmark mark='m'/> the scalar moves in front of it."""),
             M1, M2, RM[1], fijos=[(1, 1), (2, 2), (6, 6), (7, 7), (8, 8)], moviles=[(5, 3), (3, 4), (4, 5)], espera=0.6)
        paso(self, tr("""La segunda función también lo es, <bookmark mark='m'/> y el escalar pasa delante de las dos.""",
                      """So is the second function, <bookmark mark='m'/> and the scalar moves in front of both."""),
             M2, M3, RM[2], fijos=[(4, 4), (5, 5), (6, 6), (7, 7), (8, 8)], moviles=[(3, 1), (1, 2), (2, 3)], espera=0.6)
        paso(self, tr("""Y por la definición de composición <bookmark mark='m'/> llegamos al escalar por la composición.""",
                      """And by the definition of composition <bookmark mark='m'/> we reach the scalar times the composition."""),
             M3, M4, RM[3], fijos=[(1, 1), (6, 8)], moviles=[(2, 3), (4, 5), (5, 7), (7, 9)], espera=0.6)
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> la composición también es asociativa respecto al producto por escalares, y por tanto es lineal.""",
                          """So <bookmark mark='c'/> the composition is also associative with respect to scalar multiplication, and therefore it is linear."""),
                 M0, grupo(M4, 1, 10), [M1, M2, M3])
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La función inversa", "The inverse function"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA_, MI_ = matriz(IA_COLS, escala=0.5), matriz(IAI_COLS, escala=0.5, h_buff=1.2)
        lf = colorea(tx(r"f(\Vect{x})=\MV{A}{x}", font_size=42), {2: COLOR_V1, 5: COLOR_MA, 6: COLOR_V1}, 7)
        eA = colorea(tx(r"\Mat{A}=", font_size=42), {0: COLOR_MA}, 2)
        li = colorea(tx(r"f^{-1}(\Vect{y})=\InvMat{A}\Vect{y}", font_size=42), {4: COLOR_V2, (7, 10): COLOR_MA, 10: COLOR_V2}, 11)
        eI = colorea(tx(r"\InvMat{A}=", font_size=42), {(0, 3): COLOR_MA}, 4)
        bf = fila([lf, eA, MA_], pegados=(1,), buff=0.55).move_to([-3.7, 1.95, 0])
        bi = fila([li, eI, MI_], pegados=(1,), buff=0.55).move_to([3.3, 1.95, 0])
        v0, v1, v2 = [tx(vh(v), font_size=44) for v in (IX, IFX, IX)]
        v0.move_to([-4.4, 0.2, 0]); v1.move_to([0, 0.2, 0]); v2.move_to([4.4, 0.2, 0])
        af, ai = flecha_fun(v0, v1, tx("f", font_size=40)), flecha_fun(v1, v2, tx("f^{-1}", font_size=40))
        T1 = formula(FINV, BA, FF, "(", VZ, ")", BC, "=", VZ, font_size=46).move_to([-3.3, -1.7, 0])     # f⁻¹(f(z)) = z
        T2 = formula(FF, BA, FINV, "(", VX, ")", BC, "=", VX, font_size=46).move_to([3.3, -1.7, 0])      # f(f⁻¹(x)) = x
        
        with self.voiceover(text=tr("""Invertir una función es deshacer lo que hace. Veámoslo en otro ejemplo.""",
                                    """Inverting a function means undoing what it does. Let us see it in another example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta función <bookmark mark='f'/> multiplica cada vector por esta matriz. <bookmark mark='x'/> A este vector <bookmark mark='y'/> le asigna este otro.""",
                                    """This function <bookmark mark='f'/> multiplies each vector by this matrix. <bookmark mark='x'/> To this vector <bookmark mark='y'/> it assigns this other one.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(bf), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(v0), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(GrowArrow(af[0]), FadeIn(af[1]), run_time=0.5)
            self.play(FadeIn(v1), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz es invertible. <bookmark mark='i'/> La función que multiplica por su inversa <bookmark mark='r'/> devuelve ese resultado al vector inicial.""",
                                    """The matrix is invertible. <bookmark mark='i'/> The function that multiplies by its inverse <bookmark mark='r'/> takes that result back to the initial vector.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(bi), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(GrowArrow(ai[0]), FadeIn(ai[1]), run_time=0.5)
            self.play(TransformFromCopy(v0, v2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa función es la inversa de la primera, <bookmark mark='n'/> y se escribe con el exponente menos uno.""",
                                    """That function is the inverse of the first one, <bookmark mark='n'/> and it is written with the exponent minus one.""")) as tracker:
            self.wait_until_bookmark("n")
            nombres = [li[0][0:3], ai[1]]; antes = destaca(self, nombres, factor=1.2)
        self.wait(0.4)
        suelta(self, nombres, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una función y después su inversa <bookmark mark='a'/> deja cada vector como estaba. <bookmark mark='b'/> Lo mismo ocurre si aplicamos primero la inversa y después la función.""",
                                    """Applying a function and then its inverse <bookmark mark='a'/> leaves each vector as it was. <bookmark mark='b'/> The same happens if we apply the inverse first and then the function.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(T1), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(T2), run_time=0.7)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("La inversa de una función lineal", "The inverse of a linear function"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" lineal e invertible,", " linear and invertible,"), tr(" con imagen ", " with image "), r"$\EV{V}$",
                  r"$\ \Longrightarrow\ $", r"$\mifun{f^{-1}}{\EV{V}}{\EV{D}}$", tr(" lineal", " linear"),
                  tex_template=myTemplate, font_size=38).move_to([0, 2.55, 0])
        assert len(EN_[0]) == 5 and len(EN_[3]) == 1 and len(EN_[5]) == 7
        for a, b in ((0, 2), (0, 4), (3, 0), (5, 4), (5, 6)):
            EN_[a][b].set_color(COLOR_CONJ)
        T1 = formula(FINV, BA, FF, "(", VZ, ")", BC, "=", VZ, font_size=36).move_to([-3.3, 1.7, 0])     # f⁻¹(f(z)) = z
        T2 = formula(FF, BA, FINV, "(", VX, ")", BC, "=", VX, font_size=36).move_to([3.3, 1.7, 0])      # f(f⁻¹(x)) = x
        F = lambda *p: formula(*p, font_size=40)
        I0 = F(FINV, "(", VX, "+", VY, ")")                                                             # f⁻¹(x+y)
        I1 = F("=", FINV, GA, FF, BA, FINV, "(", VX, ")", BC, "+", FF, BA, FINV, "(", VY, ")", BC, GC)  # = f⁻¹(f(f⁻¹(x))+f(f⁻¹(y)))
        I2 = F("=", FINV, GA, FF, BA, FINV, "(", VX, ")", "+", FINV, "(", VY, ")", BC, GC)              # = f⁻¹(f(f⁻¹(x)+f⁻¹(y)))
        I3 = F("=", FINV, "(", VX, ")", "+", FINV, "(", VY, ")")                                        # = f⁻¹(x)+f⁻¹(y)
        IS = [I0, I1, I2, I3]
        coloca_cadena(IS, y_sup=0.7, salto=0.84, x_izq=-6.3)
        RS = rotulos(IS, [colorea(tx(r"\vect{x}=f\big(f^{-1}(\vect{x})\big)", GRAY_A, 32), {}, 15), regla(tr("$f$ es lineal", "$f$ is linear")),
                          colorea(tx(r"f^{-1}\big(f(\vect{z})\big)=\vect{z}", GRAY_A, 32), {}, 15)], 1.6)
        R2 = formula(FINV, "(", ALFA, VX, ")", "=", ALFA, FINV, "(", VX, ")", font_size=42).move_to([0, -2.85, 0])   # f⁻¹(αx) = αf⁻¹(x)
        
        with self.voiceover(text=tr("""Tomemos una función lineal e invertible, <bookmark mark='f'/> cuyos resultados llenan todo el segundo espacio. <bookmark mark='i'/> Vamos a demostrar que su inversa también es lineal.""",
                                    """Take a linear and invertible function, <bookmark mark='f'/> whose results fill the whole second space. <bookmark mark='i'/> We are going to prove that its inverse is also linear.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EN_[0:2]), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(EN_[2:4]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EN_[4:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Usaremos las dos igualdades <bookmark mark='t'/> que relacionan una función con su inversa.""",
                                    """We will use the two equalities <bookmark mark='t'/> that relate a function to its inverse.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(T1), FadeIn(T2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos de nuevo por la suma. <bookmark mark='l'/> Aplicamos la inversa a una suma de dos vectores del segundo espacio.""",
                                    """Again we start with addition. <bookmark mark='l'/> We apply the inverse to a sum of two vectors of the second space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(I0), run_time=0.6)
        self.wait(0.6)
        
        paso(self, tr("""Aplicar la inversa y después la función deja cada vector como estaba. <bookmark mark='m'/> Por eso podemos escribir así los dos sumandos.""",
                      """Applying the inverse and then the function leaves each vector as it was. <bookmark mark='m'/> That is why we can write the two terms like this."""),
             I0, I1, RS[0], fijos=[(0, 1), (1, 2), (3, 10), (5, 18)], moviles=[(2, 7), (4, 15)], usa=(T2, [T1]))
        paso(self, tr("""Como la función es distributiva respecto a la suma, <bookmark mark='m'/> podemos reunir los dos sumandos dentro de ella.""",
                      """Since the function is distributive over addition, <bookmark mark='m'/> we can gather the two terms inside it."""),
             I1, I2, RS[1], fijos=[(1, 1), (2, 2), (5, 5), (6, 6), (7, 7), (8, 8), (10, 9), (13, 10), (14, 11), (15, 12), (16, 13), (18, 15)],
             moviles=[(3, 3), (11, 3), (4, 4), (12, 4), (9, 14), (17, 14)])
        paso(self, tr("""Y aplicar la función y después su inversa también deja cada vector como estaba: <bookmark mark='m'/> podemos quitar las dos.""",
                      """And applying the function and then its inverse also leaves each vector as it was: <bookmark mark='m'/> we can remove both."""),
             I2, I3, RS[2], moviles=[(5, 1), (6, 2), (7, 3), (8, 4), (9, 5), (10, 6), (11, 7), (12, 8), (13, 9)], usa=(T1, [T2]))
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> la inversa es distributiva respecto a la suma.""",
                          """So <bookmark mark='c'/> the inverse is distributive over addition."""),
                 I0, grupo(I3, 1, 10), [I1, I2])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con pasos parecidos se demuestra <bookmark mark='e'/> que también es asociativa respecto al producto por escalares. Así que la inversa es lineal.""",
                                    """With similar steps one proves <bookmark mark='e'/> that it is also associative with respect to scalar multiplication. So the inverse is linear.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(R2), run_time=0.7)
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("El vector nulo", "The zero vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA_ = matriz(EJ_COLS, escala=0.5)
        z2, z3 = tx(vh([0, 0]), font_size=44), tx("=" + vh([0, 0, 0]), font_size=44)
        fila([MA_, z2, z3], pegados=(0,)).move_to([0, 2.05, 0])
        l2 = colorea(tx(r"\Vect{0}\in\R[2]", font_size=30), {(2, 4): COLOR_CONJ}, 4).next_to(z2, DOWN, buff=0.25)
        l3 = colorea(tx(r"\Vect{0}\in\R[3]", font_size=30), {(2, 4): COLOR_CONJ}, 4).next_to(z3[0][1:], DOWN, buff=0.25)
        l3.set_y(l2.get_y())
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" lineal", " linear"), r"$\ \Longrightarrow\ $", r"$f(\vect{0})=\vect{0}$",
                  tex_template=myTemplate, font_size=44).move_to([0, 0.5, 0])
        assert len(EN_[0]) == 5 and len(EN_[3]) == 10
        EN_[0][2].set_color(COLOR_CONJ); EN_[0][4].set_color(COLOR_CONJ)
        F = lambda *p: formula(*p, font_size=46)
        Z0 = F(FF, "(", V0, ")")                 # f(0)
        Z1 = F("=", FF, "(", Z, V0, ")")         # = f(0·0): el número cero por el vector nulo
        Z2 = F("=", Z, FF, "(", V0, ")")         # = 0 f(0)
        Z3 = F("=", V0)                          # = 0
        ZS = [Z0, Z1, Z2, Z3]
        coloca_cadena(ZS, y_sup=-0.5, salto=0.72, x_izq=-3.4)
        cero_por = lambda conj: VGroup(formula(Z, VX, "=", V0, font_size=32), regla(tr(" en ", " in ") + rf"$\EV{{{conj}}}$")).arrange(RIGHT, buff=0.15)
        RS = rotulos(ZS, [cero_por("D"), regla(tr("$f$ es lineal", "$f$ is linear")), cero_por("V")], 0.9)
        for r in (RS[0], RS[2]):
            r[1][0][-1].set_color(COLOR_CONJ)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo. <bookmark mark='e'/> Esta matriz por el vector nulo de R dos <bookmark mark='r'/> da el vector nulo de R tres.""",
                                    """Let us start with an example. <bookmark mark='e'/> This matrix times the zero vector of R two <bookmark mark='r'/> gives the zero vector of R three.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(MA_), FadeIn(z2), FadeIn(l2), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(z3), FadeIn(l3), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ocurre con todas las funciones lineales: <bookmark mark='s'/> al vector nulo del primer espacio le asignan el vector nulo del segundo. Vamos a demostrarlo.""",
                                    """It happens with every linear function: <bookmark mark='s'/> to the zero vector of the first space they assign the zero vector of the second one. Let us prove it.""")) as tracker:
            self.play(FadeIn(EN_[0:2]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(EN_[2:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por lo que la función asigna <bookmark mark='l'/> al vector nulo.""",
                                    """We start with what the function assigns <bookmark mark='l'/> to the zero vector.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(Z0), run_time=0.6)
        self.wait(0.5)
        
        paso(self, tr("""En cualquier espacio vectorial, el número cero por un vector da el vector nulo. <bookmark mark='m'/> Por eso podemos escribir el vector nulo como cero por él mismo.""",
                      """In any vector space, the number zero times a vector gives the zero vector. <bookmark mark='m'/> That is why we can write the zero vector as zero times itself."""),
             Z0, Z1, RS[0], fijos=[(0, 1), (1, 2), (2, 4), (3, 5)])
        paso(self, tr("""Como la función es asociativa respecto al producto por escalares, <bookmark mark='m'/> el número cero pasa delante de ella.""",
                      """Since the function is associative with respect to scalar multiplication, <bookmark mark='m'/> the number zero moves in front of it."""),
             Z1, Z2, RS[1], fijos=[(4, 4), (5, 5)], moviles=[(3, 1), (1, 2), (2, 3)])
        paso(self, tr("""Y el número cero por un vector del segundo espacio <bookmark mark='m'/> da el vector nulo de ese espacio.""",
                      """And the number zero times a vector of the second space <bookmark mark='m'/> gives the zero vector of that space."""),
             Z2, Z3, RS[2], moviles=[(grupo(Z2, 1, 6), 1)])
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> una función lineal asigna al vector nulo el vector nulo.""",
                          """So <bookmark mark='c'/> a linear function assigns the zero vector to the zero vector."""),
                 Z0, Z3.p[1], [Z1, Z2])
        self.wait(1.4)   # entre escenas

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una condición necesaria", "A necessary condition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" lineal", " linear"), r"$\ \Longrightarrow\ $", r"$f(\vect{0})=\vect{0}$",
                  tex_template=myTemplate, font_size=44).move_to([0, 2.45, 0])
        assert len(EN_[0]) == 5
        EN_[0][2].set_color(COLOR_CONJ); EN_[0][4].set_color(COLOR_CONJ)
        xi, xd = -3.5, 3.5
        N1 = tx(r"x\mapsto x+1", font_size=50).move_to([xi, 1.3, 0])
        N2 = tx(r"0\mapsto 1", font_size=50).move_to([xi, 0.4, 0]); assert len(N2[0]) == 4
        N3 = Tex(tr("no es lineal", "it is not linear"), font_size=38).set_color(GRAY_A).move_to([xi, -0.45, 0])
        Q1 = tx(r"x\mapsto x^2", font_size=50).move_to([xd, 1.3, 0]); assert len(Q1[0]) == 5
        Q2 = tx(r"0\mapsto 0", font_size=50).move_to([xd, 0.4, 0]); assert len(Q2[0]) == 4
        Q3 = colorea(tx(r"(1+2)^2\ne 1^2+2^2", font_size=46), {6: COLOR_ESCALAR, 7: COLOR_ESCALAR}, 13).move_to([xd, -0.45, 0])
        Q4 = Tex(tr("tampoco es lineal", "it is not linear either"), font_size=38).set_color(GRAY_A).move_to([xd, -1.3, 0])
        CN = Tex(r"$f(\vect{0})=\vect{0}$", tr(r": necesario para que $f$ sea lineal, pero no suficiente", r": necessary for $f$ to be linear, but not sufficient"),
                 tex_template=myTemplate, font_size=40).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Esta propiedad sirve para descartar funciones. Por ejemplo, <bookmark mark='e'/> la función que suma uno a cada número <bookmark mark='z'/> asigna al cero un uno, <bookmark mark='n'/> así que no es lineal.""",
                                    """This property is useful for ruling out functions. For example, <bookmark mark='e'/> the function that adds one to each number <bookmark mark='z'/> assigns one to zero, <bookmark mark='n'/> so it is not linear.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EN_), run_time=1.0)     # «esta propiedad»: el enunciado de la escena anterior
            self.wait_until_bookmark("e")
            self.play(FadeIn(N1), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(N2), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(N3), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, no basta para asegurar que una función es lineal. <bookmark mark='q'/> La función que eleva cada número al cuadrado <bookmark mark='z'/> asigna cero al cero, <bookmark mark='d'/> pero no es distributiva respecto a la suma: <bookmark mark='n'/> tampoco es lineal.""",
                                    """However, it is not enough to make sure that a function is linear. <bookmark mark='q'/> The function that squares each number <bookmark mark='z'/> assigns zero to zero, <bookmark mark='d'/> but it is not distributive over addition: <bookmark mark='n'/> it is not linear either.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(Q1), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(Q2), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(Q3), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Q4), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='c'/> asignar el vector nulo al vector nulo es necesario para que una función sea lineal, pero no es suficiente.""",
                                    """So <bookmark mark='c'/> assigning the zero vector to the zero vector is necessary for a function to be linear, but it is not sufficient.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(CN), run_time=0.7)
        self.wait(2.0)   # antes del resumen

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        IMP = r"$\ \Longrightarrow\ $"
        R1 = Tex(r"$f$", tr(" y ", " and "), r"$g$", tr(" lineales", " linear"), IMP, r"$[g\circ f]$", tr(" lineal", " linear"),
                 tex_template=myTemplate, font_size=46)
        R2 = Tex(r"$f$", tr(" lineal e invertible", " linear and invertible"), IMP, r"$f^{-1}$", tr(" lineal", " linear"),
                 tex_template=myTemplate, font_size=46)
        R3 = Tex(r"$f$", tr(" lineal", " linear"), IMP, r"$f(\vect{0})=\vect{0}$", tex_template=myTemplate, font_size=46)
        for r, k, y in ((R1, 4, 1.6), (R2, 2, 0.2), (R3, 2, -1.2)):      # las flechas de implicación, en columna
            r.shift(np.array([-0.6, y, 0]) - r[k].get_center())
        nota = Tex(tr(r"(si la imagen de $f$ es todo el segundo espacio)", r"(if the image of $f$ is the whole second space)"),
                   tex_template=myTemplate, font_size=30).set_color(GRAY_B)
        nota.next_to(R2, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> La composición de dos funciones lineales es lineal. <bookmark mark='b'/> La inversa de una función lineal e invertible también lo es. <bookmark mark='c'/> Y toda función lineal asigna al vector nulo el vector nulo.""",
                                    """Let us sum up. <bookmark mark='a'/> The composition of two linear functions is linear. <bookmark mark='b'/> The inverse of a linear and invertible function is linear too. <bookmark mark='c'/> And every linear function assigns the zero vector to the zero vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(R1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(R2), FadeIn(nota), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(R3), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo empieza la lección siete: escribiremos un sistema de ecuaciones lineales con una matriz y dos vectores.""",
                                    """The next video begins lecture seven: we will write a system of linear equations with a matrix and two vectors.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L06_V06_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L06_V06_E01_Arranque(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        t1 = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(r" es \textbf{lineal} si", r" is \textbf{linear} if"),
                 tex_template=myTemplate, font_size=44).move_to([0, 1.55, 0])
        assert len(t1[0]) == 5
        t1[0][2].set_color(COLOR_CONJ); t1[0][4].set_color(COLOR_CONJ)
        P1, P2 = definicion(-2.6, 0.2, -1.4)
        n1 = nombre(tr("distributiva respecto a la suma", "distributive over addition"))
        n1.move_to([1.5, P1[0][10].get_y(), 0], aligned_edge=LEFT)
        n2 = VGroup(nombre(tr("asociativa respecto al", "associative with respect to")),
                    nombre(tr("producto por escalares", "scalar multiplication"))).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        n2.move_to([1.5, P2[0][7].get_y(), 0], aligned_edge=LEFT)
        
        with self.voiceover(text=tr("""En este vídeo veremos tres propiedades de las funciones lineales. Hablaremos de la composición de dos funciones, de la función inversa, y de lo que una función lineal asigna al vector nulo.""",
                                    """In this video we will see three properties of linear functions. We will talk about the composition of two functions, about the inverse function, and about what a linear function assigns to the zero vector.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Recordemos que una función entre dos espacios vectoriales <bookmark mark='f'/> es lineal <bookmark mark='a'/> si es distributiva respecto a la suma, <bookmark mark='b'/> y asociativa respecto al producto por escalares.""",
                                    """Recall that a function between two vector spaces <bookmark mark='f'/> is linear <bookmark mark='a'/> if it is distributive over addition, <bookmark mark='b'/> and associative with respect to scalar multiplication.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(t1), run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(P1), FadeIn(n1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(P2), FadeIn(n2), run_time=0.6)
        self.wait(1.4)   # entre escenas

class L06_V06_E02_Componer(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Componer dos funciones", "Composing two functions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MB_, MA_ = matriz(CB_COLS, escala=0.5), matriz(CA_COLS, escala=0.5)
        lf = colorea(tx(r"f(\Vect{x})=\MV{B}{x}", font_size=42), {2: COLOR_V1, 5: COLOR_MB, 6: COLOR_V1}, 7)
        eB = colorea(tx(r"\Mat{B}=", font_size=42), {0: COLOR_MB}, 2)
        lg = colorea(tx(r"g(\Vect{y})=\MV{A}{y}", font_size=42), {2: COLOR_V2, 5: COLOR_MA, 6: COLOR_V2}, 7)
        eA = colorea(tx(r"\Mat{A}=", font_size=42), {0: COLOR_MA}, 2)
        bf = fila([lf, eB, MB_], pegados=(1,), buff=0.55).move_to([-3.7, 1.95, 0])
        bg = fila([lg, eA, MA_], pegados=(1,), buff=0.55).move_to([3.5, 1.95, 0])
        v0, v1, v2 = [tx(vh(v), font_size=44) for v in (CX, CFX, CGX)]
        v0.move_to([-4.4, 0.1, 0]); v1.move_to([0, 0.1, 0]); v2.move_to([4.4, 0.1, 0])
        af, ag = flecha_fun(v0, v1, tx("f", font_size=40)), flecha_fun(v1, v2, tx("g", font_size=40))
        esp = [tx(t, COLOR_CONJ, 36).next_to(v, DOWN, buff=0.22) for t, v in ((r"\R[2]", v0), (r"\R[3]", v1), (r"\R[2]", v2))]
        arco = CurvedArrow(v0.get_bottom() + 0.95*DOWN, v2.get_bottom() + 0.95*DOWN, angle=PI/4, color=GRAY_B, stroke_width=4, tip_length=0.22)
        r_arco = tx(r"g\circ f", font_size=40).move_to([0, arco.get_bottom()[1] + 0.55, 0])
        xc = vn("x", COLOR_V1)
        C = formula(CA, GG, CIRC, FF, CC, "(", xc, ")", "=", GG, BA, FF, "(", xc, ")", BC,
                    "=", mt("A", COLOR_MA), "(", mt("B", COLOR_MB), xc, ")", "=", mt("A", COLOR_MA), mt("B", COLOR_MB), xc,
                    font_size=44).move_to([0, -2.75, 0])
        # piezas de C: 0-4 [g∘f], 5-7 (x), 8 =, 9 g, 10 (, 11 f, 12-14 (x), 15 ), 16 =, 17 A, 18 (, 19 B, 20 x, 21 ), 22 =, 23 A, 24 B, 25 x
        
        with self.voiceover(text=tr("""Componer dos funciones es aplicar una de ellas, y después aplicar la otra al resultado. Veámoslo en este ejemplo.""",
                                    """Composing two functions means applying one of them, and then applying the other one to the result. Let us see it in this example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La primera función <bookmark mark='f'/> multiplica cada vector de R dos por esta matriz, <bookmark mark='g'/> y la segunda multiplica cada vector de R tres por esta otra.""",
                                    """The first function <bookmark mark='f'/> multiplies each vector of R two by this matrix, <bookmark mark='g'/> and the second one multiplies each vector of R three by this other matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(bf), run_time=0.7)
            self.wait_until_bookmark("g")
            self.play(FadeIn(bg), run_time=0.7)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Tomemos <bookmark mark='x'/> este vector. La primera función <bookmark mark='a'/> le asigna este vector de R tres, <bookmark mark='b'/> y la segunda asigna a ese resultado este vector de R dos.""",
                                    """Take <bookmark mark='x'/> this vector. The first function <bookmark mark='a'/> assigns to it this vector of R three, <bookmark mark='b'/> and the second one assigns to that result this vector of R two.""")) as tracker:
            self.wait_until_bookmark("x")
            self.play(FadeIn(v0), FadeIn(esp[0]), run_time=0.5)
            self.wait_until_bookmark("a")
            self.play(GrowArrow(af[0]), FadeIn(af[1]), run_time=0.5)
            self.play(FadeIn(v1), FadeIn(esp[1]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(GrowArrow(ag[0]), FadeIn(ag[1]), run_time=0.5)
            self.play(FadeIn(v2), FadeIn(esp[2]), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La función que da los dos pasos seguidos <bookmark mark='c'/> se llama composición de las dos, <bookmark mark='n'/> y se escribe con un círculo entre sus letras.""",
                                    """The function that takes the two steps in a row <bookmark mark='c'/> is called the composition of the two, <bookmark mark='n'/> and it is written with a small circle between their letters.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(Create(arco), run_time=0.9)
            self.wait_until_bookmark("n")
            self.play(FadeIn(r_arco), *[FadeIn(C.p[k]) for k in range(0, 8)], run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La función que se aplica primero se escribe a la derecha: <bookmark mark='d'/> es la que queda junto al vector.""",
                                    """The function that is applied first is written on the right: <bookmark mark='d'/> it is the one next to the vector.""")) as tracker:
            primera = [C.p[3]]; antes = destaca(self, primera, factor=1.4)      # la f de dentro de los corchetes
            self.wait_until_bookmark("d")
            suelta(self, primera, antes)
            self.play(FadeIn(C.p[8]), TransformFromCopy(C.p[1], C.p[9]), FadeIn(C.p[10]), TransformFromCopy(C.p[3], C.p[11]),
                      *[TransformFromCopy(C.p[a], C.p[b]) for a, b in ((5, 12), (6, 13), (7, 14))], FadeIn(C.p[15]), run_time=1.1)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En este ejemplo, componer es multiplicar por una matriz <bookmark mark='a'/> y después por la otra. <bookmark mark='p'/> Eso es multiplicar por el producto de las dos matrices.""",
                                    """In this example, composing means multiplying by one matrix <bookmark mark='a'/> and then by the other one. <bookmark mark='p'/> That is the same as multiplying by the product of the two matrices.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(*[FadeIn(C.p[k]) for k in range(16, 22)], run_time=0.7)
            self.wait_until_bookmark("p")
            self.play(FadeIn(C.p[22]), *[TransformFromCopy(C.p[a], C.p[b]) for a, b in ((17, 23), (19, 24), (20, 25))], run_time=0.9)
        entera(self, C)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así que esta composición vuelve a ser una función lineal.""",
                                    """So this composition is again a linear function.""")) as tracker:
            pass
        self.wait(1.4)   # entre escenas

class L06_V06_E03_ComposicionLineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La composición de funciones lineales", "The composition of linear functions"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" y ", " and "), r"$\mifun{g}{\EV{V}}{\EV{W}}$", tr(" lineales", " linear"),
                  r"$\ \Longrightarrow\ $", r"$\mifun{[g\circ f]}{\EV{D}}{\EV{W}}$", tr(" lineal", " linear"),
                  tex_template=myTemplate, font_size=40).move_to([0, 2.5, 0])
        assert len(EN_[0]) == 5 and len(EN_[2]) == 5 and len(EN_[5]) == 9
        for a, b in ((0, 2), (0, 4), (2, 2), (2, 4), (5, 6), (5, 8)):
            EN_[a][b].set_color(COLOR_CONJ)
        F = lambda *p: formula(*p, font_size=42)
        # cadena de la suma (piezas numeradas desde 0)
        L0 = F(CA, GG, CIRC, FF, CC, "(", VX, "+", VY, ")")                                         # [g∘f](x+y)
        L1 = F("=", GG, BA, FF, "(", VX, "+", VY, ")", BC)                                          # = g(f(x+y))
        L2 = F("=", GG, BA, FF, "(", VX, ")", "+", FF, "(", VY, ")", BC)                            # = g(f(x)+f(y))
        L3 = F("=", GG, BA, FF, "(", VX, ")", BC, "+", GG, BA, FF, "(", VY, ")", BC)                # = g(f(x))+g(f(y))
        L4 = F("=", CA, GG, CIRC, FF, CC, "(", VX, ")", "+", CA, GG, CIRC, FF, CC, "(", VY, ")")    # = [g∘f](x)+[g∘f](y)
        LS = [L0, L1, L2, L3, L4]
        coloca_cadena(LS, y_sup=1.45, salto=0.74, x_izq=-5.9)
        textos = lambda: [regla(tr("definición de composición", "definition of composition")), regla(tr("$f$ es lineal", "$f$ is linear")),
                          regla(tr("$g$ es lineal", "$g$ is linear")), regla(tr("definición de composición", "definition of composition"))]
        RS = rotulos(LS, textos(), 1.7)
        # cadena del producto por un escalar
        M0 = F(CA, GG, CIRC, FF, CC, "(", ALFA, VX, ")")                    # [g∘f](αx)
        M1 = F("=", GG, BA, FF, "(", ALFA, VX, ")", BC)                     # = g(f(αx))
        M2 = F("=", GG, BA, ALFA, FF, "(", VX, ")", BC)                     # = g(αf(x))
        M3 = F("=", ALFA, GG, BA, FF, "(", VX, ")", BC)                     # = αg(f(x))
        M4 = F("=", ALFA, CA, GG, CIRC, FF, CC, "(", VX, ")")               # = α[g∘f](x)
        MS = [M0, M1, M2, M3, M4]
        coloca_cadena(MS, y_sup=1.45, salto=0.74, x_izq=-5.9)
        RM = rotulos(MS, textos(), 1.7)
        
        with self.voiceover(text=tr("""Tomemos dos funciones lineales. <bookmark mark='f'/> La primera va de un espacio vectorial a otro, <bookmark mark='g'/> y la segunda va de ese segundo espacio a un tercero. <bookmark mark='c'/> Vamos a demostrar que su composición también es lineal.""",
                                    """Take two linear functions. <bookmark mark='f'/> The first one goes from one vector space to another, <bookmark mark='g'/> and the second one goes from that second space to a third one. <bookmark mark='c'/> We are going to prove that their composition is also linear.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(EN_[0]), run_time=0.5)
            self.wait_until_bookmark("g")
            self.play(FadeIn(EN_[1:4]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(EN_[4:]), run_time=0.6)
        self.wait(0.9)
        
        with self.voiceover(text=tr("""Empezamos por la suma. <bookmark mark='l'/> Aplicamos la composición a una suma de dos vectores del primer espacio.""",
                                    """We start with addition. <bookmark mark='l'/> We apply the composition to a sum of two vectors of the first space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(L0), run_time=0.6)
        self.wait(0.6)
        
        paso(self, tr("""Por la definición de composición, <bookmark mark='m'/> aplicamos la primera función a la suma, y la segunda a su resultado.""",
                      """By the definition of composition, <bookmark mark='m'/> we apply the first function to the sum, and the second one to its result."""),
             L0, L1, RS[0], fijos=[(5, 4), (6, 5), (7, 6), (8, 7), (9, 8)], moviles=[(1, 1), (3, 3)])
        paso(self, tr("""Como la primera función es distributiva respecto a la suma, <bookmark mark='m'/> podemos distribuirla entre los dos sumandos.""",
                      """Since the first function is distributive over addition, <bookmark mark='m'/> we can distribute it over the two terms."""),
             L1, L2, RS[1], fijos=[(1, 1), (2, 2), (5, 5), (6, 7), (7, 10), (9, 12)],
             moviles=[(3, 3), (3, 8), (4, 4), (4, 9), (8, 6), (8, 11)])
        paso(self, tr("""La segunda función también es distributiva, <bookmark mark='m'/> y la distribuimos entre sus dos sumandos.""",
                      """The second function is also distributive, <bookmark mark='m'/> and we distribute it over its two terms."""),
             L2, L3, RS[2], fijos=[(3, 3), (4, 4), (5, 5), (6, 6), (7, 8), (8, 11), (9, 12), (10, 13), (11, 14)],
             moviles=[(1, 1), (1, 9), (2, 2), (2, 10), (12, 7), (12, 15)])
        paso(self, tr("""Y por la definición de composición, <bookmark mark='m'/> cada sumando es la composición aplicada a uno de los vectores.""",
                      """And by the definition of composition, <bookmark mark='m'/> each term is the composition applied to one of the vectors."""),
             L3, L4, RS[3], fijos=[(5, 7), (8, 9), (13, 16)],
             moviles=[(1, 2), (3, 4), (4, 6), (6, 8), (9, 11), (11, 13), (12, 15), (14, 17)])
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> la composición es distributiva respecto a la suma.""",
                          """So <bookmark mark='c'/> the composition is distributive over addition."""),
                 L0, grupo(L4, 1, 18), [L1, L2, L3])
        self.wait(0.5)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $[g\circ f](\alpha\vect{x})=\alpha\,[g\circ f](\vect{x})$.",
                                             r"Prove that $[g\circ f](\alpha\vect{x})=\alpha\,[g\circ f](\vect{x})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la composición también es asociativa respecto al producto por escalares.",
                                                 "Pause the video and try to prove that the composition is also associative with respect to scalar multiplication."))
        
        # se retira la cadena de la suma (no todo: quedan la cabecera, el enunciado y la marca de autoría)
        self.play(*[FadeOut(m) for m in (*LS, *RS)], run_time=0.6)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='l'/> Aplicamos la composición al producto de un vector por un escalar.""",
                                    """The steps are similar. <bookmark mark='l'/> We apply the composition to the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(M0), run_time=0.6)
        self.wait(0.5)
        
        paso(self, tr("""Por la definición de composición <bookmark mark='m'/> aplicamos una función y después la otra.""",
                      """By the definition of composition <bookmark mark='m'/> we apply one function and then the other one."""),
             M0, M1, RM[0], fijos=[(5, 4), (6, 5), (7, 6), (8, 7)], moviles=[(1, 1), (3, 3)], espera=0.6)
        paso(self, tr("""Como la primera función es asociativa respecto al producto por escalares, <bookmark mark='m'/> el escalar pasa delante de ella.""",
                      """Since the first function is associative with respect to scalar multiplication, <bookmark mark='m'/> the scalar moves in front of it."""),
             M1, M2, RM[1], fijos=[(1, 1), (2, 2), (6, 6), (7, 7), (8, 8)], moviles=[(5, 3), (3, 4), (4, 5)], espera=0.6)
        paso(self, tr("""La segunda función también lo es, <bookmark mark='m'/> y el escalar pasa delante de las dos.""",
                      """So is the second function, <bookmark mark='m'/> and the scalar moves in front of both."""),
             M2, M3, RM[2], fijos=[(4, 4), (5, 5), (6, 6), (7, 7), (8, 8)], moviles=[(3, 1), (1, 2), (2, 3)], espera=0.6)
        paso(self, tr("""Y por la definición de composición <bookmark mark='m'/> llegamos al escalar por la composición.""",
                      """And by the definition of composition <bookmark mark='m'/> we reach the scalar times the composition."""),
             M3, M4, RM[3], fijos=[(1, 1), (6, 8)], moviles=[(2, 3), (4, 5), (5, 7), (7, 9)], espera=0.6)
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> la composición también es asociativa respecto al producto por escalares, y por tanto es lineal.""",
                          """So <bookmark mark='c'/> the composition is also associative with respect to scalar multiplication, and therefore it is linear."""),
                 M0, grupo(M4, 1, 10), [M1, M2, M3])
        self.wait(1.4)   # entre escenas

class L06_V06_E04_Inversa(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La función inversa", "The inverse function"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA_, MI_ = matriz(IA_COLS, escala=0.5), matriz(IAI_COLS, escala=0.5, h_buff=1.2)
        lf = colorea(tx(r"f(\Vect{x})=\MV{A}{x}", font_size=42), {2: COLOR_V1, 5: COLOR_MA, 6: COLOR_V1}, 7)
        eA = colorea(tx(r"\Mat{A}=", font_size=42), {0: COLOR_MA}, 2)
        li = colorea(tx(r"f^{-1}(\Vect{y})=\InvMat{A}\Vect{y}", font_size=42), {4: COLOR_V2, (7, 10): COLOR_MA, 10: COLOR_V2}, 11)
        eI = colorea(tx(r"\InvMat{A}=", font_size=42), {(0, 3): COLOR_MA}, 4)
        bf = fila([lf, eA, MA_], pegados=(1,), buff=0.55).move_to([-3.7, 1.95, 0])
        bi = fila([li, eI, MI_], pegados=(1,), buff=0.55).move_to([3.3, 1.95, 0])
        v0, v1, v2 = [tx(vh(v), font_size=44) for v in (IX, IFX, IX)]
        v0.move_to([-4.4, 0.2, 0]); v1.move_to([0, 0.2, 0]); v2.move_to([4.4, 0.2, 0])
        af, ai = flecha_fun(v0, v1, tx("f", font_size=40)), flecha_fun(v1, v2, tx("f^{-1}", font_size=40))
        T1 = formula(FINV, BA, FF, "(", VZ, ")", BC, "=", VZ, font_size=46).move_to([-3.3, -1.7, 0])     # f⁻¹(f(z)) = z
        T2 = formula(FF, BA, FINV, "(", VX, ")", BC, "=", VX, font_size=46).move_to([3.3, -1.7, 0])      # f(f⁻¹(x)) = x
        
        with self.voiceover(text=tr("""Invertir una función es deshacer lo que hace. Veámoslo en otro ejemplo.""",
                                    """Inverting a function means undoing what it does. Let us see it in another example.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Esta función <bookmark mark='f'/> multiplica cada vector por esta matriz. <bookmark mark='x'/> A este vector <bookmark mark='y'/> le asigna este otro.""",
                                    """This function <bookmark mark='f'/> multiplies each vector by this matrix. <bookmark mark='x'/> To this vector <bookmark mark='y'/> it assigns this other one.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(FadeIn(bf), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(v0), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(GrowArrow(af[0]), FadeIn(af[1]), run_time=0.5)
            self.play(FadeIn(v1), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La matriz es invertible. <bookmark mark='i'/> La función que multiplica por su inversa <bookmark mark='r'/> devuelve ese resultado al vector inicial.""",
                                    """The matrix is invertible. <bookmark mark='i'/> The function that multiplies by its inverse <bookmark mark='r'/> takes that result back to the initial vector.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeIn(bi), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(GrowArrow(ai[0]), FadeIn(ai[1]), run_time=0.5)
            self.play(TransformFromCopy(v0, v2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Esa función es la inversa de la primera, <bookmark mark='n'/> y se escribe con el exponente menos uno.""",
                                    """That function is the inverse of the first one, <bookmark mark='n'/> and it is written with the exponent minus one.""")) as tracker:
            self.wait_until_bookmark("n")
            nombres = [li[0][0:3], ai[1]]; antes = destaca(self, nombres, factor=1.2)
        self.wait(0.4)
        suelta(self, nombres, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Aplicar una función y después su inversa <bookmark mark='a'/> deja cada vector como estaba. <bookmark mark='b'/> Lo mismo ocurre si aplicamos primero la inversa y después la función.""",
                                    """Applying a function and then its inverse <bookmark mark='a'/> leaves each vector as it was. <bookmark mark='b'/> The same happens if we apply the inverse first and then the function.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(T1), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(T2), run_time=0.7)
        self.wait(1.4)   # entre escenas

class L06_V06_E05_InversaLineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("La inversa de una función lineal", "The inverse of a linear function"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" lineal e invertible,", " linear and invertible,"), tr(" con imagen ", " with image "), r"$\EV{V}$",
                  r"$\ \Longrightarrow\ $", r"$\mifun{f^{-1}}{\EV{V}}{\EV{D}}$", tr(" lineal", " linear"),
                  tex_template=myTemplate, font_size=38).move_to([0, 2.55, 0])
        assert len(EN_[0]) == 5 and len(EN_[3]) == 1 and len(EN_[5]) == 7
        for a, b in ((0, 2), (0, 4), (3, 0), (5, 4), (5, 6)):
            EN_[a][b].set_color(COLOR_CONJ)
        T1 = formula(FINV, BA, FF, "(", VZ, ")", BC, "=", VZ, font_size=36).move_to([-3.3, 1.7, 0])     # f⁻¹(f(z)) = z
        T2 = formula(FF, BA, FINV, "(", VX, ")", BC, "=", VX, font_size=36).move_to([3.3, 1.7, 0])      # f(f⁻¹(x)) = x
        F = lambda *p: formula(*p, font_size=40)
        I0 = F(FINV, "(", VX, "+", VY, ")")                                                             # f⁻¹(x+y)
        I1 = F("=", FINV, GA, FF, BA, FINV, "(", VX, ")", BC, "+", FF, BA, FINV, "(", VY, ")", BC, GC)  # = f⁻¹(f(f⁻¹(x))+f(f⁻¹(y)))
        I2 = F("=", FINV, GA, FF, BA, FINV, "(", VX, ")", "+", FINV, "(", VY, ")", BC, GC)              # = f⁻¹(f(f⁻¹(x)+f⁻¹(y)))
        I3 = F("=", FINV, "(", VX, ")", "+", FINV, "(", VY, ")")                                        # = f⁻¹(x)+f⁻¹(y)
        IS = [I0, I1, I2, I3]
        coloca_cadena(IS, y_sup=0.7, salto=0.84, x_izq=-6.3)
        RS = rotulos(IS, [colorea(tx(r"\vect{x}=f\big(f^{-1}(\vect{x})\big)", GRAY_A, 32), {}, 15), regla(tr("$f$ es lineal", "$f$ is linear")),
                          colorea(tx(r"f^{-1}\big(f(\vect{z})\big)=\vect{z}", GRAY_A, 32), {}, 15)], 1.6)
        R2 = formula(FINV, "(", ALFA, VX, ")", "=", ALFA, FINV, "(", VX, ")", font_size=42).move_to([0, -2.85, 0])   # f⁻¹(αx) = αf⁻¹(x)
        
        with self.voiceover(text=tr("""Tomemos una función lineal e invertible, <bookmark mark='f'/> cuyos resultados llenan todo el segundo espacio. <bookmark mark='i'/> Vamos a demostrar que su inversa también es lineal.""",
                                    """Take a linear and invertible function, <bookmark mark='f'/> whose results fill the whole second space. <bookmark mark='i'/> We are going to prove that its inverse is also linear.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EN_[0:2]), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(EN_[2:4]), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(EN_[4:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Usaremos las dos igualdades <bookmark mark='t'/> que relacionan una función con su inversa.""",
                                    """We will use the two equalities <bookmark mark='t'/> that relate a function to its inverse.""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(T1), FadeIn(T2), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos de nuevo por la suma. <bookmark mark='l'/> Aplicamos la inversa a una suma de dos vectores del segundo espacio.""",
                                    """Again we start with addition. <bookmark mark='l'/> We apply the inverse to a sum of two vectors of the second space.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(I0), run_time=0.6)
        self.wait(0.6)
        
        paso(self, tr("""Aplicar la inversa y después la función deja cada vector como estaba. <bookmark mark='m'/> Por eso podemos escribir así los dos sumandos.""",
                      """Applying the inverse and then the function leaves each vector as it was. <bookmark mark='m'/> That is why we can write the two terms like this."""),
             I0, I1, RS[0], fijos=[(0, 1), (1, 2), (3, 10), (5, 18)], moviles=[(2, 7), (4, 15)], usa=(T2, [T1]))
        paso(self, tr("""Como la función es distributiva respecto a la suma, <bookmark mark='m'/> podemos reunir los dos sumandos dentro de ella.""",
                      """Since the function is distributive over addition, <bookmark mark='m'/> we can gather the two terms inside it."""),
             I1, I2, RS[1], fijos=[(1, 1), (2, 2), (5, 5), (6, 6), (7, 7), (8, 8), (10, 9), (13, 10), (14, 11), (15, 12), (16, 13), (18, 15)],
             moviles=[(3, 3), (11, 3), (4, 4), (12, 4), (9, 14), (17, 14)])
        paso(self, tr("""Y aplicar la función y después su inversa también deja cada vector como estaba: <bookmark mark='m'/> podemos quitar las dos.""",
                      """And applying the function and then its inverse also leaves each vector as it was: <bookmark mark='m'/> we can remove both."""),
             I2, I3, RS[2], moviles=[(5, 1), (6, 2), (7, 3), (8, 4), (9, 5), (10, 6), (11, 7), (12, 8), (13, 9)], usa=(T1, [T2]))
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> la inversa es distributiva respecto a la suma.""",
                          """So <bookmark mark='c'/> the inverse is distributive over addition."""),
                 I0, grupo(I3, 1, 10), [I1, I2])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Con pasos parecidos se demuestra <bookmark mark='e'/> que también es asociativa respecto al producto por escalares. Así que la inversa es lineal.""",
                                    """With similar steps one proves <bookmark mark='e'/> that it is also associative with respect to scalar multiplication. So the inverse is linear.""")) as tracker:
            self.wait_until_bookmark("e")
            self.play(FadeIn(R2), run_time=0.7)
        self.wait(1.4)   # entre escenas

class L06_V06_E06_VectorNulo(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("El vector nulo", "The zero vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        MA_ = matriz(EJ_COLS, escala=0.5)
        z2, z3 = tx(vh([0, 0]), font_size=44), tx("=" + vh([0, 0, 0]), font_size=44)
        fila([MA_, z2, z3], pegados=(0,)).move_to([0, 2.05, 0])
        l2 = colorea(tx(r"\Vect{0}\in\R[2]", font_size=30), {(2, 4): COLOR_CONJ}, 4).next_to(z2, DOWN, buff=0.25)
        l3 = colorea(tx(r"\Vect{0}\in\R[3]", font_size=30), {(2, 4): COLOR_CONJ}, 4).next_to(z3[0][1:], DOWN, buff=0.25)
        l3.set_y(l2.get_y())
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" lineal", " linear"), r"$\ \Longrightarrow\ $", r"$f(\vect{0})=\vect{0}$",
                  tex_template=myTemplate, font_size=44).move_to([0, 0.5, 0])
        assert len(EN_[0]) == 5 and len(EN_[3]) == 10
        EN_[0][2].set_color(COLOR_CONJ); EN_[0][4].set_color(COLOR_CONJ)
        F = lambda *p: formula(*p, font_size=46)
        Z0 = F(FF, "(", V0, ")")                 # f(0)
        Z1 = F("=", FF, "(", Z, V0, ")")         # = f(0·0): el número cero por el vector nulo
        Z2 = F("=", Z, FF, "(", V0, ")")         # = 0 f(0)
        Z3 = F("=", V0)                          # = 0
        ZS = [Z0, Z1, Z2, Z3]
        coloca_cadena(ZS, y_sup=-0.5, salto=0.72, x_izq=-3.4)
        cero_por = lambda conj: VGroup(formula(Z, VX, "=", V0, font_size=32), regla(tr(" en ", " in ") + rf"$\EV{{{conj}}}$")).arrange(RIGHT, buff=0.15)
        RS = rotulos(ZS, [cero_por("D"), regla(tr("$f$ es lineal", "$f$ is linear")), cero_por("V")], 0.9)
        for r in (RS[0], RS[2]):
            r[1][0][-1].set_color(COLOR_CONJ)
        
        with self.voiceover(text=tr("""Empecemos con un ejemplo. <bookmark mark='e'/> Esta matriz por el vector nulo de R dos <bookmark mark='r'/> da el vector nulo de R tres.""",
                                    """Let us start with an example. <bookmark mark='e'/> This matrix times the zero vector of R two <bookmark mark='r'/> gives the zero vector of R three.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(MA_), FadeIn(z2), FadeIn(l2), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(z3), FadeIn(l3), run_time=0.7)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ocurre con todas las funciones lineales: <bookmark mark='s'/> al vector nulo del primer espacio le asignan el vector nulo del segundo. Vamos a demostrarlo.""",
                                    """It happens with every linear function: <bookmark mark='s'/> to the zero vector of the first space they assign the zero vector of the second one. Let us prove it.""")) as tracker:
            self.play(FadeIn(EN_[0:2]), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(EN_[2:]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Empezamos por lo que la función asigna <bookmark mark='l'/> al vector nulo.""",
                                    """We start with what the function assigns <bookmark mark='l'/> to the zero vector.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(Z0), run_time=0.6)
        self.wait(0.5)
        
        paso(self, tr("""En cualquier espacio vectorial, el número cero por un vector da el vector nulo. <bookmark mark='m'/> Por eso podemos escribir el vector nulo como cero por él mismo.""",
                      """In any vector space, the number zero times a vector gives the zero vector. <bookmark mark='m'/> That is why we can write the zero vector as zero times itself."""),
             Z0, Z1, RS[0], fijos=[(0, 1), (1, 2), (2, 4), (3, 5)])
        paso(self, tr("""Como la función es asociativa respecto al producto por escalares, <bookmark mark='m'/> el número cero pasa delante de ella.""",
                      """Since the function is associative with respect to scalar multiplication, <bookmark mark='m'/> the number zero moves in front of it."""),
             Z1, Z2, RS[1], fijos=[(4, 4), (5, 5)], moviles=[(3, 1), (1, 2), (2, 3)])
        paso(self, tr("""Y el número cero por un vector del segundo espacio <bookmark mark='m'/> da el vector nulo de ese espacio.""",
                      """And the number zero times a vector of the second space <bookmark mark='m'/> gives the zero vector of that space."""),
             Z2, Z3, RS[2], moviles=[(grupo(Z2, 1, 6), 1)])
        
        extremos(self, tr("""Así pues, <bookmark mark='c'/> una función lineal asigna al vector nulo el vector nulo.""",
                          """So <bookmark mark='c'/> a linear function assigns the zero vector to the zero vector."""),
                 Z0, Z3.p[1], [Z1, Z2])
        self.wait(1.4)   # entre escenas

class L06_V06_E07_Necesaria(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una condición necesaria", "A necessary condition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        EN_ = Tex(r"$\mifun{f}{\EV{D}}{\EV{V}}$", tr(" lineal", " linear"), r"$\ \Longrightarrow\ $", r"$f(\vect{0})=\vect{0}$",
                  tex_template=myTemplate, font_size=44).move_to([0, 2.45, 0])
        assert len(EN_[0]) == 5
        EN_[0][2].set_color(COLOR_CONJ); EN_[0][4].set_color(COLOR_CONJ)
        xi, xd = -3.5, 3.5
        N1 = tx(r"x\mapsto x+1", font_size=50).move_to([xi, 1.3, 0])
        N2 = tx(r"0\mapsto 1", font_size=50).move_to([xi, 0.4, 0]); assert len(N2[0]) == 4
        N3 = Tex(tr("no es lineal", "it is not linear"), font_size=38).set_color(GRAY_A).move_to([xi, -0.45, 0])
        Q1 = tx(r"x\mapsto x^2", font_size=50).move_to([xd, 1.3, 0]); assert len(Q1[0]) == 5
        Q2 = tx(r"0\mapsto 0", font_size=50).move_to([xd, 0.4, 0]); assert len(Q2[0]) == 4
        Q3 = colorea(tx(r"(1+2)^2\ne 1^2+2^2", font_size=46), {6: COLOR_ESCALAR, 7: COLOR_ESCALAR}, 13).move_to([xd, -0.45, 0])
        Q4 = Tex(tr("tampoco es lineal", "it is not linear either"), font_size=38).set_color(GRAY_A).move_to([xd, -1.3, 0])
        CN = Tex(r"$f(\vect{0})=\vect{0}$", tr(r": necesario para que $f$ sea lineal, pero no suficiente", r": necessary for $f$ to be linear, but not sufficient"),
                 tex_template=myTemplate, font_size=40).move_to([0, -2.6, 0])
        
        with self.voiceover(text=tr("""Esta propiedad sirve para descartar funciones. Por ejemplo, <bookmark mark='e'/> la función que suma uno a cada número <bookmark mark='z'/> asigna al cero un uno, <bookmark mark='n'/> así que no es lineal.""",
                                    """This property is useful for ruling out functions. For example, <bookmark mark='e'/> the function that adds one to each number <bookmark mark='z'/> assigns one to zero, <bookmark mark='n'/> so it is not linear.""")) as tracker:
            self.play(Write(cabecera), FadeIn(EN_), run_time=1.0)     # «esta propiedad»: el enunciado de la escena anterior
            self.wait_until_bookmark("e")
            self.play(FadeIn(N1), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(N2), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(N3), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En cambio, no basta para asegurar que una función es lineal. <bookmark mark='q'/> La función que eleva cada número al cuadrado <bookmark mark='z'/> asigna cero al cero, <bookmark mark='d'/> pero no es distributiva respecto a la suma: <bookmark mark='n'/> tampoco es lineal.""",
                                    """However, it is not enough to make sure that a function is linear. <bookmark mark='q'/> The function that squares each number <bookmark mark='z'/> assigns zero to zero, <bookmark mark='d'/> but it is not distributive over addition: <bookmark mark='n'/> it is not linear either.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(Q1), run_time=0.6)
            self.wait_until_bookmark("z")
            self.play(FadeIn(Q2), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(Q3), run_time=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(Q4), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, <bookmark mark='c'/> asignar el vector nulo al vector nulo es necesario para que una función sea lineal, pero no es suficiente.""",
                                    """So <bookmark mark='c'/> assigning the zero vector to the zero vector is necessary for a function to be linear, but it is not sufficient.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(CN), run_time=0.7)
        self.wait(2.0)   # antes del resumen

class L06_V06_E08_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        IMP = r"$\ \Longrightarrow\ $"
        R1 = Tex(r"$f$", tr(" y ", " and "), r"$g$", tr(" lineales", " linear"), IMP, r"$[g\circ f]$", tr(" lineal", " linear"),
                 tex_template=myTemplate, font_size=46)
        R2 = Tex(r"$f$", tr(" lineal e invertible", " linear and invertible"), IMP, r"$f^{-1}$", tr(" lineal", " linear"),
                 tex_template=myTemplate, font_size=46)
        R3 = Tex(r"$f$", tr(" lineal", " linear"), IMP, r"$f(\vect{0})=\vect{0}$", tex_template=myTemplate, font_size=46)
        for r, k, y in ((R1, 4, 1.6), (R2, 2, 0.2), (R3, 2, -1.2)):      # las flechas de implicación, en columna
            r.shift(np.array([-0.6, y, 0]) - r[k].get_center())
        nota = Tex(tr(r"(si la imagen de $f$ es todo el segundo espacio)", r"(if the image of $f$ is the whole second space)"),
                   tex_template=myTemplate, font_size=30).set_color(GRAY_B)
        nota.next_to(R2, DOWN, buff=0.2)
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='a'/> La composición de dos funciones lineales es lineal. <bookmark mark='b'/> La inversa de una función lineal e invertible también lo es. <bookmark mark='c'/> Y toda función lineal asigna al vector nulo el vector nulo.""",
                                    """Let us sum up. <bookmark mark='a'/> The composition of two linear functions is linear. <bookmark mark='b'/> The inverse of a linear and invertible function is linear too. <bookmark mark='c'/> And every linear function assigns the zero vector to the zero vector.""")) as tracker:
            self.play(Write(cabecera), run_time=0.8)
            self.wait_until_bookmark("a")
            self.play(FadeIn(R1), run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(R2), FadeIn(nota), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(R3), run_time=0.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo empieza la lección siete: escribiremos un sistema de ecuaciones lineales con una matriz y dos vectores.""",
                                    """The next video begins lecture seven: we will write a system of linear equations with a matrix and two vectors.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
