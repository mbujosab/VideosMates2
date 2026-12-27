from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matriz por vector: lineal en la matriz", "Matrix times vector: linear in the matrix")

COLOR_LAMBDA = COLOR_ESCALAR
# Auditoría 1 (2026-12-18): los colores del bloque L02-V05 a V10. La matriz, naranja; la segunda matriz, morado claro
# (como C en L02-V10); b azul y c verde, como en L02-V07; el escalar, amarillo
COLOR_MA, COLOR_MB = COLOR_B, PURPLE_A
COLOR_VB, COLOR_VC = COLOR_A, ManimColor("#57E05A")   # c: un verde más vivo que COLOR_C, que destaca poco (Marcos, 2026-12-18)


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def senala(escena, mobs, factor=1.2, run_time=0.25):
    """La indicación habitual de la serie (más grande y en amarillo, sin recuadro). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def cantinela(escena, pasos, factor=1.06, color=COLOR_ESCALAR, cola=0.6):
    """En cada marca se resalta la expresión entera que nombra el verbo y se sostiene hasta la marca siguiente; entonces
    vuelve a su color y tamaño (L02-V02). pasos = [(marca, [mobjects])]."""
    previo = []
    for marca, mobs in pasos:
        escena.wait_until_bookmark(marca)
        if previo:
            escena.play(*[Transform(m, g) for m, g in previo], run_time=0.12)
        previo = [(m, m.copy()) for m in mobs]
        escena.play(*[m.animate.set_color(color).scale(factor) for m in mobs], run_time=0.13)
    escena.wait(cola)
    escena.play(*[Transform(m, g) for m, g in previo], run_time=0.25)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador

# trozos de las fórmulas (glifos contados con una imagen numerada, 2026-12-07)
MA, MB, VB, LAM, PUNTO = r"\Mat{A}", r"\Mat{B}", r"\Vect{b}", r"\lambda", r"\cdot"
VC = r"\Vect{c}"                                                  # el vector de la suma, c como en el libro (2026-12-09)
BL, BR = r"\big(", r"\big)"                                      # paréntesis de fuera
def FI(m): return rf"\VectFpE{{{m}}}{{i}}"                       # ( i | M ): 5 glifos
FIs = r"\VectFpE*{A}{i}"                                         # el mismo, con paréntesis pequeños (dentro de otros)
def FS(m): return rf"\VectF{{{m}}}{{i}}"                         # i | M: 3 glifos
def LI(m, v="b"): return rf"\elemLp{{\MV{{{m}}}{{{v}}}}}{{i}}"   # i | ( M b ): 6 glifos
P0 = r"\elemL{\big((\Mat{A}+\Mat{B})\Vect{c}\big)}{i}"           # i | ( ( A + B ) c ): 10 glifos
SAB = r"\elemLp*{\Mat{A}+\Mat{B}}{i}"                            # i | ( A + B ): 7 glifos
P5 = r"\elemLp{\MV{A}{c}+\MV{B}{c}}{i}"                          # i | ( A c + B c ): 9 glifos
Q0 = r"\elemL{\big((\lambda\Mat{A})\Vect{b}\big)}{i}"            # i | ( ( λ A ) b ): 9 glifos
SLA = r"\elemLp*{\lambda\Mat{A}}{i}"                             # i | ( λ A ): 6 glifos
Q4 = r"\lambda\big(\elemLp*{\MV{A}{b}}{i}\big)"                  # λ ( i | ( A b ) ): 9 glifos
Q5 = r"\elemL{\big(\lambda(\MV{A}{b})\big)}{i}"                  # i | ( λ ( A b ) ): 9 glifos

# color de cada glifo de cada trozo, por papel: A naranja, B morado; b azul, c verde; el escalar, amarillo
COLORES = {MA: {0: COLOR_MA}, MB: {0: COLOR_MB}, VB: {0: COLOR_VB}, VC: {0: COLOR_VC}, LAM: {0: COLOR_LAMBDA},
           FI("A"): {3: COLOR_MA}, FI("B"): {3: COLOR_MB}, FIs: {3: COLOR_MA}, FS("A"): {2: COLOR_MA}, FS("B"): {2: COLOR_MB},
           LI("A"): {3: COLOR_MA, 4: COLOR_VB},
           LI("A", "c"): {3: COLOR_MA, 4: COLOR_VC}, LI("B", "c"): {3: COLOR_MB, 4: COLOR_VC},
           P0: {4: COLOR_MA, 6: COLOR_MB, 8: COLOR_VC}, SAB: {3: COLOR_MA, 5: COLOR_MB},
           P5: {3: COLOR_MA, 4: COLOR_VC, 6: COLOR_MB, 7: COLOR_VC},
           Q0: {4: COLOR_LAMBDA, 5: COLOR_MA, 7: COLOR_VB}, SLA: {3: COLOR_LAMBDA, 4: COLOR_MA},
           Q4: {0: COLOR_LAMBDA, 5: COLOR_MA, 6: COLOR_VB}, Q5: {3: COLOR_LAMBDA, 5: COLOR_MA, 6: COLOR_VB}}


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
          "filas_suma": r"\elemLp{\Mat{A}+\Mat{B}}{i}=\VectF{A}{i}+\VectF{B}{i}",
          "filas_esc":  r"\elemLp{\lambda\Mat{A}}{i}=\lambda\VectFpE{A}{i}",
          "punto_suma": r"(\Vect{x}+\Vect{y})\cdot\Vect{z}=\Vect{x}\cdot\Vect{z}+\Vect{y}\cdot\Vect{z}",
          "punto_esc":  r"(\lambda\Vect{x})\cdot\Vect{z}=\lambda(\Vect{x}\cdot\Vect{z})",
          "suma":       r"\elemLp{\Vect{x}+\Vect{y}}{i}=\eleVL{x}{i}+\eleVL{y}{i}",
          "producto":   r"\elemLp{\lambda\Vect{x}}{i}=\lambda\eleVLpE{x}{i}"}


class Panel:
    """Panel de herramientas (V06, L02-V02, L02-V06, L02-V07) con dos columnas: las reglas ya demostradas y la
    definición que pide la demostración. Cada uso se cuenta con una insignia y la campanita."""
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

    def presenta(self, pasos, factor=1.18):
        """Al presentar el panel (Marcos, 2026-12-18): cada pieza queda señalada, amarilla y algo mayor, todo el tiempo
        que la voz habla de ella: desde su marca hasta la marca de la siguiente, y la última hasta que acaba la
        locución. pasos = [(marca, clave, animaciones que van antes de señalarla)]."""
        previo = None
        for marca, clave, antes_ in pasos:
            self.escena.wait_until_bookmark(marca)
            if previo:
                self.suelta(*previo, run_time=0.15)
            if antes_:
                self.escena.play(*antes_, run_time=0.5)
            previo = ([clave], self.sostiene([clave], factor))
        self.escena.wait(max(0.1, self.escena.current_tracker.get_remaining_duration()))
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
def ley_suma(a=MA, b=MB, font_size=44):       # ( A + B ) c = A c + B c
    return Linea(["(", a, "+", b, ")", VC, "=", a, VC, "+", b, VC], font_size)


def ley_escalar(m=MA, k=LAM, font_size=44):   # ( λ A ) b = λ ( A b )
    return Linea(["(", k, m, ")", VB, "=", k, "(", m, VB, ")"], font_size)


# (A+B)c = Ac + Bc, en dos pasos, como en L02-V07 (Marcos, 2026-12-27): primero viaja la suma, A + B; después el vector se
# desdobla y cada copia va a situarse junto a una de las dos matrices
REPARTE_SUMA = [(1, 7), (2, 9), (3, 10)]
REPARTE_VECTOR = [(5, 8), (5, 11)]
DESPLAZA = [(1, 6), (0, 7), (2, 8), (4, 9), (3, 10)]    # (λA)b = λ(Ab): solo se desplazan los paréntesis

class L02_V08_LinealidadEnLaMatriz(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VS = Linea([MA, "(", VB, "+", VC, ")", "=", MA, VB, "+", MA, VC], 44)     # A(b+c) = Ab + Ac
        VE = Linea([MA, "(", LAM, VB, ")", "=", LAM, "(", MA, VB, ")"], 44)        # A(λb) = λ(Ab)
        GS, GE = ley_suma(), ley_escalar()
        XV, XM = -3.4, 3.4
        for L, x, y in ((VS, XV, 0.9), (VE, XV, -0.3), (GS, XM, 0.9), (GE, XM, -0.3)):
            L.tex.move_to([x, y, 0])
        rot_v = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=38).set_color(GRAY_A).move_to([XV, 2.0, 0])
        rot_m = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=38).set_color(COLOR_ESCALAR).move_to([XM, 2.0, 0])
        ORD = tx(r"\Mat{A},\,\Mat{B}\in\R[m\times n],\quad\Vect{b},\,\Vect{c}\in\R[n]", font_size=36).move_to([0, -1.9, 0])
        cv = [marco(VS.tex[0][1:6], color=WHITE), marco(VE.tex[0][1:5], color=WHITE)]
        cm = [marco(GS.tex[0][0:5], color=WHITE), marco(GE.tex[0][0:4], color=WHITE)]
        
        with self.voiceover(text=tr("""En el vídeo anterior vimos que el producto de una matriz por un vector <bookmark mark='l'/> es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores, <bookmark mark='p'/> y es asociativo respecto al producto de un vector por un escalar.""",
                                    """In the previous video we saw that the product of a matrix by a vector <bookmark mark='l'/> is linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors, <bookmark mark='p'/> and it is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_v), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VS.tex), Create(cv[0]), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cv[0]), FadeIn(VE.tex), Create(cv[1]), run_time=0.5)
        self.play(FadeOut(cv[1]), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""En este vídeo veremos que <bookmark mark='l'/> también es lineal en la matriz: <bookmark mark='s'/> se distribuye en las sumas de matrices, <bookmark mark='p'/> y también es asociativo respecto al producto de una matriz por un escalar.""",
                                    """In this video we will see that the product of a matrix by a vector <bookmark mark='l'/> is also linear in the matrix: <bookmark mark='s'/> it distributes over sums of matrices, <bookmark mark='p'/> and it is associative with respect to the product of a matrix by a scalar.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_m), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(GS.tex), Create(cm[0]), FadeIn(ORD), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cm[0]), FadeIn(GE.tex), Create(cm[1]), run_time=0.5)
        self.play(FadeOut(cm[1]), run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas de matrices", "Distributive over matrix addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "filas_suma", "punto_suma"], ["suma"])
        E = ley_suma(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena (auditoría 1; como L02-V07)
        S0 = Linea([P0])
        S1 = Linea(["=", BL, SAB, BR, PUNTO, VC])
        S2 = Linea(["=", BL, FS("A"), "+", FS("B"), BR, PUNTO, VC])
        S3 = Linea(["=", FI("A"), PUNTO, VC, "+", FI("B"), PUNTO, VC])
        S4 = Linea(["=", LI("A", "c"), "+", LI("B", "c")])
        S5 = Linea(["=", P5])
        coloca_cadena([S0, S1, S2, S3, S4, S5], y_sup=0.25, salto=0.68)
        
        # S0 -> S1 (las filas): (A+B) y el vector se quedan; i y la barra entran en los paréntesis de fuera; el punto aparece
        f01 = [(3 + k, S1(2, 2 + k)) for k in range(5)] + [(8, S1(5, 0))]
        m01 = [(0, S1(2, 0)), (1, S1(2, 1)), (2, S1(1, 0)), (9, S1(3, 0))]
        a01 = [S1(4, 0)]
        # S1 -> S2 (las matrices se suman fila a fila): el selector viaja a los dos sumandos; los paréntesis de dentro no bajan
        m12 = [(S1(1, 0), S2(1, 0)), (S1(3, 0), S2(5, 0)), (S1(4, 0), S2(6, 0)), (S1(5, 0), S2(7, 0)),
               (S1(2, 0), S2(2, 0)), (S1(2, 0), S2(4, 0)), (S1(2, 1), S2(2, 1)), (S1(2, 1), S2(4, 1)),
               (S1(2, 3), S2(2, 2)), (S1(2, 4), S2(3, 0)), (S1(2, 5), S2(4, 2))]
        # S2 -> S3 (el producto punto se distribuye): el punto y el vector viajan a los dos sumandos; cada fila, entre paréntesis
        m23 = ([(S2(1, 0), S3(1, 0)), (S2(1, 0), S3(5, 0)), (S2(5, 0), S3(1, 4)), (S2(5, 0), S3(5, 4)), (S2(3, 0), S3(4, 0)),
                (S2(6, 0), S3(2, 0)), (S2(6, 0), S3(6, 0)), (S2(7, 0), S3(3, 0)), (S2(7, 0), S3(7, 0))] +
               [(S2(2, k), S3(1, k + 1)) for k in range(3)] + [(S2(4, k), S3(5, k + 1)) for k in range(3)])
        # S3 -> S4 (las filas, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m34 = [(S3(4, 0), S4(2, 0))]
        for fi, v, li in ((1, 3, 1), (5, 7, 3)):
            m34 += [(S3(fi, 1), S4(li, 0)), (S3(fi, 2), S4(li, 1)), (S3(fi, 0), S4(li, 2)), (S3(fi, 3), S4(li, 3)),
                    (S3(v, 0), S4(li, 4)), (S3(fi, 4), S4(li, 5))]
        # S4 -> S5 (definición de la suma de vectores, de derecha a izquierda): los dos selectores se reúnen en uno
        m45 = [(S4(1, 0), S5(1, 0)), (S4(3, 0), S5(1, 0)), (S4(1, 1), S5(1, 1)), (S4(3, 1), S5(1, 1)), (S4(1, 2), S5(1, 2)),
               (S4(1, 3), S5(1, 3)), (S4(1, 4), S5(1, 4)), (S4(2, 0), S5(1, 5)), (S4(3, 3), S5(1, 6)), (S4(3, 4), S5(1, 7)),
               (S4(3, 5), S5(1, 8))]
        
        with self.voiceover(text=tr("""Empecemos por la suma de matrices. <bookmark mark='e'/> Queremos demostrar que el producto de una matriz por un vector <bookmark mark='r'/> se distribuye en esa suma.<bookmark mark='v3'/>""",
                                    """Let us start with matrix addition. <bookmark mark='e'/> We want to prove that the product of a matrix by a vector <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            reparte(self, E, REPARTE_SUMA, REPARTE_VECTOR)
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente (la misma locución que en L02-V07)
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
        
        # Auditoría 1 (2026-12-18): el panel se presenta en una sola locución, sin recitar cada regla entera (como L02-V07)
        with self.voiceover(text=tr("""Contamos con tres reglas ya demostradas: <bookmark mark='r1'/> cada componente del producto de una matriz por un vector es un producto punto, <bookmark mark='r2'/> cada fila de una suma de matrices es la suma de las filas, <bookmark mark='r3'/> y el producto punto se distribuye en las sumas. <bookmark mark='d1'/> Y contamos también con la definición de la suma de vectores.<bookmark mark='v2'/>""",
                                    """We can use three rules that we have already proved: <bookmark mark='r1'/> each component of the product of a matrix by a vector is a dot product, <bookmark mark='r2'/> each row of a sum of matrices is the sum of the rows, <bookmark mark='r3'/> and the dot product distributes over sums. <bookmark mark='d1'/> And we can also use the definition of vector addition.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            panel.presenta((("r1", "filas", ()), ("r2", "filas_suma", ()), ("r3", "punto_suma", ()), ("d1", "suma", [FadeIn(panel.der)])))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\Mat{A}+\Mat{B})\Vect{c}=\Mat{A}\Vect{c}+\Mat{B}\Vect{c}$.",
                                             r"Prove that $(\Mat{A}+\Mat{B})\Vect{c}=\Mat{A}\Vect{c}+\Mat{B}\Vect{c}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de una matriz por un vector se distribuye en la suma de matrices.",
                                                 "Pause the video and try to prove that the product of a matrix by a vector distributes over matrix addition."),
                               al_invitar=lambda: panel.pista("filas", "filas_suma", "punto_suma", "suma"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> Es una componente del producto de una matriz por un vector, <bookmark mark='l1'/> así que es el producto punto de una fila de esa matriz por el vector.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> It is a component of the product of a matrix by a vector, <bookmark mark='l1'/> so it is the dot product of a row of that matrix and that vector.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], S0.g[3 + k]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 1, 2, 9)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["filas"], S0, S1, f01, m01, a01, marca="l1", tenue=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como cada fila de una suma de matrices es la suma de las filas, <bookmark mark='l2'/> podemos distribuir el selector.""",
                                    """Since each row of a sum of matrices is the sum of the rows, <bookmark mark='l2'/> we can distribute the selector.""")) as tracker:
            paso(self, panel, ["filas_suma"], S1, S2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        # la misma locución que en L02-V07
        with self.voiceover(text=tr("""Como el producto punto se distribuye en las sumas, <bookmark mark='l2'/> obtenemos la suma de dos productos punto.""",
                                    """Since the dot product distributes over sums, <bookmark mark='l2'/> we get the sum of two dot products.""")) as tracker:
            paso(self, panel, ["punto_suma"], S2, S3, [], m23, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de ellos es, otra vez, <bookmark mark='l3'/> una componente del producto de una matriz por el vector.<bookmark mark='v2'/>""",
                                    """Each of those dot products is, again, <bookmark mark='l3'/> a component of the product of a matrix by the vector.""")) as tracker:
            paso(self, panel, ["filas"], S3, S4, [], m34, [], marca="l3")
        self.wait(0.8)
        
        # la misma locución que en L02-V07
        with self.voiceover(text=tr("""Y por la propiedad distributiva del selector, que sale de la definición de la suma de vectores, <bookmark mark='l4'/> podemos sacarlo como factor común.<bookmark mark='v2'/>""",
                                    """And by the distributive property of the selector, which follows from the definition of vector addition, <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma"], S4, S5, [], m45, [], marca="l4")
        self.wait(1.0)
        
        # Marcos, 2026-12-09 (como en L02-V07): se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa,
        # la voz concluye; entonces se destaca el enunciado entero
        ext = [S0.tex, S5.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> se distribuye en la suma de matrices.""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> distributes over matrix addition.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Asociativo respecto al producto de una matriz por un escalar", "Associative with respect to the product of a matrix by a scalar"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "filas_esc", "punto_esc"], ["producto"])
        E = ley_escalar(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena (auditoría 1; como L02-V07)
        T0 = Linea([Q0])
        T1 = Linea(["=", BL, SLA, BR, PUNTO, VB])
        T2 = Linea(["=", BL, LAM, FIs, BR, PUNTO, VB])
        T3 = Linea(["=", LAM, BL, FIs, PUNTO, VB, BR])
        T4 = Linea(["=", Q4])
        T5 = Linea(["=", Q5])
        coloca_cadena([T0, T1, T2, T3, T4, T5], y_sup=0.25, salto=0.68)
        
        # T0 -> T1 (las filas): (λA) y el vector se quedan; i y la barra entran en los paréntesis de fuera; el punto aparece
        f01 = [(3 + k, T1(2, 2 + k)) for k in range(4)] + [(7, T1(5, 0))]
        m01 = [(0, T1(2, 0)), (1, T1(2, 1)), (2, T1(1, 0)), (8, T1(3, 0))]
        a01 = [T1(4, 0)]
        # T1 -> T2 (producto de una matriz por un escalar, fila a fila): el escalar y el selector intercambian sus posiciones
        m12 = [(T1(1, 0), T2(1, 0)), (T1(2, 3), T2(2, 0)), (T1(2, 2), T2(3, 0)), (T1(2, 0), T2(3, 1)), (T1(2, 1), T2(3, 2)),
               (T1(2, 4), T2(3, 3)), (T1(2, 5), T2(3, 4)), (T1(3, 0), T2(4, 0)), (T1(4, 0), T2(5, 0)), (T1(5, 0), T2(6, 0))]
        # T2 -> T3 (sacar el escalar del producto punto): los paréntesis de fuera se desplazan y rodean el producto punto
        m23 = ([(T2(1, 0), T3(2, 0)), (T2(2, 0), T3(1, 0)), (T2(4, 0), T3(6, 0)), (T2(5, 0), T3(4, 0)), (T2(6, 0), T3(5, 0))] +
               igual_trozo(T2, 3, T3, 3))
        # T3 -> T4 (las filas, de derecha a izquierda): el escalar y los paréntesis de fuera se quedan
        f34 = [(T3(1, 0), T4(1, 0)), (T3(2, 0), T4(1, 1)), (T3(6, 0), T4(1, 8))]
        m34 = [(T3(3, 1), T4(1, 2)), (T3(3, 2), T4(1, 3)), (T3(3, 0), T4(1, 4)), (T3(3, 3), T4(1, 5)), (T3(5, 0), T4(1, 6)), (T3(3, 4), T4(1, 7))]
        # T4 -> T5 (definición del producto de un vector por un escalar): el escalar y el selector intercambian sus posiciones
        m45 = [(T4(1, 2), T5(1, 0)), (T4(1, 3), T5(1, 1)), (T4(1, 1), T5(1, 2)), (T4(1, 0), T5(1, 3)), (T4(1, 4), T5(1, 4)),
               (T4(1, 5), T5(1, 5)), (T4(1, 6), T5(1, 6)), (T4(1, 7), T5(1, 7)), (T4(1, 8), T5(1, 8))]
        # el cierre: las dos reglas, juntas
        GS, GE = ley_suma(), ley_escalar()
        GS.tex.move_to([0, 0.9, 0]); GE.tex.move_to([0, -0.4, 0])
        GE.tex.shift((GS.g[GS.ini[6]].get_x() - GE.g[GE.ini[5]].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de una matriz por un escalar. <bookmark mark='e'/> Queremos demostrar que <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Now let us look at the product of a matrix by a scalar. <bookmark mark='e'/> We want to prove that <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, DESPLAZA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='p'/> Esta vez contamos con que <bookmark mark='r2'/> cada fila del producto de una matriz por un escalar es el producto del escalar por la fila correspondiente.<bookmark mark='v2'/>""",
                                    """The steps are similar. <bookmark mark='p'/> This time we can use the rule that <bookmark mark='r2'/> each row of the product of a matrix by a scalar is the scalar times the corresponding row.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r2", "filas_esc", ()),))
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Contamos también con que <bookmark mark='r3'/> el producto punto es asociativo respecto al producto por un escalar, <bookmark mark='d1'/> y con la definición del producto de un vector por un escalar.<bookmark mark='v3'/>""",
                                    """We can also use the fact that <bookmark mark='r3'/> the dot product is associative with respect to scalar multiplication, <bookmark mark='d1'/> and the definition of the product of a vector by a scalar.""")) as tracker:
            panel.presenta((("r3", "punto_esc", ()), ("d1", "producto", ())))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\lambda\Mat{A})\Vect{b}=\lambda(\Mat{A}\Vect{b})$.",
                                             r"Prove that $(\lambda\Mat{A})\Vect{b}=\lambda(\Mat{A}\Vect{b})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que podemos desplazar los paréntesis.<bookmark mark='v4'/>",
                                                 "Pause the video and try to prove that we can move the parentheses."),
                               al_invitar=lambda: panel.pista("filas", "filas_esc", "punto_esc", "producto"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='l1'/> Es el producto punto de una fila por el vector. <bookmark mark='k'/> Esa fila es la de una matriz multiplicada por un escalar, así que el escalar y el selector <bookmark mark='l2'/> intercambian sus posiciones.""",
                                    """We select any component of the left-hand side. <bookmark mark='l1'/> It is the dot product of a row and the vector. <bookmark mark='k'/> That row belongs to a matrix multiplied by a scalar, so the scalar and the selector <bookmark mark='l2'/> interchange their positions.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[3 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 1, 2, 8)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["filas"], T0, T1, f01, m01, a01, marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["filas_esc"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora, del producto punto <bookmark mark='l3'/> podemos sacar el escalar. <bookmark mark='k'/> Lo que queda entre paréntesis es <bookmark mark='l4'/> una componente del producto de la matriz por el vector.<bookmark mark='v3'/>""",
                                    """Now we can <bookmark mark='l3'/> factor the scalar out of the dot product. <bookmark mark='k'/> What is left inside the parentheses is <bookmark mark='l4'/> a component of the product of the matrix by the vector.""")) as tracker:
            paso(self, panel, ["punto_esc"], T2, T3, [], m23, [], marca="l3", hasta="k")
            paso(self, panel, ["filas"], T3, T4, f34, m34, [], marca="l4", tenue=True)   # tenue: sin «= λ( )» a medias (auditoría 1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad asociativa del selector, que sale de la definición del producto de un vector por un escalar, el escalar y el selector <bookmark mark='l5'/> intercambian otra vez sus posiciones.""",
                                    """And by the associative property of the selector, which follows from the definition of the product of a vector by a scalar, the scalar and the selector <bookmark mark='l5'/> interchange their positions again.""")) as tracker:
            paso(self, panel, ["producto"], T4, T5, [], m45, [], marca="l5")
        self.wait(1.0)
        
        # Marcos, 2026-12-09 (como en L02-V07): se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa,
        # la voz concluye; entonces se destaca el enunciado entero
        ext = [T0.tex, T5.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> es asociativo respecto al producto de la matriz por un escalar.""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> is associative with respect to the product of the matrix by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.0)
        # en el silencio se retira la demostración
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas. <bookmark mark='l'/> Por tanto, el producto de una matriz por un vector es lineal en la matriz.""",
                                    """We have now proved <bookmark mark='a'/> both rules. <bookmark mark='l'/> Therefore, the product of a matrix by a vector is linear in the matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(GS.tex), FadeIn(GE.tex), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XS, XI, Y_GEN, Y_SIN = [-4.0, 0.0, 4.0], [-2.0, 2.0], 1.2, -1.0
        G = [Linea(["(", LAM, MA, ")", VB], 48), Linea([MA, "(", LAM, VB, ")"], 48), Linea([LAM, "(", MA, VB, ")"], 48)]
        for l, x in zip(G, XS):
            l.tex.move_to([x, Y_GEN, 0])
        eqG = [tx("=").move_to([x, Y_GEN, 0]) for x in XI]
        # (Ab)λ: nace de una copia de λ(Ab) y queda tras ella, mientras la fila se reparte en cuatro expresiones (Marcos,
        # 2026-12-19, como en L02-V10): con paréntesis se ve que el escalar pasa al otro lado de un vector, el producto Ab
        X4, XI4 = [-4.8, -1.6, 1.6, 4.8], [-3.2, 0.0, 3.2]
        GD = Linea(["(", MA, VB, ")", LAM], 48)
        GD.tex.move_to([X4[3], Y_GEN, 0])
        eqN = tx("=").move_to([XI4[2], Y_GEN, 0])
        # sin paréntesis: λAb = Aλb = Abλ, por glifos
        H = Linea([LAM, MA, VB, "=", MA, LAM, VB, "=", MA, VB, LAM], 56)
        H.tex.move_to([0, Y_SIN, 0])
        
        # la regla de L02-V07 (en el centro y a la derecha) y la de este vídeo (a la izquierda)
        with self.voiceover(text=tr("""En el vídeo anterior demostramos <bookmark mark='y'/> la propiedad asociativa cuando el escalar multiplica al vector. <bookmark mark='x'/> Y acabamos de demostrarla cuando multiplica a la matriz.""",
                                    """In the previous video we proved <bookmark mark='y'/> the associative property when the scalar multiplies the vector. <bookmark mark='x'/> And we have just proved it when the scalar multiplies the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("y")
            self.play(FadeIn(G[1].tex), FadeIn(eqG[1]), FadeIn(G[2].tex), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(G[0].tex), FadeIn(eqG[0]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, estas tres expresiones son iguales: <bookmark mark='m'/> el escalar puede multiplicar a la matriz, <bookmark mark='v'/> al vector <bookmark mark='p'/> o al producto de los dos.""",
                                    """So these three expressions are equal: <bookmark mark='m'/> the scalar can multiply the matrix, <bookmark mark='v'/> the vector, <bookmark mark='p'/> or the product of the two.""")) as tracker:
            cantinela(self, (("m", [G[0].tex[0][0:4]]), ("v", [G[1].tex[0][1:5]]), ("p", [G[2].tex[0][0:5]])), factor=1.12)
        self.wait(0.8)
        
        # el escalar a la derecha de un vector, antes de quitar los paréntesis (Marcos, 2026-12-19; misma frase que en L02-V10):
        # el producto Ab es un vector, y una copia de λ(Ab) se convierte en (Ab)λ mientras la fila se reparte para dejarle sitio
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado de un vector. <bookmark mark='p'/> Este producto es un vector, <bookmark mark='d'/> así que el escalar también puede ir a su derecha.""",
                                    """Remember that the scalar may be written on either side of a vector. <bookmark mark='p'/> This product is a vector, <bookmark mark='d'/> so the scalar may also be written on its right.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("p")
            prod = VGroup(*[G[2].g[k] for k in (1, 2, 3, 4)])   # junto a la λ, amarilla, crece con su color y desde su borde izquierdo
            prod_antes = prod.copy()
            self.play(prod.animate.scale(1.2, about_edge=LEFT), run_time=0.25)
            self.wait_until_bookmark("d")
            self.play(Transform(prod, prod_antes), run_time=0.25)
            self.play(G[0].tex.animate.set_x(X4[0]), eqG[0].animate.set_x(XI4[0]), G[1].tex.animate.set_x(X4[1]),
                      eqG[1].animate.set_x(XI4[1]), G[2].tex.animate.set_x(X4[2]),
                      FadeIn(eqN, rate_func=squish_rate_func(smooth, 0.5, 1)),
                      *[TransformFromCopy(G[2].g[o], GD.g[d]) for o, d in ((1, 0), (2, 1), (3, 2), (4, 3))],
                      TransformFromCopy(G[2].g[0], GD.g[4], path_arc=-PI/2), run_time=1.6)
        self.wait(1.0)
        
        # desde ahora, sin paréntesis: λ, A y b bajan de cada expresión, las tres a la vez; los paréntesis no bajan
        with self.voiceover(text=tr("""Como la posición de los paréntesis no cambia el resultado, <bookmark mark='s'/> desde ahora escribiremos estas expresiones sin paréntesis.""",
                                    """Since the position of the parentheses does not change the result, <bookmark mark='s'/> from now on we will write these expressions without parentheses.""")) as tracker:
            pars_g = [G[0].g[k] for k in (0, 3)] + [G[1].g[k] for k in (1, 4)] + [G[2].g[k] for k in (1, 4)] + [GD.g[k] for k in (0, 3)]
            # junto a las λ, amarillas, los paréntesis crecen con su color (Marcos, 2026-12-19, como en L02-V10)
            pars_antes = [x.copy() for x in pars_g]
            self.play(*[x.animate.scale(1.5) for x in pars_g], run_time=0.25)
            self.wait_until_bookmark("s")
            suelta(self, pars_g, pars_antes)
            viajeros = [G[2].g[k].copy() for k in (0, 2, 3)]
            self.play(*[TransformFromCopy(G[0].g[o], H.g[d]) for o, d in ((1, 0), (2, 1), (4, 2))],
                      *[Transform(v, H.g[d].copy()) for v, d in zip(viajeros, (0, 1, 2))],
                      *[TransformFromCopy(G[1].g[o], H.g[d]) for o, d in ((0, 4), (2, 5), (3, 6))],
                      *[TransformFromCopy(GD.g[o], H.g[d]) for o, d in ((1, 8), (2, 9), (4, 10))],
                      FadeIn(H.g[3]), FadeIn(H.g[7]), run_time=1.3)
            self.remove(*viajeros)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, el escalar puede ocupar cualquier posición. <bookmark mark='v'/> Lo único que no cambia es que el vector multiplica a la matriz por la derecha.<bookmark mark='v3'/>""",
                                    """Therefore, the scalar can be in any position. <bookmark mark='v'/> The only thing that does not change is that the vector stays on the right of the matrix.<bookmark mark='v2'/>""")) as tracker:
            lams = [H.g[k] for k in (0, 5, 10)]   # solo crecen: con el resto atenuado (destaca) no se veía qué posición ocupan (Marcos, 2026-12-18)
            self.play(*[z.animate.scale(1.4) for z in lams], run_time=0.3)
            self.wait_until_bookmark("v")
            mv = [H.g[k] for k in (1, 2, 4, 6, 8, 9)]
            self.play(*[z.animate.scale(1/1.4) for z in lams], *[z.animate.scale(1.3) for z in mv], run_time=0.3)
        self.wait(1.2)
        self.play(*[z.animate.scale(1/1.3) for z in mv], run_time=0.3)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1, f2 = ley_suma(font_size=40).tex, ley_escalar(font_size=40).tex
        f3 = tx(r"\Mat{A}(\Vect{b}+\Vect{c})=\MV{A}{b}+\MV{A}{c}\qquad\Mat{A}(\lambda\Vect{b})=\lambda(\MV{A}{b})", GRAY_A, 40)
        f4 = Linea([LAM, MA, VB, "=", MA, LAM, VB, "=", MA, VB, LAM], 40).tex
        rotulos = [tr("se distribuye en las sumas de matrices", "it distributes over sums of matrices"),
                   tr("asociativo respecto al producto de una matriz por un escalar", "associative with respect to the product of a matrix by a scalar"),
                   tr("lineal en el vector (vídeo anterior)", "linear in the vector (previous video)"),
                   tr("un escalar, una matriz y un vector: sin paréntesis", "a scalar, a matrix and a vector: no parentheses")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.18)
                         for f, r in zip((f1, f2, f3, f4), rotulos)]).arrange(DOWN, buff=0.45)
        lineal = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=36).set_color(COLOR_ESCALAR)
        todo = VGroup(lineal, filas).arrange(DOWN, buff=0.35)
        todo.scale(min(1, 6.2/todo.height)).move_to([0, -0.4, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector es lineal en la matriz, <bookmark mark='s'/> es decir, se distribuye en las sumas de matrices <bookmark mark='p'/> y es asociativo respecto al producto de una matriz por un escalar.<bookmark mark='v2'/>""",
                                    """Let us sum up. The product of a matrix by a vector is linear in the matrix, <bookmark mark='s'/> that is, it distributes over sums of matrices <bookmark mark='p'/> and it is associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el vídeo anterior vimos que también es lineal en el vector.""",
                                    """In the previous video we saw that it is also linear in the vector.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Además, al multiplicar un escalar, una matriz y un vector, los paréntesis no hacen falta.""",
                                    """And when we multiply a scalar, a matrix and a vector, the parentheses are not needed.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(filas[3]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos el producto de un vector por una matriz, con el vector a la izquierda.""",
                                    """In the next video we will see the product of a vector by a matrix, with the vector on the left.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V08_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V08_E01_Lineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VS = Linea([MA, "(", VB, "+", VC, ")", "=", MA, VB, "+", MA, VC], 44)     # A(b+c) = Ab + Ac
        VE = Linea([MA, "(", LAM, VB, ")", "=", LAM, "(", MA, VB, ")"], 44)        # A(λb) = λ(Ab)
        GS, GE = ley_suma(), ley_escalar()
        XV, XM = -3.4, 3.4
        for L, x, y in ((VS, XV, 0.9), (VE, XV, -0.3), (GS, XM, 0.9), (GE, XM, -0.3)):
            L.tex.move_to([x, y, 0])
        rot_v = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=38).set_color(GRAY_A).move_to([XV, 2.0, 0])
        rot_m = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=38).set_color(COLOR_ESCALAR).move_to([XM, 2.0, 0])
        ORD = tx(r"\Mat{A},\,\Mat{B}\in\R[m\times n],\quad\Vect{b},\,\Vect{c}\in\R[n]", font_size=36).move_to([0, -1.9, 0])
        cv = [marco(VS.tex[0][1:6], color=WHITE), marco(VE.tex[0][1:5], color=WHITE)]
        cm = [marco(GS.tex[0][0:5], color=WHITE), marco(GE.tex[0][0:4], color=WHITE)]
        
        with self.voiceover(text=tr("""En el vídeo anterior vimos que el producto de una matriz por un vector <bookmark mark='l'/> es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores, <bookmark mark='p'/> y es asociativo respecto al producto de un vector por un escalar.""",
                                    """In the previous video we saw that the product of a matrix by a vector <bookmark mark='l'/> is linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors, <bookmark mark='p'/> and it is associative with respect to the product of a vector by a scalar.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_v), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(VS.tex), Create(cv[0]), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cv[0]), FadeIn(VE.tex), Create(cv[1]), run_time=0.5)
        self.play(FadeOut(cv[1]), run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""En este vídeo veremos que <bookmark mark='l'/> también es lineal en la matriz: <bookmark mark='s'/> se distribuye en las sumas de matrices, <bookmark mark='p'/> y también es asociativo respecto al producto de una matriz por un escalar.""",
                                    """In this video we will see that the product of a matrix by a vector <bookmark mark='l'/> is also linear in the matrix: <bookmark mark='s'/> it distributes over sums of matrices, <bookmark mark='p'/> and it is associative with respect to the product of a matrix by a scalar.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("l")
            self.play(FadeIn(rot_m), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(GS.tex), Create(cm[0]), FadeIn(ORD), run_time=0.5)
            self.wait_until_bookmark("p")
            self.play(FadeOut(cm[0]), FadeIn(GE.tex), Create(cm[1]), run_time=0.5)
        self.play(FadeOut(cm[1]), run_time=0.3)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V08_E02_Suma(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas de matrices", "Distributive over matrix addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "filas_suma", "punto_suma"], ["suma"])
        E = ley_suma(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena (auditoría 1; como L02-V07)
        S0 = Linea([P0])
        S1 = Linea(["=", BL, SAB, BR, PUNTO, VC])
        S2 = Linea(["=", BL, FS("A"), "+", FS("B"), BR, PUNTO, VC])
        S3 = Linea(["=", FI("A"), PUNTO, VC, "+", FI("B"), PUNTO, VC])
        S4 = Linea(["=", LI("A", "c"), "+", LI("B", "c")])
        S5 = Linea(["=", P5])
        coloca_cadena([S0, S1, S2, S3, S4, S5], y_sup=0.25, salto=0.68)
        
        # S0 -> S1 (las filas): (A+B) y el vector se quedan; i y la barra entran en los paréntesis de fuera; el punto aparece
        f01 = [(3 + k, S1(2, 2 + k)) for k in range(5)] + [(8, S1(5, 0))]
        m01 = [(0, S1(2, 0)), (1, S1(2, 1)), (2, S1(1, 0)), (9, S1(3, 0))]
        a01 = [S1(4, 0)]
        # S1 -> S2 (las matrices se suman fila a fila): el selector viaja a los dos sumandos; los paréntesis de dentro no bajan
        m12 = [(S1(1, 0), S2(1, 0)), (S1(3, 0), S2(5, 0)), (S1(4, 0), S2(6, 0)), (S1(5, 0), S2(7, 0)),
               (S1(2, 0), S2(2, 0)), (S1(2, 0), S2(4, 0)), (S1(2, 1), S2(2, 1)), (S1(2, 1), S2(4, 1)),
               (S1(2, 3), S2(2, 2)), (S1(2, 4), S2(3, 0)), (S1(2, 5), S2(4, 2))]
        # S2 -> S3 (el producto punto se distribuye): el punto y el vector viajan a los dos sumandos; cada fila, entre paréntesis
        m23 = ([(S2(1, 0), S3(1, 0)), (S2(1, 0), S3(5, 0)), (S2(5, 0), S3(1, 4)), (S2(5, 0), S3(5, 4)), (S2(3, 0), S3(4, 0)),
                (S2(6, 0), S3(2, 0)), (S2(6, 0), S3(6, 0)), (S2(7, 0), S3(3, 0)), (S2(7, 0), S3(7, 0))] +
               [(S2(2, k), S3(1, k + 1)) for k in range(3)] + [(S2(4, k), S3(5, k + 1)) for k in range(3)])
        # S3 -> S4 (las filas, de derecha a izquierda): en cada sumando los paréntesis pasan a rodear el producto
        m34 = [(S3(4, 0), S4(2, 0))]
        for fi, v, li in ((1, 3, 1), (5, 7, 3)):
            m34 += [(S3(fi, 1), S4(li, 0)), (S3(fi, 2), S4(li, 1)), (S3(fi, 0), S4(li, 2)), (S3(fi, 3), S4(li, 3)),
                    (S3(v, 0), S4(li, 4)), (S3(fi, 4), S4(li, 5))]
        # S4 -> S5 (definición de la suma de vectores, de derecha a izquierda): los dos selectores se reúnen en uno
        m45 = [(S4(1, 0), S5(1, 0)), (S4(3, 0), S5(1, 0)), (S4(1, 1), S5(1, 1)), (S4(3, 1), S5(1, 1)), (S4(1, 2), S5(1, 2)),
               (S4(1, 3), S5(1, 3)), (S4(1, 4), S5(1, 4)), (S4(2, 0), S5(1, 5)), (S4(3, 3), S5(1, 6)), (S4(3, 4), S5(1, 7)),
               (S4(3, 5), S5(1, 8))]
        
        with self.voiceover(text=tr("""Empecemos por la suma de matrices. <bookmark mark='e'/> Queremos demostrar que el producto de una matriz por un vector <bookmark mark='r'/> se distribuye en esa suma.<bookmark mark='v3'/>""",
                                    """Let us start with matrix addition. <bookmark mark='e'/> We want to prove that the product of a matrix by a vector <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            reparte(self, E, REPARTE_SUMA, REPARTE_VECTOR)
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente (la misma locución que en L02-V07)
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
        
        # Auditoría 1 (2026-12-18): el panel se presenta en una sola locución, sin recitar cada regla entera (como L02-V07)
        with self.voiceover(text=tr("""Contamos con tres reglas ya demostradas: <bookmark mark='r1'/> cada componente del producto de una matriz por un vector es un producto punto, <bookmark mark='r2'/> cada fila de una suma de matrices es la suma de las filas, <bookmark mark='r3'/> y el producto punto se distribuye en las sumas. <bookmark mark='d1'/> Y contamos también con la definición de la suma de vectores.<bookmark mark='v2'/>""",
                                    """We can use three rules that we have already proved: <bookmark mark='r1'/> each component of the product of a matrix by a vector is a dot product, <bookmark mark='r2'/> each row of a sum of matrices is the sum of the rows, <bookmark mark='r3'/> and the dot product distributes over sums. <bookmark mark='d1'/> And we can also use the definition of vector addition.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            panel.presenta((("r1", "filas", ()), ("r2", "filas_suma", ()), ("r3", "punto_suma", ()), ("d1", "suma", [FadeIn(panel.der)])))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\Mat{A}+\Mat{B})\Vect{c}=\Mat{A}\Vect{c}+\Mat{B}\Vect{c}$.",
                                             r"Prove that $(\Mat{A}+\Mat{B})\Vect{c}=\Mat{A}\Vect{c}+\Mat{B}\Vect{c}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de una matriz por un vector se distribuye en la suma de matrices.",
                                                 "Pause the video and try to prove that the product of a matrix by a vector distributes over matrix addition."),
                               al_invitar=lambda: panel.pista("filas", "filas_suma", "punto_suma", "suma"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> Es una componente del producto de una matriz por un vector, <bookmark mark='l1'/> así que es el producto punto de una fila de esa matriz por el vector.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> It is a component of the product of a matrix by a vector, <bookmark mark='l1'/> so it is the dot product of a row of that matrix and that vector.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], S0.g[3 + k]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(S0.g[k]) for k in (0, 1, 2, 9)], run_time=0.6)   # el selector y sus paréntesis
            entera(self, S0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["filas"], S0, S1, f01, m01, a01, marca="l1", tenue=True)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como cada fila de una suma de matrices es la suma de las filas, <bookmark mark='l2'/> podemos distribuir el selector.""",
                                    """Since each row of a sum of matrices is the sum of the rows, <bookmark mark='l2'/> we can distribute the selector.""")) as tracker:
            paso(self, panel, ["filas_suma"], S1, S2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        # la misma locución que en L02-V07
        with self.voiceover(text=tr("""Como el producto punto se distribuye en las sumas, <bookmark mark='l2'/> obtenemos la suma de dos productos punto.""",
                                    """Since the dot product distributes over sums, <bookmark mark='l2'/> we get the sum of two dot products.""")) as tracker:
            paso(self, panel, ["punto_suma"], S2, S3, [], m23, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada uno de ellos es, otra vez, <bookmark mark='l3'/> una componente del producto de una matriz por el vector.<bookmark mark='v2'/>""",
                                    """Each of those dot products is, again, <bookmark mark='l3'/> a component of the product of a matrix by the vector.""")) as tracker:
            paso(self, panel, ["filas"], S3, S4, [], m34, [], marca="l3")
        self.wait(0.8)
        
        # la misma locución que en L02-V07
        with self.voiceover(text=tr("""Y por la propiedad distributiva del selector, que sale de la definición de la suma de vectores, <bookmark mark='l4'/> podemos sacarlo como factor común.<bookmark mark='v2'/>""",
                                    """And by the distributive property of the selector, which follows from the definition of vector addition, <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma"], S4, S5, [], m45, [], marca="l4")
        self.wait(1.0)
        
        # Marcos, 2026-12-09 (como en L02-V07): se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa,
        # la voz concluye; entonces se destaca el enunciado entero
        ext = [S0.tex, S5.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> se distribuye en la suma de matrices.""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> distributes over matrix addition.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V08_E03_Escalar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Asociativo respecto al producto de una matriz por un escalar", "Associative with respect to the product of a matrix by a scalar"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "filas_esc", "punto_esc"], ["producto"])
        E = ley_escalar(font_size=42)
        E.tex.move_to([0, 2.1, 0])   # arriba, en el hueco entre los paneles: separado de la cadena (auditoría 1; como L02-V07)
        T0 = Linea([Q0])
        T1 = Linea(["=", BL, SLA, BR, PUNTO, VB])
        T2 = Linea(["=", BL, LAM, FIs, BR, PUNTO, VB])
        T3 = Linea(["=", LAM, BL, FIs, PUNTO, VB, BR])
        T4 = Linea(["=", Q4])
        T5 = Linea(["=", Q5])
        coloca_cadena([T0, T1, T2, T3, T4, T5], y_sup=0.25, salto=0.68)
        
        # T0 -> T1 (las filas): (λA) y el vector se quedan; i y la barra entran en los paréntesis de fuera; el punto aparece
        f01 = [(3 + k, T1(2, 2 + k)) for k in range(4)] + [(7, T1(5, 0))]
        m01 = [(0, T1(2, 0)), (1, T1(2, 1)), (2, T1(1, 0)), (8, T1(3, 0))]
        a01 = [T1(4, 0)]
        # T1 -> T2 (producto de una matriz por un escalar, fila a fila): el escalar y el selector intercambian sus posiciones
        m12 = [(T1(1, 0), T2(1, 0)), (T1(2, 3), T2(2, 0)), (T1(2, 2), T2(3, 0)), (T1(2, 0), T2(3, 1)), (T1(2, 1), T2(3, 2)),
               (T1(2, 4), T2(3, 3)), (T1(2, 5), T2(3, 4)), (T1(3, 0), T2(4, 0)), (T1(4, 0), T2(5, 0)), (T1(5, 0), T2(6, 0))]
        # T2 -> T3 (sacar el escalar del producto punto): los paréntesis de fuera se desplazan y rodean el producto punto
        m23 = ([(T2(1, 0), T3(2, 0)), (T2(2, 0), T3(1, 0)), (T2(4, 0), T3(6, 0)), (T2(5, 0), T3(4, 0)), (T2(6, 0), T3(5, 0))] +
               igual_trozo(T2, 3, T3, 3))
        # T3 -> T4 (las filas, de derecha a izquierda): el escalar y los paréntesis de fuera se quedan
        f34 = [(T3(1, 0), T4(1, 0)), (T3(2, 0), T4(1, 1)), (T3(6, 0), T4(1, 8))]
        m34 = [(T3(3, 1), T4(1, 2)), (T3(3, 2), T4(1, 3)), (T3(3, 0), T4(1, 4)), (T3(3, 3), T4(1, 5)), (T3(5, 0), T4(1, 6)), (T3(3, 4), T4(1, 7))]
        # T4 -> T5 (definición del producto de un vector por un escalar): el escalar y el selector intercambian sus posiciones
        m45 = [(T4(1, 2), T5(1, 0)), (T4(1, 3), T5(1, 1)), (T4(1, 1), T5(1, 2)), (T4(1, 0), T5(1, 3)), (T4(1, 4), T5(1, 4)),
               (T4(1, 5), T5(1, 5)), (T4(1, 6), T5(1, 6)), (T4(1, 7), T5(1, 7)), (T4(1, 8), T5(1, 8))]
        # el cierre: las dos reglas, juntas
        GS, GE = ley_suma(), ley_escalar()
        GS.tex.move_to([0, 0.9, 0]); GE.tex.move_to([0, -0.4, 0])
        GE.tex.shift((GS.g[GS.ini[6]].get_x() - GE.g[GE.ini[5]].get_x())*RIGHT)
        
        with self.voiceover(text=tr("""Veamos ahora el producto de una matriz por un escalar. <bookmark mark='e'/> Queremos demostrar que <bookmark mark='r'/> podemos desplazar los paréntesis.""",
                                    """Now let us look at the product of a matrix by a scalar. <bookmark mark='e'/> We want to prove that <bookmark mark='r'/> we can move the parentheses.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, DESPLAZA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son parecidos. <bookmark mark='p'/> Esta vez contamos con que <bookmark mark='r2'/> cada fila del producto de una matriz por un escalar es el producto del escalar por la fila correspondiente.<bookmark mark='v2'/>""",
                                    """The steps are similar. <bookmark mark='p'/> This time we can use the rule that <bookmark mark='r2'/> each row of the product of a matrix by a scalar is the scalar times the corresponding row.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            panel.presenta((("r2", "filas_esc", ()),))
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Contamos también con que <bookmark mark='r3'/> el producto punto es asociativo respecto al producto por un escalar, <bookmark mark='d1'/> y con la definición del producto de un vector por un escalar.<bookmark mark='v3'/>""",
                                    """We can also use the fact that <bookmark mark='r3'/> the dot product is associative with respect to scalar multiplication, <bookmark mark='d1'/> and the definition of the product of a vector by a scalar.""")) as tracker:
            panel.presenta((("r3", "punto_esc", ()), ("d1", "producto", ())))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\lambda\Mat{A})\Vect{b}=\lambda(\Mat{A}\Vect{b})$.",
                                             r"Prove that $(\lambda\Mat{A})\Vect{b}=\lambda(\Mat{A}\Vect{b})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que podemos desplazar los paréntesis.<bookmark mark='v4'/>",
                                                 "Pause the video and try to prove that we can move the parentheses."),
                               al_invitar=lambda: panel.pista("filas", "filas_esc", "punto_esc", "producto"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='l1'/> Es el producto punto de una fila por el vector. <bookmark mark='k'/> Esa fila es la de una matriz multiplicada por un escalar, así que el escalar y el selector <bookmark mark='l2'/> intercambian sus posiciones.""",
                                    """We select any component of the left-hand side. <bookmark mark='l1'/> It is the dot product of a row and the vector. <bookmark mark='k'/> That row belongs to a matrix multiplied by a scalar, so the scalar and the selector <bookmark mark='l2'/> interchange their positions.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[3 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 1, 2, 8)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["filas"], T0, T1, f01, m01, a01, marca="l1", tenue=True, en_marca=True, hasta="k")
            paso(self, panel, ["filas_esc"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ahora, del producto punto <bookmark mark='l3'/> podemos sacar el escalar. <bookmark mark='k'/> Lo que queda entre paréntesis es <bookmark mark='l4'/> una componente del producto de la matriz por el vector.<bookmark mark='v3'/>""",
                                    """Now we can <bookmark mark='l3'/> factor the scalar out of the dot product. <bookmark mark='k'/> What is left inside the parentheses is <bookmark mark='l4'/> a component of the product of the matrix by the vector.""")) as tracker:
            paso(self, panel, ["punto_esc"], T2, T3, [], m23, [], marca="l3", hasta="k")
            paso(self, panel, ["filas"], T3, T4, f34, m34, [], marca="l4", tenue=True)   # tenue: sin «= λ( )» a medias (auditoría 1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la propiedad asociativa del selector, que sale de la definición del producto de un vector por un escalar, el escalar y el selector <bookmark mark='l5'/> intercambian otra vez sus posiciones.""",
                                    """And by the associative property of the selector, which follows from the definition of the product of a vector by a scalar, the scalar and the selector <bookmark mark='l5'/> interchange their positions again.""")) as tracker:
            paso(self, panel, ["producto"], T4, T5, [], m45, [], marca="l5")
        self.wait(1.0)
        
        # Marcos, 2026-12-09 (como en L02-V07): se señalan los dos extremos de la cadena (ningún lado del enunciado) y, sin pausa,
        # la voz concluye; entonces se destaca el enunciado entero
        ext = [T0.tex, T5.tex[0][1:]]
        antes = senala(self, ext, factor=1.1)
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector <bookmark mark='e'/> es asociativo respecto al producto de la matriz por un escalar.""",
                                    """So the product of a matrix by a vector <bookmark mark='e'/> is associative with respect to the product of the matrix by a scalar.""")) as tracker:
            self.wait(0.9)
            suelta(self, ext, antes)
            self.wait_until_bookmark("e")   # el enunciado, cuando la voz dice lo demostrado (Marcos, 2026-12-09)
            self.play(Indicate(E.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(E.tex)), run_time=1.0)
        self.wait(1.0)
        # en el silencio se retira la demostración
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas. <bookmark mark='l'/> Por tanto, el producto de una matriz por un vector es lineal en la matriz.""",
                                    """We have now proved <bookmark mark='a'/> both rules. <bookmark mark='l'/> Therefore, the product of a matrix by a vector is linear in the matrix.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(GS.tex), FadeIn(GE.tex), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V08_E04_SinParentesis(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Sin paréntesis", "Without parentheses"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        XS, XI, Y_GEN, Y_SIN = [-4.0, 0.0, 4.0], [-2.0, 2.0], 1.2, -1.0
        G = [Linea(["(", LAM, MA, ")", VB], 48), Linea([MA, "(", LAM, VB, ")"], 48), Linea([LAM, "(", MA, VB, ")"], 48)]
        for l, x in zip(G, XS):
            l.tex.move_to([x, Y_GEN, 0])
        eqG = [tx("=").move_to([x, Y_GEN, 0]) for x in XI]
        # (Ab)λ: nace de una copia de λ(Ab) y queda tras ella, mientras la fila se reparte en cuatro expresiones (Marcos,
        # 2026-12-19, como en L02-V10): con paréntesis se ve que el escalar pasa al otro lado de un vector, el producto Ab
        X4, XI4 = [-4.8, -1.6, 1.6, 4.8], [-3.2, 0.0, 3.2]
        GD = Linea(["(", MA, VB, ")", LAM], 48)
        GD.tex.move_to([X4[3], Y_GEN, 0])
        eqN = tx("=").move_to([XI4[2], Y_GEN, 0])
        # sin paréntesis: λAb = Aλb = Abλ, por glifos
        H = Linea([LAM, MA, VB, "=", MA, LAM, VB, "=", MA, VB, LAM], 56)
        H.tex.move_to([0, Y_SIN, 0])
        
        # la regla de L02-V07 (en el centro y a la derecha) y la de este vídeo (a la izquierda)
        with self.voiceover(text=tr("""En el vídeo anterior demostramos <bookmark mark='y'/> la propiedad asociativa cuando el escalar multiplica al vector. <bookmark mark='x'/> Y acabamos de demostrarla cuando multiplica a la matriz.""",
                                    """In the previous video we proved <bookmark mark='y'/> the associative property when the scalar multiplies the vector. <bookmark mark='x'/> And we have just proved it when the scalar multiplies the matrix.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("y")
            self.play(FadeIn(G[1].tex), FadeIn(eqG[1]), FadeIn(G[2].tex), run_time=0.7)
            self.wait_until_bookmark("x")
            self.play(FadeIn(G[0].tex), FadeIn(eqG[0]), run_time=0.7)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, estas tres expresiones son iguales: <bookmark mark='m'/> el escalar puede multiplicar a la matriz, <bookmark mark='v'/> al vector <bookmark mark='p'/> o al producto de los dos.""",
                                    """So these three expressions are equal: <bookmark mark='m'/> the scalar can multiply the matrix, <bookmark mark='v'/> the vector, <bookmark mark='p'/> or the product of the two.""")) as tracker:
            cantinela(self, (("m", [G[0].tex[0][0:4]]), ("v", [G[1].tex[0][1:5]]), ("p", [G[2].tex[0][0:5]])), factor=1.12)
        self.wait(0.8)
        
        # el escalar a la derecha de un vector, antes de quitar los paréntesis (Marcos, 2026-12-19; misma frase que en L02-V10):
        # el producto Ab es un vector, y una copia de λ(Ab) se convierte en (Ab)λ mientras la fila se reparte para dejarle sitio
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado de un vector. <bookmark mark='p'/> Este producto es un vector, <bookmark mark='d'/> así que el escalar también puede ir a su derecha.""",
                                    """Remember that the scalar may be written on either side of a vector. <bookmark mark='p'/> This product is a vector, <bookmark mark='d'/> so the scalar may also be written on its right.<bookmark mark='v2'/>""")) as tracker:
            self.wait_until_bookmark("p")
            prod = VGroup(*[G[2].g[k] for k in (1, 2, 3, 4)])   # junto a la λ, amarilla, crece con su color y desde su borde izquierdo
            prod_antes = prod.copy()
            self.play(prod.animate.scale(1.2, about_edge=LEFT), run_time=0.25)
            self.wait_until_bookmark("d")
            self.play(Transform(prod, prod_antes), run_time=0.25)
            self.play(G[0].tex.animate.set_x(X4[0]), eqG[0].animate.set_x(XI4[0]), G[1].tex.animate.set_x(X4[1]),
                      eqG[1].animate.set_x(XI4[1]), G[2].tex.animate.set_x(X4[2]),
                      FadeIn(eqN, rate_func=squish_rate_func(smooth, 0.5, 1)),
                      *[TransformFromCopy(G[2].g[o], GD.g[d]) for o, d in ((1, 0), (2, 1), (3, 2), (4, 3))],
                      TransformFromCopy(G[2].g[0], GD.g[4], path_arc=-PI/2), run_time=1.6)
        self.wait(1.0)
        
        # desde ahora, sin paréntesis: λ, A y b bajan de cada expresión, las tres a la vez; los paréntesis no bajan
        with self.voiceover(text=tr("""Como la posición de los paréntesis no cambia el resultado, <bookmark mark='s'/> desde ahora escribiremos estas expresiones sin paréntesis.""",
                                    """Since the position of the parentheses does not change the result, <bookmark mark='s'/> from now on we will write these expressions without parentheses.""")) as tracker:
            pars_g = [G[0].g[k] for k in (0, 3)] + [G[1].g[k] for k in (1, 4)] + [G[2].g[k] for k in (1, 4)] + [GD.g[k] for k in (0, 3)]
            # junto a las λ, amarillas, los paréntesis crecen con su color (Marcos, 2026-12-19, como en L02-V10)
            pars_antes = [x.copy() for x in pars_g]
            self.play(*[x.animate.scale(1.5) for x in pars_g], run_time=0.25)
            self.wait_until_bookmark("s")
            suelta(self, pars_g, pars_antes)
            viajeros = [G[2].g[k].copy() for k in (0, 2, 3)]
            self.play(*[TransformFromCopy(G[0].g[o], H.g[d]) for o, d in ((1, 0), (2, 1), (4, 2))],
                      *[Transform(v, H.g[d].copy()) for v, d in zip(viajeros, (0, 1, 2))],
                      *[TransformFromCopy(G[1].g[o], H.g[d]) for o, d in ((0, 4), (2, 5), (3, 6))],
                      *[TransformFromCopy(GD.g[o], H.g[d]) for o, d in ((1, 8), (2, 9), (4, 10))],
                      FadeIn(H.g[3]), FadeIn(H.g[7]), run_time=1.3)
            self.remove(*viajeros)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Por tanto, el escalar puede ocupar cualquier posición. <bookmark mark='v'/> Lo único que no cambia es que el vector multiplica a la matriz por la derecha.<bookmark mark='v3'/>""",
                                    """Therefore, the scalar can be in any position. <bookmark mark='v'/> The only thing that does not change is that the vector stays on the right of the matrix.<bookmark mark='v2'/>""")) as tracker:
            lams = [H.g[k] for k in (0, 5, 10)]   # solo crecen: con el resto atenuado (destaca) no se veía qué posición ocupan (Marcos, 2026-12-18)
            self.play(*[z.animate.scale(1.4) for z in lams], run_time=0.3)
            self.wait_until_bookmark("v")
            mv = [H.g[k] for k in (1, 2, 4, 6, 8, 9)]
            self.play(*[z.animate.scale(1/1.4) for z in lams], *[z.animate.scale(1.3) for z in mv], run_time=0.3)
        self.wait(1.2)
        self.play(*[z.animate.scale(1/1.3) for z in mv], run_time=0.3)
        
        self.wait(1.3)   # entre escenas, 1,3 s (Marcos, 2026-12-09: pausas más cortas)

class L02_V08_E05_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1, f2 = ley_suma(font_size=40).tex, ley_escalar(font_size=40).tex
        f3 = tx(r"\Mat{A}(\Vect{b}+\Vect{c})=\MV{A}{b}+\MV{A}{c}\qquad\Mat{A}(\lambda\Vect{b})=\lambda(\MV{A}{b})", GRAY_A, 40)
        f4 = Linea([LAM, MA, VB, "=", MA, LAM, VB, "=", MA, VB, LAM], 40).tex
        rotulos = [tr("se distribuye en las sumas de matrices", "it distributes over sums of matrices"),
                   tr("asociativo respecto al producto de una matriz por un escalar", "associative with respect to the product of a matrix by a scalar"),
                   tr("lineal en el vector (vídeo anterior)", "linear in the vector (previous video)"),
                   tr("un escalar, una matriz y un vector: sin paréntesis", "a scalar, a matrix and a vector: no parentheses")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.18)
                         for f, r in zip((f1, f2, f3, f4), rotulos)]).arrange(DOWN, buff=0.45)
        lineal = Tex(tr("Lineal en la matriz", "Linear in the matrix"), font_size=36).set_color(COLOR_ESCALAR)
        todo = VGroup(lineal, filas).arrange(DOWN, buff=0.35)
        todo.scale(min(1, 6.2/todo.height)).move_to([0, -0.4, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector es lineal en la matriz, <bookmark mark='s'/> es decir, se distribuye en las sumas de matrices <bookmark mark='p'/> y es asociativo respecto al producto de una matriz por un escalar.<bookmark mark='v2'/>""",
                                    """Let us sum up. The product of a matrix by a vector is linear in the matrix, <bookmark mark='s'/> that is, it distributes over sums of matrices <bookmark mark='p'/> and it is associative with respect to the product of a matrix by a scalar.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el vídeo anterior vimos que también es lineal en el vector.""",
                                    """In the previous video we saw that it is also linear in the vector.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Además, al multiplicar un escalar, una matriz y un vector, los paréntesis no hacen falta.""",
                                    """And when we multiply a scalar, a matrix and a vector, the parentheses are not needed.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(filas[3]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos el producto de un vector por una matriz, con el vector a la izquierda.""",
                                    """In the next video we will see the product of a vector by a matrix, with the vector on the left.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
