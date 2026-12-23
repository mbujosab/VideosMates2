from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Propiedades del vector por matriz", "Properties of vector times matrix")

def vector_col(valores, color=WHITE, escala=0.8, v_buff=0.62):
    v = IntegerMatrix([[x] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, colores=None, escala=0.8, h_buff=0.95, v_buff=0.62):
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    for col, c in zip(m.get_columns(), colores or []):
        col.set_color(c)
    return m.scale(escala)


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def senala(escena, mobs, factor=1.3, run_time=0.25, color=COLOR_ESCALAR, borde=None):
    """La indicación habitual (más grande y en amarillo, sin recuadro; L02-V05). Devuelve copias del estado anterior.
    Con color=None, lo señalado crece con su color: para lo que está junto a algo amarillo (Marcos, 2026-12-19: nunca
    todo amarillo a la vez). Con borde, crece desde ese borde (LEFT: para no pegarse al igual que tiene a su izquierda)."""
    antes = [x.copy() for x in mobs]
    def crece(x):
        a = x.animate if color is None else x.animate.set_color(color)
        return a.scale(factor) if borde is None else a.scale(factor, about_edge=borde)
    escena.play(*[crece(x) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m, como en L01-V10 y L02-V09: al ser horizontal, se
    ve que se habla de una fila (Marcos, 2026-12-19)."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.06):
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:
        p.set_y(piezas[0].get_y())
    return g


def hvec(textos, colores=None, font_size=44):
    """Un vector en horizontal, con coma tras cada componente (convenio del libro): ( t0, t1, ..., ). Las componentes
    son las piezas 1, 3, 5..."""
    piezas = ["("]
    for k, t in enumerate(textos):
        piezas += [t, r",\;" if k < len(textos) - 1 else ","]
    piezas += [")"]
    m = MathTex(*piezas, tex_template=myTemplate, font_size=font_size)
    for k, c in enumerate(colores or []):
        if c:
            m[1 + 2*k].set_color(c)
    return m


def comps(v):
    """Las componentes de un vector horizontal (hvec)."""
    return [v[1 + 2*k] for k in range((len(v) - 2)//2)]


def adorno(v):
    """Los paréntesis y las comas de un vector horizontal (hvec)."""
    return VGroup(*[v[k] for k in range(len(v)) if k in (0, len(v) - 1) or k % 2 == 0])


# Colores por letra, los mismos en todo el vídeo. Hacen falta cuatro objetos: la matriz C va en morado claro. El
# segundo vector, en el verde vivo de L02-V08 (COLOR_C destaca poco: Marcos, 2026-12-18; auditoría 1, C7).
COLOR_VA, COLOR_VB, COLOR_MB, COLOR_MC, COLOR_LAMBDA = COLOR_A, ManimColor("#57E05A"), COLOR_B, PURPLE_A, COLOR_ESCALAR
VA, VB, LAM = r"\Vect{a}", r"\Vect{b}", r"\lambda"
MA, MB, MC, MI = r"\Mat{A}", r"\Mat{B}", r"\Mat{C}", r"\Mat{I}"
MAT, MBT, MCT, MIT = r"\MatT{A}", r"\MatT{B}", r"\MatT{C}", r"\MatT{I}"      # la letra y la T: 2 glifos
PT = r")^\T"                    # ) T: el paréntesis que cierra y la transposición de lo que encierra: 2 glifos
FII = r"\VectFpE{I}{i}"         # ( i | I ): 5 glifos
CII = r"\VectCpE{I}{i}"         # ( I | i ): 5 glifos
TCA = r"\VectTC{A}{i}"          # ( A T ) | i: 6 glifos
FA = r"\VectF{A}{i}"            # i | A: 3 glifos
COLORES = {VA: {0: COLOR_VA}, VB: {0: COLOR_VB}, LAM: {0: COLOR_LAMBDA}, MA: {0: COLOR_MB}, MB: {0: COLOR_MB},
           MC: {0: COLOR_MC}, MAT: {0: COLOR_MB}, MBT: {0: COLOR_MB}, MCT: {0: COLOR_MC}, TCA: {1: COLOR_MB}, FA: {2: COLOR_MB}}

class Linea:
    """Una línea de cadena: una sola MathTex partida en trozos por su número de glifos (L02-V02)."""
    _n = {}

    def __init__(self, trozos, font_size=40):
        self.trozos = list(trozos)
        self.tex = MathTex("".join(self.trozos), tex_template=myTemplate, font_size=font_size)
        self.g = self.tex[0]
        self.ini, k = [], 0
        for t in self.trozos:
            if t not in Linea._n:
                Linea._n[t] = len(MathTex(t, tex_template=myTemplate)[0])
            self.ini.append(k); k += Linea._n[t]
        assert k == len(self.g), (self.trozos, k, len(self.g))
        for t, trozo in enumerate(self.trozos):
            for j, c in COLORES.get(trozo, {}).items():
                self.g[self(t, j)].set_color(c)

    def __call__(self, t, k=None):
        if k is None:
            return list(range(self.ini[t], self.ini[t] + Linea._n[self.trozos[t]]))
        assert 0 <= k < Linea._n[self.trozos[t]], (t, k)
        return self.ini[t] + k

    def trozo(self, t):
        return VGroup(*[self.g[i] for i in self(t)])


def igual_trozo(lo, to, ld, td):
    """Un trozo que pasa a otro, glifo a glifo. Si el destino tiene menos glifos (la matriz transpuesta que pasa a ser
    la matriz), pasan los primeros."""
    return list(zip(lo(to), ld(td)))


def T(lo, ld, *pares):
    """Pares de glifos de los trozos (to, td) que pasan de la línea lo a la línea ld."""
    return sum([igual_trozo(lo, a, ld, b) for a, b in pares], [])


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9, tenue=False):
    """Una línea nace de la anterior (L02-V02). Índices de glifos de lo y ld. Primero el igual y lo que no cambia
    (fijos); en la marca viaja lo que el paso mueve (moviles) y surge lo nuevo (aparecen). Con tenue=True, lo que no
    cambia baja atenuado y sin el igual, que aparece (y lo fijo se enciende) cuando llega lo que el paso mueve: lo fijo
    solo no se lee como una igualdad. Comprueba que cada glifo del destino tiene origen o aparece."""
    destino = list(range(len(ld.g)))
    igual = ld(0)   # la línea empieza por su igual
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen) | set(igual))
    assert cubiertos == destino, (sorted(set(destino) - set(cubiertos)), sorted(set(cubiertos) - set(destino)))
    if tenue:
        for _, j in fijos:
            ld.g[j].set_opacity(0.3)
    primero = [*extra, *[FadeIn(ld.g[j]) for j in ([] if tenue else igual)],
               *[TransformFromCopy(lo.g[i], ld.g[j]) for i, j in fijos]]
    if primero:   # si nada baja antes de la marca (todo lo mueve el paso), no hay nada que animar todavía
        escena.play(*primero, run_time=t_fijos)
    enciende = ([FadeIn(ld.g[j]) for j in igual] + [ld.g[j].animate.set_opacity(1) for _, j in fijos]) if tenue else []
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:   # dos glifos de origen se reúnen en uno: el segundo viaja como copia y se retira
            viajero = lo.g[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, ld.g[j].copy()))
        else:
            vistos.add(j); anims.append(TransformFromCopy(lo.g[i], ld.g[j]))
    escena.play(*anims, *enciende, *[FadeIn(ld.g[j]) for j in aparecen], run_time=t_moviles)
    escena.remove(*sobran)


def entera(escena, linea):
    """Tras nacer glifo a glifo, la línea vuelve a estar en la escena como un solo objeto."""
    escena.remove(*linea.g); escena.add(linea.tex)


def coloca_cadena(lineas, y_sup=0.15, salto=0.7, sangria=0.6, ancho_max=12.6, x_izq=None):
    """La primera línea arriba y las siguientes (que empiezan por '=') sangradas; todas a la misma escala. Centrada, o
    con el borde izquierdo en x_izq. Si la línea más ancha no cabe, todas se reducen igual."""
    ancho = max(max(l.tex.width for l in lineas[1:]) + sangria, lineas[0].tex.width)
    if ancho > ancho_max:
        for l in lineas:
            l.tex.scale(ancho_max/ancho)
        sangria *= ancho_max/ancho; ancho = ancho_max
    x0 = -ancho/2 if x_izq is None else x_izq
    for k, l in enumerate(lineas):
        l.tex.move_to([0, y_sup - k*salto, 0]).align_to([x0 + (sangria if k else 0), 0, 0], LEFT)


CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador

# Las piezas del panel, en blanco y con las letras con que se enunciaron en sus vídeos
PIEZAS = {"regla":  r"\Vect{a}\Mat{B}=\MatT{B}\Vect{a}",
          "sim":    r"\MatT{I}=\Mat{I}",
          "iv":     r"\Mat{I}\Vect{a}=\Vect{a}",
          "simfc":  r"\VectF{I}{i}=\VectC{I}{i}",
          "col":    r"\Mat{A}\VectCpE{I}{j}=\VectC{A}{j}",
          "tcol":   r"\VectTC{A}{i}=\VectF{A}{i}",
          "mv_sv":  r"\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}",
          "mv_ev":  r"\Mat{A}(\lambda\Vect{b})=\lambda(\Mat{A}\Vect{b})",
          "t_suma": r"(\Mat{A}+\Mat{B})^\T=\MatT{A}+\MatT{B}",
          "t_esc":  r"(\lambda\Mat{A})^\T=\lambda(\MatT{A})",   # como la enuncian el libro y L01-V14
          "mv_sm":  r"(\Mat{A}+\Mat{B})\Vect{c}=\Mat{A}\Vect{c}+\Mat{B}\Vect{c}",
          "mv_em":  r"(\lambda\Mat{A})\Vect{b}=\lambda(\Mat{A}\Vect{b})"}


class Panel:
    """Panel de herramientas (V06, L02-V06, L02-V07; Marcos, 2026-12-12: las propiedades que usan las demostraciones,
    en las esquinas superiores, siempre visibles y presentadas antes de la tarjeta de pausa). Dos columnas con título.
    Cada uso se cuenta con una insignia y la campanita."""
    def __init__(self, escena, izquierda, derecha, t_izq, t_der, y_sup=2.95, font_size=28):
        self.escena, self.piezas, self.usos, self.contadores, self.cajas = escena, {}, {}, {}, {}
        cols = []
        for claves, titulo in ((izquierda, t_izq), (derecha, t_der)):
            g = VGroup(*[MathTex(PIEZAS[c], tex_template=myTemplate, font_size=font_size) for c in claves])
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            for c, m in zip(claves, g):
                self.piezas[c] = m
            cols.append(VGroup(Tex(titulo, font_size=28).set_color(GRAY_B), g).arrange(DOWN, aligned_edge=LEFT, buff=0.2))
        self.izq = cols[0].to_edge(LEFT, buff=0.35)
        self.der = cols[1].to_edge(RIGHT, buff=1.0)
        for g in cols:
            g.align_to([0, y_sup, 0], UP)
        self.todo = VGroup(*cols)

    def mobs(self):
        """Lo que se queda en pantalla entre dos demostraciones de la misma escena."""
        return [self.izq, self.der, *self.contadores.values(), *self.cajas.values()]

    def sostiene(self, claves, factor=1.1, run_time=0.25):
        """Señala las piezas de forma sostenida (amarillas y algo mayores, creciendo desde su borde izquierdo para no
        salirse de la pantalla) y devuelve copias del estado anterior, para `suelta` (L02-V06; Marcos, 2026-12-14: una
        indicación dura lo que la voz tarda en hablar de la cosa)."""
        antes = [self.piezas[c].copy() for c in claves]
        self.escena.play(*[self.piezas[c].animate.set_color(COLOR_ESCALAR).scale(factor, about_edge=LEFT) for c in claves],
                         run_time=run_time)
        return antes

    def suelta(self, claves, antes, run_time=0.25):
        self.escena.play(*[Transform(self.piezas[c], a) for c, a in zip(claves, antes)], run_time=run_time)

    def presenta(self, pasos, factor=1.18):
        """Al presentar el panel (L02-V08; Marcos, 2026-12-18): las piezas quedan señaladas todo el tiempo que la voz
        habla de ellas: desde su marca hasta la marca siguiente, y las últimas hasta que acaba la locución.
        pasos = [(marca o None, claves, animaciones que van antes de señalarlas)]."""
        previo = None
        for marca, claves, antes_ in pasos:
            if marca:
                self.escena.wait_until_bookmark(marca)
            if previo:
                self.suelta(*previo, run_time=0.15); previo = None
            if antes_:
                self.escena.play(*antes_, run_time=0.5)
            if claves:
                previo = (claves, self.sostiene(claves, factor))
        self.escena.wait(max(0.1, self.escena.current_tracker.get_remaining_duration()))
        if previo:
            self.suelta(*previo)

    def pista(self, *claves):
        """Las piezas que hacen falta pasan a amarillo y se recuadran."""
        for c in claves:
            self.cajas[c] = marco(self.piezas[c])
        self.escena.play(*[self.piezas[c].animate.set_color(COLOR_ESCALAR) for c in claves],
                         *[Create(self.cajas[c]) for c in claves], run_time=0.8)

    def quita_pista(self):
        self.escena.play(*[self.piezas[c].animate.set_color(WHITE) for c in self.cajas],
                         *[FadeOut(b) for b in self.cajas.values()], run_time=0.5)
        self.cajas = {}

    def cuenta(self, clave, run_time=0.5):
        """Después del paso: sube el contador de usos de la pieza, con la campanita (insignia de V06)."""
        pieza = self.piezas[clave]
        self.usos[clave] = self.usos.get(clave, 0) + 1
        disco = Circle(radius=0.17, fill_color=COLOR_TITULO, fill_opacity=1, stroke_width=0)
        numero = Tex(f"\\textbf{{{self.usos[clave]}}}", font_size=24).set_color(WHITE).move_to(disco)
        nuevo = VGroup(disco, numero).move_to([pieza.get_right()[0] + 0.3 + 0.17, pieza.get_y() + 0.1, 0])
        self.escena.add_sound(CAMPANITA)
        if clave in self.contadores:
            self.escena.play(ReplacementTransform(self.contadores[clave], nuevo), run_time=run_time)
        else:
            self.escena.play(FadeIn(nuevo, scale=0.5), run_time=run_time)
        self.contadores[clave] = nuevo


def limpia(escena, quedan, run_time=0.6):
    """Se retira todo menos lo que queda (y sus partes): cabecera, sello y, entre dos demostraciones, el panel."""
    familia = set()
    for q in quedan:
        familia.update(q.get_family())
    escena.play(*[FadeOut(m) for m in escena.mobjects if not familia.intersection(m.get_family())], run_time=run_time)


def paso(escena, texto, lo, ld, panel, claves, fijos=(), moviles=(), aparecen=(), marca="l", inicio=False, espera=0.8,
         nombra=None):
    """Un paso de una cadena con panel (L02-V06 y V08; Marcos, 2026-12-14): la pieza del panel queda señalada (amarilla
    y algo mayor) todo el tiempo que la voz habla de ella, desde que la nombra (al empezar la locución o, si antes dice
    otra cosa, en la marca `nombra`) hasta que acaba la frase; mientras, baja atenuado lo que no cambia y en la marca
    llega lo que el paso mueve, con el igual. Después la pieza vuelve y sube su contador con la campanita. Con
    inicio=True, antes aparece la primera línea (lo)."""
    with escena.voiceover(text=texto) as tracker:
        if inicio:
            escena.play(FadeIn(lo.tex), run_time=0.6)
        if nombra:
            escena.wait_until_bookmark(nombra)
        antes = panel.sostiene(claves)
        nace_l(escena, lo, ld, list(fijos), list(moviles), list(aparecen), marca=marca, tenue=True, t_moviles=1.1)
        entera(escena, ld)
        escena.wait(max(0.1, tracker.get_remaining_duration()))
        panel.suelta(claves, antes)
        for c in claves:
            panel.cuenta(c)
    escena.wait(espera)


def cierra_cadena(escena, inicio, fin, enunciado, texto):
    """Final de una cadena (Marcos, 2026-12-09): se señalan sus dos extremos y, sin pausa, la voz concluye; el enunciado
    se destaca en la marca e, cuando la voz lo nombra."""
    ext = [inicio.tex, fin.tex[0][1:]]
    antes = senala(escena, ext, factor=1.1, borde=LEFT)   # desde su borde izquierdo: el final no se pega a su igual
    with escena.voiceover(text=texto) as tracker:
        escena.wait(0.9)
        suelta(escena, ext, antes)
        escena.wait_until_bookmark("e")
        escena.play(Indicate(enunciado.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(enunciado.tex)), run_time=1.0)


def lados(E):
    """Los dos lados de un enunciado: lo que hay antes del igual, y el igual con lo que le sigue."""
    k = E(E.trozos.index("="), 0)
    return VGroup(*E.g[:k]), VGroup(*E.g[k:])


def enuncia(escena, E, texto, extra=(), antes=()):
    """La voz enuncia (sin «En general»: Marcos, 2026-12-12): en la marca e aparece el lado izquierdo (y extra: la nota de los órdenes) y en la marca r, el resto."""
    izq, der = lados(E)
    with escena.voiceover(text=texto) as tracker:
        entra = [FadeIn(izq), *[FadeIn(x) for x in extra]]
        if "mark='e'" in texto:
            if antes:
                escena.play(*antes, run_time=1.0)
            escena.wait_until_bookmark("e")
            escena.play(*entra, run_time=0.6)
        else:   # sin marca e, el lado izquierdo aparece al empezar la frase, que ya habla de él (una marca inicial se dispararía al final)
            escena.play(*antes, *entra, run_time=1.0 if antes else 0.6)
        escena.wait_until_bookmark("r")
        escena.play(FadeIn(der), run_time=0.8)
        entera(escena, E)


def nota(texto, E, font_size=32):
    """Los órdenes, escritos bajo el enunciado (la voz no los dice)."""
    return Tex(texto, tex_template=myTemplate, font_size=font_size).set_color(GRAY_A).next_to(E.tex, DOWN, buff=0.3)


# Los enunciados
def con_t(fs=48):  return Linea([VA, MB, "=", MBT, VA], fs)                                        # a B = B^T a
def e_id(fs=48):   return Linea([VA, MI, "=", VA], fs)                                             # a I = a
def e_fila(fs=48): return Linea([FII, MA, "=", FA], fs)                                            # (i|I) A = i|A
def e_sv(fs=48):   return Linea(["(", VA, "+", VB, ")", MC, "=", VA, MC, "+", VB, MC], fs)         # (a + b) C = a C + b C
def e_ev(fs=48):   return Linea(["(", LAM, VA, ")", MB, "=", LAM, "(", VA, MB, ")"], fs)           # (λ a) B = λ (a B)
def e_sm(fs=48):   return Linea([VA, "(", MB, "+", MC, ")", "=", VA, MB, "+", VA, MC], fs)         # a (B + C) = a B + a C
def e_em(fs=48):   return Linea([VA, "(", LAM, MB, ")", "=", LAM, "(", VA, MB, ")"], fs)           # a (λ B) = λ (a B)

T_REGLA = tr(r"\begin{tabular}{@{}l@{}}Transponer cambia de lado\\el vector\end{tabular}", r"\begin{tabular}{@{}l@{}}Transposing moves the vector\\to the other side\end{tabular}")   # Marcos, 2026-12-22: no «Regla de reescritura»
T_VISTAS = tr("Propiedades ya vistas", "Properties already seen")
T_MV = tr("Matriz por vector", "Matrix times vector")

class L02_V10_PropiedadesVectorPorMatriz(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        F4 = 44
        # primera línea: (1, 2,) [1 0 2; 3 1 0] = 1 (1, 0, 2,) + 2 (3, 1, 0,) = (7, 2, 2,)
        N = matriz([[1, 3], [0, 1], [2, 0]], [COLOR_MB]*3)
        ah = hvec(["1", "2"], [COLOR_VA]*2)
        c1 = [tx("1", COLOR_VA, F4), tx("2", COLOR_VA, F4)]
        f1 = [hvec(["1", "0", "2"], [COLOR_MB]*3), hvec(["3", "1", "0"], [COLOR_MB]*3)]
        e1a, e1b, p1, r1 = tx("=", font_size=F4), tx("=", font_size=F4), tx("+", font_size=F4), hvec(["7", "2", "2"])
        L1 = [ah, N, e1a, c1[0], f1[0], p1, c1[1], f1[1], e1b, r1]
        fila(L1, pegados=(0, 3, 6)).move_to([0, 1.8, 0])
        # segunda línea: la transpuesta por el vector, en vertical; cada coeficiente a la derecha de su columna
        NT = matriz([[1, 0, 2], [3, 1, 0]], [COLOR_MB]*2)
        av = vector_col([1, 2], COLOR_VA)
        k2 = [vector_col([1, 0, 2], COLOR_MB), vector_col([3, 1, 0], COLOR_MB)]
        c2 = [tx("1", COLOR_VA, F4), tx("2", COLOR_VA, F4)]
        e2a, e2b, p2, r2 = tx("=", font_size=F4), tx("=", font_size=F4), tx("+", font_size=F4), vector_col([7, 2, 2])
        L2 = [NT, av, e2a, k2[0], c2[0], p2, k2[1], c2[1], e2b, r2]
        fila(L2, pegados=(0, 3, 6)).move_to([0, -0.2, 0])
        VGroup(*L2).shift((e1a.get_x() - e2a.get_x())*RIGHT)
        # el resultado de la segunda cuenta, escrito también en horizontal y bajo el de la primera: se ve de un vistazo que
        # los dos productos dan el mismo vector (Marcos, 2026-12-19)
        e2c, r2h = tx("=", font_size=F4), hvec(["7", "2", "2"])
        r2h.move_to([max(r1.get_x(), r2.get_right()[0] + 0.75 + r2h.width/2), r2.get_y(), 0])
        e2c.move_to([(r2.get_right()[0] + r2h.get_left()[0])/2, r2.get_y(), 0])
        VGroup(*L1, *L2, e2c, r2h).set_x(0)
        E = con_t(54)
        E.tex.move_to([0, -1.95, 0])
        plan = [Tex(t, font_size=32) for t in (tr("transponer", "transpose"),
                                              tr("propiedad ya demostrada", "property already proved"),
                                              tr("quitar la transposición", "remove the transposition"))]
        flechas = [tx(r"\rightarrow", GRAY_B, 36) for _ in range(2)]
        VGroup(plan[0], flechas[0], plan[1], flechas[1], plan[2]).arrange(RIGHT, buff=0.35).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos las propiedades del producto de un vector por una matriz.""",
                                    """In this video we will see the properties of the product of a vector by a matrix.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Tomemos este vector <bookmark mark='m'/> y esta matriz. <bookmark mark='c'/> Su producto es una combinación lineal de las filas de la matriz, <bookmark mark='k'/> con las componentes del vector como coeficientes.""",
                                    """Let us take this vector <bookmark mark='m'/> and this matrix. <bookmark mark='c'/> Their product is a linear combination of the rows of the matrix, <bookmark mark='k'/> with the components of the vector as coefficients.""")) as tracker:
            self.play(FadeIn(ah), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(N), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(e1a), FadeIn(p1), *[FadeIn(adorno(f)) for f in f1],
                      *[TransformFromCopy(N.get_rows()[i], VGroup(*comps(f1[i]))) for i in range(2)], run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(*[TransformFromCopy(comps(ah)[i], c1[i]) for i in range(2)], run_time=0.9)
            self.play(FadeIn(e1b), FadeIn(r1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las filas de la matriz <bookmark mark='f'/> son las columnas de su transpuesta. <bookmark mark='p'/> Por eso, el producto de la transpuesta por el vector <bookmark mark='c'/> es la misma combinación lineal.""",
                                    """The rows of the matrix <bookmark mark='f'/> are the columns of its transpose. <bookmark mark='p'/> So the product of the transpose by the vector <bookmark mark='c'/> is the same linear combination.""")) as tracker:
            # cada fila se destaca y pasa a ser una columna de la transpuesta, de una en una (Marcos, 2026-12-12)
            fN = list(N.get_rows())
            self.wait_until_bookmark("f")
            self.play(FadeIn(NT.get_brackets()), run_time=0.25)
            for i in range(2):   # con una franja que viaja con la fila y pasa a ser vertical (Marcos, 2026-12-19)
                fr = franja_fila(N, i)
                self.play(FadeIn(fr), run_time=0.2)
                self.play(TransformFromCopy(fN[i], NT.get_columns()[i]), Transform(fr, franja_columna(NT, i)), run_time=0.7)
                self.play(FadeOut(fr), run_time=0.2)
            self.wait_until_bookmark("p")
            self.play(FadeIn(av.get_brackets()), *[TransformFromCopy(comps(ah)[i], av.get_entries()[i]) for i in range(2)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(e2a), FadeIn(p2), *[FadeIn(k.get_brackets()) for k in k2],
                      *[TransformFromCopy(NT.get_columns()[i], k2[i].get_entries()) for i in range(2)],
                      *[TransformFromCopy(av.get_entries()[i], c2[i]) for i in range(2)], run_time=1.2)
            self.play(FadeIn(e2b), FadeIn(r2), run_time=0.6)
        # el vector de la segunda cuenta se escribe en horizontal y se señala con el de la primera: son el mismo vector
        self.play(FadeIn(e2c), FadeIn(adorno(r2h)), *[TransformFromCopy(r2.get_entries()[i], comps(r2h)[i]) for i in range(3)], run_time=0.8)
        antes = senala(self, [r1, r2h], factor=1.12)
        self.wait(0.9)
        suelta(self, [r1, r2h], antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ya demostramos que <bookmark mark='e'/> un vector por una matriz <bookmark mark='r'/> es igual a la transpuesta de la matriz por el vector.""",
                                    """We have already proved that <bookmark mark='e'/> the product of a vector by a matrix <bookmark mark='r'/> is the product of the transpose by the vector.""")) as tracker:
            izq, der = lados(E)
            self.wait_until_bookmark("e")
            self.play(FadeIn(izq), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(der), run_time=0.8)
            entera(self, E)
            self.play(Create(marco(E.tex)), run_time=0.6)
        self.wait(1.0)
        
        # la regla de reescritura, dicha como la de los índices de L01-V11: la T se señala y el vector viaja al otro lado y vuelve
        with self.voiceover(text=tr("""De aquí sale una regla de reescritura: <bookmark mark='t'/> transponer la matriz, o quitar la transposición, <bookmark mark='v'/> cambia de lado el vector.<bookmark mark='v2'/>""",
                                    """This gives us a rewriting rule: <bookmark mark='t'/> transposing the matrix, or removing the transposition, <bookmark mark='v'/> moves the vector to the other side.""")) as tracker:
            self.wait_until_bookmark("t")
            gT = [E.g[E(3, 1)]]
            antes = senala(self, gT, factor=1.4)
            self.wait_until_bookmark("v")
            suelta(self, gT, antes)
            viajero = E.g[E(0, 0)].copy().set_color(COLOR_ESCALAR)
            self.play(Transform(viajero, E.g[E(4, 0)].copy().set_color(COLOR_ESCALAR), path_arc=-PI/2),
                      rate_func=there_and_back_with_pause, run_time=2.0)
            self.remove(viajero)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con esta regla demostraremos todas las propiedades, y siempre del mismo modo: <bookmark mark='a'/> transponemos la matriz, <bookmark mark='b'/> aplicamos una propiedad ya demostrada del producto de una matriz por un vector, <bookmark mark='c'/> y quitamos la transposición.""",
                                    """With this rule we will prove all the properties, always in the same way: <bookmark mark='a'/> we transpose the matrix, <bookmark mark='b'/> we apply a property already proved for the product of a matrix by a vector, <bookmark mark='c'/> and we remove the transposition.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(plan[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(flechas[0]), FadeIn(plan[1]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(flechas[1]), FadeIn(plan[2]), run_time=0.5)
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Un vector por la identidad", "A vector times the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F4 = 44
        I3 = matriz([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
        ah = hvec(["2", "5", "7"], [COLOR_VA]*3)
        cs = [tx(s, COLOR_VA, F4) for s in "257"]
        fs = [hvec(list(s)) for s in ("100", "010", "001")]
        pl = [tx("+", font_size=F4) for _ in range(2)]
        eq0, eq1, res = tx("=", font_size=F4), tx("=", font_size=F4), hvec(["2", "5", "7"], [COLOR_VA]*3)
        LC = [eq0, cs[0], fs[0], pl[0], cs[1], fs[1], pl[1], cs[2], fs[2], eq1, res]
        fila(LC, pegados=(1, 4, 7)).move_to([0.3, 0.15, 0])
        # el paso intermedio de L02-V05 (Marcos, 2026-12-19): cada fila ya multiplicada por su coeficiente, bajo su sumando;
        # el coeficiente ocupa la posición del uno y los ceros se mantienen. El resultado cierra esa segunda línea.
        Y2 = LC[0].get_y() - 0.85
        pv = [hvec(list(t), [COLOR_VA if k == j else None for k in range(3)]) for j, t in enumerate(("200", "050", "007"))]
        pl2 = [tx("+", font_size=F4) for _ in range(2)]
        eq2 = tx("=", font_size=F4)
        for j in range(3):
            pv[j].move_to([fs[j].get_x(), Y2, 0])
        for k in range(2):
            pl2[k].move_to([pl[k].get_x(), Y2, 0])
        eq2.move_to([eq0.get_x(), Y2, 0])
        VGroup(eq1, res).set_y(Y2)
        fila([ah, I3], buff=0.12)
        VGroup(ah, I3).shift((LC[0].get_left()[0] - 0.6 - ah.get_left()[0])*RIGHT + (1.7 - I3.get_y())*UP)
        Eg = e_id(54)
        Eg.tex.move_to([0, -1.9, 0])
        ng = nota(tr(r"$\Mat{I}$ de orden $m$, \quad $\Vect{a}\in\R[m]$", r"$\Mat{I}$ of order $m$, \quad $\Vect{a}\in\R[m]$"), Eg, 32)
        
        with self.voiceover(text=tr("""Empecemos por la matriz identidad. <bookmark mark='v'/> Multipliquemos este vector <bookmark mark='i'/> por la identidad de orden tres.""",
                                    """Let us start with the identity matrix. <bookmark mark='v'/> We multiply this vector <bookmark mark='i'/> by the identity of order three.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ah), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es una combinación lineal de las filas de la identidad.<bookmark mark='v2'/>""",
                                    """The product is a linear combination of the rows of the identity.""")) as tracker:
            self.play(FadeIn(eq0), FadeIn(pl[0]), FadeIn(pl[1]), *[FadeIn(adorno(f)) for f in fs],
                      *[TransformFromCopy(I3.get_rows()[i], VGroup(*comps(fs[i]))) for i in range(3)],
                      *[TransformFromCopy(comps(ah)[i], cs[i]) for i in range(3)], run_time=1.5)
        self.wait(0.6)
        
        # el mismo razonamiento que en L02-V05 con las columnas, y con las mismas palabras, para que se reconozca
        unos_ = [comps(fs[j])[j] for j in range(3)]
        ceros_ = [comps(pv[j])[i] for j in range(3) for i in range(3) if i != j]
        with self.voiceover(text=tr("""Cada fila tiene <bookmark mark='u'/> un solo uno. Al multiplicarla por su coeficiente, el coeficiente <bookmark mark='q'/> queda en la posición de ese uno, <bookmark mark='z'/> y las demás componentes son cero.""",
                                    """Each row has <bookmark mark='u'/> a single component equal to one. When we multiply it by its coefficient, the coefficient <bookmark mark='q'/> ends up in the position of that one, <bookmark mark='z'/> and the other components are zero.""")) as tracker:
            self.wait_until_bookmark("u")
            a1 = senala(self, unos_, factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, unos_, a1)
            self.play(FadeIn(eq2), FadeIn(pl2[0]), FadeIn(pl2[1]), *[FadeIn(adorno(v)) for v in pv],
                      *[TransformFromCopy(VGroup(comps(fs[j])[i], cs[j]), comps(pv[j])[i]) for j in range(3) for i in range(3)], run_time=1.2)
            self.wait_until_bookmark("z")
            a2 = senala(self, ceros_, factor=1.3)
        self.wait(0.6)
        suelta(self, ceros_, a2)
        self.wait(0.4)
        
        # la misma frase (y la misma toma) que en L02-V05
        with self.voiceover(text=tr("""Al sumar los tres vectores, <bookmark mark='o'/> obtenemos el vector de partida.<bookmark mark='v3'/>""",
                                    """Adding the three vectors, <bookmark mark='o'/> we get the vector we started with.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(eq1), FadeIn(adorno(res)),
                      *[TransformFromCopy(VGroup(*[comps(pv[j])[i] for j in range(3)]), comps(res)[i]) for i in range(3)], run_time=1.0)
            antes = senala(self, [ah, res], factor=1.12)
        self.wait(0.8)
        suelta(self, [ah, res], antes)
        
        enuncia(self, Eg, tr("""Un vector por la matriz identidad <bookmark mark='r'/> da ese mismo vector.<bookmark mark='v2'/>""",
                             """A vector times the identity matrix <bookmark mark='r'/> gives that same vector."""), extra=[ng])
        self.wait(1.0)
        # el enunciado se queda y sube a su sitio con sus órdenes (no se va y vuelve); lo demás se retira (auditoría 1, C4)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello and m is not Eg.tex and m is not ng], run_time=0.6)
        
        # la demostración: a I = I^T a = I a = a
        E2 = Eg
        E2_fin = Eg.tex.copy().scale(48/54).move_to([0, 2.2, 0])
        ng_fin = ng.copy().next_to(E2_fin, DOWN, buff=0.3)
        K0, K1, K2, K3 = Linea([VA, MI], 44), Linea(["=", MIT, VA], 44), Linea(["=", MI, VA], 44), Linea(["=", VA], 44)
        cadena = [K0, K1, K2, K3]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85)   # bajo los órdenes, como en las escenas 4 y 5: el enunciado no parece su primera línea
        panel = Panel(self, ["regla"], ["sim", "iv"], T_REGLA, T_VISTAS)
        
        # el panel: las propiedades que usa la demostración, siempre a la vista (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='c'/> Usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='d'/> y dos propiedades de la matriz identidad.""",
                                    """Let us prove it. <bookmark mark='c'/> We will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='d'/> and two properties of the identity matrix.<bookmark mark='v3'/>""")) as tracker:
            self.play(Transform(Eg.tex, E2_fin), Transform(ng, ng_fin), run_time=0.8)
            # cada grupo de piezas, señalado mientras la voz habla de él (las propiedades las nombran después los pasos)
            panel.presenta([("c", ["regla"], [FadeIn(panel.izq)]), ("d", ["sim", "iv"], [FadeIn(panel.der)])])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Partimos del vector por la identidad.<bookmark mark='v3'/>""", """We start from the vector times the identity.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(K0.tex), run_time=0.6)
        self.wait(0.4)
        
        paso(self, tr("""Al transponer la identidad, <bookmark mark='l'/> el vector cambia de lado.<bookmark mark='v2'/>""",
                      """When we transpose the identity, <bookmark mark='l'/> the vector moves to the other side."""),
             K0, K1, panel, ["regla"], moviles=T(K0, K1, (0, 2), (1, 1)), aparecen=[K1(1, 1)])
        paso(self, tr("""La matriz identidad es simétrica, <bookmark mark='l'/> así que es igual a su transpuesta.""",
                      """The identity matrix is symmetric, <bookmark mark='l'/> so it is equal to its transpose."""),
             K1, K2, panel, ["sim"], fijos=T(K1, K2, (1, 1), (2, 2)))
        paso(self, tr("""Y ya vimos que la matriz identidad por un vector <bookmark mark='l'/> da ese mismo vector.<bookmark mark='v2'/>""",
                      """And we have already seen that the identity matrix times a vector <bookmark mark='l'/> gives that same vector.<bookmark mark='v2'/>"""),
             K2, K3, panel, ["iv"], moviles=T(K2, K3, (2, 1)), espera=0.6)
        
        cierra_cadena(self, K0, K3, E2, tr("""Así pues, <bookmark mark='e'/> un vector por la matriz identidad da ese mismo vector.<bookmark mark='v2'/>""",
                                            """So <bookmark mark='e'/> a vector times the identity matrix gives that same vector."""))
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Una fila de la identidad por una matriz", "A row of the identity times a matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F4 = 44
        A = matriz([[1, 3, 5], [2, 4, 6]], [COLOR_MB]*2)
        eh = hvec(["0", "1", "0"])
        cs = [tx(s, WHITE, F4) for s in "010"]
        fs = [hvec(list(s), [COLOR_MB]*2) for s in ("12", "34", "56")]
        pl = [tx("+", font_size=F4) for _ in range(2)]
        eq0, eq1, res = tx("=", font_size=F4), tx("=", font_size=F4), hvec(["3", "4"], [COLOR_MB]*2)
        LC = [eq0, cs[0], fs[0], pl[0], cs[1], fs[1], pl[1], cs[2], fs[2], eq1, res]
        fila(LC, pegados=(1, 4, 7)).move_to([0.3, -0.25, 0])
        fila([eh, A], buff=0.12)
        VGroup(eh, A).shift((LC[0].get_left()[0] - 0.6 - eh.get_left()[0])*RIGHT + (1.55 - A.get_y())*UP)
        # el nombre del vector: atenuado y unido a él por una llave, encima, para que no parezca otro factor (Marcos, 2026-12-12)
        llave = Brace(eh, UP, buff=0.12, color=GRAY_C).set_stroke(width=0)
        quien = VGroup(llave, tx(r"\VectF{I}{2}", GRAY_C, 44).next_to(llave, UP, buff=0.12))
        Eg = e_fila(54)
        Eg.tex.move_to([0, -1.7, 0])
        ng = nota(tr(r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ de orden $m$", r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ of order $m$"), Eg, 32)
        
        with self.voiceover(text=tr("""Multipliquemos ahora la segunda fila de la identidad <bookmark mark='u'/> por esta matriz.""",
                                    """Let us now multiply the second row of the identity <bookmark mark='u'/> by this matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(eh), FadeIn(quien), run_time=1.0)
            self.wait_until_bookmark("u")
            self.play(FadeIn(A), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Su producto es esta combinación lineal de las filas de la matriz.""",
                                    """Their product is this linear combination of the rows of the matrix.""")) as tracker:
            self.play(FadeIn(eq0), FadeIn(pl[0]), FadeIn(pl[1]), *[FadeIn(adorno(f)) for f in fs],
                      *[TransformFromCopy(A.get_rows()[i], VGroup(*comps(fs[i]))) for i in range(3)],
                      *[TransformFromCopy(comps(eh)[i], cs[i]) for i in range(3)], run_time=1.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las filas multiplicadas por cero dan el vector nulo, <bookmark mark='s'/> así que solo queda la que se multiplica por uno: <bookmark mark='e'/> el producto selecciona la segunda fila de la matriz.""",
                                    """The rows multiplied by zero give the zero vector, <bookmark mark='s'/> so only the row multiplied by one is left: <bookmark mark='e'/> the product selects the second row of the matrix.""")) as tracker:
            nulos = [cs[0], fs[0], cs[2], fs[2]]
            antes = senala(self, [cs[0], cs[2]], factor=1.3)
            self.wait_until_bookmark("s")
            suelta(self, [cs[0], cs[2]], antes)
            self.play(*[x.animate.set_opacity(0.3) for x in nulos], run_time=0.4)
            antes = senala(self, [cs[1]], factor=1.3)
            self.wait_until_bookmark("e")
            suelta(self, [cs[1]], antes)
            self.play(FadeIn(eq1), FadeIn(adorno(res)), *[TransformFromCopy(comps(fs[1])[k], comps(res)[k]) for k in range(2)], run_time=0.9)
            ff = franja_fila(A, 1)
            self.play(FadeIn(ff), run_time=0.25)
        self.wait(0.8)
        self.play(FadeOut(ff), run_time=0.25)
        
        enuncia(self, Eg, tr("""Una fila de la identidad por una matriz <bookmark mark='r'/> da la fila correspondiente de la matriz.""",
                             """A row of the identity times a matrix <bookmark mark='r'/> gives the corresponding row of the matrix.<bookmark mark='v2'/>"""), extra=[ng])
        self.wait(1.0)
        # el enunciado se queda y sube a su sitio con sus órdenes; lo demás se retira (auditoría 1, C4)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello and m is not Eg.tex and m is not ng], run_time=0.6)
        
        # la demostración: (i|I) A = A^T (i|I) = A^T (I|i) = (A^T)|i = i|A
        E2 = Eg
        E2_fin = Eg.tex.copy().scale(48/54).move_to([0, 2.2, 0])
        ng_fin = ng.copy().next_to(E2_fin, DOWN, buff=0.3)
        L0, L1, L2, L3, L4 = Linea([FII, MA], 44), Linea(["=", MAT, FII], 44), Linea(["=", MAT, CII], 44), Linea(["=", TCA], 44), Linea(["=", FA], 44)
        cadena = [L0, L1, L2, L3, L4]
        coloca_cadena(cadena, y_sup=0.5, salto=0.8)   # bajo los órdenes: el enunciado no parece su primera línea
        panel = Panel(self, ["regla"], ["simfc", "col", "tcol"], T_REGLA, T_VISTAS)
        
        # el panel: las propiedades que usa la demostración, siempre a la vista (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='c'/> Usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='d'/> y tres propiedades ya vistas.""",
                                    """Let us prove it. <bookmark mark='c'/> We will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='d'/> and three properties we have already seen.<bookmark mark='v2'/>""")) as tracker:
            self.play(Transform(Eg.tex, E2_fin), Transform(ng, ng_fin), run_time=0.8)
            panel.presenta([("c", ["regla"], [FadeIn(panel.izq)]), ("d", ["simfc", "col", "tcol"], [FadeIn(panel.der)])])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Partimos de una fila de la identidad por la matriz.""", """We start from a row of the identity times the matrix.""")) as tracker:
            self.play(FadeIn(L0.tex), run_time=0.6)
        self.wait(0.4)
        
        paso(self, tr("""Al transponer la matriz, <bookmark mark='l'/> esa fila de la identidad cambia de lado.""",
                      """When we transpose the matrix, <bookmark mark='l'/> that row of the identity moves to the other side."""),
             L0, L1, panel, ["regla"], moviles=T(L0, L1, (0, 2), (1, 1)), aparecen=[L1(1, 1)])
        paso(self, tr("""Como la identidad es simétrica, <bookmark mark='l'/> esa fila es también una de sus columnas.""",
                      """Since the identity is symmetric, <bookmark mark='l'/> that row is also one of its columns."""),
             L1, L2, panel, ["simfc"], fijos=T(L1, L2, (1, 1)) + [(L1(2, k), L2(2, k)) for k in (0, 2, 4)],
             moviles=[(L1(2, 1), L2(2, 3)), (L1(2, 3), L2(2, 1))])
        paso(self, tr("""Ya vimos que una matriz por una columna de la identidad <bookmark mark='l'/> selecciona la columna correspondiente: aquí, una columna de la transpuesta.""",
                      """We have already seen that a matrix times a column of the identity <bookmark mark='l'/> selects the corresponding column: here, a column of the transpose."""),
             L2, L3, panel, ["col"], moviles=[(L2(1, 0), L3(1, 1)), (L2(1, 1), L3(1, 2)), (L2(2, 0), L3(1, 0)), (L2(2, 4), L3(1, 3)),
                                     (L2(2, 2), L3(1, 4)), (L2(2, 3), L3(1, 5))])
        paso(self, tr("""Y esa columna de la transpuesta <bookmark mark='l'/> es la fila correspondiente de la matriz.""",
                      """And that column of the transpose <bookmark mark='l'/> is the corresponding row of the matrix.<bookmark mark='v3'/>"""),
             L3, L4, panel, ["tcol"], moviles=[(L3(1, 1), L4(1, 2)), (L3(1, 4), L4(1, 1)), (L3(1, 5), L4(1, 0))], espera=0.6)
        
        cierra_cadena(self, L0, L4, E2, tr("""Así pues, <bookmark mark='e'/> una fila de la identidad por una matriz selecciona la fila correspondiente de la matriz.""",
                                            """So <bookmark mark='e'/> a row of the identity times a matrix selects the corresponding row of the matrix."""))
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        
        # la suma de vectores: (a + b) C = C^T (a + b) = C^T a + C^T b = a C + b C
        Es = e_sv(44)
        Es.tex.move_to([0, 2.2, 0])
        ns = nota(tr(r"$\Vect{a},\,\Vect{b}\in\R[m]$, \quad $\Mat{C}\in\R[m\times n]$", r"$\Vect{a},\,\Vect{b}\in\R[m]$, \quad $\Mat{C}\in\R[m\times n]$"), Es)
        P0 = Linea(["(", VA, "+", VB, ")", MC], 44)
        P1 = Linea(["=", MCT, "(", VA, "+", VB, ")"], 44)
        P2 = Linea(["=", MCT, VA, "+", MCT, VB], 44)
        P3 = Linea(["=", VA, MC, "+", VB, MC], 44)
        cadena = [P0, P1, P2, P3]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85)
        panel = Panel(self, ["regla"], ["mv_sv", "mv_ev"], T_REGLA, T_MV)
        
        enuncia(self, Es, tr("""Veamos ahora la suma de vectores. Queremos demostrar que el producto de un vector por una matriz <bookmark mark='r'/> se distribuye en esa suma.<bookmark mark='v2'/>""",
                             """Let us now look at vector addition. We want to prove that the product of a vector by a matrix <bookmark mark='r'/> distributes over the sum."""),
                extra=[ns], antes=[Write(cabecera)])
        self.wait(0.8)
        
        # el panel: las propiedades que usan las dos demostraciones, siempre a la vista (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""Usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='d'/> y dos propiedades ya demostradas del producto de una matriz por un vector: <bookmark mark='s'/> es distributivo respecto a la suma de vectores, <bookmark mark='x'/> y asociativo respecto al producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """We will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='d'/> and two properties we have already proved for the product of a matrix by a vector: <bookmark mark='s'/> it distributes over vector addition, <bookmark mark='x'/> and it is associative with respect to the product of a vector by a scalar.<bookmark mark='v2'/>""")) as tracker:
            panel.presenta([(None, ["regla"], [FadeIn(panel.izq)]), ("d", [], [FadeIn(panel.der)]),
                            ("s", ["mv_sv"], []), ("x", ["mv_ev"], [])])
        self.wait(0.8)
        
        paso(self, tr("""Partimos del lado izquierdo. <bookmark mark='n'/> Al transponer la matriz, <bookmark mark='l'/> la suma de los dos vectores cambia de lado.""",
                      """We start from the left-hand side. <bookmark mark='n'/> When we transpose the matrix, <bookmark mark='l'/> the sum of the two vectors moves to the other side."""),
             P0, P1, panel, ["regla"], nombra="n", moviles=T(P0, P1, (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 1)), aparecen=[P1(1, 1)], inicio=True)
        paso(self, tr("""Por la propiedad distributiva, <bookmark mark='l'/> obtenemos la suma de dos productos.<bookmark mark='v3'/>""",
                      """By the distributive property, <bookmark mark='l'/> we get the sum of two products."""),
             P1, P2, panel, ["mv_sv"], fijos=T(P1, P2, (1, 1)), moviles=T(P1, P2, (3, 2), (4, 3), (5, 5)) + [(P1(1, k), P2(4, k)) for k in (0, 1)])
        paso(self, tr("""Y al quitar las transposiciones, <bookmark mark='l'/> cada vector cambia de lado.""",
                      """And when we remove the transpositions, <bookmark mark='l'/> each vector moves to the other side."""),
             P2, P3, panel, ["regla"], fijos=T(P2, P3, (3, 3)), moviles=T(P2, P3, (2, 1), (1, 2), (5, 4), (4, 5)), espera=0.6)
        
        cierra_cadena(self, P0, P3, Es, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> se distribuye en la suma de vectores.""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> distributes over vector addition."""))
        self.wait(1.0)
        limpia(self, [cabecera, *sello, *panel.mobs()])
        
        # el producto de un vector por un escalar: (λ a) B = B^T (λ a) = λ (B^T a) = λ (a B)
        Ep = e_ev(44)
        Ep.tex.move_to([0, 2.2, 0])
        np_ = nota(tr(r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$", r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$"), Ep)
        Q0 = Linea(["(", LAM, VA, ")", MB], 44)
        Q1 = Linea(["=", MBT, "(", LAM, VA, ")"], 44)
        Q2 = Linea(["=", LAM, "(", MBT, VA, ")"], 44)
        Q3 = Linea(["=", LAM, "(", VA, MB, ")"], 44)
        cadena = [Q0, Q1, Q2, Q3]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85)
        
        enuncia(self, Ep, tr("""Veamos ahora el producto de un vector por un escalar. Queremos demostrar <bookmark mark='r'/> la propiedad asociativa.""",
                             """Let us now look at the product of a vector by a scalar. We want to prove <bookmark mark='r'/> the associative property."""),
                extra=[np_])
        self.wait(0.8)
        
        paso(self, tr("""De nuevo, al transponer la matriz, <bookmark mark='l'/> el vector multiplicado por el escalar cambia de lado.""",
                      """Again, when we transpose the matrix, <bookmark mark='l'/> the vector multiplied by the scalar moves to the other side."""),
             Q0, Q1, panel, ["regla"], moviles=T(Q0, Q1, (0, 2), (1, 3), (2, 4), (3, 5), (4, 1)), aparecen=[Q1(1, 1)], inicio=True)
        paso(self, tr("""Por la propiedad asociativa, <bookmark mark='l'/> el escalar pasa delante del producto.""",
                      """By the associative property, <bookmark mark='l'/> the scalar moves in front of the product."""),
             Q1, Q2, panel, ["mv_ev"], moviles=T(Q1, Q2, (3, 1), (2, 2), (1, 3), (4, 4), (5, 5)))
        paso(self, tr("""Y al quitar la transposición, <bookmark mark='l'/> el vector vuelve a cambiar de lado.""",
                      """And when we remove the transposition, <bookmark mark='l'/> the vector moves to the other side again."""),
             Q2, Q3, panel, ["regla"], fijos=T(Q2, Q3, (1, 1), (2, 2), (5, 5)), moviles=T(Q2, Q3, (4, 3), (3, 4)), espera=0.6)
        
        cierra_cadena(self, Q0, Q3, Ep, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> es asociativo respecto al producto de un vector por un escalar.<bookmark mark='v3'/>""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> is associative with respect to the product of a vector by a scalar."""))
        self.wait(0.8)
        
        # el resumen de la linealidad, con las dos propiedades en pantalla (Marcos, 2026-12-12)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        F1, F2 = e_sv(54), e_ev(54)
        VGroup(F1.tex, F2.tex).arrange(DOWN, buff=1.0).move_to([0, 0.2, 0])
        with self.voiceover(text=tr("""Ya hemos demostrado las dos propiedades. <bookmark mark='l'/> Por tanto, el producto de un vector por una matriz es lineal en el vector.<bookmark mark='v2'/>""",
                                    """We have now proved both properties. <bookmark mark='l'/> Therefore, the product of a vector by a matrix is linear in the vector.""")) as tracker:
            self.play(FadeIn(F1.tex), FadeIn(F2.tex), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(Indicate(cabecera, color=COLOR_ESCALAR, scale_factor=1.15), run_time=1.2)
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        
        # la suma de matrices: su enunciado es el primero de los dos que se presentan juntos (D1), que no se va tras la tarjeta
        Es = e_sm(44)
        Es.tex.move_to([0, 2.2, 0])
        ns = nota(tr(r"$\Vect{a}\in\R[m]$, \quad $\Mat{B},\,\Mat{C}\in\R[m\times n]$", r"$\Vect{a}\in\R[m]$, \quad $\Mat{B},\,\Mat{C}\in\R[m\times n]$"), Es)
        R0 = Linea([VA, "(", MB, "+", MC, ")"], 44)
        R1 = Linea(["=", "(", MB, "+", MC, PT, VA], 44)
        R2 = Linea(["=", "(", MBT, "+", MCT, ")", VA], 44)
        R3 = Linea(["=", MBT, VA, "+", MCT, VA], 44)
        R4 = Linea(["=", VA, MB, "+", VA, MC], 44)
        cadena = [R0, R1, R2, R3, R4]
        coloca_cadena(cadena, y_sup=0.65, salto=0.8)
        ESP = 0.3   # tras la tarjeta, los pasos van más seguidos: el alumno ya ha visto el esquema cuatro veces y acaba de intentarlo (auditoría 1, O1)
        panel = Panel(self, ["regla", "t_suma", "t_esc"], ["mv_sm", "mv_em"], tr("Transposición", "Transposition"), T_MV)
        
        # las dos propiedades, enunciadas juntas, y una sola tarjeta de pausa; las propiedades que hacen falta están en el
        # panel, presentadas antes de la tarjeta, que las recuadra como pista (Marcos, 2026-12-12):
        # en el vector se han demostrado las dos; en la matriz, el alumno las intenta y después se muestran
        D1, D2 = Es, e_em(44)
        D2.tex.move_to([0, 1.2, 0])
        nd = ns.copy().move_to([0, 0.5, 0])   # los órdenes, bajo los dos enunciados; tras la tarjeta suben bajo el primero
        
        self.wait(0.5)   # una pausa breve al cambiar de tema (Marcos, 2026-12-12)
        # «La misma operación», para no repetir «el producto de un vector por una matriz» tan seguido (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""La misma operación también es lineal en la matriz: <bookmark mark='e'/> es distributiva respecto a la suma de matrices, <bookmark mark='r'/> y asociativa respecto al producto de una matriz por un escalar.<bookmark mark='v4'/>""",
                                    """The same operation is also linear in the matrix: <bookmark mark='e'/> it distributes over matrix addition, <bookmark mark='r'/> and it is associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(D1.tex), FadeIn(nd), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(D2.tex), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarlas usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='s'/> dos propiedades de la transposición, <bookmark mark='p'/> y la linealidad en la matriz del producto de una matriz por un vector.""",
                                    """To prove them, we will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='s'/> two properties of transposition, <bookmark mark='p'/> and the fact that the product of a matrix by a vector is linear in the matrix.""")) as tracker:
            # con cinco piezas, la voz no las recita una a una (Marcos, 2026-12-12; auditoría 1, O2): cada paso nombra después la suya
            panel.presenta([(None, ["regla"], [FadeIn(panel.izq)]), ("s", ["t_suma", "t_esc"], []),
                            ("p", ["mv_sm", "mv_em"], [FadeIn(panel.der)])])
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre las dos propiedades.", "Prove both properties."),
                               invitacion_voz=tr("""Pause el vídeo e intente demostrar las dos propiedades.<bookmark mark='v3'/>""",
                                                 """Pause the video and try to prove both properties."""),
                               al_invitar=lambda: panel.pista("regla", "t_suma", "t_esc", "mv_sm", "mv_em"))
        panel.quita_pista()
        # la primera propiedad se queda (no se va y vuelve: auditoría 1, C5); se retira la segunda y los órdenes suben bajo la primera
        self.play(FadeOut(D2.tex), run_time=0.6)
        
        with self.voiceover(text=tr("""Empecemos por la suma de matrices.""", """Let us start with matrix addition.""")) as tracker:
            self.play(Transform(nd, ns), run_time=0.7)
        self.wait(0.5)
        
        paso(self, tr("""Partimos del lado izquierdo. <bookmark mark='n'/> Al transponer la suma de matrices, <bookmark mark='l'/> el vector cambia de lado.""",
                      """We start from the left-hand side. <bookmark mark='n'/> When we transpose the sum of matrices, <bookmark mark='l'/> the vector moves to the other side."""),
             R0, R1, panel, ["regla"], nombra="n", moviles=T(R0, R1, (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (0, 6)), aparecen=[R1(5, 1)], inicio=True, espera=ESP)
        paso(self, tr("""La transpuesta de una suma <bookmark mark='l'/> es la suma de las transpuestas.<bookmark mark='v2'/>""",
                      """The transpose of a sum <bookmark mark='l'/> is the sum of the transposes."""),
             R1, R2, panel, ["t_suma"], fijos=T(R1, R2, (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)), moviles=[(R1(5, 1), R2(2, 1)), (R1(5, 1), R2(4, 1))], espera=ESP)
        paso(self, tr("""Por la propiedad distributiva, <bookmark mark='l'/> obtenemos la suma de dos productos.<bookmark mark='v3'/>""",
                      """By the distributive property, <bookmark mark='l'/> we get the sum of two products."""),
             R2, R3, panel, ["mv_sm"], fijos=T(R2, R3, (3, 3)), moviles=T(R2, R3, (2, 1), (4, 4), (6, 2), (6, 5)), espera=ESP)
        paso(self, tr("""Y al quitar las transposiciones, <bookmark mark='l'/> el vector cambia de lado en los dos productos.""",
                      """And when we remove the transpositions, <bookmark mark='l'/> the vector moves to the other side in both products."""),
             R3, R4, panel, ["regla"], fijos=T(R3, R4, (3, 3)), moviles=T(R3, R4, (2, 1), (1, 2), (5, 4), (4, 5)), espera=ESP + 0.2)
        
        cierra_cadena(self, R0, R4, Es, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> se distribuye en la suma de matrices.""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> distributes over matrix addition."""))
        self.wait(1.0)
        limpia(self, [cabecera, *sello, *panel.mobs()])
        
        # el producto de una matriz por un escalar
        Ep = e_em(44)
        Ep.tex.move_to([0, 2.2, 0])
        np_ = nota(tr(r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$", r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$"), Ep)
        S0 = Linea([VA, "(", LAM, MB, ")"], 44)
        S1 = Linea(["=", "(", LAM, MB, PT, VA], 44)
        S2 = Linea(["=", LAM, "(", MBT, ")", VA], 44)   # λ(Bᵀ)a, como el libro enuncia la propiedad: los paréntesis se desplazan (Marcos, 2026-12-19)
        S3 = Linea(["=", LAM, "(", MBT, VA, ")"], 44)
        S4 = Linea(["=", LAM, "(", VA, MB, ")"], 44)
        cadena = [S0, S1, S2, S3, S4]
        coloca_cadena(cadena, y_sup=0.65, salto=0.8)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de una matriz por un escalar.""",
                                    """Let us now look at the product of a matrix by a scalar.""")) as tracker:
            self.play(FadeIn(Ep.tex), FadeIn(np_), run_time=0.7)
        self.wait(0.5)
        
        paso(self, tr("""Al transponer la matriz multiplicada por el escalar, <bookmark mark='l'/> el vector cambia de lado.""",
                      """When we transpose the matrix multiplied by the scalar, <bookmark mark='l'/> the vector moves to the other side."""),
             S0, S1, panel, ["regla"], moviles=T(S0, S1, (1, 1), (2, 2), (3, 3), (4, 4), (0, 5)), aparecen=[S1(4, 1)], inicio=True, espera=ESP)
        paso(self, tr("""Esa transpuesta <bookmark mark='l'/> es el escalar por la transpuesta de la matriz.""",
                      """That transpose <bookmark mark='l'/> is the scalar times the transpose of the matrix."""),
             S1, S2, panel, ["t_esc"], fijos=T(S1, S2, (2, 1), (3, 3), (5, 5)),
             moviles=[(S1(1, 0), S2(2, 0)), (S1(4, 0), S2(4, 0)), (S1(4, 1), S2(3, 1))], espera=ESP)
        paso(self, tr("""Por la propiedad asociativa, <bookmark mark='l'/> podemos desplazar los paréntesis.<bookmark mark='v4'/>""",
                      """By the associative property, <bookmark mark='l'/> we can move the parentheses."""),
             S2, S3, panel, ["mv_em"], fijos=T(S2, S3, (1, 1), (3, 3)), moviles=T(S2, S3, (2, 2), (5, 4), (4, 5)), espera=ESP)
        paso(self, tr("""Y al quitar la transposición, <bookmark mark='l'/> el vector vuelve a cambiar de lado.""",
                      """And when we remove the transposition, <bookmark mark='l'/> the vector moves to the other side again."""),
             S3, S4, panel, ["regla"], fijos=T(S3, S4, (1, 1), (2, 2), (5, 5)), moviles=T(S3, S4, (4, 3), (3, 4)), espera=ESP + 0.2)
        
        cierra_cadena(self, S0, S4, Ep, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> es asociativo respecto al producto de una matriz por un escalar.""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> is associative with respect to the product of a matrix by a scalar."""))
        self.wait(0.8)
        
        # el resumen de la linealidad, con las dos propiedades en pantalla (Marcos, 2026-12-12)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        F1, F2 = e_sm(54), e_em(54)
        VGroup(F1.tex, F2.tex).arrange(DOWN, buff=1.0).move_to([0, 0.2, 0])
        with self.voiceover(text=tr("""Ya hemos demostrado las dos propiedades. <bookmark mark='l'/> Por tanto, el producto de un vector por una matriz es lineal en la matriz.""",
                                    """We have now proved both properties. <bookmark mark='l'/> Therefore, the product of a vector by a matrix is linear in the matrix.""")) as tracker:
            self.play(FadeIn(F1.tex), FadeIn(F2.tex), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(Indicate(cabecera, color=COLOR_ESCALAR, scale_factor=1.15), run_time=1.2)
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XS, XI, Y_GEN, Y_SIN = [-4.0, 0.0, 4.0], [-2.0, 2.0], 1.2, -1.0
        X4, XI4 = [-4.8, -1.6, 1.6, 4.8], [-3.2, 0.0, 3.2]   # la primera fila, cuando son cuatro expresiones
        G = [Linea(["(", LAM, VA, ")", MB], 48), Linea([LAM, "(", VA, MB, ")"], 48), Linea([VA, "(", LAM, MB, ")"], 48)]
        for l, x in zip(G, XS):
            l.tex.move_to([x, Y_GEN, 0])
        eqG = [tx("=").move_to([x, Y_GEN, 0]) for x in XI]
        # (aB)λ: nace de una copia de λ(aB) y se intercala tras ella (Marcos, 2026-12-19): con paréntesis se ve que el escalar
        # pasa al otro lado de un vector, el producto aB
        GD = Linea(["(", VA, MB, ")", LAM], 48)
        GD.tex.move_to([X4[2], Y_GEN, 0])
        eqN = tx("=").move_to([XI4[1], Y_GEN, 0])
        # sin paréntesis, cada expresión bajo la suya: λaB = aBλ = aλB, por glifos
        H = Linea([LAM, VA, MB, "=", VA, MB, LAM, "=", VA, LAM, MB], 56)
        H.tex.move_to([0, Y_SIN, 0])
        
        with self.voiceover(text=tr("""Hemos demostrado la propiedad asociativa <bookmark mark='y'/> cuando el escalar multiplica al vector, <bookmark mark='x'/> y también cuando multiplica a la matriz.""",
                                    """We have proved the associative property <bookmark mark='y'/> when the scalar multiplies the vector, <bookmark mark='x'/> and also when it multiplies the matrix.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("y")
            self.play(FadeIn(G[0].tex), FadeIn(eqG[0]), FadeIn(G[1].tex), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(eqG[1]), FadeIn(G[2].tex), run_time=0.7)
        self.wait(0.8)
        
        # el escalar a la derecha de un vector (L01-V15), antes de quitar los paréntesis: el producto aB es un vector, y una
        # copia de λ(aB) se convierte en (aB)λ mientras la fila se reparte para dejarle sitio
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado de un vector. <bookmark mark='p'/> Este producto es un vector, <bookmark mark='d'/> así que el escalar también puede ir a su derecha.""",
                                    """Remember that the scalar may be written on either side of a vector. <bookmark mark='p'/> This product is a vector, <bookmark mark='d'/> so the scalar may also be written on its right.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("p")
            prod = [VGroup(*[G[1].g[k] for k in (1, 2, 3, 4)])]
            antes = senala(self, prod, factor=1.2, color=None, borde=LEFT)   # desde su borde izquierdo: no pisa la λ
            self.wait_until_bookmark("d")
            suelta(self, prod, antes)
            self.play(G[0].tex.animate.set_x(X4[0]), eqG[0].animate.set_x(XI4[0]), G[1].tex.animate.set_x(X4[1]),
                      eqG[1].animate.set_x(XI4[2]), G[2].tex.animate.set_x(X4[3]),
                      FadeIn(eqN, rate_func=squish_rate_func(smooth, 0.5, 1)),
                      *[TransformFromCopy(G[1].g[o], GD.g[d]) for o, d in ((1, 0), (2, 1), (3, 2), (4, 3))],
                      TransformFromCopy(G[1].g[0], GD.g[4], path_arc=-PI/2), run_time=1.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, estas cuatro expresiones son iguales. <bookmark mark='s'/> Como la posición de los paréntesis no cambia el resultado, <bookmark mark='w'/> desde ahora las escribiremos sin paréntesis.""",
                                    """So these four expressions are equal. <bookmark mark='s'/> Since the position of the parentheses does not change the result, <bookmark mark='w'/> from now on we will write them without parentheses.""")) as tracker:
            self.wait_until_bookmark("s")
            pars_g = [G[0].g[k] for k in (0, 3)] + [G[1].g[k] for k in (1, 4)] + [GD.g[k] for k in (0, 3)] + [G[2].g[k] for k in (1, 4)]
            # junto a las λ, amarillas, los paréntesis crecen con su color (Marcos, 2026-12-19) y las λ no se apagan: son el
            # símbolo cuya agrupación deciden los paréntesis (auditoría 1, C1)
            antes = senala(self, pars_g, factor=1.5, color=None)
            self.wait_until_bookmark("w")
            suelta(self, pars_g, antes)
            # las tres expresiones sin paréntesis, con los tres sitios de λ: las dos primeras de arriba dan la misma
            viajeros = [G[1].g[k].copy() for k in (0, 2, 3)]
            self.play(*[TransformFromCopy(G[0].g[o], H.g[d]) for o, d in ((1, 0), (2, 1), (4, 2))],
                      *[Transform(v, H.g[d].copy()) for v, d in zip(viajeros, (0, 1, 2))],
                      *[TransformFromCopy(GD.g[o], H.g[d]) for o, d in ((1, 4), (2, 5), (4, 6))],
                      *[TransformFromCopy(G[2].g[o], H.g[d]) for o, d in ((0, 8), (2, 9), (3, 10))],
                      FadeIn(H.g[3]), FadeIn(H.g[7]), run_time=1.3)
            self.remove(*viajeros)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, el escalar puede ocupar cualquier posición. <bookmark mark='v'/> Lo único que no cambia es que el vector multiplica a la matriz por la izquierda.<bookmark mark='v4'/>""",
                                    """Therefore, the scalar can be in any position. <bookmark mark='v'/> The only thing that does not change is that the vector stays on the left of the matrix.""")) as tracker:
            lams = [H.g[k] for k in (0, 6, 9)]
            self.play(*[z.animate.scale(1.4) for z in lams], run_time=0.3)
            self.wait_until_bookmark("v")
            mv = [H.g[k] for k in (1, 2, 4, 5, 8, 10)]
            self.play(*[z.animate.scale(1/1.4) for z in lams], *[z.animate.scale(1.3) for z in mv], run_time=0.3)
        self.wait(1.2)
        self.play(*[z.animate.scale(1/1.3) for z in mv], run_time=0.3)
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r_id, r_fi = e_id(44), e_fila(44)
        r_sv, r_ev, r_sm, r_em = e_sv(42), e_ev(42), e_sm(42), e_em(42)
        t_v = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=32).set_color(GRAY_A)
        t_m = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=32).set_color(GRAY_A)
        r_t = con_t(46)
        VGroup(r_id.tex, r_fi.tex).arrange(RIGHT, buff=1.8).move_to([0, 2.1, 0])
        t_v.move_to([0, 1.2, 0])
        VGroup(r_sv.tex, r_ev.tex).arrange(RIGHT, buff=1.2).move_to([0, 0.55, 0])
        t_m.move_to([0, -0.35, 0])
        VGroup(r_sm.tex, r_em.tex).arrange(RIGHT, buff=1.2).move_to([0, -1.0, 0])
        r_t.tex.move_to([0, -2.35, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='i'/> Un vector por la matriz identidad da ese mismo vector, <bookmark mark='j'/> y una fila de la identidad por una matriz selecciona la fila correspondiente de la matriz.""",
                                    """Let us sum up. <bookmark mark='i'/> A vector times the identity matrix gives that same vector, <bookmark mark='j'/> and a row of the identity times a matrix selects the corresponding row of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r_id.tex), run_time=0.7)
            self.wait_until_bookmark("j")
            self.play(FadeIn(r_fi.tex), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto de un vector por una matriz es lineal en el vector <bookmark mark='m'/> y lineal en la matriz.""",
                                    """The product of a vector by a matrix is linear in the vector <bookmark mark='m'/> and linear in the matrix.""")) as tracker:
            self.play(FadeIn(t_v), FadeIn(r_sv.tex), FadeIn(r_ev.tex), run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(FadeIn(t_m), FadeIn(r_sm.tex), FadeIn(r_em.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Son propiedades análogas a las del producto de una matriz por un vector, <bookmark mark='t'/> y todas se deducen de la misma regla: <bookmark mark='u'/> transponer la matriz, o quitar la transposición, <bookmark mark='w'/> cambia de lado el vector.<bookmark mark='v4'/>""",
                                    """These properties are analogous to those of the product of a matrix by a vector, <bookmark mark='t'/> and they all follow from the same rule: <bookmark mark='u'/> transposing the matrix, or removing the transposition, <bookmark mark='w'/> moves the vector to the other side.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_t.tex), run_time=0.6)
            self.play(Create(marco(r_t.tex)), run_time=0.6)
            # la regla se escenifica como cuando se enseñó (escena 1): la T se señala y el vector viaja al otro lado y vuelve
            self.wait_until_bookmark("u")
            gT = [r_t.g[r_t(3, 1)]]
            antes = senala(self, gT, factor=1.4)
            self.wait_until_bookmark("w")
            suelta(self, gT, antes)
            viajero = r_t.g[r_t(0, 0)].copy().set_color(COLOR_ESCALAR)
            self.play(Transform(viajero, r_t.g[r_t(4, 0)].copy().set_color(COLOR_ESCALAR), path_arc=-PI/2),
                      rate_func=there_and_back_with_pause, run_time=2.0)
            self.remove(viajero)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con este vídeo termina la segunda lección. En el próximo vídeo empezaremos la tercera lección, con el producto de dos matrices.""",
                                    """This video ends the second lecture. In the next video we will start the third lecture, with the product of two matrices.""")) as tracker:
            pass
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V10_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V10_E01_Herramienta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        F4 = 44
        # primera línea: (1, 2,) [1 0 2; 3 1 0] = 1 (1, 0, 2,) + 2 (3, 1, 0,) = (7, 2, 2,)
        N = matriz([[1, 3], [0, 1], [2, 0]], [COLOR_MB]*3)
        ah = hvec(["1", "2"], [COLOR_VA]*2)
        c1 = [tx("1", COLOR_VA, F4), tx("2", COLOR_VA, F4)]
        f1 = [hvec(["1", "0", "2"], [COLOR_MB]*3), hvec(["3", "1", "0"], [COLOR_MB]*3)]
        e1a, e1b, p1, r1 = tx("=", font_size=F4), tx("=", font_size=F4), tx("+", font_size=F4), hvec(["7", "2", "2"])
        L1 = [ah, N, e1a, c1[0], f1[0], p1, c1[1], f1[1], e1b, r1]
        fila(L1, pegados=(0, 3, 6)).move_to([0, 1.8, 0])
        # segunda línea: la transpuesta por el vector, en vertical; cada coeficiente a la derecha de su columna
        NT = matriz([[1, 0, 2], [3, 1, 0]], [COLOR_MB]*2)
        av = vector_col([1, 2], COLOR_VA)
        k2 = [vector_col([1, 0, 2], COLOR_MB), vector_col([3, 1, 0], COLOR_MB)]
        c2 = [tx("1", COLOR_VA, F4), tx("2", COLOR_VA, F4)]
        e2a, e2b, p2, r2 = tx("=", font_size=F4), tx("=", font_size=F4), tx("+", font_size=F4), vector_col([7, 2, 2])
        L2 = [NT, av, e2a, k2[0], c2[0], p2, k2[1], c2[1], e2b, r2]
        fila(L2, pegados=(0, 3, 6)).move_to([0, -0.2, 0])
        VGroup(*L2).shift((e1a.get_x() - e2a.get_x())*RIGHT)
        # el resultado de la segunda cuenta, escrito también en horizontal y bajo el de la primera: se ve de un vistazo que
        # los dos productos dan el mismo vector (Marcos, 2026-12-19)
        e2c, r2h = tx("=", font_size=F4), hvec(["7", "2", "2"])
        r2h.move_to([max(r1.get_x(), r2.get_right()[0] + 0.75 + r2h.width/2), r2.get_y(), 0])
        e2c.move_to([(r2.get_right()[0] + r2h.get_left()[0])/2, r2.get_y(), 0])
        VGroup(*L1, *L2, e2c, r2h).set_x(0)
        E = con_t(54)
        E.tex.move_to([0, -1.95, 0])
        plan = [Tex(t, font_size=32) for t in (tr("transponer", "transpose"),
                                              tr("propiedad ya demostrada", "property already proved"),
                                              tr("quitar la transposición", "remove the transposition"))]
        flechas = [tx(r"\rightarrow", GRAY_B, 36) for _ in range(2)]
        VGroup(plan[0], flechas[0], plan[1], flechas[1], plan[2]).arrange(RIGHT, buff=0.35).move_to([0, -3.0, 0])
        
        with self.voiceover(text=tr("""En este vídeo veremos las propiedades del producto de un vector por una matriz.""",
                                    """In this video we will see the properties of the product of a vector by a matrix.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Tomemos este vector <bookmark mark='m'/> y esta matriz. <bookmark mark='c'/> Su producto es una combinación lineal de las filas de la matriz, <bookmark mark='k'/> con las componentes del vector como coeficientes.""",
                                    """Let us take this vector <bookmark mark='m'/> and this matrix. <bookmark mark='c'/> Their product is a linear combination of the rows of the matrix, <bookmark mark='k'/> with the components of the vector as coefficients.""")) as tracker:
            self.play(FadeIn(ah), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(N), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(e1a), FadeIn(p1), *[FadeIn(adorno(f)) for f in f1],
                      *[TransformFromCopy(N.get_rows()[i], VGroup(*comps(f1[i]))) for i in range(2)], run_time=1.2)
            self.wait_until_bookmark("k")
            self.play(*[TransformFromCopy(comps(ah)[i], c1[i]) for i in range(2)], run_time=0.9)
            self.play(FadeIn(e1b), FadeIn(r1), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las filas de la matriz <bookmark mark='f'/> son las columnas de su transpuesta. <bookmark mark='p'/> Por eso, el producto de la transpuesta por el vector <bookmark mark='c'/> es la misma combinación lineal.""",
                                    """The rows of the matrix <bookmark mark='f'/> are the columns of its transpose. <bookmark mark='p'/> So the product of the transpose by the vector <bookmark mark='c'/> is the same linear combination.""")) as tracker:
            # cada fila se destaca y pasa a ser una columna de la transpuesta, de una en una (Marcos, 2026-12-12)
            fN = list(N.get_rows())
            self.wait_until_bookmark("f")
            self.play(FadeIn(NT.get_brackets()), run_time=0.25)
            for i in range(2):   # con una franja que viaja con la fila y pasa a ser vertical (Marcos, 2026-12-19)
                fr = franja_fila(N, i)
                self.play(FadeIn(fr), run_time=0.2)
                self.play(TransformFromCopy(fN[i], NT.get_columns()[i]), Transform(fr, franja_columna(NT, i)), run_time=0.7)
                self.play(FadeOut(fr), run_time=0.2)
            self.wait_until_bookmark("p")
            self.play(FadeIn(av.get_brackets()), *[TransformFromCopy(comps(ah)[i], av.get_entries()[i]) for i in range(2)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(e2a), FadeIn(p2), *[FadeIn(k.get_brackets()) for k in k2],
                      *[TransformFromCopy(NT.get_columns()[i], k2[i].get_entries()) for i in range(2)],
                      *[TransformFromCopy(av.get_entries()[i], c2[i]) for i in range(2)], run_time=1.2)
            self.play(FadeIn(e2b), FadeIn(r2), run_time=0.6)
        # el vector de la segunda cuenta se escribe en horizontal y se señala con el de la primera: son el mismo vector
        self.play(FadeIn(e2c), FadeIn(adorno(r2h)), *[TransformFromCopy(r2.get_entries()[i], comps(r2h)[i]) for i in range(3)], run_time=0.8)
        antes = senala(self, [r1, r2h], factor=1.12)
        self.wait(0.9)
        suelta(self, [r1, r2h], antes)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Ya demostramos que <bookmark mark='e'/> un vector por una matriz <bookmark mark='r'/> es igual a la transpuesta de la matriz por el vector.""",
                                    """We have already proved that <bookmark mark='e'/> the product of a vector by a matrix <bookmark mark='r'/> is the product of the transpose by the vector.""")) as tracker:
            izq, der = lados(E)
            self.wait_until_bookmark("e")
            self.play(FadeIn(izq), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(der), run_time=0.8)
            entera(self, E)
            self.play(Create(marco(E.tex)), run_time=0.6)
        self.wait(1.0)
        
        # la regla de reescritura, dicha como la de los índices de L01-V11: la T se señala y el vector viaja al otro lado y vuelve
        with self.voiceover(text=tr("""De aquí sale una regla de reescritura: <bookmark mark='t'/> transponer la matriz, o quitar la transposición, <bookmark mark='v'/> cambia de lado el vector.<bookmark mark='v2'/>""",
                                    """This gives us a rewriting rule: <bookmark mark='t'/> transposing the matrix, or removing the transposition, <bookmark mark='v'/> moves the vector to the other side.""")) as tracker:
            self.wait_until_bookmark("t")
            gT = [E.g[E(3, 1)]]
            antes = senala(self, gT, factor=1.4)
            self.wait_until_bookmark("v")
            suelta(self, gT, antes)
            viajero = E.g[E(0, 0)].copy().set_color(COLOR_ESCALAR)
            self.play(Transform(viajero, E.g[E(4, 0)].copy().set_color(COLOR_ESCALAR), path_arc=-PI/2),
                      rate_func=there_and_back_with_pause, run_time=2.0)
            self.remove(viajero)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con esta regla demostraremos todas las propiedades, y siempre del mismo modo: <bookmark mark='a'/> transponemos la matriz, <bookmark mark='b'/> aplicamos una propiedad ya demostrada del producto de una matriz por un vector, <bookmark mark='c'/> y quitamos la transposición.""",
                                    """With this rule we will prove all the properties, always in the same way: <bookmark mark='a'/> we transpose the matrix, <bookmark mark='b'/> we apply a property already proved for the product of a matrix by a vector, <bookmark mark='c'/> and we remove the transposition.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(plan[0]), run_time=0.5)
            self.wait_until_bookmark("b")
            self.play(FadeIn(flechas[0]), FadeIn(plan[1]), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(flechas[1]), FadeIn(plan[2]), run_time=0.5)
        self.wait(1.3)

class L02_V10_E02_Identidad(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Un vector por la identidad", "A vector times the identity"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F4 = 44
        I3 = matriz([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
        ah = hvec(["2", "5", "7"], [COLOR_VA]*3)
        cs = [tx(s, COLOR_VA, F4) for s in "257"]
        fs = [hvec(list(s)) for s in ("100", "010", "001")]
        pl = [tx("+", font_size=F4) for _ in range(2)]
        eq0, eq1, res = tx("=", font_size=F4), tx("=", font_size=F4), hvec(["2", "5", "7"], [COLOR_VA]*3)
        LC = [eq0, cs[0], fs[0], pl[0], cs[1], fs[1], pl[1], cs[2], fs[2], eq1, res]
        fila(LC, pegados=(1, 4, 7)).move_to([0.3, 0.15, 0])
        # el paso intermedio de L02-V05 (Marcos, 2026-12-19): cada fila ya multiplicada por su coeficiente, bajo su sumando;
        # el coeficiente ocupa la posición del uno y los ceros se mantienen. El resultado cierra esa segunda línea.
        Y2 = LC[0].get_y() - 0.85
        pv = [hvec(list(t), [COLOR_VA if k == j else None for k in range(3)]) for j, t in enumerate(("200", "050", "007"))]
        pl2 = [tx("+", font_size=F4) for _ in range(2)]
        eq2 = tx("=", font_size=F4)
        for j in range(3):
            pv[j].move_to([fs[j].get_x(), Y2, 0])
        for k in range(2):
            pl2[k].move_to([pl[k].get_x(), Y2, 0])
        eq2.move_to([eq0.get_x(), Y2, 0])
        VGroup(eq1, res).set_y(Y2)
        fila([ah, I3], buff=0.12)
        VGroup(ah, I3).shift((LC[0].get_left()[0] - 0.6 - ah.get_left()[0])*RIGHT + (1.7 - I3.get_y())*UP)
        Eg = e_id(54)
        Eg.tex.move_to([0, -1.9, 0])
        ng = nota(tr(r"$\Mat{I}$ de orden $m$, \quad $\Vect{a}\in\R[m]$", r"$\Mat{I}$ of order $m$, \quad $\Vect{a}\in\R[m]$"), Eg, 32)
        
        with self.voiceover(text=tr("""Empecemos por la matriz identidad. <bookmark mark='v'/> Multipliquemos este vector <bookmark mark='i'/> por la identidad de orden tres.""",
                                    """Let us start with the identity matrix. <bookmark mark='v'/> We multiply this vector <bookmark mark='i'/> by the identity of order three.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("v")
            self.play(FadeIn(ah), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(FadeIn(I3), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es una combinación lineal de las filas de la identidad.<bookmark mark='v2'/>""",
                                    """The product is a linear combination of the rows of the identity.""")) as tracker:
            self.play(FadeIn(eq0), FadeIn(pl[0]), FadeIn(pl[1]), *[FadeIn(adorno(f)) for f in fs],
                      *[TransformFromCopy(I3.get_rows()[i], VGroup(*comps(fs[i]))) for i in range(3)],
                      *[TransformFromCopy(comps(ah)[i], cs[i]) for i in range(3)], run_time=1.5)
        self.wait(0.6)
        
        # el mismo razonamiento que en L02-V05 con las columnas, y con las mismas palabras, para que se reconozca
        unos_ = [comps(fs[j])[j] for j in range(3)]
        ceros_ = [comps(pv[j])[i] for j in range(3) for i in range(3) if i != j]
        with self.voiceover(text=tr("""Cada fila tiene <bookmark mark='u'/> un solo uno. Al multiplicarla por su coeficiente, el coeficiente <bookmark mark='q'/> queda en la posición de ese uno, <bookmark mark='z'/> y las demás componentes son cero.""",
                                    """Each row has <bookmark mark='u'/> a single component equal to one. When we multiply it by its coefficient, the coefficient <bookmark mark='q'/> ends up in the position of that one, <bookmark mark='z'/> and the other components are zero.""")) as tracker:
            self.wait_until_bookmark("u")
            a1 = senala(self, unos_, factor=1.4)
            self.wait_until_bookmark("q")
            suelta(self, unos_, a1)
            self.play(FadeIn(eq2), FadeIn(pl2[0]), FadeIn(pl2[1]), *[FadeIn(adorno(v)) for v in pv],
                      *[TransformFromCopy(VGroup(comps(fs[j])[i], cs[j]), comps(pv[j])[i]) for j in range(3) for i in range(3)], run_time=1.2)
            self.wait_until_bookmark("z")
            a2 = senala(self, ceros_, factor=1.3)
        self.wait(0.6)
        suelta(self, ceros_, a2)
        self.wait(0.4)
        
        # la misma frase (y la misma toma) que en L02-V05
        with self.voiceover(text=tr("""Al sumar los tres vectores, <bookmark mark='o'/> obtenemos el vector de partida.<bookmark mark='v3'/>""",
                                    """Adding the three vectors, <bookmark mark='o'/> we get the vector we started with.""")) as tracker:
            self.wait_until_bookmark("o")
            self.play(FadeIn(eq1), FadeIn(adorno(res)),
                      *[TransformFromCopy(VGroup(*[comps(pv[j])[i] for j in range(3)]), comps(res)[i]) for i in range(3)], run_time=1.0)
            antes = senala(self, [ah, res], factor=1.12)
        self.wait(0.8)
        suelta(self, [ah, res], antes)
        
        enuncia(self, Eg, tr("""Un vector por la matriz identidad <bookmark mark='r'/> da ese mismo vector.<bookmark mark='v2'/>""",
                             """A vector times the identity matrix <bookmark mark='r'/> gives that same vector."""), extra=[ng])
        self.wait(1.0)
        # el enunciado se queda y sube a su sitio con sus órdenes (no se va y vuelve); lo demás se retira (auditoría 1, C4)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello and m is not Eg.tex and m is not ng], run_time=0.6)
        
        # la demostración: a I = I^T a = I a = a
        E2 = Eg
        E2_fin = Eg.tex.copy().scale(48/54).move_to([0, 2.2, 0])
        ng_fin = ng.copy().next_to(E2_fin, DOWN, buff=0.3)
        K0, K1, K2, K3 = Linea([VA, MI], 44), Linea(["=", MIT, VA], 44), Linea(["=", MI, VA], 44), Linea(["=", VA], 44)
        cadena = [K0, K1, K2, K3]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85)   # bajo los órdenes, como en las escenas 4 y 5: el enunciado no parece su primera línea
        panel = Panel(self, ["regla"], ["sim", "iv"], T_REGLA, T_VISTAS)
        
        # el panel: las propiedades que usa la demostración, siempre a la vista (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='c'/> Usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='d'/> y dos propiedades de la matriz identidad.""",
                                    """Let us prove it. <bookmark mark='c'/> We will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='d'/> and two properties of the identity matrix.<bookmark mark='v3'/>""")) as tracker:
            self.play(Transform(Eg.tex, E2_fin), Transform(ng, ng_fin), run_time=0.8)
            # cada grupo de piezas, señalado mientras la voz habla de él (las propiedades las nombran después los pasos)
            panel.presenta([("c", ["regla"], [FadeIn(panel.izq)]), ("d", ["sim", "iv"], [FadeIn(panel.der)])])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Partimos del vector por la identidad.<bookmark mark='v3'/>""", """We start from the vector times the identity.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(K0.tex), run_time=0.6)
        self.wait(0.4)
        
        paso(self, tr("""Al transponer la identidad, <bookmark mark='l'/> el vector cambia de lado.<bookmark mark='v2'/>""",
                      """When we transpose the identity, <bookmark mark='l'/> the vector moves to the other side."""),
             K0, K1, panel, ["regla"], moviles=T(K0, K1, (0, 2), (1, 1)), aparecen=[K1(1, 1)])
        paso(self, tr("""La matriz identidad es simétrica, <bookmark mark='l'/> así que es igual a su transpuesta.""",
                      """The identity matrix is symmetric, <bookmark mark='l'/> so it is equal to its transpose."""),
             K1, K2, panel, ["sim"], fijos=T(K1, K2, (1, 1), (2, 2)))
        paso(self, tr("""Y ya vimos que la matriz identidad por un vector <bookmark mark='l'/> da ese mismo vector.<bookmark mark='v2'/>""",
                      """And we have already seen that the identity matrix times a vector <bookmark mark='l'/> gives that same vector.<bookmark mark='v2'/>"""),
             K2, K3, panel, ["iv"], moviles=T(K2, K3, (2, 1)), espera=0.6)
        
        cierra_cadena(self, K0, K3, E2, tr("""Así pues, <bookmark mark='e'/> un vector por la matriz identidad da ese mismo vector.<bookmark mark='v2'/>""",
                                            """So <bookmark mark='e'/> a vector times the identity matrix gives that same vector."""))
        self.wait(1.3)

class L02_V10_E03_FilaIdentidad(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Una fila de la identidad por una matriz", "A row of the identity times a matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F4 = 44
        A = matriz([[1, 3, 5], [2, 4, 6]], [COLOR_MB]*2)
        eh = hvec(["0", "1", "0"])
        cs = [tx(s, WHITE, F4) for s in "010"]
        fs = [hvec(list(s), [COLOR_MB]*2) for s in ("12", "34", "56")]
        pl = [tx("+", font_size=F4) for _ in range(2)]
        eq0, eq1, res = tx("=", font_size=F4), tx("=", font_size=F4), hvec(["3", "4"], [COLOR_MB]*2)
        LC = [eq0, cs[0], fs[0], pl[0], cs[1], fs[1], pl[1], cs[2], fs[2], eq1, res]
        fila(LC, pegados=(1, 4, 7)).move_to([0.3, -0.25, 0])
        fila([eh, A], buff=0.12)
        VGroup(eh, A).shift((LC[0].get_left()[0] - 0.6 - eh.get_left()[0])*RIGHT + (1.55 - A.get_y())*UP)
        # el nombre del vector: atenuado y unido a él por una llave, encima, para que no parezca otro factor (Marcos, 2026-12-12)
        llave = Brace(eh, UP, buff=0.12, color=GRAY_C).set_stroke(width=0)
        quien = VGroup(llave, tx(r"\VectF{I}{2}", GRAY_C, 44).next_to(llave, UP, buff=0.12))
        Eg = e_fila(54)
        Eg.tex.move_to([0, -1.7, 0])
        ng = nota(tr(r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ de orden $m$", r"$\Mat{A}\in\R[m\times n]$, \quad $\Mat{I}$ of order $m$"), Eg, 32)
        
        with self.voiceover(text=tr("""Multipliquemos ahora la segunda fila de la identidad <bookmark mark='u'/> por esta matriz.""",
                                    """Let us now multiply the second row of the identity <bookmark mark='u'/> by this matrix.""")) as tracker:
            self.play(Write(cabecera), FadeIn(eh), FadeIn(quien), run_time=1.0)
            self.wait_until_bookmark("u")
            self.play(FadeIn(A), run_time=0.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Su producto es esta combinación lineal de las filas de la matriz.""",
                                    """Their product is this linear combination of the rows of the matrix.""")) as tracker:
            self.play(FadeIn(eq0), FadeIn(pl[0]), FadeIn(pl[1]), *[FadeIn(adorno(f)) for f in fs],
                      *[TransformFromCopy(A.get_rows()[i], VGroup(*comps(fs[i]))) for i in range(3)],
                      *[TransformFromCopy(comps(eh)[i], cs[i]) for i in range(3)], run_time=1.5)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Las filas multiplicadas por cero dan el vector nulo, <bookmark mark='s'/> así que solo queda la que se multiplica por uno: <bookmark mark='e'/> el producto selecciona la segunda fila de la matriz.""",
                                    """The rows multiplied by zero give the zero vector, <bookmark mark='s'/> so only the row multiplied by one is left: <bookmark mark='e'/> the product selects the second row of the matrix.""")) as tracker:
            nulos = [cs[0], fs[0], cs[2], fs[2]]
            antes = senala(self, [cs[0], cs[2]], factor=1.3)
            self.wait_until_bookmark("s")
            suelta(self, [cs[0], cs[2]], antes)
            self.play(*[x.animate.set_opacity(0.3) for x in nulos], run_time=0.4)
            antes = senala(self, [cs[1]], factor=1.3)
            self.wait_until_bookmark("e")
            suelta(self, [cs[1]], antes)
            self.play(FadeIn(eq1), FadeIn(adorno(res)), *[TransformFromCopy(comps(fs[1])[k], comps(res)[k]) for k in range(2)], run_time=0.9)
            ff = franja_fila(A, 1)
            self.play(FadeIn(ff), run_time=0.25)
        self.wait(0.8)
        self.play(FadeOut(ff), run_time=0.25)
        
        enuncia(self, Eg, tr("""Una fila de la identidad por una matriz <bookmark mark='r'/> da la fila correspondiente de la matriz.""",
                             """A row of the identity times a matrix <bookmark mark='r'/> gives the corresponding row of the matrix.<bookmark mark='v2'/>"""), extra=[ng])
        self.wait(1.0)
        # el enunciado se queda y sube a su sitio con sus órdenes; lo demás se retira (auditoría 1, C4)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello and m is not Eg.tex and m is not ng], run_time=0.6)
        
        # la demostración: (i|I) A = A^T (i|I) = A^T (I|i) = (A^T)|i = i|A
        E2 = Eg
        E2_fin = Eg.tex.copy().scale(48/54).move_to([0, 2.2, 0])
        ng_fin = ng.copy().next_to(E2_fin, DOWN, buff=0.3)
        L0, L1, L2, L3, L4 = Linea([FII, MA], 44), Linea(["=", MAT, FII], 44), Linea(["=", MAT, CII], 44), Linea(["=", TCA], 44), Linea(["=", FA], 44)
        cadena = [L0, L1, L2, L3, L4]
        coloca_cadena(cadena, y_sup=0.5, salto=0.8)   # bajo los órdenes: el enunciado no parece su primera línea
        panel = Panel(self, ["regla"], ["simfc", "col", "tcol"], T_REGLA, T_VISTAS)
        
        # el panel: las propiedades que usa la demostración, siempre a la vista (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='c'/> Usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='d'/> y tres propiedades ya vistas.""",
                                    """Let us prove it. <bookmark mark='c'/> We will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='d'/> and three properties we have already seen.<bookmark mark='v2'/>""")) as tracker:
            self.play(Transform(Eg.tex, E2_fin), Transform(ng, ng_fin), run_time=0.8)
            panel.presenta([("c", ["regla"], [FadeIn(panel.izq)]), ("d", ["simfc", "col", "tcol"], [FadeIn(panel.der)])])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Partimos de una fila de la identidad por la matriz.""", """We start from a row of the identity times the matrix.""")) as tracker:
            self.play(FadeIn(L0.tex), run_time=0.6)
        self.wait(0.4)
        
        paso(self, tr("""Al transponer la matriz, <bookmark mark='l'/> esa fila de la identidad cambia de lado.""",
                      """When we transpose the matrix, <bookmark mark='l'/> that row of the identity moves to the other side."""),
             L0, L1, panel, ["regla"], moviles=T(L0, L1, (0, 2), (1, 1)), aparecen=[L1(1, 1)])
        paso(self, tr("""Como la identidad es simétrica, <bookmark mark='l'/> esa fila es también una de sus columnas.""",
                      """Since the identity is symmetric, <bookmark mark='l'/> that row is also one of its columns."""),
             L1, L2, panel, ["simfc"], fijos=T(L1, L2, (1, 1)) + [(L1(2, k), L2(2, k)) for k in (0, 2, 4)],
             moviles=[(L1(2, 1), L2(2, 3)), (L1(2, 3), L2(2, 1))])
        paso(self, tr("""Ya vimos que una matriz por una columna de la identidad <bookmark mark='l'/> selecciona la columna correspondiente: aquí, una columna de la transpuesta.""",
                      """We have already seen that a matrix times a column of the identity <bookmark mark='l'/> selects the corresponding column: here, a column of the transpose."""),
             L2, L3, panel, ["col"], moviles=[(L2(1, 0), L3(1, 1)), (L2(1, 1), L3(1, 2)), (L2(2, 0), L3(1, 0)), (L2(2, 4), L3(1, 3)),
                                     (L2(2, 2), L3(1, 4)), (L2(2, 3), L3(1, 5))])
        paso(self, tr("""Y esa columna de la transpuesta <bookmark mark='l'/> es la fila correspondiente de la matriz.""",
                      """And that column of the transpose <bookmark mark='l'/> is the corresponding row of the matrix.<bookmark mark='v3'/>"""),
             L3, L4, panel, ["tcol"], moviles=[(L3(1, 1), L4(1, 2)), (L3(1, 4), L4(1, 1)), (L3(1, 5), L4(1, 0))], espera=0.6)
        
        cierra_cadena(self, L0, L4, E2, tr("""Así pues, <bookmark mark='e'/> una fila de la identidad por una matriz selecciona la fila correspondiente de la matriz.""",
                                            """So <bookmark mark='e'/> a row of the identity times a matrix selects the corresponding row of the matrix."""))
        self.wait(1.3)

class L02_V10_E04_LinealVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        
        # la suma de vectores: (a + b) C = C^T (a + b) = C^T a + C^T b = a C + b C
        Es = e_sv(44)
        Es.tex.move_to([0, 2.2, 0])
        ns = nota(tr(r"$\Vect{a},\,\Vect{b}\in\R[m]$, \quad $\Mat{C}\in\R[m\times n]$", r"$\Vect{a},\,\Vect{b}\in\R[m]$, \quad $\Mat{C}\in\R[m\times n]$"), Es)
        P0 = Linea(["(", VA, "+", VB, ")", MC], 44)
        P1 = Linea(["=", MCT, "(", VA, "+", VB, ")"], 44)
        P2 = Linea(["=", MCT, VA, "+", MCT, VB], 44)
        P3 = Linea(["=", VA, MC, "+", VB, MC], 44)
        cadena = [P0, P1, P2, P3]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85)
        panel = Panel(self, ["regla"], ["mv_sv", "mv_ev"], T_REGLA, T_MV)
        
        enuncia(self, Es, tr("""Veamos ahora la suma de vectores. Queremos demostrar que el producto de un vector por una matriz <bookmark mark='r'/> se distribuye en esa suma.<bookmark mark='v2'/>""",
                             """Let us now look at vector addition. We want to prove that the product of a vector by a matrix <bookmark mark='r'/> distributes over the sum."""),
                extra=[ns], antes=[Write(cabecera)])
        self.wait(0.8)
        
        # el panel: las propiedades que usan las dos demostraciones, siempre a la vista (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""Usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='d'/> y dos propiedades ya demostradas del producto de una matriz por un vector: <bookmark mark='s'/> es distributivo respecto a la suma de vectores, <bookmark mark='x'/> y asociativo respecto al producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """We will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='d'/> and two properties we have already proved for the product of a matrix by a vector: <bookmark mark='s'/> it distributes over vector addition, <bookmark mark='x'/> and it is associative with respect to the product of a vector by a scalar.<bookmark mark='v2'/>""")) as tracker:
            panel.presenta([(None, ["regla"], [FadeIn(panel.izq)]), ("d", [], [FadeIn(panel.der)]),
                            ("s", ["mv_sv"], []), ("x", ["mv_ev"], [])])
        self.wait(0.8)
        
        paso(self, tr("""Partimos del lado izquierdo. <bookmark mark='n'/> Al transponer la matriz, <bookmark mark='l'/> la suma de los dos vectores cambia de lado.""",
                      """We start from the left-hand side. <bookmark mark='n'/> When we transpose the matrix, <bookmark mark='l'/> the sum of the two vectors moves to the other side."""),
             P0, P1, panel, ["regla"], nombra="n", moviles=T(P0, P1, (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 1)), aparecen=[P1(1, 1)], inicio=True)
        paso(self, tr("""Por la propiedad distributiva, <bookmark mark='l'/> obtenemos la suma de dos productos.<bookmark mark='v3'/>""",
                      """By the distributive property, <bookmark mark='l'/> we get the sum of two products."""),
             P1, P2, panel, ["mv_sv"], fijos=T(P1, P2, (1, 1)), moviles=T(P1, P2, (3, 2), (4, 3), (5, 5)) + [(P1(1, k), P2(4, k)) for k in (0, 1)])
        paso(self, tr("""Y al quitar las transposiciones, <bookmark mark='l'/> cada vector cambia de lado.""",
                      """And when we remove the transpositions, <bookmark mark='l'/> each vector moves to the other side."""),
             P2, P3, panel, ["regla"], fijos=T(P2, P3, (3, 3)), moviles=T(P2, P3, (2, 1), (1, 2), (5, 4), (4, 5)), espera=0.6)
        
        cierra_cadena(self, P0, P3, Es, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> se distribuye en la suma de vectores.""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> distributes over vector addition."""))
        self.wait(1.0)
        limpia(self, [cabecera, *sello, *panel.mobs()])
        
        # el producto de un vector por un escalar: (λ a) B = B^T (λ a) = λ (B^T a) = λ (a B)
        Ep = e_ev(44)
        Ep.tex.move_to([0, 2.2, 0])
        np_ = nota(tr(r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$", r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$"), Ep)
        Q0 = Linea(["(", LAM, VA, ")", MB], 44)
        Q1 = Linea(["=", MBT, "(", LAM, VA, ")"], 44)
        Q2 = Linea(["=", LAM, "(", MBT, VA, ")"], 44)
        Q3 = Linea(["=", LAM, "(", VA, MB, ")"], 44)
        cadena = [Q0, Q1, Q2, Q3]
        coloca_cadena(cadena, y_sup=0.55, salto=0.85)
        
        enuncia(self, Ep, tr("""Veamos ahora el producto de un vector por un escalar. Queremos demostrar <bookmark mark='r'/> la propiedad asociativa.""",
                             """Let us now look at the product of a vector by a scalar. We want to prove <bookmark mark='r'/> the associative property."""),
                extra=[np_])
        self.wait(0.8)
        
        paso(self, tr("""De nuevo, al transponer la matriz, <bookmark mark='l'/> el vector multiplicado por el escalar cambia de lado.""",
                      """Again, when we transpose the matrix, <bookmark mark='l'/> the vector multiplied by the scalar moves to the other side."""),
             Q0, Q1, panel, ["regla"], moviles=T(Q0, Q1, (0, 2), (1, 3), (2, 4), (3, 5), (4, 1)), aparecen=[Q1(1, 1)], inicio=True)
        paso(self, tr("""Por la propiedad asociativa, <bookmark mark='l'/> el escalar pasa delante del producto.""",
                      """By the associative property, <bookmark mark='l'/> the scalar moves in front of the product."""),
             Q1, Q2, panel, ["mv_ev"], moviles=T(Q1, Q2, (3, 1), (2, 2), (1, 3), (4, 4), (5, 5)))
        paso(self, tr("""Y al quitar la transposición, <bookmark mark='l'/> el vector vuelve a cambiar de lado.""",
                      """And when we remove the transposition, <bookmark mark='l'/> the vector moves to the other side again."""),
             Q2, Q3, panel, ["regla"], fijos=T(Q2, Q3, (1, 1), (2, 2), (5, 5)), moviles=T(Q2, Q3, (4, 3), (3, 4)), espera=0.6)
        
        cierra_cadena(self, Q0, Q3, Ep, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> es asociativo respecto al producto de un vector por un escalar.<bookmark mark='v3'/>""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> is associative with respect to the product of a vector by a scalar."""))
        self.wait(0.8)
        
        # el resumen de la linealidad, con las dos propiedades en pantalla (Marcos, 2026-12-12)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        F1, F2 = e_sv(54), e_ev(54)
        VGroup(F1.tex, F2.tex).arrange(DOWN, buff=1.0).move_to([0, 0.2, 0])
        with self.voiceover(text=tr("""Ya hemos demostrado las dos propiedades. <bookmark mark='l'/> Por tanto, el producto de un vector por una matriz es lineal en el vector.<bookmark mark='v2'/>""",
                                    """We have now proved both properties. <bookmark mark='l'/> Therefore, the product of a vector by a matrix is linear in the vector.""")) as tracker:
            self.play(FadeIn(F1.tex), FadeIn(F2.tex), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(Indicate(cabecera, color=COLOR_ESCALAR, scale_factor=1.15), run_time=1.2)
        self.wait(1.3)

class L02_V10_E05_LinealMatriz(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        
        # la suma de matrices: su enunciado es el primero de los dos que se presentan juntos (D1), que no se va tras la tarjeta
        Es = e_sm(44)
        Es.tex.move_to([0, 2.2, 0])
        ns = nota(tr(r"$\Vect{a}\in\R[m]$, \quad $\Mat{B},\,\Mat{C}\in\R[m\times n]$", r"$\Vect{a}\in\R[m]$, \quad $\Mat{B},\,\Mat{C}\in\R[m\times n]$"), Es)
        R0 = Linea([VA, "(", MB, "+", MC, ")"], 44)
        R1 = Linea(["=", "(", MB, "+", MC, PT, VA], 44)
        R2 = Linea(["=", "(", MBT, "+", MCT, ")", VA], 44)
        R3 = Linea(["=", MBT, VA, "+", MCT, VA], 44)
        R4 = Linea(["=", VA, MB, "+", VA, MC], 44)
        cadena = [R0, R1, R2, R3, R4]
        coloca_cadena(cadena, y_sup=0.65, salto=0.8)
        ESP = 0.3   # tras la tarjeta, los pasos van más seguidos: el alumno ya ha visto el esquema cuatro veces y acaba de intentarlo (auditoría 1, O1)
        panel = Panel(self, ["regla", "t_suma", "t_esc"], ["mv_sm", "mv_em"], tr("Transposición", "Transposition"), T_MV)
        
        # las dos propiedades, enunciadas juntas, y una sola tarjeta de pausa; las propiedades que hacen falta están en el
        # panel, presentadas antes de la tarjeta, que las recuadra como pista (Marcos, 2026-12-12):
        # en el vector se han demostrado las dos; en la matriz, el alumno las intenta y después se muestran
        D1, D2 = Es, e_em(44)
        D2.tex.move_to([0, 1.2, 0])
        nd = ns.copy().move_to([0, 0.5, 0])   # los órdenes, bajo los dos enunciados; tras la tarjeta suben bajo el primero
        
        self.wait(0.5)   # una pausa breve al cambiar de tema (Marcos, 2026-12-12)
        # «La misma operación», para no repetir «el producto de un vector por una matriz» tan seguido (Marcos, 2026-12-12)
        with self.voiceover(text=tr("""La misma operación también es lineal en la matriz: <bookmark mark='e'/> es distributiva respecto a la suma de matrices, <bookmark mark='r'/> y asociativa respecto al producto de una matriz por un escalar.<bookmark mark='v4'/>""",
                                    """The same operation is also linear in the matrix: <bookmark mark='e'/> it distributes over matrix addition, <bookmark mark='r'/> and it is associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(D1.tex), FadeIn(nd), run_time=0.7)
            self.wait_until_bookmark("r")
            self.play(FadeIn(D2.tex), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarlas usaremos que transponer la matriz cambia de lado el vector, <bookmark mark='s'/> dos propiedades de la transposición, <bookmark mark='p'/> y la linealidad en la matriz del producto de una matriz por un vector.""",
                                    """To prove them, we will use the fact that transposing the matrix moves the vector to the other side, <bookmark mark='s'/> two properties of transposition, <bookmark mark='p'/> and the fact that the product of a matrix by a vector is linear in the matrix.""")) as tracker:
            # con cinco piezas, la voz no las recita una a una (Marcos, 2026-12-12; auditoría 1, O2): cada paso nombra después la suya
            panel.presenta([(None, ["regla"], [FadeIn(panel.izq)]), ("s", ["t_suma", "t_esc"], []),
                            ("p", ["mv_sm", "mv_em"], [FadeIn(panel.der)])])
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr("Demuestre las dos propiedades.", "Prove both properties."),
                               invitacion_voz=tr("""Pause el vídeo e intente demostrar las dos propiedades.<bookmark mark='v3'/>""",
                                                 """Pause the video and try to prove both properties."""),
                               al_invitar=lambda: panel.pista("regla", "t_suma", "t_esc", "mv_sm", "mv_em"))
        panel.quita_pista()
        # la primera propiedad se queda (no se va y vuelve: auditoría 1, C5); se retira la segunda y los órdenes suben bajo la primera
        self.play(FadeOut(D2.tex), run_time=0.6)
        
        with self.voiceover(text=tr("""Empecemos por la suma de matrices.""", """Let us start with matrix addition.""")) as tracker:
            self.play(Transform(nd, ns), run_time=0.7)
        self.wait(0.5)
        
        paso(self, tr("""Partimos del lado izquierdo. <bookmark mark='n'/> Al transponer la suma de matrices, <bookmark mark='l'/> el vector cambia de lado.""",
                      """We start from the left-hand side. <bookmark mark='n'/> When we transpose the sum of matrices, <bookmark mark='l'/> the vector moves to the other side."""),
             R0, R1, panel, ["regla"], nombra="n", moviles=T(R0, R1, (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (0, 6)), aparecen=[R1(5, 1)], inicio=True, espera=ESP)
        paso(self, tr("""La transpuesta de una suma <bookmark mark='l'/> es la suma de las transpuestas.<bookmark mark='v2'/>""",
                      """The transpose of a sum <bookmark mark='l'/> is the sum of the transposes."""),
             R1, R2, panel, ["t_suma"], fijos=T(R1, R2, (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)), moviles=[(R1(5, 1), R2(2, 1)), (R1(5, 1), R2(4, 1))], espera=ESP)
        paso(self, tr("""Por la propiedad distributiva, <bookmark mark='l'/> obtenemos la suma de dos productos.<bookmark mark='v3'/>""",
                      """By the distributive property, <bookmark mark='l'/> we get the sum of two products."""),
             R2, R3, panel, ["mv_sm"], fijos=T(R2, R3, (3, 3)), moviles=T(R2, R3, (2, 1), (4, 4), (6, 2), (6, 5)), espera=ESP)
        paso(self, tr("""Y al quitar las transposiciones, <bookmark mark='l'/> el vector cambia de lado en los dos productos.""",
                      """And when we remove the transpositions, <bookmark mark='l'/> the vector moves to the other side in both products."""),
             R3, R4, panel, ["regla"], fijos=T(R3, R4, (3, 3)), moviles=T(R3, R4, (2, 1), (1, 2), (5, 4), (4, 5)), espera=ESP + 0.2)
        
        cierra_cadena(self, R0, R4, Es, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> se distribuye en la suma de matrices.""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> distributes over matrix addition."""))
        self.wait(1.0)
        limpia(self, [cabecera, *sello, *panel.mobs()])
        
        # el producto de una matriz por un escalar
        Ep = e_em(44)
        Ep.tex.move_to([0, 2.2, 0])
        np_ = nota(tr(r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$", r"$\Vect{a}\in\R[m]$, \quad $\Mat{B}\in\R[m\times n]$"), Ep)
        S0 = Linea([VA, "(", LAM, MB, ")"], 44)
        S1 = Linea(["=", "(", LAM, MB, PT, VA], 44)
        S2 = Linea(["=", LAM, "(", MBT, ")", VA], 44)   # λ(Bᵀ)a, como el libro enuncia la propiedad: los paréntesis se desplazan (Marcos, 2026-12-19)
        S3 = Linea(["=", LAM, "(", MBT, VA, ")"], 44)
        S4 = Linea(["=", LAM, "(", VA, MB, ")"], 44)
        cadena = [S0, S1, S2, S3, S4]
        coloca_cadena(cadena, y_sup=0.65, salto=0.8)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de una matriz por un escalar.""",
                                    """Let us now look at the product of a matrix by a scalar.""")) as tracker:
            self.play(FadeIn(Ep.tex), FadeIn(np_), run_time=0.7)
        self.wait(0.5)
        
        paso(self, tr("""Al transponer la matriz multiplicada por el escalar, <bookmark mark='l'/> el vector cambia de lado.""",
                      """When we transpose the matrix multiplied by the scalar, <bookmark mark='l'/> the vector moves to the other side."""),
             S0, S1, panel, ["regla"], moviles=T(S0, S1, (1, 1), (2, 2), (3, 3), (4, 4), (0, 5)), aparecen=[S1(4, 1)], inicio=True, espera=ESP)
        paso(self, tr("""Esa transpuesta <bookmark mark='l'/> es el escalar por la transpuesta de la matriz.""",
                      """That transpose <bookmark mark='l'/> is the scalar times the transpose of the matrix."""),
             S1, S2, panel, ["t_esc"], fijos=T(S1, S2, (2, 1), (3, 3), (5, 5)),
             moviles=[(S1(1, 0), S2(2, 0)), (S1(4, 0), S2(4, 0)), (S1(4, 1), S2(3, 1))], espera=ESP)
        paso(self, tr("""Por la propiedad asociativa, <bookmark mark='l'/> podemos desplazar los paréntesis.<bookmark mark='v4'/>""",
                      """By the associative property, <bookmark mark='l'/> we can move the parentheses."""),
             S2, S3, panel, ["mv_em"], fijos=T(S2, S3, (1, 1), (3, 3)), moviles=T(S2, S3, (2, 2), (5, 4), (4, 5)), espera=ESP)
        paso(self, tr("""Y al quitar la transposición, <bookmark mark='l'/> el vector vuelve a cambiar de lado.""",
                      """And when we remove the transposition, <bookmark mark='l'/> the vector moves to the other side again."""),
             S3, S4, panel, ["regla"], fijos=T(S3, S4, (1, 1), (2, 2), (5, 5)), moviles=T(S3, S4, (4, 3), (3, 4)), espera=ESP + 0.2)
        
        cierra_cadena(self, S0, S4, Ep, tr("""Así pues, el producto de un vector por una matriz <bookmark mark='e'/> es asociativo respecto al producto de una matriz por un escalar.""",
                                            """So the product of a vector by a matrix <bookmark mark='e'/> is associative with respect to the product of a matrix by a scalar."""))
        self.wait(0.8)
        
        # el resumen de la linealidad, con las dos propiedades en pantalla (Marcos, 2026-12-12)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        F1, F2 = e_sm(54), e_em(54)
        VGroup(F1.tex, F2.tex).arrange(DOWN, buff=1.0).move_to([0, 0.2, 0])
        with self.voiceover(text=tr("""Ya hemos demostrado las dos propiedades. <bookmark mark='l'/> Por tanto, el producto de un vector por una matriz es lineal en la matriz.""",
                                    """We have now proved both properties. <bookmark mark='l'/> Therefore, the product of a vector by a matrix is linear in the matrix.""")) as tracker:
            self.play(FadeIn(F1.tex), FadeIn(F2.tex), run_time=0.8)
            self.wait_until_bookmark("l")
            self.play(Indicate(cabecera, color=COLOR_ESCALAR, scale_factor=1.15), run_time=1.2)
        self.wait(1.3)

class L02_V10_E06_SinParentesis(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XS, XI, Y_GEN, Y_SIN = [-4.0, 0.0, 4.0], [-2.0, 2.0], 1.2, -1.0
        X4, XI4 = [-4.8, -1.6, 1.6, 4.8], [-3.2, 0.0, 3.2]   # la primera fila, cuando son cuatro expresiones
        G = [Linea(["(", LAM, VA, ")", MB], 48), Linea([LAM, "(", VA, MB, ")"], 48), Linea([VA, "(", LAM, MB, ")"], 48)]
        for l, x in zip(G, XS):
            l.tex.move_to([x, Y_GEN, 0])
        eqG = [tx("=").move_to([x, Y_GEN, 0]) for x in XI]
        # (aB)λ: nace de una copia de λ(aB) y se intercala tras ella (Marcos, 2026-12-19): con paréntesis se ve que el escalar
        # pasa al otro lado de un vector, el producto aB
        GD = Linea(["(", VA, MB, ")", LAM], 48)
        GD.tex.move_to([X4[2], Y_GEN, 0])
        eqN = tx("=").move_to([XI4[1], Y_GEN, 0])
        # sin paréntesis, cada expresión bajo la suya: λaB = aBλ = aλB, por glifos
        H = Linea([LAM, VA, MB, "=", VA, MB, LAM, "=", VA, LAM, MB], 56)
        H.tex.move_to([0, Y_SIN, 0])
        
        with self.voiceover(text=tr("""Hemos demostrado la propiedad asociativa <bookmark mark='y'/> cuando el escalar multiplica al vector, <bookmark mark='x'/> y también cuando multiplica a la matriz.""",
                                    """We have proved the associative property <bookmark mark='y'/> when the scalar multiplies the vector, <bookmark mark='x'/> and also when it multiplies the matrix.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("y")
            self.play(FadeIn(G[0].tex), FadeIn(eqG[0]), FadeIn(G[1].tex), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(eqG[1]), FadeIn(G[2].tex), run_time=0.7)
        self.wait(0.8)
        
        # el escalar a la derecha de un vector (L01-V15), antes de quitar los paréntesis: el producto aB es un vector, y una
        # copia de λ(aB) se convierte en (aB)λ mientras la fila se reparte para dejarle sitio
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado de un vector. <bookmark mark='p'/> Este producto es un vector, <bookmark mark='d'/> así que el escalar también puede ir a su derecha.""",
                                    """Remember that the scalar may be written on either side of a vector. <bookmark mark='p'/> This product is a vector, <bookmark mark='d'/> so the scalar may also be written on its right.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("p")
            prod = [VGroup(*[G[1].g[k] for k in (1, 2, 3, 4)])]
            antes = senala(self, prod, factor=1.2, color=None, borde=LEFT)   # desde su borde izquierdo: no pisa la λ
            self.wait_until_bookmark("d")
            suelta(self, prod, antes)
            self.play(G[0].tex.animate.set_x(X4[0]), eqG[0].animate.set_x(XI4[0]), G[1].tex.animate.set_x(X4[1]),
                      eqG[1].animate.set_x(XI4[2]), G[2].tex.animate.set_x(X4[3]),
                      FadeIn(eqN, rate_func=squish_rate_func(smooth, 0.5, 1)),
                      *[TransformFromCopy(G[1].g[o], GD.g[d]) for o, d in ((1, 0), (2, 1), (3, 2), (4, 3))],
                      TransformFromCopy(G[1].g[0], GD.g[4], path_arc=-PI/2), run_time=1.6)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, estas cuatro expresiones son iguales. <bookmark mark='s'/> Como la posición de los paréntesis no cambia el resultado, <bookmark mark='w'/> desde ahora las escribiremos sin paréntesis.""",
                                    """So these four expressions are equal. <bookmark mark='s'/> Since the position of the parentheses does not change the result, <bookmark mark='w'/> from now on we will write them without parentheses.""")) as tracker:
            self.wait_until_bookmark("s")
            pars_g = [G[0].g[k] for k in (0, 3)] + [G[1].g[k] for k in (1, 4)] + [GD.g[k] for k in (0, 3)] + [G[2].g[k] for k in (1, 4)]
            # junto a las λ, amarillas, los paréntesis crecen con su color (Marcos, 2026-12-19) y las λ no se apagan: son el
            # símbolo cuya agrupación deciden los paréntesis (auditoría 1, C1)
            antes = senala(self, pars_g, factor=1.5, color=None)
            self.wait_until_bookmark("w")
            suelta(self, pars_g, antes)
            # las tres expresiones sin paréntesis, con los tres sitios de λ: las dos primeras de arriba dan la misma
            viajeros = [G[1].g[k].copy() for k in (0, 2, 3)]
            self.play(*[TransformFromCopy(G[0].g[o], H.g[d]) for o, d in ((1, 0), (2, 1), (4, 2))],
                      *[Transform(v, H.g[d].copy()) for v, d in zip(viajeros, (0, 1, 2))],
                      *[TransformFromCopy(GD.g[o], H.g[d]) for o, d in ((1, 4), (2, 5), (4, 6))],
                      *[TransformFromCopy(G[2].g[o], H.g[d]) for o, d in ((0, 8), (2, 9), (3, 10))],
                      FadeIn(H.g[3]), FadeIn(H.g[7]), run_time=1.3)
            self.remove(*viajeros)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, el escalar puede ocupar cualquier posición. <bookmark mark='v'/> Lo único que no cambia es que el vector multiplica a la matriz por la izquierda.<bookmark mark='v4'/>""",
                                    """Therefore, the scalar can be in any position. <bookmark mark='v'/> The only thing that does not change is that the vector stays on the left of the matrix.""")) as tracker:
            lams = [H.g[k] for k in (0, 6, 9)]
            self.play(*[z.animate.scale(1.4) for z in lams], run_time=0.3)
            self.wait_until_bookmark("v")
            mv = [H.g[k] for k in (1, 2, 4, 5, 8, 10)]
            self.play(*[z.animate.scale(1/1.4) for z in lams], *[z.animate.scale(1.3) for z in mv], run_time=0.3)
        self.wait(1.2)
        self.play(*[z.animate.scale(1/1.3) for z in mv], run_time=0.3)
        self.wait(1.3)

class L02_V10_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        r_id, r_fi = e_id(44), e_fila(44)
        r_sv, r_ev, r_sm, r_em = e_sv(42), e_ev(42), e_sm(42), e_em(42)
        t_v = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=32).set_color(GRAY_A)
        t_m = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=32).set_color(GRAY_A)
        r_t = con_t(46)
        VGroup(r_id.tex, r_fi.tex).arrange(RIGHT, buff=1.8).move_to([0, 2.1, 0])
        t_v.move_to([0, 1.2, 0])
        VGroup(r_sv.tex, r_ev.tex).arrange(RIGHT, buff=1.2).move_to([0, 0.55, 0])
        t_m.move_to([0, -0.35, 0])
        VGroup(r_sm.tex, r_em.tex).arrange(RIGHT, buff=1.2).move_to([0, -1.0, 0])
        r_t.tex.move_to([0, -2.35, 0])
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='i'/> Un vector por la matriz identidad da ese mismo vector, <bookmark mark='j'/> y una fila de la identidad por una matriz selecciona la fila correspondiente de la matriz.""",
                                    """Let us sum up. <bookmark mark='i'/> A vector times the identity matrix gives that same vector, <bookmark mark='j'/> and a row of the identity times a matrix selects the corresponding row of the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(r_id.tex), run_time=0.7)
            self.wait_until_bookmark("j")
            self.play(FadeIn(r_fi.tex), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto de un vector por una matriz es lineal en el vector <bookmark mark='m'/> y lineal en la matriz.""",
                                    """The product of a vector by a matrix is linear in the vector <bookmark mark='m'/> and linear in the matrix.""")) as tracker:
            self.play(FadeIn(t_v), FadeIn(r_sv.tex), FadeIn(r_ev.tex), run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(FadeIn(t_m), FadeIn(r_sm.tex), FadeIn(r_em.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Son propiedades análogas a las del producto de una matriz por un vector, <bookmark mark='t'/> y todas se deducen de la misma regla: <bookmark mark='u'/> transponer la matriz, o quitar la transposición, <bookmark mark='w'/> cambia de lado el vector.<bookmark mark='v4'/>""",
                                    """These properties are analogous to those of the product of a matrix by a vector, <bookmark mark='t'/> and they all follow from the same rule: <bookmark mark='u'/> transposing the matrix, or removing the transposition, <bookmark mark='w'/> moves the vector to the other side.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(FadeIn(r_t.tex), run_time=0.6)
            self.play(Create(marco(r_t.tex)), run_time=0.6)
            # la regla se escenifica como cuando se enseñó (escena 1): la T se señala y el vector viaja al otro lado y vuelve
            self.wait_until_bookmark("u")
            gT = [r_t.g[r_t(3, 1)]]
            antes = senala(self, gT, factor=1.4)
            self.wait_until_bookmark("w")
            suelta(self, gT, antes)
            viajero = r_t.g[r_t(0, 0)].copy().set_color(COLOR_ESCALAR)
            self.play(Transform(viajero, r_t.g[r_t(4, 0)].copy().set_color(COLOR_ESCALAR), path_arc=-PI/2),
                      rate_func=there_and_back_with_pause, run_time=2.0)
            self.remove(viajero)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con este vídeo termina la segunda lección. En el próximo vídeo empezaremos la tercera lección, con el producto de dos matrices.""",
                                    """This video ends the second lecture. In the next video we will start the third lecture, with the product of two matrices.""")) as tracker:
            pass
        self.wait(1.5)


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
