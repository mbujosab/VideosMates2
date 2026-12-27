from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matriz por vector: lineal en el vector", "Matrix times vector: linear in the vector")

COLOR_LAMBDA = COLOR_ESCALAR
COLOR_M = COLOR_B   # la matriz, que está fija (como el vector fijo de L02-V02)



def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def resalta(escena, mobs, color=COLOR_ESCALAR, factor=1.3, run_time=0.3):
    escena.play(*[x.animate.set_color(color).scale(factor) for x in mobs], run_time=run_time)


def apaga(escena, mobs, color=WHITE, factor=1.3, run_time=0.3):
    escena.play(*[x.animate.set_color(color).scale(1/factor) for x in mobs], run_time=run_time)


def senala(escena, mobs, factor=1.2, run_time=0.25):
    """La indicación habitual de la serie (más grande y en amarillo, sin recuadro). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


TENUE = 0.45      # opacidad del resto cuando algo se destaca: menos señalado, pero siempre visible (Marcos, 2026-12-27; antes 0,3)


def factores(escena, glifos, pasos):
    """Cada factor crece con su color cuando la voz lo nombra y el resto de la fórmula se atenúa (Marcos, 2026-12-27).
    pasos = [(marca, índices, factor)]. Devuelve las copias del estado anterior, para soltar con suelta()."""
    antes = [x.copy() for x in glifos]
    for marca, idx, f_ in pasos:
        escena.wait_until_bookmark(marca)
        escena.play(*[Transform(x, o.copy().scale(f_) if k in idx else o.copy().set_opacity(TENUE))
                      for k, (x, o) in enumerate(zip(glifos, antes))], run_time=0.3)
    return antes


def destaca(escena, formula, indices, factor=1.4, tenue=TENUE, run_time=0.3):
    """Para señalar glifos que ya son amarillos (Marcos, 2026-12-17: crecer en amarillo apenas se nota): crecen y el
    resto de la fórmula se atenúa. Devuelve (glifos, copias del estado anterior) para soltar con suelta()."""
    g = list(formula[0])
    antes = [x.copy() for x in g]
    escena.play(*[x.animate.scale(factor) if k in indices else x.animate.set_opacity(tenue) for k, x in enumerate(g)],
                run_time=run_time)
    return g, antes


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)



CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador

# trozos de las fórmulas (glifos contados con una imagen numerada, 2026-12-07)
MA, MB, VB, VC, LAM, PUNTO, CD = r"\Mat{A}", r"\Mat{B}", r"\Vect{b}", r"\Vect{c}", r"\lambda", r"\cdot", r"\cdots"
VK = r"{\Vect{c}}"                                               # el vector de coeficientes de la escena 4 (amarillo)
BL, BR = r"\big(", r"\big)"                                      # paréntesis de fuera
FI = r"\VectFpE{A}{i}"                                           # ( i | A ): 5 glifos
FIs = r"\VectFpE*{A}{i}"                                         # el mismo, con paréntesis pequeños (dentro de otros)
def LI(v): return rf"\elemLp{{\MV{{A}}{{{v}}}}}{{i}}"            # i | ( A v ): 6 glifos
P0 = r"\elemL{\big(\Mat{A}(\Vect{b}+\Vect{c})\big)}{i}"          # i | ( A ( b + c ) ): 10 glifos
P4 = r"\elemLp{\MV{A}{b}+\MV{A}{c}}{i}"                          # i | ( A b + A c ): 9 glifos
R0 = r"\elemL{\big(\Mat{A}(\Vect{b}\lambda)\big)}{i}"            # i | ( A ( b λ ) ): 9 glifos
R3 = r"\big(\elemLp*{\MV{A}{b}}{i}\big)\lambda"                  # ( i | ( A b ) ) λ: 9 glifos
R4 = r"\elemL{\big((\MV{A}{b})\lambda\big)}{i}"                  # i | ( ( A b ) λ ): 9 glifos
C1 = r"\Mat{A}\big(\VectC{B}{1}c_1+\cdots+\VectC{B}{n}c_n\big)"  # A ( B | 1 c 1 + ... + B | n c n ): 18 glifos
def C2(j): return rf"\Mat{{A}}\big(\VectC{{B}}{{{j}}}c_{j}\big)"         # A ( B | j c j ): 8 glifos
def C3(j): return rf"\big(\Mat{{A}}\VectCpE*{{B}}{{{j}}}\big)c_{j}"      # ( A ( B | j ) ) c j: 10 glifos
C4 = r"\begin{bmatrix}\Mat{A}\VectCpE*{B}{1};&\cdots&\Mat{A}\VectCpE*{B}{n};\end{bmatrix}\Vect{c}"   # [ A ( B | 1 ) ; ... A ( B | n ) ; ] c: 20 glifos

# color de cada glifo de cada trozo, por papel (como en L02-V02): la matriz, fija, naranja; b azul; c verde; el escalar
# y los coeficientes, amarillo
COLORES = {MA: {0: COLOR_M}, VB: {0: COLOR_A}, VC: {0: COLOR_C}, LAM: {0: COLOR_LAMBDA},
           VK: {0: COLOR_ESCALAR}, FI: {3: COLOR_M}, FIs: {3: COLOR_M}, LI("b"): {3: COLOR_M, 4: COLOR_A}, LI("c"): {3: COLOR_M, 4: COLOR_C},
           P0: {3: COLOR_M, 5: COLOR_A, 7: COLOR_C}, P4: {3: COLOR_M, 4: COLOR_A, 6: COLOR_M, 7: COLOR_C},
           R0: {3: COLOR_M, 5: COLOR_A, 6: COLOR_LAMBDA}, R3: {4: COLOR_M, 5: COLOR_A, 8: COLOR_LAMBDA},
           R4: {4: COLOR_M, 5: COLOR_A, 7: COLOR_LAMBDA},
           C1: {0: COLOR_M, 5: COLOR_ESCALAR, 6: COLOR_ESCALAR, 15: COLOR_ESCALAR, 16: COLOR_ESCALAR},
           C4: {1: COLOR_M, 11: COLOR_M, 19: COLOR_ESCALAR}}
for j in ("1", "n"):
    COLORES.update({C2(j): {0: COLOR_M, 5: COLOR_ESCALAR, 6: COLOR_ESCALAR}, C3(j): {1: COLOR_M, 8: COLOR_ESCALAR, 9: COLOR_ESCALAR}})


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
    """Un trozo que pasa entero, glifo a glifo (los dos trozos tienen los mismos glifos)."""
    return list(zip(lo(to), ld(td)))


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9, tenue=False,
           con_moviles=()):
    """Una línea nace de la anterior (L02-V02). Índices de glifos de lo y ld. Primero lo que no cambia (fijos), que
    baja atenuado si tenue=True; en la marca viaja lo que el paso mueve (moviles) y surge lo nuevo (aparecen). El igual
    llega con lo que el paso mueve, salvo que haya fijos sin atenuar: un igual solo bajo la cadena, mientras la voz
    nombra la regla, es un signo colgado (auditoría 1, 2026-12-17). con_moviles: animaciones que van a la vez que lo
    que el paso mueve. Comprueba que cada glifo del destino tiene origen o aparece."""
    destino = list(range(len(ld.g)))
    igual = ld(0)   # la línea empieza por su igual
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen) | set(igual))
    assert cubiertos == destino, (sorted(set(destino) - set(cubiertos)), sorted(set(cubiertos) - set(destino)))
    if tenue:
        for _, j in fijos:
            ld.g[j].set_opacity(0.3)
    igual_ya = bool(fijos) and not tenue
    antes_ = [*extra, *[FadeIn(ld.g[j]) for j in (igual if igual_ya else [])],
              *[TransformFromCopy(lo.g[i], ld.g[j]) for i, j in fijos]]
    if antes_:
        escena.play(*antes_, run_time=t_fijos)
    enciende = ([] if igual_ya else [FadeIn(ld.g[j]) for j in igual]) + ([ld.g[j].animate.set_opacity(1) for _, j in fijos] if tenue else [])
    if marca is not None:
        escena.wait_until_bookmark(marca)
    vistos, sobran, anims = {j for _, j in fijos}, [], []
    for i, j in moviles:
        if j in vistos:   # dos glifos de origen se reúnen en uno: el segundo viaja como copia y se retira
            viajero = lo.g[i].copy(); sobran.append(viajero)
            anims.append(Transform(viajero, ld.g[j].copy()))
        else:
            vistos.add(j); anims.append(TransformFromCopy(lo.g[i], ld.g[j]))
    escena.play(*anims, *enciende, *con_moviles, *[FadeIn(ld.g[j]) for j in aparecen], run_time=t_moviles)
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


PIEZAS = {"filas":      r"\elemLp{\MV{A}{b}}{i}=\VectFpE{A}{i}\cdot\Vect{b}",
          "punto_suma": r"\Vect{x}\cdot(\Vect{y}+\Vect{z})=\Vect{x}\cdot\Vect{y}+\Vect{x}\cdot\Vect{z}",
          "suma":       r"\elemLp{\Vect{x}+\Vect{y}}{i}=\eleVL{x}{i}+\eleVL{y}{i}",
          # con el escalar a la derecha (escena del escalar): basta desplazar los paréntesis
          "punto_esc_d": r"\Vect{x}\cdot(\Vect{z}\lambda)=(\Vect{x}\cdot\Vect{z})\lambda",
          "producto_d":  r"\elemLp{\Vect{x}\lambda}{i}=\eleVLpE{x}{i}\lambda"}


class Panel:
    """Panel de herramientas (V06, L02-V02, L02-V06) con dos columnas: las reglas ya demostradas y la definición que
    pide la demostración. Cada uso se cuenta con una insignia y la campanita."""
    def __init__(self, escena, izquierda, derecha, y_sup=2.95, font_size=28):
        self.escena, self.piezas, self.usos, self.contadores, self.cajas = escena, {}, {}, {}, {}
        cols = []
        for claves, titulo in ((izquierda, tr("Reglas ya demostradas", "Rules already proved")), (derecha, tr("Definición", "Definition"))):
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

    def enciende(self, clave, run_time=0.4):
        """Al nombrarla al presentar el panel: la pieza crece un instante."""
        return Indicate(self.piezas[clave], color=COLOR_ESCALAR, scale_factor=1.12, run_time=run_time)

    def anim_sostiene(self, claves, factor=1.1):
        """Animaciones que señalan las piezas de forma sostenida (amarillas y algo mayores, creciendo desde su borde
        izquierdo para no salirse de la pantalla) y copias del estado anterior, para `suelta` (L02-V06)."""
        antes = [self.piezas[c].copy() for c in claves]
        return antes, [self.piezas[c].animate.set_color(COLOR_ESCALAR).scale(factor, about_edge=LEFT) for c in claves]

    def sostiene(self, claves, factor=1.1, run_time=0.25):
        antes, anims = self.anim_sostiene(claves, factor)
        self.escena.play(*anims, run_time=run_time)
        return antes

    def suelta(self, claves, antes, run_time=0.25):
        self.escena.play(*[Transform(self.piezas[c], a) for c, a in zip(claves, antes)], run_time=run_time)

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


def paso(escena, panel, claves, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.1, tenue=False,
         en_marca=False, hasta=None):
    """Un paso con panel (L02-V06; Marcos, 2026-12-14). La pieza del panel queda señalada (amarilla y algo mayor) todo
    el tiempo que la voz habla de ella: desde ya (o, con en_marca=True, desde la marca, a la vez que viaja lo que el
    paso mueve) hasta que la voz acaba la frase (o hasta la marca `hasta`, si la locución sigue con otro paso).
    Entonces la pieza vuelve y suben los contadores con la campanita."""
    if en_marca:
        antes, con = panel.anim_sostiene(claves)
    else:
        antes, con = panel.sostiene(claves), []
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, t_moviles=t_moviles, tenue=tenue, con_moviles=con)
    entera(escena, ld)
    if hasta is not None:
        escena.wait_until_bookmark(hasta)
    else:
        escena.wait(max(0.1, escena.current_tracker.get_remaining_duration()))
    panel.suelta(claves, antes)
    for c in claves:
        panel.cuenta(c)


def rehace(escena, L, pares, run_time=1.3):
    """Escenifica una regla en su enunciado (L02-V02): el lado derecho se atenúa y se vuelve a formar con copias de los
    glifos del izquierdo, que viajan a su sitio (pares = [(trozo origen, trozo destino)], trozos de un glifo)."""
    destinos = sorted({d for _, d in pares})
    escena.play(*[L.g[L.ini[d]].animate.set_opacity(0.15) for d in destinos], run_time=0.3)
    viajeros = [L.g[L.ini[o]].copy() for o, _ in pares]
    escena.play(*[v.animate.move_to(L.g[L.ini[d]]) for v, (_, d) in zip(viajeros, pares)], run_time=run_time)
    escena.remove(*viajeros)
    for d in destinos:
        L.g[L.ini[d]].set_opacity(1)


def reparte(escena, L, primero, despues, t1=0.9, t2=1.2):
    """Como rehace, en dos pasos: viajan los trozos de `primero` y, cuando han llegado, los de `despues`, por encima de la
    fórmula (en arco, para no cruzarla). El igual se atenúa con el lado derecho y vuelve cuando el lado está completo:
    entre un paso y otro se leería una igualdad falsa, A(b+c) = b+c (auditoría 2, 2026-12-27)."""
    igual = L.g[L.ini[6]]
    escena.play(*[L.g[L.ini[d]].animate.set_opacity(0.15) for _, d in primero + despues], igual.animate.set_opacity(0.15),
                run_time=0.3)
    for pares, arco, t in ((primero, 0, t1), (despues, -PI/2, t2)):
        viajeros = [L.g[L.ini[o]].copy() for o, _ in pares]
        escena.play(*[v.animate(path_arc=arco).move_to(L.g[L.ini[d]]) for v, (_, d) in zip(viajeros, pares)], run_time=t)
        escena.remove(*viajeros)
        for _, d in pares:
            L.g[L.ini[d]].set_opacity(1)
    escena.play(igual.animate.set_opacity(1), run_time=0.2)


# los dos enunciados, por trozos de un glifo
def ley_suma(m=MA, font_size=44):       # A ( b + c ) = A b + A c
    return Linea([m, "(", VB, "+", VC, ")", "=", m, VB, "+", m, VC], font_size)


def ley_escalar(m=MA, k=LAM, font_size=44):   # A ( λ b ) = λ ( A b )
    return Linea([m, "(", k, VB, ")", "=", k, "(", m, VB, ")"], font_size)


# A(b+c) = Ab + Ac, en dos pasos (Marcos, 2026-12-27): primero viaja la suma, b + c; después la matriz se desdobla y cada
# copia va a situarse junto a uno de los dos vectores
REPARTE_SUMA = [(2, 8), (3, 9), (4, 11)]
REPARTE_MATRIZ = [(0, 7), (0, 10)]
SACA = [(2, 6), (1, 7), (0, 8), (3, 9), (4, 10)]       # A(λb) = λ(Ab): el escalar sale delante

class L02_V07_LinealidadMatrizPorVector(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        PS = tx(r"\Vect{x}\cdot(\Vect{y}+\Vect{z})=\Vect{x}\cdot\Vect{y}+\Vect{x}\cdot\Vect{z}", font_size=44)   # 15 glifos
        PE = tx(r"\Vect{x}\cdot(\lambda\Vect{z})=\lambda(\Vect{x}\cdot\Vect{z})", font_size=44)                       # 13 glifos
        # Marcos, 2026-12-17: las mismas ayudas en los dos grupos de reglas (colores por papel y recuadro en la suma y en el
        # producto por un escalar). El vector fijo, como la matriz; los sumandos, como b y c
        assert len(PS[0]) == 15 and len(PE[0]) == 13
        for m_, cs_ in ((PS, {0: COLOR_M, 3: COLOR_A, 5: COLOR_C, 8: COLOR_M, 10: COLOR_A, 12: COLOR_M, 14: COLOR_C}),
                        (PE, {0: COLOR_M, 3: COLOR_LAMBDA, 4: COLOR_C, 7: COLOR_LAMBDA, 9: COLOR_M, 11: COLOR_C})):
            for k_, c_ in cs_.items():
                m_[0][k_].set_color(c_)
        GS, GE = ley_suma(), ley_escalar()
        XP, XM = -3.4, 3.4
        for m_, x, y in ((PS, XP, 0.9), (PE, XP, -0.3), (GS.tex, XM, 0.9), (GE.tex, XM, -0.3)):
            m_.move_to([x, y, 0])
        rot_p = Tex(tr("Producto punto: lineal", "Dot product: linear"), font_size=38).set_color(GRAY_A).move_to([XP, 2.0, 0])
        rot_m = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=38).set_color(COLOR_ESCALAR).move_to([XM, 2.0, 0])
        ORD = tx(r"\Mat{A}\in\R[m\times n],\quad\Vect{b},\,\Vect{c}\in\R[n]", font_size=36).move_to([XM, -1.6, 0])
        cm = [marco(GS.tex[0][1:6], color=WHITE), marco(GE.tex[0][1:5], color=WHITE)]
        cp = [marco(PS[0][2:7], color=WHITE), marco(PE[0][2:6], color=WHITE)]
        
        with self.voiceover(text=tr("""Ya vimos que el producto punto <bookmark mark='l'/> es lineal en cada uno de sus dos vectores: <bookmark mark='s'/> se distribuye en las sumas, <bookmark mark='p'/> y es asociativo respecto al producto por un escalar.<bookmark mark='v2'/>""",
                                    """We have already seen that the dot product <bookmark mark='l'/> is linear in each of its two vectors: <bookmark mark='s'/> it distributes over sums, <bookmark mark='p'/> and it is associative with respect to scalar multiplication.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_p), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(PS), Create(cp[0]), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cp[0]), FadeIn(PE), Create(cp[1]), run_time=0.5)
        self.play(FadeOut(cp[1]), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""En este vídeo veremos que el producto de una matriz por un vector <bookmark mark='l'/> también es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores, <bookmark mark='p'/> y es asociativo respecto al producto de un vector por un escalar.""",
                                    """In this video we will see that the product of a matrix by a vector <bookmark mark='l'/> is also linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors, <bookmark mark='p'/> and it is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_m), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(GS.tex), Create(cm[0]), FadeIn(ORD), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cm[0]), FadeIn(GE.tex), Create(cm[1]), run_time=0.5)
        self.play(FadeOut(cm[1]), run_time=0.3)
        self.wait(1.3)   # con el fundido del recuadro, 1,8 s: tiempo para mirar la última regla sin él (Marcos, 2026-12-17)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas de vectores", "Distributive over vector addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "punto_suma"], ["suma"])
        E = ley_suma(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena, no parece parte de ella (Marcos, 2026-12-17)
        S0 = Linea([P0])
        S1 = Linea(["=", FI, PUNTO, "(", VB, "+", VC, ")"])
        S2 = Linea(["=", FI, PUNTO, VB, "+", FI, PUNTO, VC])
        S3 = Linea(["=", LI("b"), "+", LI("c")])
        S4 = Linea(["=", P4])
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.2)
        
        # S0 -> S1 (las filas): (b+c) se queda; i, la barra y la matriz forman la fila, con los paréntesis de fuera; el punto aparece
        f01 = [(4 + k, S1(3 + k, 0)) for k in range(5)]
        m01 = [(0, S1(1, 1)), (1, S1(1, 2)), (3, S1(1, 3)), (2, S1(1, 0)), (9, S1(1, 4))]
        a01 = [S1(2, 0)]
        # S1 -> S2 (el producto punto se distribuye): la fila y el punto viajan a los dos sumandos; los paréntesis no bajan
        m12 = (igual_trozo(S1, 1, S2, 1) + igual_trozo(S1, 1, S2, 5) + [(S1(2, 0), S2(2, 0)), (S1(2, 0), S2(6, 0)),
               (S1(4, 0), S2(3, 0)), (S1(5, 0), S2(4, 0)), (S1(6, 0), S2(7, 0))])
        # S2 -> S3 (las filas, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m23 = [(S2(4, 0), S3(2, 0))]
        for fi, v, li in ((1, 3, 1), (5, 7, 3)):
            m23 += [(S2(fi, 1), S3(li, 0)), (S2(fi, 2), S3(li, 1)), (S2(fi, 0), S3(li, 2)), (S2(fi, 3), S3(li, 3)),
                    (S2(v, 0), S3(li, 4)), (S2(fi, 4), S3(li, 5))]
        # S3 -> S4 (definición de la suma de vectores, de derecha a izquierda): los dos selectores se reúnen en uno
        m34 = [(S3(1, 0), S4(1, 0)), (S3(3, 0), S4(1, 0)), (S3(1, 1), S4(1, 1)), (S3(3, 1), S4(1, 1)), (S3(1, 2), S4(1, 2)),
               (S3(1, 3), S4(1, 3)), (S3(1, 4), S4(1, 4)), (S3(2, 0), S4(1, 5)), (S3(3, 3), S4(1, 6)), (S3(3, 4), S4(1, 7)),
               (S3(3, 5), S4(1, 8))]
        
        with self.voiceover(text=tr("""Empecemos por la suma de vectores. <bookmark mark='e'/> Queremos demostrar que el producto de una matriz por un vector <bookmark mark='r'/> se distribuye en ella.""",
                                    """Let us start with vector addition. <bookmark mark='e'/> We want to prove that the product of a matrix by a vector <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            reparte(self, E, REPARTE_SUMA, REPARTE_MATRIZ)
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente
        with self.voiceover(text=tr("""A cada lado del igual hay un vector. <bookmark mark='c'/> Para demostrar que los dos vectores son iguales, veremos que lo son componente a componente.<bookmark mark='v4'/>""",
                                    """There is a vector on each side of the equals sign. <bookmark mark='c'/> To prove that the two vectors are equal, we will show that they are equal component by component.""")) as tracker:
            # una llave con el rótulo «vector» bajo cada lado, hasta el final de la locución (Marcos, 2026-12-27; antes los dos
            # lados crecían en amarillo a la vez y no se distinguían)
            lados = [E.tex[0][0:6], E.tex[0][7:12]]
            bajo_ = min(l.get_bottom()[1] for l in lados) - 0.12      # las dos llaves, a la misma altura
            llaves = VGroup()
            for lado in lados:
                ll = Brace(lado, DOWN, color=COLOR_ESCALAR)
                ll.shift(UP*(bajo_ - ll.get_top()[1]))
                llaves.add(VGroup(ll, Tex("vector", font_size=36, color=COLOR_ESCALAR).next_to(ll, DOWN, buff=0.12)))
            self.play(FadeIn(llaves), run_time=0.5)
        self.play(FadeOut(llaves), run_time=0.4)
        self.wait(0.4)
        
        # Auditoría 1 y Marcos, 2026-12-17: el panel se presenta en una sola locución, sin recitar cada regla entera (la de las
        # filas la dice completa el primer paso)
        with self.voiceover(text=tr("""Contamos con dos reglas ya demostradas: <bookmark mark='r1'/> cada componente del producto de una matriz por un vector es un producto punto, <bookmark mark='r2'/> y el producto punto se distribuye en las sumas. <bookmark mark='d1'/> Y contamos también con la definición de la suma de vectores.""",
                                    """We can use two rules that we have already proved: <bookmark mark='r1'/> each component of the product of a matrix by a vector is a dot product, <bookmark mark='r2'/> and the dot product distributes over sums. <bookmark mark='d1'/> And we can also use the definition of vector addition.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            for marca_, clave_ in (("r1", "filas"), ("r2", "punto_suma")):
                self.wait_until_bookmark(marca_)
                self.play(panel.enciende(clave_))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("suma"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$.",
                                             r"Prove that $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de una matriz por un vector se distribuye en la suma de vectores.",
                                                 "Pause the video and try to prove that the product of a matrix by a vector distributes over vector addition."),
                               al_invitar=lambda: panel.pista("filas", "punto_suma", "suma"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> Es una componente del producto de una matriz por un vector, <bookmark mark='l1'/> así que es el producto punto de la fila correspondiente por ese vector.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> It is a component of the product of a matrix by a vector, <bookmark mark='l1'/> so it is the dot product of the corresponding row and that vector.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], S0.g[3 + k]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 1, 2, 9)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["filas"], S0, S1, f01, m01, a01, marca="l1", tenue=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto punto se distribuye en las sumas, <bookmark mark='l2'/> obtenemos la suma de dos productos punto.""",
                                    """Since the dot product distributes over sums, <bookmark mark='l2'/> we get the sum of two dot products.""")) as tracker:
            paso(self, panel, ["punto_suma"], S1, S2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de ellos es, otra vez, <bookmark mark='l3'/> una componente del producto de la matriz por un vector.""",
                                    """Each of those dot products is, again, <bookmark mark='l3'/> a component of the product of the matrix by a vector.""")) as tracker:
            paso(self, panel, ["filas"], S2, S3, [], m23, [], marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad distributiva del selector, que sale de la definición de la suma de vectores, <bookmark mark='l4'/> podemos sacarlo como factor común.<bookmark mark='v2'/>""",
                                    """And by the distributive property of the selector, which follows from the definition of vector addition, <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma"], S3, S4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        # Marcos, 2026-12-09: se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa, la voz concluye;
        # entonces se destaca el enunciado entero
        ext = [S0.tex, S4.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> se distribuye en la suma de vectores.""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> distributes over vector addition.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Asociativo respecto al producto de un vector por un escalar", "Associative with respect to the product of a vector by a scalar"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # Con el escalar a la derecha (Marcos, 2026-12-07): en toda la cadena basta desplazar los paréntesis; nada se cruza
        panel = Panel(self, ["filas", "punto_esc_d"], ["producto_d"])
        E = Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 42)    # A ( b λ ) = ( A b ) λ
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena, no parece parte de ella (Marcos, 2026-12-17)
        X1 = Linea([MA, "(", LAM, VB, ")"], 42)                               # A ( λ b ), de donde nace
        X1.tex.shift(E.g[E.ini[0]].get_center() - X1.g[X1.ini[0]].get_center())
        T0 = Linea([R0])
        T1 = Linea(["=", FI, PUNTO, "(", VB, LAM, ")"])
        T2 = Linea(["=", BL, FIs, PUNTO, VB, BR, LAM])
        T3 = Linea(["=", R3])
        T4 = Linea(["=", R4])
        coloca_cadena([T0, T1, T2, T3, T4], y_sup=0.2)
        
        # T0 -> T1 (las filas): (bλ) se queda; los paréntesis de fuera rodean la fila y aparece el punto
        f01 = [(4 + k, S) for k, S in enumerate((T1(3, 0), T1(4, 0), T1(5, 0), T1(6, 0)))]
        m01 = [(0, T1(1, 1)), (1, T1(1, 2)), (3, T1(1, 3)), (2, T1(1, 0)), (8, T1(1, 4))]
        a01 = [T1(2, 0)]
        # T1 -> T2 (el escalar del producto punto, a la derecha): los paréntesis se desplazan a rodear el producto punto
        m12 = (igual_trozo(T1, 1, T2, 2) + [(T1(2, 0), T2(3, 0)), (T1(3, 0), T2(1, 0)), (T1(4, 0), T2(4, 0)), (T1(6, 0), T2(5, 0)),
               (T1(5, 0), T2(6, 0))])
        # T2 -> T3 (las filas, de derecha a izquierda): los paréntesis de fuera y el escalar se quedan
        f23 = [(T2(1, 0), T3(1, 0)), (T2(5, 0), T3(1, 7)), (T2(6, 0), T3(1, 8))]
        m23 = [(T2(2, 1), T3(1, 1)), (T2(2, 2), T3(1, 2)), (T2(2, 0), T3(1, 3)), (T2(2, 3), T3(1, 4)), (T2(4, 0), T3(1, 5)), (T2(2, 4), T3(1, 6))]
        # T3 -> T4 (definición del producto de un vector por un escalar, de derecha a izquierda): desplazar los paréntesis
        m34 = [(T3(1, 1), T4(1, 0)), (T3(1, 2), T4(1, 1)), (T3(1, 0), T4(1, 2)), (T3(1, 3), T4(1, 3)), (T3(1, 4), T4(1, 4)),
               (T3(1, 5), T4(1, 5)), (T3(1, 6), T4(1, 6)), (T3(1, 8), T4(1, 7)), (T3(1, 7), T4(1, 8))]
        # al final (Marcos, 2026-12-09): arriba la regla demostrada; debajo, la cadena que la lleva al escalar a la izquierda,
        # A(λb) = A(bλ) = (Ab)λ = λ(Ab), un paso por frase; debajo, la regla con el escalar a la izquierda. Para cerrar, las dos reglas.
        D3 = Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 44)
        D3.tex.move_to([0, 1.7, 0])
        CH = Linea([MA, "(", LAM, VB, ")", "=", MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM, "=", LAM, "(", MA, VB, ")"], 44)
        CH.tex.move_to([0, 0.3, 0])
        ch = lambda k: CH.g[CH.ini[k]]
        GS, GE = ley_suma(), ley_escalar()
        GE.tex.move_to([0, -1.1, 0]); GS.tex.move_to([0, 0.4, 0])   # al cerrar, GE sube a -0,6: las dos reglas a 1,0 (Marcos, 2026-12-17: a 1,4 quedaban muy separadas)
        GS.tex.shift((GE.g[GE.ini[5]].get_x() - GS.g[GS.ini[6]].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """Now let us look at the product of a vector by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(X1.tex), run_time=0.8)   # auditoría 1: la escena no empieza con la pantalla vacía
        self.wait(0.3)
        
        # Marcos, 2026-12-09: una sola frase, «..., así que lo escribimos a la derecha», que cierre bien
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado del vector, <bookmark mark='d'/> así que lo escribimos a la derecha.<bookmark mark='v4'/>""",
                                    """Remember that the scalar may be written on either side of the vector, <bookmark mark='d'/> so we write it on the right.""")) as tracker:
            self.remove(X1.tex); self.add(*X1.g)
            self.wait_until_bookmark("d")
            # λ pasa al otro lado de b (por encima) y b ocupa su sitio
            self.play(*[ReplacementTransform(X1.g[X1.ini[o]], E.g[E.ini[d]], path_arc=(0.9 if o == 2 else 0))
                        for o, d in ((0, 0), (1, 1), (2, 3), (3, 2), (4, 4))], run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Queremos demostrar que podemos sacar el escalar <bookmark mark='p'/> con solo desplazar los paréntesis.<bookmark mark='v2'/>""",
                                    """We want to prove that we can factor out the scalar <bookmark mark='p'/> just by moving the parentheses.""")) as tracker:
            self.wait_until_bookmark("p")
            # (Ab)λ: los paréntesis viajan desde su sitio a rodear Ab y lo demás se copia
            self.play(FadeIn(E.g[E.ini[5]]),
                      *[TransformFromCopy(E.g[E.ini[o]], E.g[E.ini[d]]) for o, d in ((0, 7), (2, 8), (3, 10))],
                      *[TransformFromCopy(E.g[E.ini[o]], E.g[E.ini[d]], path_arc=-0.6) for o, d in ((1, 6), (4, 9))],
                      run_time=1.2)
            entera(self, E)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='p'/> Esta vez contamos con que <bookmark mark='r2'/> el producto punto es asociativo respecto al producto por un escalar, <bookmark mark='d1'/> y con la definición del producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """The steps are similar. <bookmark mark='p'/> This time we can use the fact that <bookmark mark='r2'/> the dot product is associative with respect to scalar multiplication, <bookmark mark='d1'/> and the definition of the product of a vector by a scalar.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            self.wait_until_bookmark("r2")
            self.play(panel.enciende("punto_esc_d"))
            self.wait_until_bookmark("d1")
            self.play(panel.enciende("producto_d"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\Vect{b}\lambda)=(\Mat{A}\Vect{b})\lambda$.",
                                             r"Prove that $\Mat{A}(\Vect{b}\lambda)=(\Mat{A}\Vect{b})\lambda$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar esta regla.<bookmark mark='v3'/>",
                                                 "Pause the video and try to prove this rule."),
                               al_invitar=lambda: panel.pista("filas", "punto_esc_d", "producto_d"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='l1'/> Es el producto punto de la fila correspondiente por el vector. <bookmark mark='k'/> Del producto punto podemos sacar el escalar: como está a la derecha, <bookmark mark='l2'/> basta desplazar los paréntesis.""",
                                    """We select any component of the left-hand side. <bookmark mark='l1'/> It is the dot product of the corresponding row and the vector. <bookmark mark='k'/> We can factor the scalar out of the dot product: since the scalar is on the right, <bookmark mark='l2'/> we only need to move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[3 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 1, 2, 8)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["filas"], T0, T1, f01, m01, a01, marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["punto_esc_d"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo que queda entre paréntesis es <bookmark mark='l3'/> una componente del producto de la matriz por el vector. <bookmark mark='k'/> Y por la propiedad asociativa del selector, que sale de la definición del producto de un vector por un escalar, <bookmark mark='l4'/> desplazamos otra vez los paréntesis.<bookmark mark='v2'/>""",
                                    """What is left inside the parentheses is <bookmark mark='l3'/> a component of the product of the matrix by the vector. <bookmark mark='k'/> And by the associative property of the selector, which follows from the definition of the product of a vector by a scalar, <bookmark mark='l4'/> we move the parentheses once more.""")) as tracker:
            paso(self, panel, ["filas"], T2, T3, f23, m23, [], marca="l3", tenue=True, hasta="k")
            paso(self, panel, ["producto_d"], T3, T4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        # Marcos, 2026-12-09: se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa, la voz concluye;
        # entonces se destaca el enunciado entero
        ext = [T0.tex, T4.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> es asociativo respecto al producto de un vector por un escalar.<bookmark mark='v3'/>""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.0)
        # en el silencio se retira la demostración y queda arriba la regla demostrada
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        self.play(FadeIn(D3.tex), run_time=0.6)
        
        # Con el escalar a la izquierda (Marcos, 2026-12-09: faltaba ligar las ideas): pasarlo a la derecha, la regla demostrada
        # y volver a escribirlo a la izquierda, un paso por frase
        with self.voiceover(text=tr("""Veamos la misma regla <bookmark mark='i'/> con el escalar a la izquierda del vector.""",
                                    """Let us look at the same rule <bookmark mark='i'/> with the scalar on the left of the vector.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(*[FadeIn(ch(k)) for k in range(5)], run_time=0.6)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Como el escalar puede escribirse a cualquier lado del vector, <bookmark mark='d'/> lo pasamos a la derecha.""",
                                    """Since the scalar may be written on either side of the vector, <bookmark mark='d'/> we move it to the right.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(ch(5)), *[TransformFromCopy(ch(o), ch(d)) for o, d in ((0, 6), (1, 7), (4, 10))],
                      TransformFromCopy(ch(2), ch(9), path_arc=0.9), TransformFromCopy(ch(3), ch(8), path_arc=-0.5), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la regla que acabamos de demostrar, <bookmark mark='p'/> basta desplazar los paréntesis.<bookmark mark='v2'/>""",
                                    """By the rule we have just proved, <bookmark mark='p'/> we only need to move the parentheses.""")) as tracker:
            self.play(Indicate(D3.tex, color=COLOR_ESCALAR, scale_factor=1.1), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(ch(11)), *[TransformFromCopy(ch(o), ch(d)) for o, d in ((6, 13), (8, 14), (9, 16))],
                      *[TransformFromCopy(ch(o), ch(d), path_arc=-0.6) for o, d in ((7, 12), (10, 15))], run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y como el producto de la matriz por el vector es otro vector, <bookmark mark='i'/> podemos escribir el escalar a su izquierda.""",
                                    """And since the product of the matrix by the vector is another vector, <bookmark mark='i'/> we can write the scalar on its left.""")) as tracker:
            # (Ab) crece con sus colores y la λ, que ya es amarilla, se atenúa mientras tanto (auditoría 2, 2026-12-27)
            ab = [ch(k) for k in (12, 13, 14, 15, 16)]
            antes = [x.copy() for x in ab]
            self.play(*[x.animate.scale(1.25) for x in ab[:4]], ab[4].animate.set_opacity(TENUE), run_time=0.25)
            self.wait_until_bookmark("i")
            suelta(self, ab, antes)
            self.play(FadeIn(ch(17)), *[TransformFromCopy(ch(o), ch(d)) for o, d in ((12, 19), (13, 20), (14, 21), (15, 22))],
                      TransformFromCopy(ch(16), ch(18), path_arc=0.9), run_time=1.1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, con el escalar a la izquierda, <bookmark mark='r'/> la regla dice que podemos sacar el escalar.<bookmark mark='v9'/>""",
                                    """So, with the scalar on the left, <bookmark mark='r'/> the rule says that we can factor out the scalar.""")) as tracker:
            ext = [VGroup(*[ch(k) for k in range(5)]), VGroup(*[ch(k) for k in range(18, 23)])]
            antes = senala(self, ext, factor=1.1)
            self.wait_until_bookmark("r")
            suelta(self, ext, antes)
            self.play(FadeIn(GE.g[GE.ini[5]]), *[TransformFromCopy(ch(k), GE.g[GE.ini[k]]) for k in range(5)],
                      *[TransformFromCopy(ch(18 + k), GE.g[GE.ini[6 + k]]) for k in range(5)], run_time=0.9)
            entera(self, GE)
            rehace(self, GE, SACA, run_time=1.0)
            caja_ge = marco(GE.tex)
            self.play(Create(caja_ge), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas. <bookmark mark='l'/> Por tanto, el producto de una matriz por un vector es lineal en el vector.""",
                                    """We have now proved <bookmark mark='a'/> both rules. <bookmark mark='l'/> Therefore, the product of a matrix by a vector is linear in the vector.""")) as tracker:
            self.play(FadeOut(D3.tex), *[FadeOut(g_) for g_ in CH.g], run_time=0.5)
            self.wait_until_bookmark("a")
            # auditoría 1: «las dos reglas» = el recuadro pasa a rodear las dos
            ge_fin = GE.tex.copy().shift(0.5*UP)
            self.play(FadeIn(GS.tex), GE.tex.animate.shift(0.5*UP), Transform(caja_ge, marco(VGroup(GS.tex, ge_fin))), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matriz por una combinación lineal", "A matrix times a linear combination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # la cadena del libro, con un rótulo a la derecha de cada paso
        K0 = Linea([MA, "(", MB, VK, ")"])
        K1 = Linea(["=", C1])
        K2 = Linea(["=", C2(1), "+", CD, "+", C2("n")])
        K3 = Linea(["=", C3(1), "+", CD, "+", C3("n")])
        K4 = Linea(["=", C4])
        cadena = [K0, K1, K2, K3, K4]
        coloca_cadena(cadena, y_sup=1.75, salto=1.0, ancho_max=8.2, x_izq=-6.6)
        textos = [tr("definición del producto", "definition of the product"),
                  tr("se distribuye en las sumas (varias veces)", "distributes over sums (several times)"),
                  tr("desplazar los paréntesis", "move the parentheses"),
                  tr("definición del producto", "definition of the product")]
        rk = [Tex(t, font_size=32).set_color(GRAY_A) for t in textos]
        x_r = max(l.tex.get_right()[0] for l in cadena) + 0.45
        for r_, l in zip(rk, cadena[1:]):
            r_.move_to([0, l.tex.get_y(), 0]).align_to([x_r, 0, 0], LEFT)
        if rk[1].get_right()[0] > 6.75:   # el rótulo más largo, en dos líneas si no cabe
            rk[1].scale_to_fit_width(6.75 - x_r)
        
        # K0 -> K1 (definición): la matriz A y sus paréntesis se quedan; B y c viajan a los dos sumandos
        f01 = [(0, K1(1, 0)), (1, K1(1, 1)), (4, K1(1, 17))]
        m01 = [(2, K1(1, 2)), (2, K1(1, 12)), (3, K1(1, 5)), (3, K1(1, 15))]
        a01 = [K1(1, k) for k in (3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 16)]
        # K1 -> K2 (se distribuye): la matriz y los paréntesis viajan a cada sumando
        m12 = ([(K1(1, 0), K2(t, 0)) for t in (1, 5)] + [(K1(1, 1), K2(t, 1)) for t in (1, 5)] + [(K1(1, 17), K2(t, 7)) for t in (1, 5)] +
               [(K1(1, 2 + k), K2(1, 2 + k)) for k in range(5)] + [(K1(1, 12 + k), K2(5, 2 + k)) for k in range(5)] +
               [(K1(1, 7), K2(2, 0))] + [(K1(1, 8 + k), K2(3, k)) for k in range(3)] + [(K1(1, 11), K2(4, 0))])
        # K2 -> K3 (escalar a la derecha): en cada sumando los paréntesis se desplazan a rodear A(B|j); los de la columna aparecen
        m23 = igual_trozo(K2, 2, K3, 2) + igual_trozo(K2, 3, K3, 3) + igual_trozo(K2, 4, K3, 4)
        for t in (1, 5):
            m23 += [(K2(t, o), K3(t, d)) for o, d in ((1, 0), (0, 1), (2, 3), (3, 4), (4, 5), (7, 7), (5, 8), (6, 9))]
        a23 = [K3(t, k) for t in (1, 5) for k in (2, 6)]
        # K3 -> K4 (definición, de derecha a izquierda): los productos pasan a ser las columnas de una matriz; los coeficientes, el vector
        m34 = ([(K3(1, 1 + k), K4(1, 1 + k)) for k in range(6)] + [(K3(5, 1 + k), K4(1, 11 + k)) for k in range(6)] +
               [(K3(3, k), K4(1, 8 + k)) for k in range(3)] + [(K3(1, 8), K4(1, 19)), (K3(5, 8), K4(1, 19))])
        a34 = [K4(1, k) for k in (0, 7, 17, 18)]
        
        # Preámbulo (Marcos, 2026-12-07): antes de la cadena, qué es el objeto y qué vamos a ver, con el resultado en pantalla
        PA = tx(r"\VectC{B}{1}c_1+\cdots+\VectC{B}{n}c_n=\Mat{B}\Vect{c}", font_size=46).move_to([0, 1.2, 0])
        for k in (3, 4, 13, 14, 17):
            PA[0][k].set_color(COLOR_ESCALAR)
        ST = tx(r"\Mat{A}(\Mat{B}\Vect{c})=" + C4, font_size=46).move_to([0, -0.9, 0])
        # auditoría 1: los órdenes, escritos (la condición no se dice en la voz)
        ORD = tx(r"\Mat{A}\in\R[p\times m],\quad\Mat{B}\in\R[m\times n],\quad\Vect{c}\in\R[n]", font_size=36).move_to([0, -2.3, 0])
        for k, c_ in ((0, COLOR_M), (3, COLOR_ESCALAR), (7, COLOR_M), (17, COLOR_M), (25, COLOR_ESCALAR)):
            ST[0][k].set_color(c_)
        
        # el enlace con lo anterior (auditoría 2, 2026-12-27)
        with self.voiceover(text=tr("""Veamos una consecuencia de estas dos reglas.<bookmark mark='v3'/>""",
                                    """Let us look at a consequence of these two rules.<bookmark mark='v4'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Una combinación lineal de vectores <bookmark mark='c'/> se escribe como <bookmark mark='m'/> el producto de una matriz por un vector: <bookmark mark='v'/> los vectores son las columnas de la matriz, <bookmark mark='k'/> y los coeficientes son las componentes del vector.""",
                                    """A linear combination of vectors <bookmark mark='c'/> can be written as <bookmark mark='m'/> the product of a matrix by a vector: <bookmark mark='v'/> the vectors are the columns of the matrix, <bookmark mark='k'/> and the coefficients are the components of the vector.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(PA[0][:15]), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA[0][15:]), run_time=0.5)
            self.wait_until_bookmark("v")
            cols = [PA[0][0:3], PA[0][10:13], PA[0][16]]
            antes = senala(self, cols, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, cols, antes)
            coefs = [PA[0][3:5], PA[0][13:15], PA[0][17]]
            resalta(self, coefs, factor=1.3)
        self.wait(0.6)
        apaga(self, coefs, color=COLOR_ESCALAR, factor=1.3)
        
        # Marcos, 2026-12-09: dicho con las letras y en dos frases (antes «al multiplicarla por otra matriz...», que no se entendía)
        with self.voiceover(text=tr("""Vamos a ver que, <bookmark mark='a'/> al multiplicar la matriz 'A' por esta combinación lineal, <bookmark mark='r'/> obtenemos otra combinación lineal <bookmark mark='c'/> con el mismo vector de coeficientes.<bookmark mark='v2'/>""",
                                    """We are going to see that, <bookmark mark='a'/> when we multiply the matrix A by this linear combination, <bookmark mark='r'/> we get another linear combination <bookmark mark='c'/> with the same vector of coefficients.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ST[0][:5]), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ST[0][5:]), FadeIn(ORD), run_time=0.6)
            self.wait_until_bookmark("c")
            cc, antes = destaca(self, ST, (3, 25))
        self.wait(0.5)
        suelta(self, cc, antes)
        
        with self.voiceover(text=tr("""Los vectores que se combinan son ahora <bookmark mark='v'/> las columnas de una nueva matriz: <bookmark mark='p'/> los productos de <bookmark mark='ma'/> la matriz 'A' por <bookmark mark='mb'/> cada columna de la matriz B.<bookmark mark='v2'/>""",
                                    """The vectors being combined are now <bookmark mark='v'/> the columns of a new matrix: <bookmark mark='p'/> the products of <bookmark mark='ma'/> the matrix A by <bookmark mark='mb'/> each column of the matrix B.""")) as tracker:
            self.wait_until_bookmark("v")
            nueva = [ST[0][6:25]]
            antes = senala(self, nueva, factor=1.04)   # más, y los corchetes tocan el igual y la c (auditoría 2)
            self.wait_until_bookmark("p")
            suelta(self, nueva, antes)
            # cada factor crece con su color cuando la voz lo nombra, y el resto se atenúa: las dos A y después las columnas de B
            # (Marcos, 2026-12-27)
            st = list(ST[0])
            antes = factores(self, st, (("ma", (7, 17), 1.3), ("mb", (9, 10, 11, 19, 20, 21), 1.18)))
        self.wait(0.8)
        suelta(self, st, antes)
        self.wait(0.6)
        self.play(FadeOut(PA), FadeOut(ST), FadeOut(ORD), run_time=0.6)
        
        with self.voiceover(text=tr("""Veamos por qué. <bookmark mark='a'/> Partimos del producto de la matriz por la combinación lineal.""",
                                    """Let us see why. <bookmark mark='a'/> We start from the product of the matrix by the linear combination.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(K0.tex), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de columnas.""",
                                    """By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of columns.""")) as tracker:
            nace_l(self, K0, K1, f01, m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.1, tenue=True)
            entera(self, K1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto se distribuye en las sumas de vectores, <bookmark mark='l2'/> la matriz multiplica a cada sumando.""",
                                    """Since the product distributes over sums of vectors, <bookmark mark='l2'/> the matrix multiplies each term.""")) as tracker:
            nace_l(self, K1, K2, [], m12, [], marca="l2", extra=[FadeIn(rk[1])], t_moviles=1.2)
            entera(self, K2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como los escalares están a la derecha, <bookmark mark='l3'/> en cada sumando basta desplazar los paréntesis.""",
                                    """And since the scalars are on the right, <bookmark mark='l3'/> in each term we only need to move the parentheses.""")) as tracker:
            nace_l(self, K2, K3, [], m23, a23, marca="l3", extra=[FadeIn(rk[2])], t_moviles=1.2)
            entera(self, K3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos obtenido otra combinación lineal, con los mismos coeficientes. <bookmark mark='k'/> De nuevo, por la definición del producto de una matriz por un vector, <bookmark mark='l4'/> es el producto de una nueva matriz por el mismo vector.<bookmark mark='v3'/>""",
                                    """The result is another linear combination, with the same coefficients. <bookmark mark='k'/> Again, by the definition of the product of a matrix by a vector, <bookmark mark='l4'/> it is the product of a new matrix by the same vector.""")) as tracker:
            cs = [VGroup(K3.g[K3(t, 8)], K3.g[K3(t, 9)]) for t in (1, 5)]
            resalta(self, cs, factor=1.3)
            self.wait_until_bookmark("k")
            apaga(self, cs, color=COLOR_ESCALAR, factor=1.3)
            nace_l(self, K3, K4, [], m34, a34, marca="l4", extra=[FadeIn(rk[3])], t_moviles=1.2)
            entera(self, K4)
        self.wait(0.5)
        
        # Marcos, 2026-12-09: la narración pide decir cómo es esa nueva matriz
        with self.voiceover(text=tr("""Cada una de sus columnas es el producto de <bookmark mark='ma'/> la matriz 'A' por <bookmark mark='mb'/> la columna correspondiente de la matriz B.""",
                                    """Each of its columns is the product of <bookmark mark='ma'/> the matrix A by <bookmark mark='mb'/> the corresponding column of the matrix B.""")) as tracker:
            # como en el preámbulo: las dos A y después las columnas de B
            k4 = [K4.g[K4(0, 0)]] + [K4.g[K4(1, k)] for k in range(20)]
            antes = factores(self, k4, (("ma", (2, 12), 1.3), ("mb", (4, 5, 6, 14, 15, 16), 1.18)))
        self.wait(0.6)
        suelta(self, k4, antes)
        self.wait(0.4)
        
        # Marcos, 2026-12-21 (como el libro tras el Corolario 2.2.3): se anticipa el nombre de la nueva matriz.
        # 2026-12-27: la frase empieza por «En la lección tres», para que no parezca que el nombre es de esta lección
        mat_ab = VGroup(*[K4.g[K4(1, k)] for k in range(19)])
        llave_ab = Brace(mat_ab, DOWN, buff=0.12)
        rot_ab = tx(r"\Mat{A}\Mat{B}", font_size=40).next_to(llave_ab, DOWN, buff=0.12)
        rot_ab[0][0].set_color(COLOR_M)
        with self.voiceover(text=tr("""En la lección tres, a esta nueva matriz la llamaremos <bookmark mark='ab'/> producto de la matriz 'A' por la matriz B.<bookmark mark='v2'/>""",
                                    """In lecture three, we will call this new matrix <bookmark mark='ab'/> the product A B.""")) as tracker:
            self.wait_until_bookmark("ab")
            self.play(GrowFromCenter(llave_ab), FadeIn(rot_ab), run_time=0.6)
        self.wait(1.2)   # lo que sigue concluye la cadena, no este aparte (auditoría 2)
        
        with self.voiceover(text=tr("""Así pues, una matriz por una combinación lineal de vectores es otra combinación lineal, <bookmark mark='c'/> con el mismo vector de coeficientes.""",
                                    """So a matrix times a linear combination of vectors is another linear combination, <bookmark mark='c'/> with the same vector of coefficients.""")) as tracker:
            # Marcos, 2026-12-17: los pasos intermedios se retiran, el principio y el final de la cadena se juntan en el centro
            # y se recuadra la igualdad demostrada
            FIN = Linea([MA, "(", MB, VK, ")", "=", C4], 46).tex.move_to([0, 0, 0])
            self.play(*[FadeOut(m_) for m_ in (K1.tex, K2.tex, K3.tex, *rk, llave_ab, rot_ab)], run_time=0.6)
            self.play(ReplacementTransform(K0.tex[0], FIN[0][:5]), ReplacementTransform(K4.tex[0], FIN[0][5:]), run_time=1.2)
            self.remove(K0.tex, K4.tex, *FIN[0]); self.add(FIN)
            self.play(Create(marco(FIN)), run_time=0.6)
            # «el mismo vector de coeficientes» = se señalan las dos c, como en el resumen (Marcos, 2026-12-27)
            self.wait_until_bookmark("c")
            cc, antes = destaca(self, FIN, (3, len(FIN[0]) - 1))
        self.wait(0.6)
        suelta(self, cc, antes)
        self.wait(1.4)   # antes del resumen, algo más que entre las demás escenas (Marcos, 2026-12-17)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = ley_suma(font_size=40).tex
        f2 = VGroup(ley_escalar(font_size=40).tex, Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 40).tex).arrange(RIGHT, buff=1.0)
        f3 = Linea([MA, "(", MB, VK, ")", "=", C4], 40).tex
        rotulos = [tr("se distribuye en las sumas de vectores", "it distributes over sums of vectors"),
                   tr("asociativo respecto al producto de un vector por un escalar", "associative with respect to the product of a vector by a scalar"),
                   tr("matriz por una combinación lineal: otra, con los mismos coeficientes",
                      "a matrix times a linear combination: another one, with the same coefficients")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.2)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.6)
        lineal = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=36).set_color(COLOR_ESCALAR)
        VGroup(lineal, filas).arrange(DOWN, buff=0.4).move_to([0, -0.45, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores <bookmark mark='p'/> y es asociativo respecto al producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """Let us sum up. The product of a matrix by a vector is linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors <bookmark mark='p'/> and it is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También hemos visto que una matriz por una combinación lineal de vectores es otra combinación lineal, <bookmark mark='c'/> con el mismo vector de coeficientes.<bookmark mark='v3'/>""",
                                    """We have also seen that a matrix times a linear combination of vectors is another linear combination, <bookmark mark='c'/> with the same vector of coefficients.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
            # Marcos, 2026-12-17: «el mismo vector de coeficientes» = se señalan las dos c
            self.wait_until_bookmark("c")
            cc, antes = destaca(self, f3, (3, 25))   # ya son amarillas: crecen y el resto de la fórmula se atenúa
        self.wait(0.6)
        suelta(self, cc, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el producto de una matriz por un vector también es lineal en la matriz.<bookmark mark='v2'/>""",
                                    """In the next video we will see that the product of a matrix by a vector is also linear in the matrix.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V07_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V07_E01_Lineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        PS = tx(r"\Vect{x}\cdot(\Vect{y}+\Vect{z})=\Vect{x}\cdot\Vect{y}+\Vect{x}\cdot\Vect{z}", font_size=44)   # 15 glifos
        PE = tx(r"\Vect{x}\cdot(\lambda\Vect{z})=\lambda(\Vect{x}\cdot\Vect{z})", font_size=44)                       # 13 glifos
        # Marcos, 2026-12-17: las mismas ayudas en los dos grupos de reglas (colores por papel y recuadro en la suma y en el
        # producto por un escalar). El vector fijo, como la matriz; los sumandos, como b y c
        assert len(PS[0]) == 15 and len(PE[0]) == 13
        for m_, cs_ in ((PS, {0: COLOR_M, 3: COLOR_A, 5: COLOR_C, 8: COLOR_M, 10: COLOR_A, 12: COLOR_M, 14: COLOR_C}),
                        (PE, {0: COLOR_M, 3: COLOR_LAMBDA, 4: COLOR_C, 7: COLOR_LAMBDA, 9: COLOR_M, 11: COLOR_C})):
            for k_, c_ in cs_.items():
                m_[0][k_].set_color(c_)
        GS, GE = ley_suma(), ley_escalar()
        XP, XM = -3.4, 3.4
        for m_, x, y in ((PS, XP, 0.9), (PE, XP, -0.3), (GS.tex, XM, 0.9), (GE.tex, XM, -0.3)):
            m_.move_to([x, y, 0])
        rot_p = Tex(tr("Producto punto: lineal", "Dot product: linear"), font_size=38).set_color(GRAY_A).move_to([XP, 2.0, 0])
        rot_m = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=38).set_color(COLOR_ESCALAR).move_to([XM, 2.0, 0])
        ORD = tx(r"\Mat{A}\in\R[m\times n],\quad\Vect{b},\,\Vect{c}\in\R[n]", font_size=36).move_to([XM, -1.6, 0])
        cm = [marco(GS.tex[0][1:6], color=WHITE), marco(GE.tex[0][1:5], color=WHITE)]
        cp = [marco(PS[0][2:7], color=WHITE), marco(PE[0][2:6], color=WHITE)]
        
        with self.voiceover(text=tr("""Ya vimos que el producto punto <bookmark mark='l'/> es lineal en cada uno de sus dos vectores: <bookmark mark='s'/> se distribuye en las sumas, <bookmark mark='p'/> y es asociativo respecto al producto por un escalar.<bookmark mark='v2'/>""",
                                    """We have already seen that the dot product <bookmark mark='l'/> is linear in each of its two vectors: <bookmark mark='s'/> it distributes over sums, <bookmark mark='p'/> and it is associative with respect to scalar multiplication.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_p), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(PS), Create(cp[0]), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cp[0]), FadeIn(PE), Create(cp[1]), run_time=0.5)
        self.play(FadeOut(cp[1]), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""En este vídeo veremos que el producto de una matriz por un vector <bookmark mark='l'/> también es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores, <bookmark mark='p'/> y es asociativo respecto al producto de un vector por un escalar.""",
                                    """In this video we will see that the product of a matrix by a vector <bookmark mark='l'/> is also linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors, <bookmark mark='p'/> and it is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_m), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(GS.tex), Create(cm[0]), FadeIn(ORD), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cm[0]), FadeIn(GE.tex), Create(cm[1]), run_time=0.5)
        self.play(FadeOut(cm[1]), run_time=0.3)
        self.wait(1.3)   # con el fundido del recuadro, 1,8 s: tiempo para mirar la última regla sin él (Marcos, 2026-12-17)

class L02_V07_E02_Suma(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas de vectores", "Distributive over vector addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "punto_suma"], ["suma"])
        E = ley_suma(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena, no parece parte de ella (Marcos, 2026-12-17)
        S0 = Linea([P0])
        S1 = Linea(["=", FI, PUNTO, "(", VB, "+", VC, ")"])
        S2 = Linea(["=", FI, PUNTO, VB, "+", FI, PUNTO, VC])
        S3 = Linea(["=", LI("b"), "+", LI("c")])
        S4 = Linea(["=", P4])
        coloca_cadena([S0, S1, S2, S3, S4], y_sup=0.2)
        
        # S0 -> S1 (las filas): (b+c) se queda; i, la barra y la matriz forman la fila, con los paréntesis de fuera; el punto aparece
        f01 = [(4 + k, S1(3 + k, 0)) for k in range(5)]
        m01 = [(0, S1(1, 1)), (1, S1(1, 2)), (3, S1(1, 3)), (2, S1(1, 0)), (9, S1(1, 4))]
        a01 = [S1(2, 0)]
        # S1 -> S2 (el producto punto se distribuye): la fila y el punto viajan a los dos sumandos; los paréntesis no bajan
        m12 = (igual_trozo(S1, 1, S2, 1) + igual_trozo(S1, 1, S2, 5) + [(S1(2, 0), S2(2, 0)), (S1(2, 0), S2(6, 0)),
               (S1(4, 0), S2(3, 0)), (S1(5, 0), S2(4, 0)), (S1(6, 0), S2(7, 0))])
        # S2 -> S3 (las filas, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m23 = [(S2(4, 0), S3(2, 0))]
        for fi, v, li in ((1, 3, 1), (5, 7, 3)):
            m23 += [(S2(fi, 1), S3(li, 0)), (S2(fi, 2), S3(li, 1)), (S2(fi, 0), S3(li, 2)), (S2(fi, 3), S3(li, 3)),
                    (S2(v, 0), S3(li, 4)), (S2(fi, 4), S3(li, 5))]
        # S3 -> S4 (definición de la suma de vectores, de derecha a izquierda): los dos selectores se reúnen en uno
        m34 = [(S3(1, 0), S4(1, 0)), (S3(3, 0), S4(1, 0)), (S3(1, 1), S4(1, 1)), (S3(3, 1), S4(1, 1)), (S3(1, 2), S4(1, 2)),
               (S3(1, 3), S4(1, 3)), (S3(1, 4), S4(1, 4)), (S3(2, 0), S4(1, 5)), (S3(3, 3), S4(1, 6)), (S3(3, 4), S4(1, 7)),
               (S3(3, 5), S4(1, 8))]
        
        with self.voiceover(text=tr("""Empecemos por la suma de vectores. <bookmark mark='e'/> Queremos demostrar que el producto de una matriz por un vector <bookmark mark='r'/> se distribuye en ella.""",
                                    """Let us start with vector addition. <bookmark mark='e'/> We want to prove that the product of a matrix by a vector <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            reparte(self, E, REPARTE_SUMA, REPARTE_MATRIZ)
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente
        with self.voiceover(text=tr("""A cada lado del igual hay un vector. <bookmark mark='c'/> Para demostrar que los dos vectores son iguales, veremos que lo son componente a componente.<bookmark mark='v4'/>""",
                                    """There is a vector on each side of the equals sign. <bookmark mark='c'/> To prove that the two vectors are equal, we will show that they are equal component by component.""")) as tracker:
            # una llave con el rótulo «vector» bajo cada lado, hasta el final de la locución (Marcos, 2026-12-27; antes los dos
            # lados crecían en amarillo a la vez y no se distinguían)
            lados = [E.tex[0][0:6], E.tex[0][7:12]]
            bajo_ = min(l.get_bottom()[1] for l in lados) - 0.12      # las dos llaves, a la misma altura
            llaves = VGroup()
            for lado in lados:
                ll = Brace(lado, DOWN, color=COLOR_ESCALAR)
                ll.shift(UP*(bajo_ - ll.get_top()[1]))
                llaves.add(VGroup(ll, Tex("vector", font_size=36, color=COLOR_ESCALAR).next_to(ll, DOWN, buff=0.12)))
            self.play(FadeIn(llaves), run_time=0.5)
        self.play(FadeOut(llaves), run_time=0.4)
        self.wait(0.4)
        
        # Auditoría 1 y Marcos, 2026-12-17: el panel se presenta en una sola locución, sin recitar cada regla entera (la de las
        # filas la dice completa el primer paso)
        with self.voiceover(text=tr("""Contamos con dos reglas ya demostradas: <bookmark mark='r1'/> cada componente del producto de una matriz por un vector es un producto punto, <bookmark mark='r2'/> y el producto punto se distribuye en las sumas. <bookmark mark='d1'/> Y contamos también con la definición de la suma de vectores.""",
                                    """We can use two rules that we have already proved: <bookmark mark='r1'/> each component of the product of a matrix by a vector is a dot product, <bookmark mark='r2'/> and the dot product distributes over sums. <bookmark mark='d1'/> And we can also use the definition of vector addition.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            for marca_, clave_ in (("r1", "filas"), ("r2", "punto_suma")):
                self.wait_until_bookmark(marca_)
                self.play(panel.enciende(clave_))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("suma"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$.",
                                             r"Prove that $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de una matriz por un vector se distribuye en la suma de vectores.",
                                                 "Pause the video and try to prove that the product of a matrix by a vector distributes over vector addition."),
                               al_invitar=lambda: panel.pista("filas", "punto_suma", "suma"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> Es una componente del producto de una matriz por un vector, <bookmark mark='l1'/> así que es el producto punto de la fila correspondiente por ese vector.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> It is a component of the product of a matrix by a vector, <bookmark mark='l1'/> so it is the dot product of the corresponding row and that vector.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], S0.g[3 + k]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 1, 2, 9)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["filas"], S0, S1, f01, m01, a01, marca="l1", tenue=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto punto se distribuye en las sumas, <bookmark mark='l2'/> obtenemos la suma de dos productos punto.""",
                                    """Since the dot product distributes over sums, <bookmark mark='l2'/> we get the sum of two dot products.""")) as tracker:
            paso(self, panel, ["punto_suma"], S1, S2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de ellos es, otra vez, <bookmark mark='l3'/> una componente del producto de la matriz por un vector.""",
                                    """Each of those dot products is, again, <bookmark mark='l3'/> a component of the product of the matrix by a vector.""")) as tracker:
            paso(self, panel, ["filas"], S2, S3, [], m23, [], marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad distributiva del selector, que sale de la definición de la suma de vectores, <bookmark mark='l4'/> podemos sacarlo como factor común.<bookmark mark='v2'/>""",
                                    """And by the distributive property of the selector, which follows from the definition of vector addition, <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma"], S3, S4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        # Marcos, 2026-12-09: se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa, la voz concluye;
        # entonces se destaca el enunciado entero
        ext = [S0.tex, S4.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> se distribuye en la suma de vectores.""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> distributes over vector addition.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V07_E03_Escalar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Asociativo respecto al producto de un vector por un escalar", "Associative with respect to the product of a vector by a scalar"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # Con el escalar a la derecha (Marcos, 2026-12-07): en toda la cadena basta desplazar los paréntesis; nada se cruza
        panel = Panel(self, ["filas", "punto_esc_d"], ["producto_d"])
        E = Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 42)    # A ( b λ ) = ( A b ) λ
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena, no parece parte de ella (Marcos, 2026-12-17)
        X1 = Linea([MA, "(", LAM, VB, ")"], 42)                               # A ( λ b ), de donde nace
        X1.tex.shift(E.g[E.ini[0]].get_center() - X1.g[X1.ini[0]].get_center())
        T0 = Linea([R0])
        T1 = Linea(["=", FI, PUNTO, "(", VB, LAM, ")"])
        T2 = Linea(["=", BL, FIs, PUNTO, VB, BR, LAM])
        T3 = Linea(["=", R3])
        T4 = Linea(["=", R4])
        coloca_cadena([T0, T1, T2, T3, T4], y_sup=0.2)
        
        # T0 -> T1 (las filas): (bλ) se queda; los paréntesis de fuera rodean la fila y aparece el punto
        f01 = [(4 + k, S) for k, S in enumerate((T1(3, 0), T1(4, 0), T1(5, 0), T1(6, 0)))]
        m01 = [(0, T1(1, 1)), (1, T1(1, 2)), (3, T1(1, 3)), (2, T1(1, 0)), (8, T1(1, 4))]
        a01 = [T1(2, 0)]
        # T1 -> T2 (el escalar del producto punto, a la derecha): los paréntesis se desplazan a rodear el producto punto
        m12 = (igual_trozo(T1, 1, T2, 2) + [(T1(2, 0), T2(3, 0)), (T1(3, 0), T2(1, 0)), (T1(4, 0), T2(4, 0)), (T1(6, 0), T2(5, 0)),
               (T1(5, 0), T2(6, 0))])
        # T2 -> T3 (las filas, de derecha a izquierda): los paréntesis de fuera y el escalar se quedan
        f23 = [(T2(1, 0), T3(1, 0)), (T2(5, 0), T3(1, 7)), (T2(6, 0), T3(1, 8))]
        m23 = [(T2(2, 1), T3(1, 1)), (T2(2, 2), T3(1, 2)), (T2(2, 0), T3(1, 3)), (T2(2, 3), T3(1, 4)), (T2(4, 0), T3(1, 5)), (T2(2, 4), T3(1, 6))]
        # T3 -> T4 (definición del producto de un vector por un escalar, de derecha a izquierda): desplazar los paréntesis
        m34 = [(T3(1, 1), T4(1, 0)), (T3(1, 2), T4(1, 1)), (T3(1, 0), T4(1, 2)), (T3(1, 3), T4(1, 3)), (T3(1, 4), T4(1, 4)),
               (T3(1, 5), T4(1, 5)), (T3(1, 6), T4(1, 6)), (T3(1, 8), T4(1, 7)), (T3(1, 7), T4(1, 8))]
        # al final (Marcos, 2026-12-09): arriba la regla demostrada; debajo, la cadena que la lleva al escalar a la izquierda,
        # A(λb) = A(bλ) = (Ab)λ = λ(Ab), un paso por frase; debajo, la regla con el escalar a la izquierda. Para cerrar, las dos reglas.
        D3 = Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 44)
        D3.tex.move_to([0, 1.7, 0])
        CH = Linea([MA, "(", LAM, VB, ")", "=", MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM, "=", LAM, "(", MA, VB, ")"], 44)
        CH.tex.move_to([0, 0.3, 0])
        ch = lambda k: CH.g[CH.ini[k]]
        GS, GE = ley_suma(), ley_escalar()
        GE.tex.move_to([0, -1.1, 0]); GS.tex.move_to([0, 0.4, 0])   # al cerrar, GE sube a -0,6: las dos reglas a 1,0 (Marcos, 2026-12-17: a 1,4 quedaban muy separadas)
        GS.tex.shift((GE.g[GE.ini[5]].get_x() - GS.g[GS.ini[6]].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """Now let us look at the product of a vector by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(X1.tex), run_time=0.8)   # auditoría 1: la escena no empieza con la pantalla vacía
        self.wait(0.3)
        
        # Marcos, 2026-12-09: una sola frase, «..., así que lo escribimos a la derecha», que cierre bien
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado del vector, <bookmark mark='d'/> así que lo escribimos a la derecha.<bookmark mark='v4'/>""",
                                    """Remember that the scalar may be written on either side of the vector, <bookmark mark='d'/> so we write it on the right.""")) as tracker:
            self.remove(X1.tex); self.add(*X1.g)
            self.wait_until_bookmark("d")
            # λ pasa al otro lado de b (por encima) y b ocupa su sitio
            self.play(*[ReplacementTransform(X1.g[X1.ini[o]], E.g[E.ini[d]], path_arc=(0.9 if o == 2 else 0))
                        for o, d in ((0, 0), (1, 1), (2, 3), (3, 2), (4, 4))], run_time=0.9)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Queremos demostrar que podemos sacar el escalar <bookmark mark='p'/> con solo desplazar los paréntesis.<bookmark mark='v2'/>""",
                                    """We want to prove that we can factor out the scalar <bookmark mark='p'/> just by moving the parentheses.""")) as tracker:
            self.wait_until_bookmark("p")
            # (Ab)λ: los paréntesis viajan desde su sitio a rodear Ab y lo demás se copia
            self.play(FadeIn(E.g[E.ini[5]]),
                      *[TransformFromCopy(E.g[E.ini[o]], E.g[E.ini[d]]) for o, d in ((0, 7), (2, 8), (3, 10))],
                      *[TransformFromCopy(E.g[E.ini[o]], E.g[E.ini[d]], path_arc=-0.6) for o, d in ((1, 6), (4, 9))],
                      run_time=1.2)
            entera(self, E)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='p'/> Esta vez contamos con que <bookmark mark='r2'/> el producto punto es asociativo respecto al producto por un escalar, <bookmark mark='d1'/> y con la definición del producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """The steps are similar. <bookmark mark='p'/> This time we can use the fact that <bookmark mark='r2'/> the dot product is associative with respect to scalar multiplication, <bookmark mark='d1'/> and the definition of the product of a vector by a scalar.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            self.wait_until_bookmark("r2")
            self.play(panel.enciende("punto_esc_d"))
            self.wait_until_bookmark("d1")
            self.play(panel.enciende("producto_d"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\Vect{b}\lambda)=(\Mat{A}\Vect{b})\lambda$.",
                                             r"Prove that $\Mat{A}(\Vect{b}\lambda)=(\Mat{A}\Vect{b})\lambda$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar esta regla.<bookmark mark='v3'/>",
                                                 "Pause the video and try to prove this rule."),
                               al_invitar=lambda: panel.pista("filas", "punto_esc_d", "producto_d"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='l1'/> Es el producto punto de la fila correspondiente por el vector. <bookmark mark='k'/> Del producto punto podemos sacar el escalar: como está a la derecha, <bookmark mark='l2'/> basta desplazar los paréntesis.""",
                                    """We select any component of the left-hand side. <bookmark mark='l1'/> It is the dot product of the corresponding row and the vector. <bookmark mark='k'/> We can factor the scalar out of the dot product: since the scalar is on the right, <bookmark mark='l2'/> we only need to move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[3 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 1, 2, 8)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["filas"], T0, T1, f01, m01, a01, marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["punto_esc_d"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo que queda entre paréntesis es <bookmark mark='l3'/> una componente del producto de la matriz por el vector. <bookmark mark='k'/> Y por la propiedad asociativa del selector, que sale de la definición del producto de un vector por un escalar, <bookmark mark='l4'/> desplazamos otra vez los paréntesis.<bookmark mark='v2'/>""",
                                    """What is left inside the parentheses is <bookmark mark='l3'/> a component of the product of the matrix by the vector. <bookmark mark='k'/> And by the associative property of the selector, which follows from the definition of the product of a vector by a scalar, <bookmark mark='l4'/> we move the parentheses once more.""")) as tracker:
            paso(self, panel, ["filas"], T2, T3, f23, m23, [], marca="l3", tenue=True, hasta="k")
            paso(self, panel, ["producto_d"], T3, T4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        # Marcos, 2026-12-09: se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa, la voz concluye;
        # entonces se destaca el enunciado entero
        ext = [T0.tex, T4.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> es asociativo respecto al producto de un vector por un escalar.<bookmark mark='v3'/>""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.0)
        # en el silencio se retira la demostración y queda arriba la regla demostrada
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        self.play(FadeIn(D3.tex), run_time=0.6)
        
        # Con el escalar a la izquierda (Marcos, 2026-12-09: faltaba ligar las ideas): pasarlo a la derecha, la regla demostrada
        # y volver a escribirlo a la izquierda, un paso por frase
        with self.voiceover(text=tr("""Veamos la misma regla <bookmark mark='i'/> con el escalar a la izquierda del vector.""",
                                    """Let us look at the same rule <bookmark mark='i'/> with the scalar on the left of the vector.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(*[FadeIn(ch(k)) for k in range(5)], run_time=0.6)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Como el escalar puede escribirse a cualquier lado del vector, <bookmark mark='d'/> lo pasamos a la derecha.""",
                                    """Since the scalar may be written on either side of the vector, <bookmark mark='d'/> we move it to the right.""")) as tracker:
            self.wait_until_bookmark("d")
            self.play(FadeIn(ch(5)), *[TransformFromCopy(ch(o), ch(d)) for o, d in ((0, 6), (1, 7), (4, 10))],
                      TransformFromCopy(ch(2), ch(9), path_arc=0.9), TransformFromCopy(ch(3), ch(8), path_arc=-0.5), run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la regla que acabamos de demostrar, <bookmark mark='p'/> basta desplazar los paréntesis.<bookmark mark='v2'/>""",
                                    """By the rule we have just proved, <bookmark mark='p'/> we only need to move the parentheses.""")) as tracker:
            self.play(Indicate(D3.tex, color=COLOR_ESCALAR, scale_factor=1.1), run_time=1.0)
            self.wait_until_bookmark("p")
            self.play(FadeIn(ch(11)), *[TransformFromCopy(ch(o), ch(d)) for o, d in ((6, 13), (8, 14), (9, 16))],
                      *[TransformFromCopy(ch(o), ch(d), path_arc=-0.6) for o, d in ((7, 12), (10, 15))], run_time=1.1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Y como el producto de la matriz por el vector es otro vector, <bookmark mark='i'/> podemos escribir el escalar a su izquierda.""",
                                    """And since the product of the matrix by the vector is another vector, <bookmark mark='i'/> we can write the scalar on its left.""")) as tracker:
            # (Ab) crece con sus colores y la λ, que ya es amarilla, se atenúa mientras tanto (auditoría 2, 2026-12-27)
            ab = [ch(k) for k in (12, 13, 14, 15, 16)]
            antes = [x.copy() for x in ab]
            self.play(*[x.animate.scale(1.25) for x in ab[:4]], ab[4].animate.set_opacity(TENUE), run_time=0.25)
            self.wait_until_bookmark("i")
            suelta(self, ab, antes)
            self.play(FadeIn(ch(17)), *[TransformFromCopy(ch(o), ch(d)) for o, d in ((12, 19), (13, 20), (14, 21), (15, 22))],
                      TransformFromCopy(ch(16), ch(18), path_arc=0.9), run_time=1.1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, con el escalar a la izquierda, <bookmark mark='r'/> la regla dice que podemos sacar el escalar.<bookmark mark='v9'/>""",
                                    """So, with the scalar on the left, <bookmark mark='r'/> the rule says that we can factor out the scalar.""")) as tracker:
            ext = [VGroup(*[ch(k) for k in range(5)]), VGroup(*[ch(k) for k in range(18, 23)])]
            antes = senala(self, ext, factor=1.1)
            self.wait_until_bookmark("r")
            suelta(self, ext, antes)
            self.play(FadeIn(GE.g[GE.ini[5]]), *[TransformFromCopy(ch(k), GE.g[GE.ini[k]]) for k in range(5)],
                      *[TransformFromCopy(ch(18 + k), GE.g[GE.ini[6 + k]]) for k in range(5)], run_time=0.9)
            entera(self, GE)
            rehace(self, GE, SACA, run_time=1.0)
            caja_ge = marco(GE.tex)
            self.play(Create(caja_ge), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas. <bookmark mark='l'/> Por tanto, el producto de una matriz por un vector es lineal en el vector.""",
                                    """We have now proved <bookmark mark='a'/> both rules. <bookmark mark='l'/> Therefore, the product of a matrix by a vector is linear in the vector.""")) as tracker:
            self.play(FadeOut(D3.tex), *[FadeOut(g_) for g_ in CH.g], run_time=0.5)
            self.wait_until_bookmark("a")
            # auditoría 1: «las dos reglas» = el recuadro pasa a rodear las dos
            ge_fin = GE.tex.copy().shift(0.5*UP)
            self.play(FadeIn(GS.tex), GE.tex.animate.shift(0.5*UP), Transform(caja_ge, marco(VGroup(GS.tex, ge_fin))), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V07_E04_Combinacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matriz por una combinación lineal", "A matrix times a linear combination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # la cadena del libro, con un rótulo a la derecha de cada paso
        K0 = Linea([MA, "(", MB, VK, ")"])
        K1 = Linea(["=", C1])
        K2 = Linea(["=", C2(1), "+", CD, "+", C2("n")])
        K3 = Linea(["=", C3(1), "+", CD, "+", C3("n")])
        K4 = Linea(["=", C4])
        cadena = [K0, K1, K2, K3, K4]
        coloca_cadena(cadena, y_sup=1.75, salto=1.0, ancho_max=8.2, x_izq=-6.6)
        textos = [tr("definición del producto", "definition of the product"),
                  tr("se distribuye en las sumas (varias veces)", "distributes over sums (several times)"),
                  tr("desplazar los paréntesis", "move the parentheses"),
                  tr("definición del producto", "definition of the product")]
        rk = [Tex(t, font_size=32).set_color(GRAY_A) for t in textos]
        x_r = max(l.tex.get_right()[0] for l in cadena) + 0.45
        for r_, l in zip(rk, cadena[1:]):
            r_.move_to([0, l.tex.get_y(), 0]).align_to([x_r, 0, 0], LEFT)
        if rk[1].get_right()[0] > 6.75:   # el rótulo más largo, en dos líneas si no cabe
            rk[1].scale_to_fit_width(6.75 - x_r)
        
        # K0 -> K1 (definición): la matriz A y sus paréntesis se quedan; B y c viajan a los dos sumandos
        f01 = [(0, K1(1, 0)), (1, K1(1, 1)), (4, K1(1, 17))]
        m01 = [(2, K1(1, 2)), (2, K1(1, 12)), (3, K1(1, 5)), (3, K1(1, 15))]
        a01 = [K1(1, k) for k in (3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 16)]
        # K1 -> K2 (se distribuye): la matriz y los paréntesis viajan a cada sumando
        m12 = ([(K1(1, 0), K2(t, 0)) for t in (1, 5)] + [(K1(1, 1), K2(t, 1)) for t in (1, 5)] + [(K1(1, 17), K2(t, 7)) for t in (1, 5)] +
               [(K1(1, 2 + k), K2(1, 2 + k)) for k in range(5)] + [(K1(1, 12 + k), K2(5, 2 + k)) for k in range(5)] +
               [(K1(1, 7), K2(2, 0))] + [(K1(1, 8 + k), K2(3, k)) for k in range(3)] + [(K1(1, 11), K2(4, 0))])
        # K2 -> K3 (escalar a la derecha): en cada sumando los paréntesis se desplazan a rodear A(B|j); los de la columna aparecen
        m23 = igual_trozo(K2, 2, K3, 2) + igual_trozo(K2, 3, K3, 3) + igual_trozo(K2, 4, K3, 4)
        for t in (1, 5):
            m23 += [(K2(t, o), K3(t, d)) for o, d in ((1, 0), (0, 1), (2, 3), (3, 4), (4, 5), (7, 7), (5, 8), (6, 9))]
        a23 = [K3(t, k) for t in (1, 5) for k in (2, 6)]
        # K3 -> K4 (definición, de derecha a izquierda): los productos pasan a ser las columnas de una matriz; los coeficientes, el vector
        m34 = ([(K3(1, 1 + k), K4(1, 1 + k)) for k in range(6)] + [(K3(5, 1 + k), K4(1, 11 + k)) for k in range(6)] +
               [(K3(3, k), K4(1, 8 + k)) for k in range(3)] + [(K3(1, 8), K4(1, 19)), (K3(5, 8), K4(1, 19))])
        a34 = [K4(1, k) for k in (0, 7, 17, 18)]
        
        # Preámbulo (Marcos, 2026-12-07): antes de la cadena, qué es el objeto y qué vamos a ver, con el resultado en pantalla
        PA = tx(r"\VectC{B}{1}c_1+\cdots+\VectC{B}{n}c_n=\Mat{B}\Vect{c}", font_size=46).move_to([0, 1.2, 0])
        for k in (3, 4, 13, 14, 17):
            PA[0][k].set_color(COLOR_ESCALAR)
        ST = tx(r"\Mat{A}(\Mat{B}\Vect{c})=" + C4, font_size=46).move_to([0, -0.9, 0])
        # auditoría 1: los órdenes, escritos (la condición no se dice en la voz)
        ORD = tx(r"\Mat{A}\in\R[p\times m],\quad\Mat{B}\in\R[m\times n],\quad\Vect{c}\in\R[n]", font_size=36).move_to([0, -2.3, 0])
        for k, c_ in ((0, COLOR_M), (3, COLOR_ESCALAR), (7, COLOR_M), (17, COLOR_M), (25, COLOR_ESCALAR)):
            ST[0][k].set_color(c_)
        
        # el enlace con lo anterior (auditoría 2, 2026-12-27)
        with self.voiceover(text=tr("""Veamos una consecuencia de estas dos reglas.<bookmark mark='v3'/>""",
                                    """Let us look at a consequence of these two rules.<bookmark mark='v4'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Una combinación lineal de vectores <bookmark mark='c'/> se escribe como <bookmark mark='m'/> el producto de una matriz por un vector: <bookmark mark='v'/> los vectores son las columnas de la matriz, <bookmark mark='k'/> y los coeficientes son las componentes del vector.""",
                                    """A linear combination of vectors <bookmark mark='c'/> can be written as <bookmark mark='m'/> the product of a matrix by a vector: <bookmark mark='v'/> the vectors are the columns of the matrix, <bookmark mark='k'/> and the coefficients are the components of the vector.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(PA[0][:15]), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(FadeIn(PA[0][15:]), run_time=0.5)
            self.wait_until_bookmark("v")
            cols = [PA[0][0:3], PA[0][10:13], PA[0][16]]
            antes = senala(self, cols, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, cols, antes)
            coefs = [PA[0][3:5], PA[0][13:15], PA[0][17]]
            resalta(self, coefs, factor=1.3)
        self.wait(0.6)
        apaga(self, coefs, color=COLOR_ESCALAR, factor=1.3)
        
        # Marcos, 2026-12-09: dicho con las letras y en dos frases (antes «al multiplicarla por otra matriz...», que no se entendía)
        with self.voiceover(text=tr("""Vamos a ver que, <bookmark mark='a'/> al multiplicar la matriz 'A' por esta combinación lineal, <bookmark mark='r'/> obtenemos otra combinación lineal <bookmark mark='c'/> con el mismo vector de coeficientes.<bookmark mark='v2'/>""",
                                    """We are going to see that, <bookmark mark='a'/> when we multiply the matrix A by this linear combination, <bookmark mark='r'/> we get another linear combination <bookmark mark='c'/> with the same vector of coefficients.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(ST[0][:5]), run_time=0.5)
            self.wait_until_bookmark("r")
            self.play(FadeIn(ST[0][5:]), FadeIn(ORD), run_time=0.6)
            self.wait_until_bookmark("c")
            cc, antes = destaca(self, ST, (3, 25))
        self.wait(0.5)
        suelta(self, cc, antes)
        
        with self.voiceover(text=tr("""Los vectores que se combinan son ahora <bookmark mark='v'/> las columnas de una nueva matriz: <bookmark mark='p'/> los productos de <bookmark mark='ma'/> la matriz 'A' por <bookmark mark='mb'/> cada columna de la matriz B.<bookmark mark='v2'/>""",
                                    """The vectors being combined are now <bookmark mark='v'/> the columns of a new matrix: <bookmark mark='p'/> the products of <bookmark mark='ma'/> the matrix A by <bookmark mark='mb'/> each column of the matrix B.""")) as tracker:
            self.wait_until_bookmark("v")
            nueva = [ST[0][6:25]]
            antes = senala(self, nueva, factor=1.04)   # más, y los corchetes tocan el igual y la c (auditoría 2)
            self.wait_until_bookmark("p")
            suelta(self, nueva, antes)
            # cada factor crece con su color cuando la voz lo nombra, y el resto se atenúa: las dos A y después las columnas de B
            # (Marcos, 2026-12-27)
            st = list(ST[0])
            antes = factores(self, st, (("ma", (7, 17), 1.3), ("mb", (9, 10, 11, 19, 20, 21), 1.18)))
        self.wait(0.8)
        suelta(self, st, antes)
        self.wait(0.6)
        self.play(FadeOut(PA), FadeOut(ST), FadeOut(ORD), run_time=0.6)
        
        with self.voiceover(text=tr("""Veamos por qué. <bookmark mark='a'/> Partimos del producto de la matriz por la combinación lineal.""",
                                    """Let us see why. <bookmark mark='a'/> We start from the product of the matrix by the linear combination.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(K0.tex), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de columnas.""",
                                    """By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of columns.""")) as tracker:
            nace_l(self, K0, K1, f01, m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.1, tenue=True)
            entera(self, K1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el producto se distribuye en las sumas de vectores, <bookmark mark='l2'/> la matriz multiplica a cada sumando.""",
                                    """Since the product distributes over sums of vectors, <bookmark mark='l2'/> the matrix multiplies each term.""")) as tracker:
            nace_l(self, K1, K2, [], m12, [], marca="l2", extra=[FadeIn(rk[1])], t_moviles=1.2)
            entera(self, K2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como los escalares están a la derecha, <bookmark mark='l3'/> en cada sumando basta desplazar los paréntesis.""",
                                    """And since the scalars are on the right, <bookmark mark='l3'/> in each term we only need to move the parentheses.""")) as tracker:
            nace_l(self, K2, K3, [], m23, a23, marca="l3", extra=[FadeIn(rk[2])], t_moviles=1.2)
            entera(self, K3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Hemos obtenido otra combinación lineal, con los mismos coeficientes. <bookmark mark='k'/> De nuevo, por la definición del producto de una matriz por un vector, <bookmark mark='l4'/> es el producto de una nueva matriz por el mismo vector.<bookmark mark='v3'/>""",
                                    """The result is another linear combination, with the same coefficients. <bookmark mark='k'/> Again, by the definition of the product of a matrix by a vector, <bookmark mark='l4'/> it is the product of a new matrix by the same vector.""")) as tracker:
            cs = [VGroup(K3.g[K3(t, 8)], K3.g[K3(t, 9)]) for t in (1, 5)]
            resalta(self, cs, factor=1.3)
            self.wait_until_bookmark("k")
            apaga(self, cs, color=COLOR_ESCALAR, factor=1.3)
            nace_l(self, K3, K4, [], m34, a34, marca="l4", extra=[FadeIn(rk[3])], t_moviles=1.2)
            entera(self, K4)
        self.wait(0.5)
        
        # Marcos, 2026-12-09: la narración pide decir cómo es esa nueva matriz
        with self.voiceover(text=tr("""Cada una de sus columnas es el producto de <bookmark mark='ma'/> la matriz 'A' por <bookmark mark='mb'/> la columna correspondiente de la matriz B.""",
                                    """Each of its columns is the product of <bookmark mark='ma'/> the matrix A by <bookmark mark='mb'/> the corresponding column of the matrix B.""")) as tracker:
            # como en el preámbulo: las dos A y después las columnas de B
            k4 = [K4.g[K4(0, 0)]] + [K4.g[K4(1, k)] for k in range(20)]
            antes = factores(self, k4, (("ma", (2, 12), 1.3), ("mb", (4, 5, 6, 14, 15, 16), 1.18)))
        self.wait(0.6)
        suelta(self, k4, antes)
        self.wait(0.4)
        
        # Marcos, 2026-12-21 (como el libro tras el Corolario 2.2.3): se anticipa el nombre de la nueva matriz.
        # 2026-12-27: la frase empieza por «En la lección tres», para que no parezca que el nombre es de esta lección
        mat_ab = VGroup(*[K4.g[K4(1, k)] for k in range(19)])
        llave_ab = Brace(mat_ab, DOWN, buff=0.12)
        rot_ab = tx(r"\Mat{A}\Mat{B}", font_size=40).next_to(llave_ab, DOWN, buff=0.12)
        rot_ab[0][0].set_color(COLOR_M)
        with self.voiceover(text=tr("""En la lección tres, a esta nueva matriz la llamaremos <bookmark mark='ab'/> producto de la matriz 'A' por la matriz B.<bookmark mark='v2'/>""",
                                    """In lecture three, we will call this new matrix <bookmark mark='ab'/> the product A B.""")) as tracker:
            self.wait_until_bookmark("ab")
            self.play(GrowFromCenter(llave_ab), FadeIn(rot_ab), run_time=0.6)
        self.wait(1.2)   # lo que sigue concluye la cadena, no este aparte (auditoría 2)
        
        with self.voiceover(text=tr("""Así pues, una matriz por una combinación lineal de vectores es otra combinación lineal, <bookmark mark='c'/> con el mismo vector de coeficientes.""",
                                    """So a matrix times a linear combination of vectors is another linear combination, <bookmark mark='c'/> with the same vector of coefficients.""")) as tracker:
            # Marcos, 2026-12-17: los pasos intermedios se retiran, el principio y el final de la cadena se juntan en el centro
            # y se recuadra la igualdad demostrada
            FIN = Linea([MA, "(", MB, VK, ")", "=", C4], 46).tex.move_to([0, 0, 0])
            self.play(*[FadeOut(m_) for m_ in (K1.tex, K2.tex, K3.tex, *rk, llave_ab, rot_ab)], run_time=0.6)
            self.play(ReplacementTransform(K0.tex[0], FIN[0][:5]), ReplacementTransform(K4.tex[0], FIN[0][5:]), run_time=1.2)
            self.remove(K0.tex, K4.tex, *FIN[0]); self.add(FIN)
            self.play(Create(marco(FIN)), run_time=0.6)
            # «el mismo vector de coeficientes» = se señalan las dos c, como en el resumen (Marcos, 2026-12-27)
            self.wait_until_bookmark("c")
            cc, antes = destaca(self, FIN, (3, len(FIN[0]) - 1))
        self.wait(0.6)
        suelta(self, cc, antes)
        self.wait(1.4)   # antes del resumen, algo más que entre las demás escenas (Marcos, 2026-12-17)

class L02_V07_E05_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = ley_suma(font_size=40).tex
        f2 = VGroup(ley_escalar(font_size=40).tex, Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 40).tex).arrange(RIGHT, buff=1.0)
        f3 = Linea([MA, "(", MB, VK, ")", "=", C4], 40).tex
        rotulos = [tr("se distribuye en las sumas de vectores", "it distributes over sums of vectors"),
                   tr("asociativo respecto al producto de un vector por un escalar", "associative with respect to the product of a vector by a scalar"),
                   tr("matriz por una combinación lineal: otra, con los mismos coeficientes",
                      "a matrix times a linear combination: another one, with the same coefficients")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.2)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.6)
        lineal = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=36).set_color(COLOR_ESCALAR)
        VGroup(lineal, filas).arrange(DOWN, buff=0.4).move_to([0, -0.45, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores <bookmark mark='p'/> y es asociativo respecto al producto de un vector por un escalar.<bookmark mark='v2'/>""",
                                    """Let us sum up. The product of a matrix by a vector is linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors <bookmark mark='p'/> and it is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""También hemos visto que una matriz por una combinación lineal de vectores es otra combinación lineal, <bookmark mark='c'/> con el mismo vector de coeficientes.<bookmark mark='v3'/>""",
                                    """We have also seen that a matrix times a linear combination of vectors is another linear combination, <bookmark mark='c'/> with the same vector of coefficients.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
            # Marcos, 2026-12-17: «el mismo vector de coeficientes» = se señalan las dos c
            self.wait_until_bookmark("c")
            cc, antes = destaca(self, f3, (3, 25))   # ya son amarillas: crecen y el resto de la fórmula se atenúa
        self.wait(0.6)
        suelta(self, cc, antes)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos que el producto de una matriz por un vector también es lineal en la matriz.<bookmark mark='v2'/>""",
                                    """In the next video we will see that the product of a matrix by a vector is also linear in the matrix.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
