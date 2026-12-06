from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("La linealidad del producto punto", "Linearity of the dot product")

Q_EJ = [3, 2, 1]      # la cesta del sábado: kilos de patatas, docenas de huevos, litros de aceite (la de L02-V01)
R_EJ = [2, 0, 1]      # la del domingo
P_EJ = [1, 3, 6]      # los precios, en euros
QR_EJ = [q + r for q, r in zip(Q_EJ, R_EJ)]   # (5, 2, 2): la compra de una vez
DOS_Q = [2*q for q in Q_EJ]                   # (6, 4, 2): el doble
A3_EJ, B3_EJ, C3_EJ = [1, 0], [2, 3], [0, 1]  # tres vectores: a·b = 2, b·c = 3
COLOR_LAMBDA = COLOR_ESCALAR


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def con_nombre(tex, mob, font_size=48):
    return VGroup(MathTex(tex, tex_template=myTemplate, font_size=font_size), mob).arrange(RIGHT, buff=0.2)


def leyenda(rotulos, v, x_der, font_size=30):
    """Rótulos alineados a la derecha en x_der, cada uno a la altura de su componente de v (como en V08)."""
    filas = VGroup(*[Tex(r, font_size=font_size) for r in rotulos])
    for f, e in zip(filas, v.get_entries()):
        f.move_to([x_der - f.width/2, e.get_y(), 0])
    return filas


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def resalta(escena, mobs, color=COLOR_ESCALAR, factor=1.3, run_time=0.3):
    """Resaltado inmediato y sostenido (color y tamaño), sin la subida lenta de Indicate."""
    escena.play(*[x.animate.set_color(color).scale(factor) for x in mobs], run_time=run_time)


def apaga(escena, mobs, color=WHITE, factor=1.3, run_time=0.3):
    escena.play(*[x.animate.set_color(color).scale(1/factor) for x in mobs], run_time=run_time)


def cantinela(escena, pasos, factor=1.06, color=COLOR_ESCALAR, cola=0.6):
    """En cada marca se resalta la expresión entera que nombra el verbo (color y tamaño, 0,25 s) y se sostiene hasta
    la marca siguiente; entonces vuelve a su color y tamaño (a una copia guardada antes de resaltarla: los colores de
    cada vector se conservan). pasos = [(marca, [mobjects])]."""
    previo = []
    for marca, mobs in pasos:
        escena.wait_until_bookmark(marca)
        if previo:
            escena.play(*[Transform(m, g) for m, g in previo], run_time=0.12)
        previo = [(m, m.copy()) for m in mobs]
        escena.play(*[m.animate.set_color(color).scale(factor) for m in mobs], run_time=0.13)
    escena.wait(cola)
    escena.play(*[Transform(m, g) for m, g in previo], run_time=0.25)


CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador

# trozos de las cadenas
def X(i): return rf"\eleVRpE{{x}}{{{i}}}"                                   # (x|i): 5 glifos
def Y(i): return rf"\eleVRpE{{y}}{{{i}}}"
def Z(i): return rf"\eleVRpE{{z}}{{{i}}}"
def xb(i): return rf"\eleVR{{x}}{{{i}}}"                                    # x|i: 3 glifos
def yb(i): return rf"\eleVR{{y}}{{{i}}}"
# Paréntesis anidados (Marcos, 2026-12-02): los de fuera más grandes que los de dentro. Los de dentro, con estrella de
# nacal (paréntesis pequeños); los de fuera, \big como los trozos sin estrella. Mismos glifos: los índices no cambian.
def Xs(i): return rf"\eleVRpE*{{x}}{{{i}}}"                                 # (x|i) pequeño, dentro de otros paréntesis
def Ys(i): return rf"\eleVRpE*{{y}}{{{i}}}"
def Zs(i): return rf"\eleVRpE*{{z}}{{{i}}}"
BL, BR = r"\big(", r"\big)"                                                   # paréntesis de fuera
def PL(i): return rf"\parentesis{{\elemRp*{{\lambda\Vect{{x}}}}{{{i}}}}}"    # ((λx)|i): 8 glifos
def PXY(i): return rf"\parentesis{{\elemRp*{{\Vect{{x}}+\Vect{{y}}}}{{{i}}}}}" # ((x+y)|i): 9 glifos
# sin paréntesis donde la notación es asociativa (Marcos, 2026-12-06): el selector solo en el vector que la cadena
# transforma; las componentes del vector fijo, con subíndice
def PL0(i): return rf"\elemRp{{\lambda\Vect{{x}}}}{{{i}}}"                    # ( λ x ) | i: 6 glifos
def PXY0(i): return rf"\elemRp{{\Vect{{x}}+\Vect{{y}}}}{{{i}}}"               # ( x + y ) | i: 7 glifos
def xs(i): return rf"{{x}}_{i}"                                                   # x i: 2 glifos (subíndice en cuanto es natural: Marcos, 2026-12-06)
def ys(i): return rf"y_{i}"
def zi(i): return rf"z_{i}"                                                   # z i: 2 glifos
LAM, VX, VY, VZ, PUNTO, CD = r"\lambda", r"\Vect{x}", r"\Vect{y}", r"\Vect{z}", r"\cdot", r"\cdots"
VA, VB, VC = r"\Vect{a}", r"\Vect{b}", r"\Vect{c}"

# color de cada glifo de cada trozo, por papel, como en el ejemplo (revisión del 2026-12-02): x azul (la cesta q),
# y verde (la cesta r), z naranja (los precios p, el vector fijo); el escalar amarillo. Los tres vectores de la
# escena 6: a azul, b naranja, c verde
COLORES = {VX: {0: COLOR_A}, VY: {0: COLOR_C}, VZ: {0: COLOR_B}, LAM: {0: COLOR_LAMBDA},
           VA: {0: COLOR_A}, VB: {0: COLOR_B}, VC: {0: COLOR_C}}
for i in ("1", "n"):
    COLORES.update({Xs(i): {1: COLOR_A}, Ys(i): {1: COLOR_C}, Zs(i): {1: COLOR_B}})
    COLORES.update({X(i): {1: COLOR_A}, Y(i): {1: COLOR_C}, Z(i): {1: COLOR_B}, xb(i): {0: COLOR_A}, yb(i): {0: COLOR_C},
                    PL(i): {2: COLOR_LAMBDA, 3: COLOR_A}, PXY(i): {2: COLOR_A, 4: COLOR_C},
                    PL0(i): {1: COLOR_LAMBDA, 2: COLOR_A}, PXY0(i): {1: COLOR_A, 3: COLOR_C}, zi(i): {0: COLOR_B}, xs(i): {0: COLOR_A}, ys(i): {0: COLOR_C}})


def funde(escena, la, lb, pares, fuera, run_time=1.0):
    """Dos tiempos en la misma línea (Marcos, 2026-12-06): la línea la, ya en pantalla, pasa a lb en su sitio; los
    glifos de fuera se desvanecen y los demás van a su sitio (lb no ha sido origen de nada: destino limpio)."""
    escena.remove(la.tex); escena.add(*la.g)
    escena.play(*[FadeOut(la.g[i]) for i in fuera], *[Transform(la.g[o], lb.g[d]) for o, d in pares], run_time=run_time)
    escena.remove(*la.g); escena.add(lb.tex)


class Linea:
    """Una línea de cadena: una sola MathTex partida en trozos por su número de glifos."""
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


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), tramo=None, marca=None, extra=(), t_fijos=0.8, t_moviles=0.9,
           moviles2=(), aparecen2=(), marca2=None, arco=None, tenue=False):
    """Una línea (o un tramo de una fila) nace de la anterior (V13). Índices de glifos de lo y ld. Con moviles2, lo que
    se mueve viaja en dos tiempos: primero moviles (con aparecen) y después moviles2 (con aparecen2), en marca2 si se
    da. Con arco = {glifo de origen: radianes}, ese glifo viaja en arco (hacia la derecha, positivo pasa por encima y
    negativo por debajo): en un intercambio, un vector va por encima y el otro por debajo, y las trayectorias no se
    pisan (Marcos, 2026-12-02). Con tenue=True (V14, V15; H6 de la cuarta auditoría), lo que no cambia baja atenuado y
    sin el igual, que aparece (y lo fijo se enciende) cuando llega lo que el paso mueve: lo fijo solo no se lee como una
    igualdad."""
    arco = arco or {}
    t0, t1 = tramo or (0, len(ld.trozos) - 1)
    destino = [i for t in range(t0, t1 + 1) for i in ld(t)]
    igual = ld(t0)   # el tramo empieza por su igual
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | {j for _, j in moviles2} | set(aparecen) | set(aparecen2) | set(igual))
    assert cubiertos == destino, (sorted(set(destino) - set(cubiertos)), sorted(set(cubiertos) - set(destino)))
    if tenue:
        for _, j in fijos:
            ld.g[j].set_opacity(0.3)
    escena.play(*extra, *[FadeIn(ld.g[j]) for j in ([] if tenue else igual)],
                *[TransformFromCopy(lo.g[i], ld.g[j]) for i, j in fijos], run_time=t_fijos)
    enciende = ([FadeIn(ld.g[j]) for j in igual] + [ld.g[j].animate.set_opacity(1) for _, j in fijos]) if tenue else []
    if marca is not None:
        escena.wait_until_bookmark(marca)
    # si dos glifos de origen se reúnen en uno de destino, el segundo viaja como copia y se retira
    vistos, sobran = {j for _, j in fijos}, []
    for tiempo, (movs, nuevos) in enumerate(((moviles, aparecen), (moviles2, aparecen2))):
        if not (movs or nuevos):
            continue
        if tiempo == 1 and marca2 is not None:
            escena.wait_until_bookmark(marca2)
        anims = []
        for i, j in movs:
            if j in vistos:
                viajero = lo.g[i].copy()
                sobran.append(viajero)
                anims.append(Transform(viajero, ld.g[j].copy(), path_arc=arco.get(i, 0)))
            else:
                vistos.add(j)
                anims.append(TransformFromCopy(lo.g[i], ld.g[j], path_arc=arco.get(i, 0)))
        escena.play(*anims, *[FadeIn(ld.g[j]) for j in nuevos], *enciende, run_time=t_moviles)
        enciende = []
    if enciende:
        escena.play(*enciende, run_time=0.4)
    escena.remove(*sobran)


def entera(escena, linea):
    """Tras nacer glifo a glifo, la línea vuelve a estar en la escena como un solo objeto."""
    escena.remove(*linea.g); escena.add(linea.tex)


def coloca_cadena(lineas, y_sup=0.15, salto=0.66, sangria=0.6, ancho_max=12.6):
    """La primera línea arriba y las siguientes (que empiezan por '=') sangradas; todas a la misma escala y el
    conjunto centrado. Si la línea más ancha no cabe, todas se reducen igual."""
    ancho = max(l.tex.width for l in lineas[1:]) + sangria
    ancho = max(ancho, lineas[0].tex.width)
    if ancho > ancho_max:
        for l in lineas:
            l.tex.scale(ancho_max/ancho)
        sangria *= ancho_max/ancho; ancho = ancho_max
    x_izq = -ancho/2
    for k, l in enumerate(lineas):
        l.tex.move_to([0, y_sup - k*salto, 0]).align_to([x_izq + (sangria if k else 0), 0, 0], LEFT)


DEFINICIONES = {"punto":    r"\Vect{a}\cdot\Vect{b}=a_1b_1+\cdots+a_nb_n",
                "producto": r"\elemRp{\lambda\Vect{a}}{i}=\lambda\eleVRpE{a}{i}",
                "suma":     r"\elemRp{\Vect{a}+\Vect{b}}{i}=\eleVR{a}{i}+\eleVR{b}{i}"}
REALES = {1: r"a+b=b+a", 2: r"a+(b+c)=(a+b)+c", 5: r"ab=ba", 6: r"a(b+c)=ab+ac", 7: r"a(bc)=(ab)c"}   # numeración de V05 y V07


class Panel:
    """Panel de herramientas (V06, V07, L02-V01): las definiciones que pide la demostración a la izquierda y las
    propiedades de los números reales a la derecha, en pequeño. Cada uso se cuenta con una insignia y la campanita."""
    def __init__(self, escena, definiciones, reales, y_sup=2.95, font_size=28):
        self.escena, self.piezas, self.usos, self.contadores, self.cajas = escena, {}, {}, {}, {}
        izq = VGroup(*[MathTex(DEFINICIONES[c], tex_template=myTemplate, font_size=font_size) for c in definiciones])
        izq.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        for c, m in zip(definiciones, izq):
            self.piezas[c] = m
        der = VGroup(*[MathTex(f"{k}.\\;", REALES[k], tex_template=myTemplate, font_size=font_size) for k in reales])
        der.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        for k, m in zip(reales, der):
            self.piezas[k] = m
        cab_izq = Tex(tr("Definiciones", "Definitions"), font_size=28).set_color(GRAY_B)
        cab_der = Tex(tr("Números reales", "Real numbers"), font_size=28).set_color(GRAY_B)
        self.izq = VGroup(cab_izq, izq).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(LEFT, buff=0.35)
        self.der = VGroup(cab_der, der).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(RIGHT, buff=1.0)
        for g in (self.izq, self.der):
            g.align_to([0, y_sup, 0], UP)
        self.todo = VGroup(self.izq, self.der)

    def enciende(self, clave, run_time=0.4):
        """Al nombrarla al presentar el panel: la pieza crece un instante."""
        return Indicate(self.piezas[clave], color=COLOR_ESCALAR, scale_factor=1.12, run_time=run_time)

    def senala(self, clave):
        return Indicate(self.piezas[clave], color=COLOR_RESULTADO, scale_factor=1.12)

    def pista(self, *claves):
        """Las piezas que hacen falta pasan a amarillo y se recuadran (el amarillo solo no se ve en baja resolución)."""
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


def paso(escena, panel, claves, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=0.9, moviles2=(),
         aparecen2=(), marca2=None, tenue=False):
    """Un paso de una demostración con panel (orden de V06): la pieza parpadea mientras se copia lo que no cambia,
    en la marca viaja lo que el paso mueve y, con la línea completa, suben los contadores con la campanita."""
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, extra=[panel.senala(c) for c in claves],
           t_moviles=t_moviles, moviles2=moviles2, aparecen2=aparecen2, marca2=marca2, tenue=tenue)
    entera(escena, ld)
    for c in claves:
        panel.cuenta(c)


def rehace(escena, L, pares, run_time=1.3):
    """Escenifica una regla en su enunciado (Marcos, 2026-12-02): el lado derecho se atenúa y se vuelve a formar con
    copias de los glifos del izquierdo, que viajan a su sitio (pares = [(trozo origen, trozo destino)], trozos de un
    glifo). Al acabar, el lado derecho vuelve a estar entero, como antes."""
    destinos = sorted({d for _, d in pares})
    escena.play(*[L.g[L.ini[d]].animate.set_opacity(0.15) for d in destinos], run_time=0.3)
    viajeros = [L.g[L.ini[o]].copy() for o, _ in pares]
    escena.play(*[v.animate.move_to(L.g[L.ini[d]]) for v, (_, d) in zip(viajeros, pares)], run_time=run_time)
    escena.remove(*viajeros)
    for d in destinos:
        L.g[L.ini[d]].set_opacity(1)


# (x+y)·z = x·z + y·z: x, y y «·z» (dos veces) viajan a los dos sumandos
REPARTE = [(1, 8), (5, 9), (6, 10), (2, 11), (3, 12), (5, 13), (6, 14)]
# (λx)·z = λ(x·z): el escalar sale delante y x·z queda entre los paréntesis
SACA = [(1, 7), (0, 8), (2, 9), (4, 10), (5, 11), (3, 12)]


def enunciado(trozos, y=1.0, font_size=42):
    return Linea(trozos, font_size).tex.move_to([0, y, 0])


class L02_V02_LinealidadProductoPunto(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VQ, VR, VP = r"\Vect{q}", r"\Vect{r}", r"\Vect{p}"
        q, r, qr, p = vector_col(Q_EJ, COLOR_A), vector_col(R_EJ, COLOR_C), vector_col(QR_EJ), vector_col(P_EJ, COLOR_B)
        nq, nr, nqr, np_ = con_nombre(VQ + "=", q), con_nombre(VR + "=", r), con_nombre(VQ + "+" + VR + "=", qr), con_nombre(VP + "=", p)
        nq[0].set_color(COLOR_A); nr[0].set_color(COLOR_C); np_[0].set_color(COLOR_B)
        nqr[0][0][0].set_color(COLOR_A); nqr[0][0][2].set_color(COLOR_C)
        fila = VGroup(nq, nr, nqr, np_).arrange(RIGHT, buff=0.42).move_to([1.05, 1.15, 0])
        ley = leyenda([tr("patatas (kilos)", "potatoes (kilos)"), tr("huevos (docenas)", "eggs (dozens)"), tr("aceite (litros)", "oil (litres)")],
                      q, nq.get_left()[0] - 0.25, font_size=32)
        rot = [Tex(t, font_size=32).set_color(c).next_to(v, UP, buff=0.22) for t, c, v in
               ((tr("sábado", "Saturday"), COLOR_A, q), (tr("domingo", "Sunday"), COLOR_C, r), (tr("precios (euros)", "prices (euros)"), COLOR_B, p))]
        for x in rot[1:]:
            x.align_to(rot[0], DOWN)
        
        
        def cuenta(trozos, y):
            m = MathTex(*trozos, tex_template=myTemplate, font_size=42).move_to([0, y, 0])
            for k, t in enumerate(trozos):
                m[k].set_color({VQ: COLOR_A, VR: COLOR_C, VP: COLOR_B}.get(t, WHITE))
            return m
        
        
        cq = cuenta([VQ, PUNTO, VP, "=", "15"], -1.0)
        cr = cuenta([VR, PUNTO, VP, "=", "8"], -1.75)
        cqr = cuenta(["(", VQ, "+", VR, ")", PUNTO, VP, "=", "23", "=", "15", "+", "8"], -2.6)
        for c_ in (cr, cqr):   # los iguales, en columna
            c_.shift((cq[3].get_x() - c_[3 if c_ is cr else 7].get_x())*RIGHT)
        c2q = cuenta(["(", "2", VQ, ")", PUNTO, VP, "=", "30", "=", "2", PUNTO, "15"], -1.75)
        c2q.shift((cq[3].get_x() - c2q[6].get_x())*RIGHT)
        # las dos igualdades con letras del cierre, juntas y con los iguales en columna (puente a la escena 2)
        LS = cuenta(["(", VQ, "+", VR, ")", PUNTO, VP, "=", VQ, PUNTO, VP, "+", VR, PUNTO, VP], -1.3)
        L2 = cuenta(["(", "2", VQ, ")", PUNTO, VP, "=", "2", "(", VQ, PUNTO, VP, ")"], -2.3)
        LS.shift((cq[3].get_x() - LS[7].get_x())*RIGHT); L2.shift((cq[3].get_x() - L2[6].get_x())*RIGHT)
        dosq = vector_col(DOS_Q, COLOR_A)
        ndosq = con_nombre(r"2" + VQ + "=", dosq); ndosq[0][0][1].set_color(COLOR_A)
        ndosq.move_to(nr).align_to(nr, LEFT)
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        # H5 de la cuarta auditoría (2026-12-04): sin voz, las cuentas no dicen que son costes; rótulo a la izquierda de la
        # columna de las cuentas, a la altura de la primera; entra con el primer coste y sale con las cuentas numéricas
        rot_coste = Tex(tr("coste (euros)", "cost (euros)"), font_size=32).set_color(GRAY_A)
        rot_coste.move_to([0, cq.get_y(), 0]).align_to([cqr.get_left()[0] - 0.45, 0, 0], RIGHT)
        
        with self.voiceover(text=tr("""En este vídeo veremos lo que ocurre al combinar el producto punto con la suma de vectores y con el producto por un escalar.""",
                                    """In this video we will see what happens when we combine the dot product with vector addition and with scalar multiplication.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        # (la primera locución es un trozo de la toma anterior, que acababa en «Los precios no cambian.»; 2026-12-02)
        with self.voiceover(text=tr("""Omega y sus amigos hacen la compra dos días seguidos. <bookmark mark='q'/> El sábado compran esta cesta, <bookmark mark='r'/> y el domingo, esta otra.""",
                                    """Omega and friends go shopping two days in a row. <bookmark mark='q'/> On Saturday they buy this basket, <bookmark mark='r'/> and on Sunday, this second basket.""")) as tracker:
            entra(self, om)
            self.wait_until_bookmark("q")
            self.play(FadeIn(ley), FadeIn(nq), FadeIn(rot[0]), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nr), FadeIn(rot[1]), run_time=0.8)
        self.wait(0.3)
        
        # los precios fijos, dicho en la escena del ejemplo (Marcos, 2026-12-02): la escena 2 lo recuerda
        with self.voiceover(text=tr("""Los precios no cambian de un día para otro.<bookmark mark='v2'/>""",
                                    """The prices do not change from one day to the next.""")) as tracker:
            self.play(FadeIn(np_), FadeIn(rot[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El coste de una compra es el producto punto de la cesta por los precios: cada cantidad se multiplica por su precio, y se suman los resultados. <bookmark mark='c1'/> El sábado gastan quince euros, <bookmark mark='c2'/> y el domingo, ocho.""",
                                    """The cost of a purchase is the dot product of the basket and the prices: each quantity is multiplied by its price, and the results are added. <bookmark mark='c1'/> On Saturday they spend fifteen euros, <bookmark mark='c2'/> and on Sunday, eight.""")) as tracker:
            self.wait_until_bookmark("c1")
            self.play(TransformFromCopy(nq[0][0][0], cq[0]), TransformFromCopy(np_[0][0][0], cq[2]), FadeIn(cq[1]), run_time=0.6)
            self.play(FadeIn(cq[3]), FadeIn(cq[4]), FadeIn(rot_coste), run_time=0.4)
            self.wait_until_bookmark("c2")
            self.play(TransformFromCopy(nr[0][0][0], cr[0]), TransformFromCopy(np_[0][0][0], cr[2]), FadeIn(cr[1]), run_time=0.6)
            self.play(FadeIn(cr[3]), FadeIn(cr[4]), run_time=0.4)
        self.wait(1.0)
        
        # la cesta total nace de las dos (cada componente, de las dos de su fila); su coste, de la suma y los precios
        with self.voiceover(text=tr("""Si hubieran comprado todo de una vez, <bookmark mark='s'/> la cesta sería la suma de las dos. <bookmark mark='t'/> Su coste sería veintitrés euros: <bookmark mark='u'/> lo mismo que la suma de los costes de las dos cestas.""",
                                    """If they had bought everything at once, <bookmark mark='s'/> the basket would be the sum of the two baskets. <bookmark mark='t'/> Its cost would be twenty-three euros: <bookmark mark='u'/> the same as the sum of the two costs.""")) as tracker:
            self.wait_until_bookmark("s")
            eq_, er_, eqr = q.get_entries(), r.get_entries(), qr.get_entries()
            self.play(FadeIn(nqr[0]), FadeIn(qr.get_brackets()),
                      *[TransformFromCopy(VGroup(eq_[k], er_[k]), eqr[k]) for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(*[FadeIn(cqr[k]) for k in range(7)], run_time=0.6)
            self.play(FadeIn(cqr[7]), FadeIn(cqr[8]), run_time=0.4)
            cambia(self, om, "alegria")
            self.wait_until_bookmark("u")
            self.play(FadeIn(cqr[9]), TransformFromCopy(cq[4], cqr[10]), FadeIn(cqr[11]), TransformFromCopy(cr[4], cqr[12]), run_time=0.8)
            cambia(self, om, "normal", mira=UL)   # la alegría dura un instante
        self.wait(1.0)
        
        # la cantinela de V14: en cada verbo, la operación que nombra. La voz dice de vez en cuando de qué cesta es el coste, no
        # «el coste» a secas (Marcos, 2026-12-01)
        with self.voiceover(text=tr("""Da igual <bookmark mark='a1'/> sumar primero las cestas y <bookmark mark='a2'/> calcular después el coste de la cesta total, que <bookmark mark='a3'/> calcular primero el coste de cada cesta y <bookmark mark='a4'/> sumar después los dos costes.""",
                                    """We can <bookmark mark='a1'/> add the baskets first and <bookmark mark='a2'/> then calculate the cost of the combined basket. Or we can <bookmark mark='a3'/> calculate the cost of each basket first and <bookmark mark='a4'/> then add the two costs. The result is the same.""")) as tracker:
            # en cada verbo, la expresión entera que nombra (revisión del 2026-12-02): q+r, (q+r)·p, q·p y r·p, 15+8
            cantinela(self, (("a1", [cqr[1:4]]), ("a2", [cqr[0:7]]), ("a3", [cq[0:3], cr[0:3]]), ("a4", [cqr[10:13]])))
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ahora, si el sábado <bookmark mark='d'/> compraran el doble de cada ingrediente, <bookmark mark='e'/> el coste de la cesta también sería el doble: treinta euros.""",
                                    """Now, if on Saturday <bookmark mark='d'/> they bought twice as much of each ingredient, <bookmark mark='e'/> the cost of the basket would also double: thirty euros.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[FadeOut(x) for x in (nr, rot[1], nqr, cr, cqr)], run_time=0.6)
            self.wait_until_bookmark("d")
            edq = dosq.get_entries()
            self.play(FadeIn(ndosq[0]), FadeIn(dosq.get_brackets()),
                      *[TransformFromCopy(q.get_entries()[k], edq[k]) for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(c2q[k]) for k in range(6)], run_time=0.6)
            self.play(FadeIn(c2q[6]), FadeIn(c2q[7]), run_time=0.4)
            self.play(FadeIn(c2q[8]), FadeIn(c2q[9]), FadeIn(c2q[10]), TransformFromCopy(cq[4], c2q[11]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Da igual <bookmark mark='b1'/> multiplicar primero la cesta por dos y <bookmark mark='b2'/> calcular después el coste de la nueva cesta, que <bookmark mark='b3'/> calcular primero el coste de la cesta del sábado y <bookmark mark='b4'/> multiplicarlo después por dos.""",
                                    """We can <bookmark mark='b1'/> multiply the basket by two first and <bookmark mark='b2'/> then calculate the cost of the new basket. Or we can <bookmark mark='b3'/> calculate the cost of Saturday's basket first and <bookmark mark='b4'/> then multiply that cost by two. The result is the same.""")) as tracker:
            # 2q, (2q)·p, q·p, 2·15
            cantinela(self, (("b1", [c2q[1:3]]), ("b2", [c2q[0:6]]), ("b3", [cq[0:3]]), ("b4", [c2q[9:12]])))
        self.wait(1.0)
        
        # «estas dos igualdades»: las dos, juntas y con letras. La de la suma vuelve (se retiró al empezar el doble) y la del
        # doble nace de su cuenta; las cuentas numéricas se retiran (revisión del 2026-12-02; nada de «vectores cualesquiera»)
        # «ilustra» con antecedente (Marcos, 2026-12-02): lo que el ejemplo ilustra son estas dos igualdades; el nombre
        # («lineal en el primer argumento») llega en la escena 2
        with self.voiceover(text=tr("""Este ejemplo ilustra que el producto punto cumple <bookmark mark='i'/> estas dos igualdades. <bookmark mark='e'/> Vamos a demostrar que se cumplen siempre.""",
                                    """This example illustrates that the dot product satisfies <bookmark mark='i'/> these two equalities. <bookmark mark='e'/> We are going to prove that they always hold.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeOut(cq), FadeOut(rot_coste), *[FadeOut(c2q[k]) for k in range(7, 12)],
                      *[ReplacementTransform(c2q[k], L2[k]) for k in range(7)], FadeIn(L2[7:]), FadeIn(LS), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(Create(marco(VGroup(LS, L2))), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        # H4 (auditoría del 2026-12-02): la escena abre con «Dos reglas» y la cabecera pasa a «Lineal en el primer argumento»
        # cuando la voz dice el nombre; sin rótulo debajo (repetía la cabecera)
        cabecera = Tex(tr("Dos reglas", "Two rules"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cab_lineal = Tex(tr("Lineal en el primer argumento", "Linear in the first argument"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        VQ, VR, VP = r"\Vect{q}", r"\Vect{r}", r"\Vect{p}"
        COLORES.update({VQ: {0: COLOR_A}, VR: {0: COLOR_C}, VP: {0: COLOR_B}})
        ES = Linea(["(", VQ, "+", VR, ")", PUNTO, VP, "=", VQ, PUNTO, VP, "+", VR, PUNTO, VP], 44)   # del ejemplo
        E2 = Linea(["(", "2", VQ, ")", PUNTO, VP, "=", "2", "(", VQ, PUNTO, VP, ")"], 44)
        GS = Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 44)    # generales
        GE = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")"], 44)
        for L, y in ((ES, 0.8), (GS, 0.8), (E2, -0.6), (GE, -0.6)):
            L.tex.move_to([0, y, 0])
        for a_, b_ in ((GS, ES), (E2, ES), (GE, ES)):   # los iguales en columna
            a_.tex.shift((ES.g[ES.ini[7]].get_x() - a_.g[a_.ini[7 if a_ is GS else 6]].get_x())*RIGHT)
        fijo = Tex(tr("el segundo vector, fijo", "the second vector fixed"), font_size=32).set_color(COLOR_B).next_to(E2.tex, DOWN, buff=0.6)
        fijo.set_x(0)
        lineal = Tex(tr("lineal en el primer argumento", "linear in the first argument"), font_size=36).set_color(COLOR_ESCALAR)
        lineal.next_to(fijo, DOWN, buff=0.45)
        
        
        def generaliza(escena, lo, ld, cambian):
            """lo pasa a ld: FadeTransform de los glifos que cambian (índices de trozo) y Transform del resto."""
            anims = []
            for t in range(len(lo.trozos)):
                for i, j in zip(lo(t), ld(t)):
                    anims.append(FadeTransform(lo.g[i], ld.g[j]) if t in cambian else Transform(lo.g[i], ld.g[j].copy()))
            escena.play(*anims, run_time=0.9)
            escena.remove(lo.tex, *lo.g); escena.add(ld.tex)
        
        
        # H1 de la cuarta auditoría (2026-12-04): la frase de 34 palabras, partida; «dice que» describe lo que se va a demostrar
        # (el «Vamos a demostrar» queda solo al final de la escena 1) y desplazar los paréntesis es la manera de sacar el escalar
        with self.voiceover(text=tr("""En el ejemplo, <bookmark mark='pp'/> los precios estaban fijos <bookmark mark='cc'/> y cambiaba la cesta. <bookmark mark='f'/> Dejemos fijo el segundo vector. <bookmark mark='s'/> La primera igualdad dice que el producto punto se distribuye en las sumas. <bookmark mark='p'/> La segunda, que es asociativo respecto al producto por un escalar: <bookmark mark='d'/> al desplazar los paréntesis, <bookmark mark='e'/> sacamos el escalar.<bookmark mark='v3'/>""",
                                    """In the example, <bookmark mark='pp'/> the prices were fixed <bookmark mark='cc'/> and the basket changed. <bookmark mark='f'/> Let us keep the second vector fixed. <bookmark mark='s'/> The first equality says that the dot product distributes over sums. <bookmark mark='p'/> The second equality says that it is associative with respect to scalar multiplication: <bookmark mark='d'/> by moving the parentheses, <bookmark mark='e'/> we factor out the scalar.""")) as tracker:
            # (Marcos, 2026-12-02) los precios se señalan mientras la voz dice que estaban fijos, y las cestas (la suma y la
            # doble) mientras dice que cambiaba la cesta; con el segundo vector fijo, las dos igualdades pasan a ser generales y
            # se señala z; cada regla se escenifica en su palabra
            ps = [ES.g[ES.ini[t]] for t in (6, 10, 14)] + [E2.g[E2.ini[t]] for t in (5, 11)]
            cestas = [ES.tex[0][0:5], E2.tex[0][0:4]]
            guarda_c = [m.copy() for m in cestas]
            self.play(Write(cabecera), FadeIn(ES.tex), FadeIn(E2.tex), run_time=1)
            self.wait_until_bookmark("pp")
            resalta(self, ps, color=COLOR_B, factor=1.3, run_time=0.25)
            self.wait_until_bookmark("cc")
            apaga(self, ps, color=COLOR_B, factor=1.3, run_time=0.2)
            self.play(*[m.animate.set_color(COLOR_ESCALAR).scale(1.12) for m in cestas], run_time=0.25)
            self.wait_until_bookmark("f")
            self.play(*[Transform(m, g) for m, g in zip(cestas, guarda_c)], run_time=0.25)
            self.play(*[FadeTransform(ES.g[i], GS.g[j]) if t in (1, 3, 6, 8, 10, 12, 14) else Transform(ES.g[i], GS.g[j].copy())
                        for t in range(len(ES.trozos)) for i, j in zip(ES(t), GS(t))],
                      *[FadeTransform(E2.g[i], GE.g[j]) if t in (1, 2, 5, 7, 9, 11) else Transform(E2.g[i], GE.g[j].copy())
                        for t in range(len(E2.trozos)) for i, j in zip(E2(t), GE(t))], run_time=0.9)
            self.remove(ES.tex, *ES.g, E2.tex, *E2.g); self.add(GS.tex, GE.tex)
            zs = [GS.g[GS.ini[t]] for t in (6, 10, 14)] + [GE.g[GE.ini[t]] for t in (5, 11)]
            self.play(FadeIn(fijo), *[z.animate.scale(1.3) for z in zs], run_time=0.25)
            self.wait_until_bookmark("s")
            self.play(*[z.animate.scale(1/1.3) for z in zs], run_time=0.2)
            rehace(self, GS, REPARTE)
            self.wait_until_bookmark("p")
            rehace(self, GE, SACA)
            self.wait_until_bookmark("d")
            # los paréntesis de (λx) viajan a su sitio en λ(x·z) y vuelven
            self.play(Transform(GE.g[GE.ini[0]], GE.g[GE.ini[8]].copy(), rate_func=there_and_back_with_pause),
                      Transform(GE.g[GE.ini[3]], GE.g[GE.ini[12]].copy(), rate_func=there_and_back_with_pause), run_time=2)
            self.wait_until_bookmark("e")
            resalta(self, [GE.g[GE.ini[7]]], factor=1.5)
        self.wait(0.8)
        apaga(self, [GE.g[GE.ini[7]]], color=COLOR_LAMBDA, factor=1.5)
        
        with self.voiceover(text=tr("""De una operación que cumple estas dos reglas se dice que es <bookmark mark='n'/> lineal en el primer argumento, <bookmark mark='v'/> es decir, en el vector de la izquierda.<bookmark mark='v2'/>""",
                                    """An operation that satisfies these two rules is said to be <bookmark mark='n'/> linear in the first argument, <bookmark mark='v'/> that is, in the vector on the left.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeTransform(cabecera, cab_lineal), run_time=0.6)
            self.wait_until_bookmark("v")
            # (x+y) y (λx), el vector de la izquierda de cada igualdad, en un recuadro blanco: sin cambiar sus colores, para
            # que no se confunda con el λ amarillo del otro lado (Marcos, 2026-12-02)
            cajas = [marco(GS.tex[0][0:5], color=WHITE), marco(GE.tex[0][0:4], color=WHITE)]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
        self.wait(1.2)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.3)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Asociativo respecto al producto por un escalar", "Associative with respect to scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["punto", "producto"], [6])
        E = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")"], 42)
        E.tex.move_to([0, 1.0, 0])
        # cadena sin paréntesis donde no hacen falta (Marcos, 2026-12-06); la de seis líneas, en
        # tmp/L02-V02-LinealidadProductoPunto.antes_sin_parentesis_20261206.org
        A0 = Linea(["(", LAM, VX, ")", PUNTO, VZ])
        A1 = Linea(["=", PL0(1), zi(1), "+", CD, "+", PL0("n"), zi("n")])
        A2 = Linea(["=", LAM, xs(1), zi(1), "+", CD, "+", LAM, xs("n"), zi("n")])
        A3 = Linea(["=", LAM, BL, xs(1), zi(1), "+", CD, "+", xs("n"), zi("n"), BR])
        A4 = Linea(["=", LAM, "(", VX, PUNTO, VZ, ")"])
        cadena = [A0, A1, A2, A3, A4]
        coloca_cadena(cadena)
        # el segundo paso, en dos tiempos en la misma línea: primero λ(x|i) (desplazar los paréntesis), después λx_i
        A2a = Linea(["=", LAM, Xs(1), zi(1), "+", CD, "+", LAM, Xs("n"), zi("n")])
        A2a.tex.shift(A2.g[0].get_center() - A2a.g[0].get_center())
        A3.g[0].set_color(COLOR_REGLA)   # paso con números reales
        
        # A0 -> A1 (definición del producto punto): (λx) va a cada (λx)|i y z a cada z_i
        a01 = [A1(p, k) for p in (1, 6) for k in (4, 5)] + [A1(p, 1) for p in (2, 7)] + A1(3) + A1(4) + A1(5)
        m01 = [(A0.ini[t], A1(p, t)) for p in (1, 6) for t in range(4)] + [(A0.ini[5], A1(p, 0)) for p in (2, 7)]
        # A1 -> A2a (definición del producto por un escalar: desplazar los paréntesis)
        f12 = sum([igual_trozo(A1, o, A2a, d) for o, d in ((2, 3), (3, 4), (4, 5), (5, 6), (7, 9))], [])
        m12 = []
        for p, b in ((1, 1), (6, 7)):
            m12 += [(A1(p, 0), A2a(b + 1, 0)), (A1(p, 1), A2a(b, 0)), (A1(p, 2), A2a(b + 1, 1)), (A1(p, 3), A2a(b + 1, 4)),
                    (A1(p, 4), A2a(b + 1, 2)), (A1(p, 5), A2a(b + 1, 3))]
        # A2a -> A2, en la misma línea: (x|i) se funde en x_i
        p22 = [(0, 0)] + sum([igual_trozo(A2a, t, A2, t) for t in (1, 3, 4, 5, 6, 7, 9)], [])
        p22 += [(A2a(t, o), A2(t, d)) for t in (2, 8) for o, d in ((1, 0), (3, 1))]
        q22 = [A2a(t, k) for t in (2, 8) for k in (0, 2, 4)]
        # A2 -> A3 (distributiva: el escalar, factor común)
        f23 = sum([igual_trozo(A2, o, A3, d) for o, d in ((2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (8, 8), (9, 9))], [])
        m23 = [(A2(1, 0), A3(1, 0)), (A2(7, 0), A3(1, 0))]
        a23 = [A3(2, 0), A3(10, 0)]
        # A3 -> A4 (definición del producto punto, de derecha a izquierda)
        f34 = [(A3(1, 0), A4(1, 0)), (A3(2, 0), A4(2, 0)), (A3(10, 0), A4(6, 0))]
        m34 = [(A3(3, 0), A4(3, 0)), (A3(8, 0), A4(3, 0)), (A3(4, 0), A4(5, 0)), (A3(9, 0), A4(5, 0))]
        
        with self.voiceover(text=tr("""Empecemos por el escalar. <bookmark mark='e'/> Queremos demostrar que podemos sacarlo del producto punto.""",
                                    """Let us start with the scalar. <bookmark mark='e'/> We want to prove that we can factor it out of the dot product.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarlo contamos con las definiciones <bookmark mark='d1'/> del producto punto <bookmark mark='d2'/> y del producto de un vector por un escalar, y con una propiedad de los números reales: <bookmark mark='r6'/> la distributiva.""",
                                    """To prove it we can use the definitions <bookmark mark='d1'/> of the dot product <bookmark mark='d2'/> and of the product of a vector by a scalar, and one property of real numbers: <bookmark mark='r6'/> the distributive property.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            for marca, clave in (("d1", "punto"), ("d2", "producto"), ("r6", 6)):
                self.wait_until_bookmark(marca)
                self.play(panel.enciende(clave))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\lambda\Vect{x})\cdot\Vect{z}=\lambda(\Vect{x}\cdot\Vect{z})$.",
                                             r"Prove that $(\lambda\Vect{x})\cdot\Vect{z}=\lambda(\Vect{x}\cdot\Vect{z})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que podemos sacar el escalar del producto punto.",
                                                 "Pause the video and try to prove that we can factor the scalar out of the dot product."),
                               al_invitar=lambda: panel.pista("punto", "producto", 6))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Partimos del lado izquierdo. <bookmark mark='k'/> Por la definición del producto punto <bookmark mark='l1'/> podemos escribirlo como una suma de productos de componentes.""",
                                    """We start from the left-hand side. <bookmark mark='k'/> By the definition of the dot product <bookmark mark='l1'/> we can write it as a sum of products of components.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[i], A0.g[i]) for i in range(6)], run_time=1.0)
            entera(self, A0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["punto"], A0, A1, [], m01, a01, marca="l1", t_moviles=1.2)
        self.wait(0.8)
        
        # cómo se escriben las componentes de cada vector (Marcos, 2026-12-06)
        with self.voiceover(text=tr("""El primer vector es el producto de un escalar por un vector, <bookmark mark='s'/> así que escribimos sus componentes con el selector; <bookmark mark='z'/> las del segundo, con subíndice.<bookmark mark='v2'/>""",
                                    """The first vector is a scalar times a vector, <bookmark mark='s'/> so we write its components with the selector, <bookmark mark='z'/> and the components of the second vector with a subscript.""")) as tracker:
            # H3 de la quinta auditoría: «es un producto» señala los dos (λx)
            prod_ = [A1.g[A1(p, k)] for p in (1, 6) for k in range(4)]
            for x in prod_:
                x.save_state()
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.2) for x in prod_], run_time=0.25)
            self.wait_until_bookmark("s")
            sel_ = [A1.g[A1(p, k)] for p in (1, 6) for k in (4, 5)]
            self.play(*[Restore(x) for x in prod_], *[x.animate.set_color(COLOR_ESCALAR).scale(1.4) for x in sel_], run_time=0.25)
            self.wait_until_bookmark("z")
            sub_ = [A1.g[A1(p, 1)] for p in (2, 7)]
            self.play(*[x.animate.set_color(WHITE).scale(1 / 1.4) for x in sel_], *[x.animate.set_color(COLOR_ESCALAR).scale(1.4) for x in sub_], run_time=0.25)
            self.wait(max(0.1, tracker.get_remaining_duration()))
            self.play(*[x.animate.set_color(WHITE).scale(1 / 1.4) for x in sub_], run_time=0.25)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la definición del producto de un vector por un escalar, <bookmark mark='l2'/> podemos desplazar los paréntesis, <bookmark mark='s'/> y ya podemos escribir esas componentes con subíndice.""",
                                    """By the definition of the product of a vector by a scalar, <bookmark mark='l2'/> we can move the parentheses, <bookmark mark='s'/> and now we can write those components with a subscript.""")) as tracker:
            paso(self, panel, ["producto"], A1, A2a, f12, m12, marca="l2", t_moviles=1.2, tenue=True)
            self.wait_until_bookmark("s")
            self.wait(0.7)   # H3 de la quinta auditoría: la línea con el selector se ve un poco más
            funde(self, A2a, A2, p22, q22)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El escalar multiplica a todos los sumandos, <bookmark mark='k'/> así que por la distributiva <bookmark mark='l4'/> podemos sacarlo como factor común.""",
                                    """The scalar multiplies every term, <bookmark mark='k'/> so by the distributive property <bookmark mark='l4'/> we can factor it out.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[Indicate(A2.g[A2(t, 0)], color=COLOR_ESCALAR, scale_factor=1.6) for t in (1, 7)], run_time=0.9)
            self.wait_until_bookmark("k")
            paso(self, panel, [6], A2, A3, f23, m23, a23, marca="l4", t_moviles=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto punto, <bookmark mark='l5'/> la suma entre paréntesis es el producto punto de x por z.""",
                                    """And by the definition of the dot product, <bookmark mark='l5'/> the sum in parentheses is the dot product of x and z.<bookmark mark='v3'/>""")) as tracker:
            paso(self, panel, ["punto"], A3, A4, f34, m34, [A4(4, 0)], marca="l5", t_moviles=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, el producto punto es asociativo respecto al producto por un escalar.""",
                                    """So the dot product is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Indicate(A0.tex, color=COLOR_ESCALAR), Indicate(A4.tex, color=COLOR_ESCALAR),
                      Create(marco(E.tex)), run_time=1.4)
        self.wait(1.0)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas", "Distributive over addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en el primer argumento", "Linear in the first argument"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        panel = Panel(self, ["punto", "suma"], [1, 2, 5, 6])
        E = Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 42)
        E.tex.move_to([0, 0.35, 0])   # bajo el panel: la columna de los números reales tiene cuatro propiedades
        B0 = Linea(["(", VX, "+", VY, ")", PUNTO, VZ])
        B1 = Linea(["=", PXY0(1), zi(1), "+", CD, "+", PXY0("n"), zi("n")])
        B2 = Linea(["=", BL, xs(1), "+", ys(1), BR, zi(1), "+", CD, "+", BL, xs("n"), "+", ys("n"), BR, zi("n")])
        B3 = Linea(["=", xs(1), zi(1), "+", ys(1), zi(1), "+", CD, "+", xs("n"), zi("n"), "+", ys("n"), zi("n")])
        B4 = Linea(["=", BL, xs(1), zi(1), "+", CD, "+", xs("n"), zi("n"), BR, "+", BL, ys(1), zi(1), "+", CD, "+", ys("n"), zi("n"), BR])
        B5 = Linea(["=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ])
        cadena = [B0, B1, B2, B3, B4, B5]
        coloca_cadena(cadena, y_sup=-0.35, salto=0.62)
        # el segundo paso, en dos tiempos en la misma línea: primero (x|i + y|i) (distribuir el selector), después (x_i + y_i)
        B2a = Linea(["=", BL, xb(1), "+", yb(1), BR, zi(1), "+", CD, "+", BL, xb("n"), "+", yb("n"), BR, zi("n")])
        B2a.tex.shift(B2.g[0].get_center() - B2a.g[0].get_center())
        for L in (B3, B4):
            L.g[0].set_color(COLOR_REGLA)   # pasos con números reales
        
        # B0 -> B1 (definición del producto punto): (x+y) va a cada (x+y)|i y z a cada z_i
        m01 = [(B0.ini[t], B1(p, t)) for p in (1, 6) for t in range(5)] + [(B0.ini[6], B1(p, 0)) for p in (2, 7)]
        a01 = [B1(p, k) for p in (1, 6) for k in (5, 6)] + [B1(p, 1) for p in (2, 7)] + B1(3) + B1(4) + B1(5)
        # B1 -> B2a (definición de suma: distribuir el selector; la barra y el índice viajan a los dos sumandos)
        f12 = sum([igual_trozo(B1, o, B2a, d) for o, d in ((2, 6), (3, 7), (4, 8), (5, 9), (7, 15))], [])
        m12 = []
        for p, b in ((1, 1), (6, 10)):
            m12 += [(B1(p, 0), B2a(b, 0)), (B1(p, 1), B2a(b + 1, 0)), (B1(p, 2), B2a(b + 2, 0)), (B1(p, 3), B2a(b + 3, 0)),
                    (B1(p, 5), B2a(b + 1, 1)), (B1(p, 5), B2a(b + 3, 1)), (B1(p, 6), B2a(b + 1, 2)), (B1(p, 6), B2a(b + 3, 2)),
                    (B1(p, 4), B2a(b + 4, 0))]
        # B2a -> B2, en la misma línea: x|i e y|i se funden en x_i e y_i
        p22 = [(0, 0)] + sum([igual_trozo(B2a, t, B2, t) for t in (1, 3, 5, 6, 7, 8, 9, 10, 12, 14, 15)], [])
        p22 += [(B2a(t, o), B2(t, d)) for t in (2, 4, 11, 13) for o, d in ((0, 0), (2, 1))]
        q22 = [B2a(t, 1) for t in (2, 4, 11, 13)]
        # B2 -> B3 (conmutativa del producto y distributiva: la componente de z se reparte; los paréntesis no bajan)
        f23 = sum([igual_trozo(B2, o, B3, d) for o, d in ((7, 6), (8, 7), (9, 8))], [])
        m23, a23 = [[], []], [[], []]
        for g, (b2, b3) in enumerate(((1, 1), (10, 9))):
            m23[g] += igual_trozo(B2, b2 + 5, B3, b3 + 1) + igual_trozo(B2, b2 + 5, B3, b3 + 4)
            m23[g] += igual_trozo(B2, b2 + 1, B3, b3) + [(B2(b2 + 2, 0), B3(b3 + 2, 0))] + igual_trozo(B2, b2 + 3, B3, b3 + 3)
        # B3 -> B4 (conmutativa y asociativa de la suma): primero viajan los sumandos de x y después los de y
        m34x = sum([igual_trozo(B3, o, B4, d) for o, d in ((1, 2), (2, 3), (9, 7), (10, 8), (7, 5))], [])
        m34x += [(B3(6, 0), B4(4, 0)), (B3(8, 0), B4(6, 0))]
        m34y = sum([igual_trozo(B3, o, B4, d) for o, d in ((4, 12), (5, 13), (12, 17), (13, 18), (7, 15))], [])
        m34y += [(B3(3, 0), B4(14, 0)), (B3(11, 0), B4(16, 0))]
        a34 = [B4(10, 0), B4(1, 0), B4(9, 0), B4(11, 0), B4(19, 0)]
        # B4 -> B5 (definición del producto punto, de derecha a izquierda)
        m45 = [(B4(2, 0), B5(1, 0)), (B4(7, 0), B5(1, 0)), (B4(3, 0), B5(3, 0)), (B4(8, 0), B5(3, 0)), (B4(10, 0), B5(4, 0)),
               (B4(12, 0), B5(5, 0)), (B4(17, 0), B5(5, 0)), (B4(13, 0), B5(7, 0)), (B4(18, 0), B5(7, 0))]
        a45 = [B5(2, 0), B5(6, 0)]
        # al final vuelven las dos reglas de la escena 2, con su nombre
        GS = Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 44)
        GE = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")"], 44)
        GS.tex.move_to([0, 0.6, 0]); GE.tex.move_to([0, -0.7, 0])
        GE.tex.shift((GS.g[GS.ini[7]].get_x() - GE.g[GE.ini[6]].get_x())*RIGHT)
        lineal = Tex(tr("lineal en el primer argumento", "linear in the first argument"), font_size=36).set_color(COLOR_ESCALAR)
        lineal.next_to(GE.tex, DOWN, buff=0.7).set_x(0)
        
        with self.voiceover(text=tr("""Ahora, la suma de vectores. <bookmark mark='e'/> Queremos demostrar que el producto punto <bookmark mark='r'/> se distribuye en ella.<bookmark mark='v2'/>""",
                                    """Next, the sum of two vectors. <bookmark mark='e'/> We want to prove that the dot product <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE)   # la regla se escenifica en el enunciado (Marcos, 2026-12-02)
        self.wait(0.8)
        
        # las cuatro propiedades de los números reales, una tras otra y sin nombrarlas (la voz las cuenta)
        with self.voiceover(text=tr("""Esta vez contamos con las definiciones <bookmark mark='d1'/> del producto punto <bookmark mark='d2'/> y de la suma de vectores, <bookmark mark='r'/> y con cuatro propiedades de los números reales.""",
                                    """This time we can use the definitions <bookmark mark='d1'/> of the dot product <bookmark mark='d2'/> and of vector addition, <bookmark mark='r'/> and four properties of real numbers.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            for marca, clave in (("d1", "punto"), ("d2", "suma")):
                self.wait_until_bookmark(marca)
                self.play(panel.enciende(clave))
            self.wait_until_bookmark("r")
            for clave in (1, 2, 5, 6):
                self.play(panel.enciende(clave, run_time=0.35))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\Vect{x}+\Vect{y})\cdot\Vect{z}=\Vect{x}\cdot\Vect{z}+\Vect{y}\cdot\Vect{z}$.",
                                             r"Prove that $(\Vect{x}+\Vect{y})\cdot\Vect{z}=\Vect{x}\cdot\Vect{z}+\Vect{y}\cdot\Vect{z}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto punto se distribuye en la suma de vectores.<bookmark mark='v2'/>",
                                                 "Pause the video and try to prove that the dot product distributes over vector addition."),
                               al_invitar=lambda: panel.pista("punto", "suma", 1, 2, 5, 6))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Como antes, por la definición del producto punto <bookmark mark='l1'/> escribimos el lado izquierdo como una suma de productos de componentes.""",
                                    """As before, by the definition of the dot product <bookmark mark='l1'/> we write the left-hand side as a sum of products of components.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[i], B0.g[i]) for i in range(7)], run_time=1.0)
            entera(self, B0)
            paso(self, panel, ["punto"], B0, B1, [], m01, a01, marca="l1", t_moviles=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición de la suma de vectores <bookmark mark='l2'/> podemos distribuir el selector, <bookmark mark='s'/> y escribimos esas componentes con subíndice.<bookmark mark='v2'/>""",
                                    """By the definition of vector addition <bookmark mark='l2'/> we can distribute the selector, <bookmark mark='s'/> and we write those components with a subscript.""")) as tracker:
            paso(self, panel, ["suma"], B1, B2a, f12, m12, marca="l2", t_moviles=1.2, tenue=True)   # H2 de la quinta auditoría
            self.wait_until_bookmark("s")
            funde(self, B2a, B2, p22, q22)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya todo son números reales. <bookmark mark='k'/> Como da igual el orden de los factores, por la distributiva <bookmark mark='l3'/> podemos repartir el segundo factor en cada sumando.""",
                                    """Now all the terms are real numbers. <bookmark mark='k'/> Since the order of the factors does not matter, by the distributive property <bookmark mark='l3'/> we can distribute the second factor in each term.""")) as tracker:
            self.wait_until_bookmark("k")
            paso(self, panel, [5, 6], B2, B3, f23, m23[0], a23[0], marca="l3", t_moviles=1.2, moviles2=m23[1], aparecen2=a23[1])
        self.wait(0.8)
        
        # qué hay que mirar en la reagrupación (Marcos, 2026-12-02): los productos de x con z, y los de y con z; las letras,
        # escritas con su nombre («equis», «íes», «zetas»), que con la letra suelta Tristan no las articulaba bien
        with self.voiceover(text=tr("""Por las propiedades conmutativa y asociativa de la suma <bookmark mark='l4'/> podemos reagrupar los productos: <bookmark mark='lx'/> por un lado, los de las equis con las zetas, <bookmark mark='ly'/> y por otro, los de las íes con las zetas.<bookmark mark='v3'/>""",
                                    """By the commutative and associative properties of addition <bookmark mark='l4'/> we can regroup the terms: <bookmark mark='lx'/> first, the terms with x, <bookmark mark='ly'/> and then, the terms with y.<bookmark mark='v2'/>""")) as tracker:
            paso(self, panel, [1, 2], B3, B4, [], m34x, a34, marca="lx", t_moviles=1.2, moviles2=m34y, marca2="ly")
        self.wait(1.8)   # el paso más difícil de ver: un segundo más de respiro
        
        with self.voiceover(text=tr("""Y por la definición del producto punto, <bookmark mark='l5'/> cada una de esas sumas es un producto punto.""",
                                    """And by the definition of the dot product, <bookmark mark='l5'/> each of those sums is a dot product.""")) as tracker:
            paso(self, panel, ["punto"], B4, B5, [], m45, a45, marca="l5", t_moviles=1.2)
        self.wait(1.0)
        
        # (la primera frase es un trozo de la toma «Así pues, ... Es lineal en el primer argumento.», tirada v3, 2026-12-02)
        with self.voiceover(text=tr("""Así pues, el producto punto se distribuye en la suma.""",
                                    """Therefore, the dot product distributes over the sum.""")) as tracker:
            self.play(Indicate(B0.tex, color=COLOR_ESCALAR), Indicate(B5.tex, color=COLOR_ESCALAR),
                      Create(marco(E.tex)), run_time=1.4)
        self.wait(0.8)
        
        # transición (Marcos, 2026-12-02): las dos reglas juntas, cada una en su palabra, y la conclusión que las reúne
        # H4 de la cuarta auditoría (2026-12-04): sin repetir los nombres de las dos reglas (la frase anterior acaba de decir
        # «se distribuye en la suma»); las dos igualdades entran una tras otra en «las dos reglas»
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas en el primer vector. <bookmark mark='l'/> Por tanto, el producto punto es lineal en el primer argumento.<bookmark mark='v2'/>""",
                                    """We have now proved <bookmark mark='a'/> both rules for the first vector. <bookmark mark='l'/> So the dot product is linear in the first argument.""")) as tracker:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(GE.tex), run_time=0.5)
            self.play(FadeIn(GS.tex), run_time=0.5)
            self.wait_until_bookmark("l")   # la cabecera pasa a decir lo que se acaba de concluir
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)   # sin rótulo debajo (H4)
        self.wait(0.6)   # transición a la escena 5 algo más corta (Marcos, 2026-12-02)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Lineal en el segundo argumento", "Linear in the second argument"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        SIM = Linea([VX, PUNTO, VY, "=", VY, PUNTO, VX], 42)
        SIM.tex.move_to([0, 2.2, 0])
        C = Linea([VX, PUNTO, "(", LAM, VZ, ")",  "=",  "(", LAM, VZ, ")", PUNTO, VX,  "=",  LAM, "(", VZ, PUNTO, VX, ")",
                   "=",  LAM, "(", VX, PUNTO, VZ, ")"], 42)
        D = Linea([VX, PUNTO, "(", VY, "+", VZ, ")",  "=",  "(", VY, "+", VZ, ")", PUNTO, VX,  "=",  VY, PUNTO, VX, "+", VZ, PUNTO, VX,
                   "=",  VX, PUNTO, VY, "+", VX, PUNTO, VZ], 42)
        C.tex.move_to([0, 0.95, 0]); D.tex.move_to([0, -0.85, 0])
        # todos los trozos de SIM, C y D son de un glifo: L.ini[t] es el glifo del trozo t. Bajo cada igual, de dónde sale el paso
        ARRIBA, ABAJO = 0.9, -0.9   # arcos de los intercambios (hacia la derecha: positivo por encima)
        
        
        def rotulos(L, iguales, centro):
            rs = [Tex(t, font_size=32).set_color(c) for t, c in ((tr("simetría", "symmetry"), COLOR_REGLA), (centro, COLOR_ESCALAR),
                                                                 (tr("simetría", "symmetry"), COLOR_REGLA))]
            for r_, t in zip(rs, iguales):
                r_.next_to(L.g[L.ini[t]], DOWN, buff=0.4)
            return rs
        
        
        rot_c = rotulos(C, (6, 13, 20), tr("sacar el escalar", "factor out"))
        rot_d = rotulos(D, (7, 15, 23), tr("se distribuye", "distributes"))
        F = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")", "=", VX, PUNTO, "(", LAM, VZ, ")"], 44)
        F.tex.move_to([0, -2.75, 0])
        
        # transición (Marcos, 2026-12-02): qué se va a ver y por qué
        # H4 de la cuarta auditoría (2026-12-04): una sola locución («...a su simetría. El producto punto es simétrico: ...»
        # decía lo mismo dos veces); x·y entra en «su simetría» y los vectores se cruzan en «da igual»
        with self.voiceover(text=tr("""Veamos ahora el segundo argumento. <bookmark mark='t'/> El producto punto también es lineal en él, <bookmark mark='m'/> y esto se debe a su simetría: <bookmark mark='s'/> da igual cuál de los dos vectores va primero.""",
                                    """Now let us look at the second argument. <bookmark mark='t'/> The dot product is also linear in the second argument, <bookmark mark='m'/> and this follows from the symmetry of the dot product: <bookmark mark='s'/> it does not matter which of the two vectors comes first.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("t")   # H1: el escalar y la suma, ahora en el segundo vector, ya en su sitio
            self.play(*[FadeIn(C.g[i]) for t in range(6) for i in C(t)], *[FadeIn(D.g[i]) for t in range(7) for i in D(t)], run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(SIM.g[SIM.ini[t]]) for t in range(3)], run_time=0.6)
            # los dos vectores se cruzan
            nace_l(self, SIM, SIM, [(SIM.ini[1], SIM.ini[5])], [(SIM.ini[0], SIM.ini[6]), (SIM.ini[2], SIM.ini[4])],
                   tramo=(3, 6), marca="s", t_moviles=1.1, arco={SIM.ini[0]: ARRIBA, SIM.ini[2]: ABAJO})
            entera(self, SIM)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si el escalar está en el segundo vector, <bookmark mark='s1'/> por la simetría podemos intercambiar los dos vectores. <bookmark mark='s2'/> Ahora el escalar está en el primero, así que podemos sacarlo. <bookmark mark='s3'/> Y por la simetría otra vez, los vectores vuelven a su sitio.""",
                                    """If the scalar is in the second vector, <bookmark mark='s1'/> by symmetry we can interchange the two vectors. <bookmark mark='s2'/> Now the scalar is in the first vector, so we can factor it out. <bookmark mark='s3'/> And by symmetry again, we put the vectors back in their places.""")) as tracker:
            # simetría: (λz) y x cambian de sitio
            nace_l(self, C, C, [], [(C.ini[2 + k], C.ini[7 + k]) for k in range(4)] + [(C.ini[1], C.ini[11]), (C.ini[0], C.ini[12])],
                   tramo=(6, 12), marca="s1", extra=[FadeIn(rot_c[0])], t_moviles=1.1,
                   arco={C.ini[0]: ARRIBA, **{C.ini[2 + k]: ABAJO for k in range(4)}})
            # sacar el escalar: el «(» pasa detrás del escalar y el «)» detrás de x
            nace_l(self, C, C, [], [(C.ini[7], C.ini[15]), (C.ini[8], C.ini[14]), (C.ini[9], C.ini[16]), (C.ini[10], C.ini[19]),
                                   (C.ini[11], C.ini[17]), (C.ini[12], C.ini[18])],
                   tramo=(13, 19), marca="s2", extra=[FadeIn(rot_c[1])], t_moviles=1.1)
            # simetría: z y x cambian de sitio dentro de los paréntesis
            nace_l(self, C, C, [(C.ini[14], C.ini[21]), (C.ini[15], C.ini[22]), (C.ini[17], C.ini[24]), (C.ini[19], C.ini[26])],
                   [(C.ini[16], C.ini[25]), (C.ini[18], C.ini[23])], tramo=(20, 26), marca="s3", extra=[FadeIn(rot_c[2])], t_moviles=1.0,
                   arco={C.ini[16]: ARRIBA, C.ini[18]: ABAJO})
            entera(self, C)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con la suma hacemos lo mismo: <bookmark mark='s1'/> intercambiamos los vectores, <bookmark mark='s2'/> distribuimos el producto punto en la suma, <bookmark mark='s3'/> e intercambiamos otra vez.""",
                                    """We do the same with the sum: <bookmark mark='s1'/> we interchange the vectors, <bookmark mark='s2'/> distribute the dot product over the sum, <bookmark mark='s3'/> and interchange them again.""")) as tracker:
            # simetría: (y+z) pasa delante y x detrás
            nace_l(self, D, D, [], [(D.ini[2 + k], D.ini[8 + k]) for k in range(5)] + [(D.ini[1], D.ini[13]), (D.ini[0], D.ini[14])],
                   tramo=(7, 14), marca="s1", extra=[FadeIn(rot_d[0])], t_moviles=1.1,
                   arco={D.ini[0]: ARRIBA, **{D.ini[2 + k]: ABAJO for k in range(5)}})
            # se distribuye en la suma: el punto y x viajan a los dos sumandos
            nace_l(self, D, D, [], [(D.ini[9], D.ini[16]), (D.ini[11], D.ini[20]), (D.ini[10], D.ini[19]), (D.ini[13], D.ini[17]),
                                   (D.ini[13], D.ini[21]), (D.ini[14], D.ini[18]), (D.ini[14], D.ini[22])],
                   tramo=(15, 22), marca="s2", extra=[FadeIn(rot_d[1])], t_moviles=1.1)
            # simetría en cada sumando
            nace_l(self, D, D, [(D.ini[19], D.ini[27])],
                   [(D.ini[16], D.ini[26]), (D.ini[17], D.ini[25]), (D.ini[18], D.ini[24]),
                    (D.ini[20], D.ini[30]), (D.ini[21], D.ini[29]), (D.ini[22], D.ini[28])],
                   tramo=(23, 30), marca="s3", extra=[FadeIn(rot_d[2])], t_moviles=1.0,
                   arco={D.ini[16]: ARRIBA, D.ini[18]: ABAJO, D.ini[20]: ARRIBA, D.ini[22]: ABAJO})
            entera(self, D)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, el producto punto es lineal en sus dos argumentos. <bookmark mark='e'/> En particular, podemos sacar un escalar de cualquiera de los dos vectores.""",
                                    """So the dot product is linear in both arguments. <bookmark mark='e'/> In particular, we can factor a scalar out of either vector.""")) as tracker:
            self.wait_until_bookmark("e")
            # λ(x·z) y x·(λz) vienen de la primera fila; (λx)·z, de la escena 3
            self.play(FadeIn(F.g[F.ini[6]]), *[TransformFromCopy(C.g[C.ini[20 + k]], F.g[F.ini[6 + k]]) for k in range(1, 7)],
                      FadeIn(F.g[F.ini[13]]), *[TransformFromCopy(C.g[C.ini[k]], F.g[F.ini[14 + k]]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(F.g[F.ini[t]]) for t in range(6)], run_time=0.8)
            entera(self, F)
        self.wait(1.0)
        # H2 de la cuarta auditoría (2026-12-04): en el silencio, se retira lo que ya ha cumplido y F sube al centro, para
        # que la línea del escalar a la derecha nazca debajo con aire, a 44 pt y lejos de los subtítulos
        self.play(FadeOut(SIM.tex), FadeOut(C.tex), FadeOut(D.tex), *[FadeOut(r_) for r_ in rot_c + rot_d],
                  F.tex.animate.move_to([0, 0.6, 0]), run_time=0.8)
        
        # el escalar a la derecha del segundo vector (encargo del 2026-12-02, primera aplicación del convenio de L01-V15,
        # bλ = λb): x·(λz) se copia debajo, λ pasa al otro lado de z y, al desplazar los paréntesis, nace (x·z)λ.
        # Sin cadena ni panel: no es una propiedad nueva. Una MathTex por estado: S1 = x·(λz) y S3 = x·(zλ) = (x·z)λ
        S1 = Linea([VX, PUNTO, "(", LAM, VZ, ")"], 44)
        S3 = Linea([VX, PUNTO, "(", VZ, LAM, ")", "=", "(", VX, PUNTO, VZ, ")", LAM], 44)
        S3.tex.move_to([0, -0.6, 0])   # F ya está en su sitio final (y = 0,6): 1,2 por debajo
        S3.tex.shift((F.g[F.ini[14]].get_left()[0] - S3.g[S3.ini[0]].get_left()[0])*RIGHT)   # bajo x·(λz)
        S1.tex.shift(S3.g[S3.ini[0]].get_center() - S1.g[S1.ini[0]].get_center())
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado del vector. <bookmark mark='d'/> Si lo escribimos a la derecha del segundo vector, <bookmark mark='p'/> basta desplazar los paréntesis.""",
                                    """Remember that the scalar may be written on either side of the vector. <bookmark mark='d'/> If we write it on the right of the second vector, <bookmark mark='p'/> we only need to move the parentheses.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[TransformFromCopy(F.g[F.ini[14 + k]], S1.g[S1.ini[k]]) for k in range(6)], run_time=0.9)
            self.wait_until_bookmark("d")
            # λ pasa al otro lado de z (por encima) y z ocupa su sitio; x, el punto y los paréntesis se ajustan a S3
            self.play(*[ReplacementTransform(S1.g[S1.ini[o]], S3.g[S3.ini[d]], path_arc=(0.9 if o == 3 else 0))
                        for o, d in ((0, 0), (1, 1), (2, 2), (3, 4), (4, 3), (5, 5))], run_time=0.9)
            self.wait_until_bookmark("p")
            # (x·z)λ: los paréntesis viajan desde su sitio a la izquierda y lo demás se copia
            self.play(FadeIn(S3.g[S3.ini[6]]),
                      *[TransformFromCopy(S3.g[S3.ini[o]], S3.g[S3.ini[d]]) for o, d in ((0, 8), (1, 9), (3, 10), (4, 12))],
                      *[TransformFromCopy(S3.g[S3.ini[o]], S3.g[S3.ini[d]], path_arc=-0.6) for o, d in ((2, 7), (5, 11))],
                      run_time=1.2)
            entera(self, S3)
        self.wait(1.2)
        self.play(FadeOut(S3.tex), run_time=0.4)   # la escena 6 arranca con la línea de antes
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Tres vectores", "Three vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")", "=", VX, PUNTO, "(", LAM, VZ, ")"], 44)
        F.tex.move_to([0, 2.15, 0])
        QA = Linea(["(", VA, PUNTO, VB, ")", VC], 44).tex
        QB = Linea([VA, "(", VB, PUNTO, VC, ")"], 44).tex
        interroga = icono("pregunta", alto=0.55)
        Q = VGroup(QA, interroga, QB).arrange(RIGHT, buff=0.45).move_to([0, 2.15, 0])
        distinto = MathTex(r"\neq", font_size=52).move_to(interroga)
        nota = Tex(tr("en general", "in general"), font_size=32).set_color(GRAY_A).next_to(Q, RIGHT, buff=0.5)
        a, b, c = vector_col(A3_EJ, COLOR_A), vector_col(B3_EJ, COLOR_B), vector_col(C3_EJ, COLOR_C)
        na, nb, nc = con_nombre(VA + "=", a), con_nombre(VB + "=", b), con_nombre(VC + "=", c)
        for n_, col in ((na, COLOR_A), (nb, COLOR_B), (nc, COLOR_C)):
            n_[0].set_color(col)
        VGroup(na, nb, nc).arrange(RIGHT, buff=1.4).move_to([0, 0.55, 0])
        COL = {VA: COLOR_A, VB: COLOR_B, VC: COLOR_C}
        
        
        def cuenta(trozos, resultado, y):
            m = MathTex(*trozos, tex_template=myTemplate, font_size=44)
            for k, t in enumerate(trozos):
                m[k].set_color(COL.get(t, WHITE))
            v = vector_col(resultado, escala=0.8)   # H3 de la cuarta auditoría: al tamaño de los datos
            return VGroup(m, v).arrange(RIGHT, buff=0.2).move_to([0, y, 0])
        
        
        uno = cuenta(["(", VA, PUNTO, VB, ")", VC, "=", "2", VC, "="], [0, 2], -1.25)
        dos = cuenta([VA, "(", VB, PUNTO, VC, ")", "=", VA, "3", "="], [3, 0], -2.75)
        dos.shift((uno[0][6].get_x() - dos[0][6].get_x())*RIGHT)   # los iguales, en columna
        u, d_ = uno[0], dos[0]
        
        with self.voiceover(text=tr("""Con un escalar, <bookmark mark='d'/> los paréntesis se pueden desplazar. <bookmark mark='t'/> Con un tercer vector en el lugar del escalar, no.""",
                                    """With a scalar, <bookmark mark='d'/> the parentheses can be moved. <bookmark mark='t'/> With a third vector in place of the scalar, they cannot.""")) as tracker:
            self.play(Write(cabecera), FadeIn(F.tex), run_time=1)
            self.wait_until_bookmark("d")
            self.play(Transform(F.g[F.ini[0]], F.g[F.ini[8]].copy(), rate_func=there_and_back_with_pause),
                      Transform(F.g[F.ini[3]], F.g[F.ini[12]].copy(), rate_func=there_and_back_with_pause), run_time=2)
            self.wait_until_bookmark("t")
            self.play(FadeOut(F.tex), FadeIn(QA), FadeIn(QB), run_time=0.8)
            self.play(FadeIn(interroga, scale=0.5), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estos tres vectores.""",
                                    """Take these three vectors.""")) as tracker:
            self.play(FadeIn(na), FadeIn(nb), FadeIn(nc), run_time=0.8)
        self.wait(0.6)
        
        # tiradas v2 de las dos frases (la 'a' salía corta en la primera tirada; 2026-12-02)
        with self.voiceover(text=tr("""Si calculamos primero el producto punto del vector 'a' por b, <bookmark mark='ab'/> obtenemos dos, <bookmark mark='c'/> y dos por c es este vector.<bookmark mark='v2'/>""",
                                    """If we first calculate the dot product of the first two vectors, <bookmark mark='ab'/> we get two, <bookmark mark='c'/> and two times c is this vector.""")) as tracker:
            self.play(*[FadeIn(u[k]) for k in range(5)], run_time=0.6)
            self.wait_until_bookmark("ab")
            # H1 de la quinta auditoría: el 2 nace solo (sin «c =», que daría (a·b)c = 2, un vector igual a un número)
            self.play(TransformFromCopy(VGroup(*u[0:5]), u[7]), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(u[5]), FadeIn(u[6]), run_time=0.3)
            self.play(TransformFromCopy(u[5], u[8]), run_time=0.4)
            self.play(FadeIn(u[9]), FadeIn(uno[1]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si calculamos primero el de b por c, <bookmark mark='bc'/> obtenemos tres, <bookmark mark='a'/> y el producto del vector 'a' por tres es este otro.<bookmark mark='v2'/>""",
                                    """If we first calculate the dot product of the last two vectors, <bookmark mark='bc'/> we get three, <bookmark mark='a'/> and the vector 'a' times three is this other vector.""")) as tracker:
            self.play(*[FadeIn(d_[k]) for k in range(1, 6)], run_time=0.6)
            self.wait_until_bookmark("bc")
            self.play(TransformFromCopy(VGroup(*d_[1:6]), d_[8]), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(FadeIn(d_[0]), FadeIn(d_[6]), run_time=0.3)
            self.play(TransformFromCopy(d_[0], d_[7]), run_time=0.4)
            self.play(FadeIn(d_[9]), FadeIn(dos[1]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los dos resultados <bookmark mark='n'/> son distintos.<bookmark mark='v3'/>""",
                                    """The two results <bookmark mark='n'/> are different.""")) as tracker:
            resalta(self, [uno[1], dos[1]], factor=1.2)
            self.wait_until_bookmark("n")
            self.play(FadeTransform(interroga, distinto), FadeIn(nota), run_time=0.6)
        self.wait(0.8)
        apaga(self, [uno[1], dos[1]], factor=1.2)
        
        # H6 (auditoría del 2026-12-02): la causa entera, sin «por eso»: el número multiplica después al vector que queda
        with self.voiceover(text=tr("""El producto punto toma dos vectores <bookmark mark='u'/> y devuelve un número, <bookmark mark='m'/> que después multiplica al vector que queda. <bookmark mark='p'/> Así pues, con tres vectores, <bookmark mark='q'/> los paréntesis no se pueden quitar: indican <bookmark mark='d'/> los dos vectores que se multiplican entre sí.""",
                                    """The dot product takes two vectors <bookmark mark='u'/> and returns a number, <bookmark mark='m'/> which then multiplies the remaining vector. <bookmark mark='p'/> So, with three vectors, <bookmark mark='q'/> the parentheses cannot be dropped: they show <bookmark mark='d'/> the two vectors that are multiplied together.""")) as tracker:
            self.wait_until_bookmark("u")
            resalta(self, [u[7], d_[8]], factor=1.4)
            self.wait_until_bookmark("m")
            apaga(self, [u[7], d_[8]], factor=1.4)
            resalta(self, [VGroup(u[7], u[8]), VGroup(d_[7], d_[8])], factor=1.15)
            self.wait_until_bookmark("p")
            apaga(self, [VGroup(u[7], u[8]), VGroup(d_[7], d_[8])], factor=1.15)
            for m_, col in ((u[8], COLOR_C), (d_[7], COLOR_A)):   # los vectores recuperan su color
                m_.set_color(col)
            # 2026-12-05: cada cosa en su palabra (marcas q, d injertadas): los paréntesis y, después, los dos vectores de dentro
            parentesis = [QA[0][0], QA[0][4], QB[0][1], QB[0][5]]
            self.wait_until_bookmark("q")
            self.play(*[Indicate(x, color=COLOR_ESCALAR, scale_factor=1.6) for x in parentesis], run_time=1.2)
            self.wait_until_bookmark("d")
            self.play(*[x.animate.scale(1.3) for x in (QA[0][1], QA[0][3], QB[0][2], QB[0][4])],
                      rate_func=there_and_back_with_pause, run_time=1.6)
        self.wait(1.2)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = VGroup(Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 40).tex,
                    Linea([VX, PUNTO, "(", VY, "+", VZ, ")", "=", VX, PUNTO, VY, "+", VX, PUNTO, VZ], 40).tex).arrange(RIGHT, buff=0.9)
        f2 = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")", "=", VX, PUNTO, "(", LAM, VZ, ")"], 40).tex
        f3 = Linea(["(", VA, PUNTO, VB, ")", VC, r"\neq", VA, "(", VB, PUNTO, VC, ")"], 40).tex
        rotulos = [tr("se distribuye en las sumas", "it distributes over sums"),
                   tr("un escalar se puede sacar de cualquiera de los dos vectores", "a scalar can be factored out of either vector"),
                   tr("con tres vectores, los paréntesis no se quitan", "with three vectors, the parentheses stay")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.2)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.65)   # H5: rótulos a 36 pt, repartidos
        # «lineal en sus dos argumentos» encima de las dos primeras filas, en horizontal (vertical no se lee en un móvil)
        lineal = Tex(tr("Lineal en sus dos argumentos", "Linear in both arguments"), font_size=36).set_color(COLOR_ESCALAR)
        VGroup(lineal, filas).arrange(DOWN, buff=0.4).move_to([0, -0.5, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto punto es lineal en sus dos argumentos: <bookmark mark='s'/> se distribuye en las sumas <bookmark mark='p'/> y podemos sacar un escalar de cualquiera de los dos vectores.""",
                                    """Let us sum up. The dot product is linear in both arguments: <bookmark mark='s'/> it distributes over sums <bookmark mark='p'/> and we can factor a scalar out of either of the two vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con tres vectores, los paréntesis no se pueden quitar: necesitamos saber qué vectores se multiplican entre sí.""",
                                    """With three vectors, the parentheses cannot be dropped: we need to know which vectors are multiplied together.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las combinaciones lineales de vectores.""",
                                    """In the next video we will look at linear combinations of vectors.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V02_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V02_E01_Compra(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VQ, VR, VP = r"\Vect{q}", r"\Vect{r}", r"\Vect{p}"
        q, r, qr, p = vector_col(Q_EJ, COLOR_A), vector_col(R_EJ, COLOR_C), vector_col(QR_EJ), vector_col(P_EJ, COLOR_B)
        nq, nr, nqr, np_ = con_nombre(VQ + "=", q), con_nombre(VR + "=", r), con_nombre(VQ + "+" + VR + "=", qr), con_nombre(VP + "=", p)
        nq[0].set_color(COLOR_A); nr[0].set_color(COLOR_C); np_[0].set_color(COLOR_B)
        nqr[0][0][0].set_color(COLOR_A); nqr[0][0][2].set_color(COLOR_C)
        fila = VGroup(nq, nr, nqr, np_).arrange(RIGHT, buff=0.42).move_to([1.05, 1.15, 0])
        ley = leyenda([tr("patatas (kilos)", "potatoes (kilos)"), tr("huevos (docenas)", "eggs (dozens)"), tr("aceite (litros)", "oil (litres)")],
                      q, nq.get_left()[0] - 0.25, font_size=32)
        rot = [Tex(t, font_size=32).set_color(c).next_to(v, UP, buff=0.22) for t, c, v in
               ((tr("sábado", "Saturday"), COLOR_A, q), (tr("domingo", "Sunday"), COLOR_C, r), (tr("precios (euros)", "prices (euros)"), COLOR_B, p))]
        for x in rot[1:]:
            x.align_to(rot[0], DOWN)
        
        
        def cuenta(trozos, y):
            m = MathTex(*trozos, tex_template=myTemplate, font_size=42).move_to([0, y, 0])
            for k, t in enumerate(trozos):
                m[k].set_color({VQ: COLOR_A, VR: COLOR_C, VP: COLOR_B}.get(t, WHITE))
            return m
        
        
        cq = cuenta([VQ, PUNTO, VP, "=", "15"], -1.0)
        cr = cuenta([VR, PUNTO, VP, "=", "8"], -1.75)
        cqr = cuenta(["(", VQ, "+", VR, ")", PUNTO, VP, "=", "23", "=", "15", "+", "8"], -2.6)
        for c_ in (cr, cqr):   # los iguales, en columna
            c_.shift((cq[3].get_x() - c_[3 if c_ is cr else 7].get_x())*RIGHT)
        c2q = cuenta(["(", "2", VQ, ")", PUNTO, VP, "=", "30", "=", "2", PUNTO, "15"], -1.75)
        c2q.shift((cq[3].get_x() - c2q[6].get_x())*RIGHT)
        # las dos igualdades con letras del cierre, juntas y con los iguales en columna (puente a la escena 2)
        LS = cuenta(["(", VQ, "+", VR, ")", PUNTO, VP, "=", VQ, PUNTO, VP, "+", VR, PUNTO, VP], -1.3)
        L2 = cuenta(["(", "2", VQ, ")", PUNTO, VP, "=", "2", "(", VQ, PUNTO, VP, ")"], -2.3)
        LS.shift((cq[3].get_x() - LS[7].get_x())*RIGHT); L2.shift((cq[3].get_x() - L2[6].get_x())*RIGHT)
        dosq = vector_col(DOS_Q, COLOR_A)
        ndosq = con_nombre(r"2" + VQ + "=", dosq); ndosq[0][0][1].set_color(COLOR_A)
        ndosq.move_to(nr).align_to(nr, LEFT)
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        # H5 de la cuarta auditoría (2026-12-04): sin voz, las cuentas no dicen que son costes; rótulo a la izquierda de la
        # columna de las cuentas, a la altura de la primera; entra con el primer coste y sale con las cuentas numéricas
        rot_coste = Tex(tr("coste (euros)", "cost (euros)"), font_size=32).set_color(GRAY_A)
        rot_coste.move_to([0, cq.get_y(), 0]).align_to([cqr.get_left()[0] - 0.45, 0, 0], RIGHT)
        
        with self.voiceover(text=tr("""En este vídeo veremos lo que ocurre al combinar el producto punto con la suma de vectores y con el producto por un escalar.""",
                                    """In this video we will see what happens when we combine the dot product with vector addition and with scalar multiplication.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        # (la primera locución es un trozo de la toma anterior, que acababa en «Los precios no cambian.»; 2026-12-02)
        with self.voiceover(text=tr("""Omega y sus amigos hacen la compra dos días seguidos. <bookmark mark='q'/> El sábado compran esta cesta, <bookmark mark='r'/> y el domingo, esta otra.""",
                                    """Omega and friends go shopping two days in a row. <bookmark mark='q'/> On Saturday they buy this basket, <bookmark mark='r'/> and on Sunday, this second basket.""")) as tracker:
            entra(self, om)
            self.wait_until_bookmark("q")
            self.play(FadeIn(ley), FadeIn(nq), FadeIn(rot[0]), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(nr), FadeIn(rot[1]), run_time=0.8)
        self.wait(0.3)
        
        # los precios fijos, dicho en la escena del ejemplo (Marcos, 2026-12-02): la escena 2 lo recuerda
        with self.voiceover(text=tr("""Los precios no cambian de un día para otro.<bookmark mark='v2'/>""",
                                    """The prices do not change from one day to the next.""")) as tracker:
            self.play(FadeIn(np_), FadeIn(rot[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""El coste de una compra es el producto punto de la cesta por los precios: cada cantidad se multiplica por su precio, y se suman los resultados. <bookmark mark='c1'/> El sábado gastan quince euros, <bookmark mark='c2'/> y el domingo, ocho.""",
                                    """The cost of a purchase is the dot product of the basket and the prices: each quantity is multiplied by its price, and the results are added. <bookmark mark='c1'/> On Saturday they spend fifteen euros, <bookmark mark='c2'/> and on Sunday, eight.""")) as tracker:
            self.wait_until_bookmark("c1")
            self.play(TransformFromCopy(nq[0][0][0], cq[0]), TransformFromCopy(np_[0][0][0], cq[2]), FadeIn(cq[1]), run_time=0.6)
            self.play(FadeIn(cq[3]), FadeIn(cq[4]), FadeIn(rot_coste), run_time=0.4)
            self.wait_until_bookmark("c2")
            self.play(TransformFromCopy(nr[0][0][0], cr[0]), TransformFromCopy(np_[0][0][0], cr[2]), FadeIn(cr[1]), run_time=0.6)
            self.play(FadeIn(cr[3]), FadeIn(cr[4]), run_time=0.4)
        self.wait(1.0)
        
        # la cesta total nace de las dos (cada componente, de las dos de su fila); su coste, de la suma y los precios
        with self.voiceover(text=tr("""Si hubieran comprado todo de una vez, <bookmark mark='s'/> la cesta sería la suma de las dos. <bookmark mark='t'/> Su coste sería veintitrés euros: <bookmark mark='u'/> lo mismo que la suma de los costes de las dos cestas.""",
                                    """If they had bought everything at once, <bookmark mark='s'/> the basket would be the sum of the two baskets. <bookmark mark='t'/> Its cost would be twenty-three euros: <bookmark mark='u'/> the same as the sum of the two costs.""")) as tracker:
            self.wait_until_bookmark("s")
            eq_, er_, eqr = q.get_entries(), r.get_entries(), qr.get_entries()
            self.play(FadeIn(nqr[0]), FadeIn(qr.get_brackets()),
                      *[TransformFromCopy(VGroup(eq_[k], er_[k]), eqr[k]) for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(*[FadeIn(cqr[k]) for k in range(7)], run_time=0.6)
            self.play(FadeIn(cqr[7]), FadeIn(cqr[8]), run_time=0.4)
            cambia(self, om, "alegria")
            self.wait_until_bookmark("u")
            self.play(FadeIn(cqr[9]), TransformFromCopy(cq[4], cqr[10]), FadeIn(cqr[11]), TransformFromCopy(cr[4], cqr[12]), run_time=0.8)
            cambia(self, om, "normal", mira=UL)   # la alegría dura un instante
        self.wait(1.0)
        
        # la cantinela de V14: en cada verbo, la operación que nombra. La voz dice de vez en cuando de qué cesta es el coste, no
        # «el coste» a secas (Marcos, 2026-12-01)
        with self.voiceover(text=tr("""Da igual <bookmark mark='a1'/> sumar primero las cestas y <bookmark mark='a2'/> calcular después el coste de la cesta total, que <bookmark mark='a3'/> calcular primero el coste de cada cesta y <bookmark mark='a4'/> sumar después los dos costes.""",
                                    """We can <bookmark mark='a1'/> add the baskets first and <bookmark mark='a2'/> then calculate the cost of the combined basket. Or we can <bookmark mark='a3'/> calculate the cost of each basket first and <bookmark mark='a4'/> then add the two costs. The result is the same.""")) as tracker:
            # en cada verbo, la expresión entera que nombra (revisión del 2026-12-02): q+r, (q+r)·p, q·p y r·p, 15+8
            cantinela(self, (("a1", [cqr[1:4]]), ("a2", [cqr[0:7]]), ("a3", [cq[0:3], cr[0:3]]), ("a4", [cqr[10:13]])))
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ahora, si el sábado <bookmark mark='d'/> compraran el doble de cada ingrediente, <bookmark mark='e'/> el coste de la cesta también sería el doble: treinta euros.""",
                                    """Now, if on Saturday <bookmark mark='d'/> they bought twice as much of each ingredient, <bookmark mark='e'/> the cost of the basket would also double: thirty euros.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[FadeOut(x) for x in (nr, rot[1], nqr, cr, cqr)], run_time=0.6)
            self.wait_until_bookmark("d")
            edq = dosq.get_entries()
            self.play(FadeIn(ndosq[0]), FadeIn(dosq.get_brackets()),
                      *[TransformFromCopy(q.get_entries()[k], edq[k]) for k in range(3)], run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(*[FadeIn(c2q[k]) for k in range(6)], run_time=0.6)
            self.play(FadeIn(c2q[6]), FadeIn(c2q[7]), run_time=0.4)
            self.play(FadeIn(c2q[8]), FadeIn(c2q[9]), FadeIn(c2q[10]), TransformFromCopy(cq[4], c2q[11]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Da igual <bookmark mark='b1'/> multiplicar primero la cesta por dos y <bookmark mark='b2'/> calcular después el coste de la nueva cesta, que <bookmark mark='b3'/> calcular primero el coste de la cesta del sábado y <bookmark mark='b4'/> multiplicarlo después por dos.""",
                                    """We can <bookmark mark='b1'/> multiply the basket by two first and <bookmark mark='b2'/> then calculate the cost of the new basket. Or we can <bookmark mark='b3'/> calculate the cost of Saturday's basket first and <bookmark mark='b4'/> then multiply that cost by two. The result is the same.""")) as tracker:
            # 2q, (2q)·p, q·p, 2·15
            cantinela(self, (("b1", [c2q[1:3]]), ("b2", [c2q[0:6]]), ("b3", [cq[0:3]]), ("b4", [c2q[9:12]])))
        self.wait(1.0)
        
        # «estas dos igualdades»: las dos, juntas y con letras. La de la suma vuelve (se retiró al empezar el doble) y la del
        # doble nace de su cuenta; las cuentas numéricas se retiran (revisión del 2026-12-02; nada de «vectores cualesquiera»)
        # «ilustra» con antecedente (Marcos, 2026-12-02): lo que el ejemplo ilustra son estas dos igualdades; el nombre
        # («lineal en el primer argumento») llega en la escena 2
        with self.voiceover(text=tr("""Este ejemplo ilustra que el producto punto cumple <bookmark mark='i'/> estas dos igualdades. <bookmark mark='e'/> Vamos a demostrar que se cumplen siempre.""",
                                    """This example illustrates that the dot product satisfies <bookmark mark='i'/> these two equalities. <bookmark mark='e'/> We are going to prove that they always hold.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(FadeOut(cq), FadeOut(rot_coste), *[FadeOut(c2q[k]) for k in range(7, 12)],
                      *[ReplacementTransform(c2q[k], L2[k]) for k in range(7)], FadeIn(L2[7:]), FadeIn(LS), run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(Create(marco(VGroup(LS, L2))), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_media()

class L02_V02_E02_Lineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        # H4 (auditoría del 2026-12-02): la escena abre con «Dos reglas» y la cabecera pasa a «Lineal en el primer argumento»
        # cuando la voz dice el nombre; sin rótulo debajo (repetía la cabecera)
        cabecera = Tex(tr("Dos reglas", "Two rules"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cab_lineal = Tex(tr("Lineal en el primer argumento", "Linear in the first argument"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        VQ, VR, VP = r"\Vect{q}", r"\Vect{r}", r"\Vect{p}"
        COLORES.update({VQ: {0: COLOR_A}, VR: {0: COLOR_C}, VP: {0: COLOR_B}})
        ES = Linea(["(", VQ, "+", VR, ")", PUNTO, VP, "=", VQ, PUNTO, VP, "+", VR, PUNTO, VP], 44)   # del ejemplo
        E2 = Linea(["(", "2", VQ, ")", PUNTO, VP, "=", "2", "(", VQ, PUNTO, VP, ")"], 44)
        GS = Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 44)    # generales
        GE = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")"], 44)
        for L, y in ((ES, 0.8), (GS, 0.8), (E2, -0.6), (GE, -0.6)):
            L.tex.move_to([0, y, 0])
        for a_, b_ in ((GS, ES), (E2, ES), (GE, ES)):   # los iguales en columna
            a_.tex.shift((ES.g[ES.ini[7]].get_x() - a_.g[a_.ini[7 if a_ is GS else 6]].get_x())*RIGHT)
        fijo = Tex(tr("el segundo vector, fijo", "the second vector fixed"), font_size=32).set_color(COLOR_B).next_to(E2.tex, DOWN, buff=0.6)
        fijo.set_x(0)
        lineal = Tex(tr("lineal en el primer argumento", "linear in the first argument"), font_size=36).set_color(COLOR_ESCALAR)
        lineal.next_to(fijo, DOWN, buff=0.45)
        
        
        def generaliza(escena, lo, ld, cambian):
            """lo pasa a ld: FadeTransform de los glifos que cambian (índices de trozo) y Transform del resto."""
            anims = []
            for t in range(len(lo.trozos)):
                for i, j in zip(lo(t), ld(t)):
                    anims.append(FadeTransform(lo.g[i], ld.g[j]) if t in cambian else Transform(lo.g[i], ld.g[j].copy()))
            escena.play(*anims, run_time=0.9)
            escena.remove(lo.tex, *lo.g); escena.add(ld.tex)
        
        
        # H1 de la cuarta auditoría (2026-12-04): la frase de 34 palabras, partida; «dice que» describe lo que se va a demostrar
        # (el «Vamos a demostrar» queda solo al final de la escena 1) y desplazar los paréntesis es la manera de sacar el escalar
        with self.voiceover(text=tr("""En el ejemplo, <bookmark mark='pp'/> los precios estaban fijos <bookmark mark='cc'/> y cambiaba la cesta. <bookmark mark='f'/> Dejemos fijo el segundo vector. <bookmark mark='s'/> La primera igualdad dice que el producto punto se distribuye en las sumas. <bookmark mark='p'/> La segunda, que es asociativo respecto al producto por un escalar: <bookmark mark='d'/> al desplazar los paréntesis, <bookmark mark='e'/> sacamos el escalar.<bookmark mark='v3'/>""",
                                    """In the example, <bookmark mark='pp'/> the prices were fixed <bookmark mark='cc'/> and the basket changed. <bookmark mark='f'/> Let us keep the second vector fixed. <bookmark mark='s'/> The first equality says that the dot product distributes over sums. <bookmark mark='p'/> The second equality says that it is associative with respect to scalar multiplication: <bookmark mark='d'/> by moving the parentheses, <bookmark mark='e'/> we factor out the scalar.""")) as tracker:
            # (Marcos, 2026-12-02) los precios se señalan mientras la voz dice que estaban fijos, y las cestas (la suma y la
            # doble) mientras dice que cambiaba la cesta; con el segundo vector fijo, las dos igualdades pasan a ser generales y
            # se señala z; cada regla se escenifica en su palabra
            ps = [ES.g[ES.ini[t]] for t in (6, 10, 14)] + [E2.g[E2.ini[t]] for t in (5, 11)]
            cestas = [ES.tex[0][0:5], E2.tex[0][0:4]]
            guarda_c = [m.copy() for m in cestas]
            self.play(Write(cabecera), FadeIn(ES.tex), FadeIn(E2.tex), run_time=1)
            self.wait_until_bookmark("pp")
            resalta(self, ps, color=COLOR_B, factor=1.3, run_time=0.25)
            self.wait_until_bookmark("cc")
            apaga(self, ps, color=COLOR_B, factor=1.3, run_time=0.2)
            self.play(*[m.animate.set_color(COLOR_ESCALAR).scale(1.12) for m in cestas], run_time=0.25)
            self.wait_until_bookmark("f")
            self.play(*[Transform(m, g) for m, g in zip(cestas, guarda_c)], run_time=0.25)
            self.play(*[FadeTransform(ES.g[i], GS.g[j]) if t in (1, 3, 6, 8, 10, 12, 14) else Transform(ES.g[i], GS.g[j].copy())
                        for t in range(len(ES.trozos)) for i, j in zip(ES(t), GS(t))],
                      *[FadeTransform(E2.g[i], GE.g[j]) if t in (1, 2, 5, 7, 9, 11) else Transform(E2.g[i], GE.g[j].copy())
                        for t in range(len(E2.trozos)) for i, j in zip(E2(t), GE(t))], run_time=0.9)
            self.remove(ES.tex, *ES.g, E2.tex, *E2.g); self.add(GS.tex, GE.tex)
            zs = [GS.g[GS.ini[t]] for t in (6, 10, 14)] + [GE.g[GE.ini[t]] for t in (5, 11)]
            self.play(FadeIn(fijo), *[z.animate.scale(1.3) for z in zs], run_time=0.25)
            self.wait_until_bookmark("s")
            self.play(*[z.animate.scale(1/1.3) for z in zs], run_time=0.2)
            rehace(self, GS, REPARTE)
            self.wait_until_bookmark("p")
            rehace(self, GE, SACA)
            self.wait_until_bookmark("d")
            # los paréntesis de (λx) viajan a su sitio en λ(x·z) y vuelven
            self.play(Transform(GE.g[GE.ini[0]], GE.g[GE.ini[8]].copy(), rate_func=there_and_back_with_pause),
                      Transform(GE.g[GE.ini[3]], GE.g[GE.ini[12]].copy(), rate_func=there_and_back_with_pause), run_time=2)
            self.wait_until_bookmark("e")
            resalta(self, [GE.g[GE.ini[7]]], factor=1.5)
        self.wait(0.8)
        apaga(self, [GE.g[GE.ini[7]]], color=COLOR_LAMBDA, factor=1.5)
        
        with self.voiceover(text=tr("""De una operación que cumple estas dos reglas se dice que es <bookmark mark='n'/> lineal en el primer argumento, <bookmark mark='v'/> es decir, en el vector de la izquierda.<bookmark mark='v2'/>""",
                                    """An operation that satisfies these two rules is said to be <bookmark mark='n'/> linear in the first argument, <bookmark mark='v'/> that is, in the vector on the left.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeTransform(cabecera, cab_lineal), run_time=0.6)
            self.wait_until_bookmark("v")
            # (x+y) y (λx), el vector de la izquierda de cada igualdad, en un recuadro blanco: sin cambiar sus colores, para
            # que no se confunda con el λ amarillo del otro lado (Marcos, 2026-12-02)
            cajas = [marco(GS.tex[0][0:5], color=WHITE), marco(GE.tex[0][0:4], color=WHITE)]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
        self.wait(1.2)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.3)
        
        self.pausa_media()

class L02_V02_E03_Escalar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Asociativo respecto al producto por un escalar", "Associative with respect to scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["punto", "producto"], [6])
        E = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")"], 42)
        E.tex.move_to([0, 1.0, 0])
        # cadena sin paréntesis donde no hacen falta (Marcos, 2026-12-06); la de seis líneas, en
        # tmp/L02-V02-LinealidadProductoPunto.antes_sin_parentesis_20261206.org
        A0 = Linea(["(", LAM, VX, ")", PUNTO, VZ])
        A1 = Linea(["=", PL0(1), zi(1), "+", CD, "+", PL0("n"), zi("n")])
        A2 = Linea(["=", LAM, xs(1), zi(1), "+", CD, "+", LAM, xs("n"), zi("n")])
        A3 = Linea(["=", LAM, BL, xs(1), zi(1), "+", CD, "+", xs("n"), zi("n"), BR])
        A4 = Linea(["=", LAM, "(", VX, PUNTO, VZ, ")"])
        cadena = [A0, A1, A2, A3, A4]
        coloca_cadena(cadena)
        # el segundo paso, en dos tiempos en la misma línea: primero λ(x|i) (desplazar los paréntesis), después λx_i
        A2a = Linea(["=", LAM, Xs(1), zi(1), "+", CD, "+", LAM, Xs("n"), zi("n")])
        A2a.tex.shift(A2.g[0].get_center() - A2a.g[0].get_center())
        A3.g[0].set_color(COLOR_REGLA)   # paso con números reales
        
        # A0 -> A1 (definición del producto punto): (λx) va a cada (λx)|i y z a cada z_i
        a01 = [A1(p, k) for p in (1, 6) for k in (4, 5)] + [A1(p, 1) for p in (2, 7)] + A1(3) + A1(4) + A1(5)
        m01 = [(A0.ini[t], A1(p, t)) for p in (1, 6) for t in range(4)] + [(A0.ini[5], A1(p, 0)) for p in (2, 7)]
        # A1 -> A2a (definición del producto por un escalar: desplazar los paréntesis)
        f12 = sum([igual_trozo(A1, o, A2a, d) for o, d in ((2, 3), (3, 4), (4, 5), (5, 6), (7, 9))], [])
        m12 = []
        for p, b in ((1, 1), (6, 7)):
            m12 += [(A1(p, 0), A2a(b + 1, 0)), (A1(p, 1), A2a(b, 0)), (A1(p, 2), A2a(b + 1, 1)), (A1(p, 3), A2a(b + 1, 4)),
                    (A1(p, 4), A2a(b + 1, 2)), (A1(p, 5), A2a(b + 1, 3))]
        # A2a -> A2, en la misma línea: (x|i) se funde en x_i
        p22 = [(0, 0)] + sum([igual_trozo(A2a, t, A2, t) for t in (1, 3, 4, 5, 6, 7, 9)], [])
        p22 += [(A2a(t, o), A2(t, d)) for t in (2, 8) for o, d in ((1, 0), (3, 1))]
        q22 = [A2a(t, k) for t in (2, 8) for k in (0, 2, 4)]
        # A2 -> A3 (distributiva: el escalar, factor común)
        f23 = sum([igual_trozo(A2, o, A3, d) for o, d in ((2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (8, 8), (9, 9))], [])
        m23 = [(A2(1, 0), A3(1, 0)), (A2(7, 0), A3(1, 0))]
        a23 = [A3(2, 0), A3(10, 0)]
        # A3 -> A4 (definición del producto punto, de derecha a izquierda)
        f34 = [(A3(1, 0), A4(1, 0)), (A3(2, 0), A4(2, 0)), (A3(10, 0), A4(6, 0))]
        m34 = [(A3(3, 0), A4(3, 0)), (A3(8, 0), A4(3, 0)), (A3(4, 0), A4(5, 0)), (A3(9, 0), A4(5, 0))]
        
        with self.voiceover(text=tr("""Empecemos por el escalar. <bookmark mark='e'/> Queremos demostrar que podemos sacarlo del producto punto.""",
                                    """Let us start with the scalar. <bookmark mark='e'/> We want to prove that we can factor it out of the dot product.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para demostrarlo contamos con las definiciones <bookmark mark='d1'/> del producto punto <bookmark mark='d2'/> y del producto de un vector por un escalar, y con una propiedad de los números reales: <bookmark mark='r6'/> la distributiva.""",
                                    """To prove it we can use the definitions <bookmark mark='d1'/> of the dot product <bookmark mark='d2'/> and of the product of a vector by a scalar, and one property of real numbers: <bookmark mark='r6'/> the distributive property.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            for marca, clave in (("d1", "punto"), ("d2", "producto"), ("r6", 6)):
                self.wait_until_bookmark(marca)
                self.play(panel.enciende(clave))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\lambda\Vect{x})\cdot\Vect{z}=\lambda(\Vect{x}\cdot\Vect{z})$.",
                                             r"Prove that $(\lambda\Vect{x})\cdot\Vect{z}=\lambda(\Vect{x}\cdot\Vect{z})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que podemos sacar el escalar del producto punto.",
                                                 "Pause the video and try to prove that we can factor the scalar out of the dot product."),
                               al_invitar=lambda: panel.pista("punto", "producto", 6))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Partimos del lado izquierdo. <bookmark mark='k'/> Por la definición del producto punto <bookmark mark='l1'/> podemos escribirlo como una suma de productos de componentes.""",
                                    """We start from the left-hand side. <bookmark mark='k'/> By the definition of the dot product <bookmark mark='l1'/> we can write it as a sum of products of components.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[i], A0.g[i]) for i in range(6)], run_time=1.0)
            entera(self, A0)
            self.wait_until_bookmark("k")
            paso(self, panel, ["punto"], A0, A1, [], m01, a01, marca="l1", t_moviles=1.2)
        self.wait(0.8)
        
        # cómo se escriben las componentes de cada vector (Marcos, 2026-12-06)
        with self.voiceover(text=tr("""El primer vector es el producto de un escalar por un vector, <bookmark mark='s'/> así que escribimos sus componentes con el selector; <bookmark mark='z'/> las del segundo, con subíndice.<bookmark mark='v2'/>""",
                                    """The first vector is a scalar times a vector, <bookmark mark='s'/> so we write its components with the selector, <bookmark mark='z'/> and the components of the second vector with a subscript.""")) as tracker:
            # H3 de la quinta auditoría: «es un producto» señala los dos (λx)
            prod_ = [A1.g[A1(p, k)] for p in (1, 6) for k in range(4)]
            for x in prod_:
                x.save_state()
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.2) for x in prod_], run_time=0.25)
            self.wait_until_bookmark("s")
            sel_ = [A1.g[A1(p, k)] for p in (1, 6) for k in (4, 5)]
            self.play(*[Restore(x) for x in prod_], *[x.animate.set_color(COLOR_ESCALAR).scale(1.4) for x in sel_], run_time=0.25)
            self.wait_until_bookmark("z")
            sub_ = [A1.g[A1(p, 1)] for p in (2, 7)]
            self.play(*[x.animate.set_color(WHITE).scale(1 / 1.4) for x in sel_], *[x.animate.set_color(COLOR_ESCALAR).scale(1.4) for x in sub_], run_time=0.25)
            self.wait(max(0.1, tracker.get_remaining_duration()))
            self.play(*[x.animate.set_color(WHITE).scale(1 / 1.4) for x in sub_], run_time=0.25)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la definición del producto de un vector por un escalar, <bookmark mark='l2'/> podemos desplazar los paréntesis, <bookmark mark='s'/> y ya podemos escribir esas componentes con subíndice.""",
                                    """By the definition of the product of a vector by a scalar, <bookmark mark='l2'/> we can move the parentheses, <bookmark mark='s'/> and now we can write those components with a subscript.""")) as tracker:
            paso(self, panel, ["producto"], A1, A2a, f12, m12, marca="l2", t_moviles=1.2, tenue=True)
            self.wait_until_bookmark("s")
            self.wait(0.7)   # H3 de la quinta auditoría: la línea con el selector se ve un poco más
            funde(self, A2a, A2, p22, q22)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El escalar multiplica a todos los sumandos, <bookmark mark='k'/> así que por la distributiva <bookmark mark='l4'/> podemos sacarlo como factor común.""",
                                    """The scalar multiplies every term, <bookmark mark='k'/> so by the distributive property <bookmark mark='l4'/> we can factor it out.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[Indicate(A2.g[A2(t, 0)], color=COLOR_ESCALAR, scale_factor=1.6) for t in (1, 7)], run_time=0.9)
            self.wait_until_bookmark("k")
            paso(self, panel, [6], A2, A3, f23, m23, a23, marca="l4", t_moviles=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto punto, <bookmark mark='l5'/> la suma entre paréntesis es el producto punto de x por z.""",
                                    """And by the definition of the dot product, <bookmark mark='l5'/> the sum in parentheses is the dot product of x and z.<bookmark mark='v3'/>""")) as tracker:
            paso(self, panel, ["punto"], A3, A4, f34, m34, [A4(4, 0)], marca="l5", t_moviles=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, el producto punto es asociativo respecto al producto por un escalar.""",
                                    """So the dot product is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Indicate(A0.tex, color=COLOR_ESCALAR), Indicate(A4.tex, color=COLOR_ESCALAR),
                      Create(marco(E.tex)), run_time=1.4)
        self.wait(1.0)
        
        self.pausa_media()

class L02_V02_E04_Suma(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas", "Distributive over addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en el primer argumento", "Linear in the first argument"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        panel = Panel(self, ["punto", "suma"], [1, 2, 5, 6])
        E = Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 42)
        E.tex.move_to([0, 0.35, 0])   # bajo el panel: la columna de los números reales tiene cuatro propiedades
        B0 = Linea(["(", VX, "+", VY, ")", PUNTO, VZ])
        B1 = Linea(["=", PXY0(1), zi(1), "+", CD, "+", PXY0("n"), zi("n")])
        B2 = Linea(["=", BL, xs(1), "+", ys(1), BR, zi(1), "+", CD, "+", BL, xs("n"), "+", ys("n"), BR, zi("n")])
        B3 = Linea(["=", xs(1), zi(1), "+", ys(1), zi(1), "+", CD, "+", xs("n"), zi("n"), "+", ys("n"), zi("n")])
        B4 = Linea(["=", BL, xs(1), zi(1), "+", CD, "+", xs("n"), zi("n"), BR, "+", BL, ys(1), zi(1), "+", CD, "+", ys("n"), zi("n"), BR])
        B5 = Linea(["=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ])
        cadena = [B0, B1, B2, B3, B4, B5]
        coloca_cadena(cadena, y_sup=-0.35, salto=0.62)
        # el segundo paso, en dos tiempos en la misma línea: primero (x|i + y|i) (distribuir el selector), después (x_i + y_i)
        B2a = Linea(["=", BL, xb(1), "+", yb(1), BR, zi(1), "+", CD, "+", BL, xb("n"), "+", yb("n"), BR, zi("n")])
        B2a.tex.shift(B2.g[0].get_center() - B2a.g[0].get_center())
        for L in (B3, B4):
            L.g[0].set_color(COLOR_REGLA)   # pasos con números reales
        
        # B0 -> B1 (definición del producto punto): (x+y) va a cada (x+y)|i y z a cada z_i
        m01 = [(B0.ini[t], B1(p, t)) for p in (1, 6) for t in range(5)] + [(B0.ini[6], B1(p, 0)) for p in (2, 7)]
        a01 = [B1(p, k) for p in (1, 6) for k in (5, 6)] + [B1(p, 1) for p in (2, 7)] + B1(3) + B1(4) + B1(5)
        # B1 -> B2a (definición de suma: distribuir el selector; la barra y el índice viajan a los dos sumandos)
        f12 = sum([igual_trozo(B1, o, B2a, d) for o, d in ((2, 6), (3, 7), (4, 8), (5, 9), (7, 15))], [])
        m12 = []
        for p, b in ((1, 1), (6, 10)):
            m12 += [(B1(p, 0), B2a(b, 0)), (B1(p, 1), B2a(b + 1, 0)), (B1(p, 2), B2a(b + 2, 0)), (B1(p, 3), B2a(b + 3, 0)),
                    (B1(p, 5), B2a(b + 1, 1)), (B1(p, 5), B2a(b + 3, 1)), (B1(p, 6), B2a(b + 1, 2)), (B1(p, 6), B2a(b + 3, 2)),
                    (B1(p, 4), B2a(b + 4, 0))]
        # B2a -> B2, en la misma línea: x|i e y|i se funden en x_i e y_i
        p22 = [(0, 0)] + sum([igual_trozo(B2a, t, B2, t) for t in (1, 3, 5, 6, 7, 8, 9, 10, 12, 14, 15)], [])
        p22 += [(B2a(t, o), B2(t, d)) for t in (2, 4, 11, 13) for o, d in ((0, 0), (2, 1))]
        q22 = [B2a(t, 1) for t in (2, 4, 11, 13)]
        # B2 -> B3 (conmutativa del producto y distributiva: la componente de z se reparte; los paréntesis no bajan)
        f23 = sum([igual_trozo(B2, o, B3, d) for o, d in ((7, 6), (8, 7), (9, 8))], [])
        m23, a23 = [[], []], [[], []]
        for g, (b2, b3) in enumerate(((1, 1), (10, 9))):
            m23[g] += igual_trozo(B2, b2 + 5, B3, b3 + 1) + igual_trozo(B2, b2 + 5, B3, b3 + 4)
            m23[g] += igual_trozo(B2, b2 + 1, B3, b3) + [(B2(b2 + 2, 0), B3(b3 + 2, 0))] + igual_trozo(B2, b2 + 3, B3, b3 + 3)
        # B3 -> B4 (conmutativa y asociativa de la suma): primero viajan los sumandos de x y después los de y
        m34x = sum([igual_trozo(B3, o, B4, d) for o, d in ((1, 2), (2, 3), (9, 7), (10, 8), (7, 5))], [])
        m34x += [(B3(6, 0), B4(4, 0)), (B3(8, 0), B4(6, 0))]
        m34y = sum([igual_trozo(B3, o, B4, d) for o, d in ((4, 12), (5, 13), (12, 17), (13, 18), (7, 15))], [])
        m34y += [(B3(3, 0), B4(14, 0)), (B3(11, 0), B4(16, 0))]
        a34 = [B4(10, 0), B4(1, 0), B4(9, 0), B4(11, 0), B4(19, 0)]
        # B4 -> B5 (definición del producto punto, de derecha a izquierda)
        m45 = [(B4(2, 0), B5(1, 0)), (B4(7, 0), B5(1, 0)), (B4(3, 0), B5(3, 0)), (B4(8, 0), B5(3, 0)), (B4(10, 0), B5(4, 0)),
               (B4(12, 0), B5(5, 0)), (B4(17, 0), B5(5, 0)), (B4(13, 0), B5(7, 0)), (B4(18, 0), B5(7, 0))]
        a45 = [B5(2, 0), B5(6, 0)]
        # al final vuelven las dos reglas de la escena 2, con su nombre
        GS = Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 44)
        GE = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")"], 44)
        GS.tex.move_to([0, 0.6, 0]); GE.tex.move_to([0, -0.7, 0])
        GE.tex.shift((GS.g[GS.ini[7]].get_x() - GE.g[GE.ini[6]].get_x())*RIGHT)
        lineal = Tex(tr("lineal en el primer argumento", "linear in the first argument"), font_size=36).set_color(COLOR_ESCALAR)
        lineal.next_to(GE.tex, DOWN, buff=0.7).set_x(0)
        
        with self.voiceover(text=tr("""Ahora, la suma de vectores. <bookmark mark='e'/> Queremos demostrar que el producto punto <bookmark mark='r'/> se distribuye en ella.<bookmark mark='v2'/>""",
                                    """Next, the sum of two vectors. <bookmark mark='e'/> We want to prove that the dot product <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE)   # la regla se escenifica en el enunciado (Marcos, 2026-12-02)
        self.wait(0.8)
        
        # las cuatro propiedades de los números reales, una tras otra y sin nombrarlas (la voz las cuenta)
        with self.voiceover(text=tr("""Esta vez contamos con las definiciones <bookmark mark='d1'/> del producto punto <bookmark mark='d2'/> y de la suma de vectores, <bookmark mark='r'/> y con cuatro propiedades de los números reales.""",
                                    """This time we can use the definitions <bookmark mark='d1'/> of the dot product <bookmark mark='d2'/> and of vector addition, <bookmark mark='r'/> and four properties of real numbers.""")) as tracker:
            self.play(FadeIn(panel.todo), run_time=0.8)
            for marca, clave in (("d1", "punto"), ("d2", "suma")):
                self.wait_until_bookmark(marca)
                self.play(panel.enciende(clave))
            self.wait_until_bookmark("r")
            for clave in (1, 2, 5, 6):
                self.play(panel.enciende(clave, run_time=0.35))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $(\Vect{x}+\Vect{y})\cdot\Vect{z}=\Vect{x}\cdot\Vect{z}+\Vect{y}\cdot\Vect{z}$.",
                                             r"Prove that $(\Vect{x}+\Vect{y})\cdot\Vect{z}=\Vect{x}\cdot\Vect{z}+\Vect{y}\cdot\Vect{z}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto punto se distribuye en la suma de vectores.<bookmark mark='v2'/>",
                                                 "Pause the video and try to prove that the dot product distributes over vector addition."),
                               al_invitar=lambda: panel.pista("punto", "suma", 1, 2, 5, 6))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Como antes, por la definición del producto punto <bookmark mark='l1'/> escribimos el lado izquierdo como una suma de productos de componentes.""",
                                    """As before, by the definition of the dot product <bookmark mark='l1'/> we write the left-hand side as a sum of products of components.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[i], B0.g[i]) for i in range(7)], run_time=1.0)
            entera(self, B0)
            paso(self, panel, ["punto"], B0, B1, [], m01, a01, marca="l1", t_moviles=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición de la suma de vectores <bookmark mark='l2'/> podemos distribuir el selector, <bookmark mark='s'/> y escribimos esas componentes con subíndice.<bookmark mark='v2'/>""",
                                    """By the definition of vector addition <bookmark mark='l2'/> we can distribute the selector, <bookmark mark='s'/> and we write those components with a subscript.""")) as tracker:
            paso(self, panel, ["suma"], B1, B2a, f12, m12, marca="l2", t_moviles=1.2, tenue=True)   # H2 de la quinta auditoría
            self.wait_until_bookmark("s")
            funde(self, B2a, B2, p22, q22)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya todo son números reales. <bookmark mark='k'/> Como da igual el orden de los factores, por la distributiva <bookmark mark='l3'/> podemos repartir el segundo factor en cada sumando.""",
                                    """Now all the terms are real numbers. <bookmark mark='k'/> Since the order of the factors does not matter, by the distributive property <bookmark mark='l3'/> we can distribute the second factor in each term.""")) as tracker:
            self.wait_until_bookmark("k")
            paso(self, panel, [5, 6], B2, B3, f23, m23[0], a23[0], marca="l3", t_moviles=1.2, moviles2=m23[1], aparecen2=a23[1])
        self.wait(0.8)
        
        # qué hay que mirar en la reagrupación (Marcos, 2026-12-02): los productos de x con z, y los de y con z; las letras,
        # escritas con su nombre («equis», «íes», «zetas»), que con la letra suelta Tristan no las articulaba bien
        with self.voiceover(text=tr("""Por las propiedades conmutativa y asociativa de la suma <bookmark mark='l4'/> podemos reagrupar los productos: <bookmark mark='lx'/> por un lado, los de las equis con las zetas, <bookmark mark='ly'/> y por otro, los de las íes con las zetas.<bookmark mark='v3'/>""",
                                    """By the commutative and associative properties of addition <bookmark mark='l4'/> we can regroup the terms: <bookmark mark='lx'/> first, the terms with x, <bookmark mark='ly'/> and then, the terms with y.<bookmark mark='v2'/>""")) as tracker:
            paso(self, panel, [1, 2], B3, B4, [], m34x, a34, marca="lx", t_moviles=1.2, moviles2=m34y, marca2="ly")
        self.wait(1.8)   # el paso más difícil de ver: un segundo más de respiro
        
        with self.voiceover(text=tr("""Y por la definición del producto punto, <bookmark mark='l5'/> cada una de esas sumas es un producto punto.""",
                                    """And by the definition of the dot product, <bookmark mark='l5'/> each of those sums is a dot product.""")) as tracker:
            paso(self, panel, ["punto"], B4, B5, [], m45, a45, marca="l5", t_moviles=1.2)
        self.wait(1.0)
        
        # (la primera frase es un trozo de la toma «Así pues, ... Es lineal en el primer argumento.», tirada v3, 2026-12-02)
        with self.voiceover(text=tr("""Así pues, el producto punto se distribuye en la suma.""",
                                    """Therefore, the dot product distributes over the sum.""")) as tracker:
            self.play(Indicate(B0.tex, color=COLOR_ESCALAR), Indicate(B5.tex, color=COLOR_ESCALAR),
                      Create(marco(E.tex)), run_time=1.4)
        self.wait(0.8)
        
        # transición (Marcos, 2026-12-02): las dos reglas juntas, cada una en su palabra, y la conclusión que las reúne
        # H4 de la cuarta auditoría (2026-12-04): sin repetir los nombres de las dos reglas (la frase anterior acaba de decir
        # «se distribuye en la suma»); las dos igualdades entran una tras otra en «las dos reglas»
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas en el primer vector. <bookmark mark='l'/> Por tanto, el producto punto es lineal en el primer argumento.<bookmark mark='v2'/>""",
                                    """We have now proved <bookmark mark='a'/> both rules for the first vector. <bookmark mark='l'/> So the dot product is linear in the first argument.""")) as tracker:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
            self.wait_until_bookmark("a")
            self.play(FadeIn(GE.tex), run_time=0.5)
            self.play(FadeIn(GS.tex), run_time=0.5)
            self.wait_until_bookmark("l")   # la cabecera pasa a decir lo que se acaba de concluir
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)   # sin rótulo debajo (H4)
        self.wait(0.6)   # transición a la escena 5 algo más corta (Marcos, 2026-12-02)
        
        self.pausa_media()

class L02_V02_E05_SegundoArgumento(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Lineal en el segundo argumento", "Linear in the second argument"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        SIM = Linea([VX, PUNTO, VY, "=", VY, PUNTO, VX], 42)
        SIM.tex.move_to([0, 2.2, 0])
        C = Linea([VX, PUNTO, "(", LAM, VZ, ")",  "=",  "(", LAM, VZ, ")", PUNTO, VX,  "=",  LAM, "(", VZ, PUNTO, VX, ")",
                   "=",  LAM, "(", VX, PUNTO, VZ, ")"], 42)
        D = Linea([VX, PUNTO, "(", VY, "+", VZ, ")",  "=",  "(", VY, "+", VZ, ")", PUNTO, VX,  "=",  VY, PUNTO, VX, "+", VZ, PUNTO, VX,
                   "=",  VX, PUNTO, VY, "+", VX, PUNTO, VZ], 42)
        C.tex.move_to([0, 0.95, 0]); D.tex.move_to([0, -0.85, 0])
        # todos los trozos de SIM, C y D son de un glifo: L.ini[t] es el glifo del trozo t. Bajo cada igual, de dónde sale el paso
        ARRIBA, ABAJO = 0.9, -0.9   # arcos de los intercambios (hacia la derecha: positivo por encima)
        
        
        def rotulos(L, iguales, centro):
            rs = [Tex(t, font_size=32).set_color(c) for t, c in ((tr("simetría", "symmetry"), COLOR_REGLA), (centro, COLOR_ESCALAR),
                                                                 (tr("simetría", "symmetry"), COLOR_REGLA))]
            for r_, t in zip(rs, iguales):
                r_.next_to(L.g[L.ini[t]], DOWN, buff=0.4)
            return rs
        
        
        rot_c = rotulos(C, (6, 13, 20), tr("sacar el escalar", "factor out"))
        rot_d = rotulos(D, (7, 15, 23), tr("se distribuye", "distributes"))
        F = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")", "=", VX, PUNTO, "(", LAM, VZ, ")"], 44)
        F.tex.move_to([0, -2.75, 0])
        
        # transición (Marcos, 2026-12-02): qué se va a ver y por qué
        # H4 de la cuarta auditoría (2026-12-04): una sola locución («...a su simetría. El producto punto es simétrico: ...»
        # decía lo mismo dos veces); x·y entra en «su simetría» y los vectores se cruzan en «da igual»
        with self.voiceover(text=tr("""Veamos ahora el segundo argumento. <bookmark mark='t'/> El producto punto también es lineal en él, <bookmark mark='m'/> y esto se debe a su simetría: <bookmark mark='s'/> da igual cuál de los dos vectores va primero.""",
                                    """Now let us look at the second argument. <bookmark mark='t'/> The dot product is also linear in the second argument, <bookmark mark='m'/> and this follows from the symmetry of the dot product: <bookmark mark='s'/> it does not matter which of the two vectors comes first.<bookmark mark='v2'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("t")   # H1: el escalar y la suma, ahora en el segundo vector, ya en su sitio
            self.play(*[FadeIn(C.g[i]) for t in range(6) for i in C(t)], *[FadeIn(D.g[i]) for t in range(7) for i in D(t)], run_time=0.8)
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(SIM.g[SIM.ini[t]]) for t in range(3)], run_time=0.6)
            # los dos vectores se cruzan
            nace_l(self, SIM, SIM, [(SIM.ini[1], SIM.ini[5])], [(SIM.ini[0], SIM.ini[6]), (SIM.ini[2], SIM.ini[4])],
                   tramo=(3, 6), marca="s", t_moviles=1.1, arco={SIM.ini[0]: ARRIBA, SIM.ini[2]: ABAJO})
            entera(self, SIM)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Si el escalar está en el segundo vector, <bookmark mark='s1'/> por la simetría podemos intercambiar los dos vectores. <bookmark mark='s2'/> Ahora el escalar está en el primero, así que podemos sacarlo. <bookmark mark='s3'/> Y por la simetría otra vez, los vectores vuelven a su sitio.""",
                                    """If the scalar is in the second vector, <bookmark mark='s1'/> by symmetry we can interchange the two vectors. <bookmark mark='s2'/> Now the scalar is in the first vector, so we can factor it out. <bookmark mark='s3'/> And by symmetry again, we put the vectors back in their places.""")) as tracker:
            # simetría: (λz) y x cambian de sitio
            nace_l(self, C, C, [], [(C.ini[2 + k], C.ini[7 + k]) for k in range(4)] + [(C.ini[1], C.ini[11]), (C.ini[0], C.ini[12])],
                   tramo=(6, 12), marca="s1", extra=[FadeIn(rot_c[0])], t_moviles=1.1,
                   arco={C.ini[0]: ARRIBA, **{C.ini[2 + k]: ABAJO for k in range(4)}})
            # sacar el escalar: el «(» pasa detrás del escalar y el «)» detrás de x
            nace_l(self, C, C, [], [(C.ini[7], C.ini[15]), (C.ini[8], C.ini[14]), (C.ini[9], C.ini[16]), (C.ini[10], C.ini[19]),
                                   (C.ini[11], C.ini[17]), (C.ini[12], C.ini[18])],
                   tramo=(13, 19), marca="s2", extra=[FadeIn(rot_c[1])], t_moviles=1.1)
            # simetría: z y x cambian de sitio dentro de los paréntesis
            nace_l(self, C, C, [(C.ini[14], C.ini[21]), (C.ini[15], C.ini[22]), (C.ini[17], C.ini[24]), (C.ini[19], C.ini[26])],
                   [(C.ini[16], C.ini[25]), (C.ini[18], C.ini[23])], tramo=(20, 26), marca="s3", extra=[FadeIn(rot_c[2])], t_moviles=1.0,
                   arco={C.ini[16]: ARRIBA, C.ini[18]: ABAJO})
            entera(self, C)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Con la suma hacemos lo mismo: <bookmark mark='s1'/> intercambiamos los vectores, <bookmark mark='s2'/> distribuimos el producto punto en la suma, <bookmark mark='s3'/> e intercambiamos otra vez.""",
                                    """We do the same with the sum: <bookmark mark='s1'/> we interchange the vectors, <bookmark mark='s2'/> distribute the dot product over the sum, <bookmark mark='s3'/> and interchange them again.""")) as tracker:
            # simetría: (y+z) pasa delante y x detrás
            nace_l(self, D, D, [], [(D.ini[2 + k], D.ini[8 + k]) for k in range(5)] + [(D.ini[1], D.ini[13]), (D.ini[0], D.ini[14])],
                   tramo=(7, 14), marca="s1", extra=[FadeIn(rot_d[0])], t_moviles=1.1,
                   arco={D.ini[0]: ARRIBA, **{D.ini[2 + k]: ABAJO for k in range(5)}})
            # se distribuye en la suma: el punto y x viajan a los dos sumandos
            nace_l(self, D, D, [], [(D.ini[9], D.ini[16]), (D.ini[11], D.ini[20]), (D.ini[10], D.ini[19]), (D.ini[13], D.ini[17]),
                                   (D.ini[13], D.ini[21]), (D.ini[14], D.ini[18]), (D.ini[14], D.ini[22])],
                   tramo=(15, 22), marca="s2", extra=[FadeIn(rot_d[1])], t_moviles=1.1)
            # simetría en cada sumando
            nace_l(self, D, D, [(D.ini[19], D.ini[27])],
                   [(D.ini[16], D.ini[26]), (D.ini[17], D.ini[25]), (D.ini[18], D.ini[24]),
                    (D.ini[20], D.ini[30]), (D.ini[21], D.ini[29]), (D.ini[22], D.ini[28])],
                   tramo=(23, 30), marca="s3", extra=[FadeIn(rot_d[2])], t_moviles=1.0,
                   arco={D.ini[16]: ARRIBA, D.ini[18]: ABAJO, D.ini[20]: ARRIBA, D.ini[22]: ABAJO})
            entera(self, D)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, el producto punto es lineal en sus dos argumentos. <bookmark mark='e'/> En particular, podemos sacar un escalar de cualquiera de los dos vectores.""",
                                    """So the dot product is linear in both arguments. <bookmark mark='e'/> In particular, we can factor a scalar out of either vector.""")) as tracker:
            self.wait_until_bookmark("e")
            # λ(x·z) y x·(λz) vienen de la primera fila; (λx)·z, de la escena 3
            self.play(FadeIn(F.g[F.ini[6]]), *[TransformFromCopy(C.g[C.ini[20 + k]], F.g[F.ini[6 + k]]) for k in range(1, 7)],
                      FadeIn(F.g[F.ini[13]]), *[TransformFromCopy(C.g[C.ini[k]], F.g[F.ini[14 + k]]) for k in range(6)], run_time=0.9)
            self.play(*[FadeIn(F.g[F.ini[t]]) for t in range(6)], run_time=0.8)
            entera(self, F)
        self.wait(1.0)
        # H2 de la cuarta auditoría (2026-12-04): en el silencio, se retira lo que ya ha cumplido y F sube al centro, para
        # que la línea del escalar a la derecha nazca debajo con aire, a 44 pt y lejos de los subtítulos
        self.play(FadeOut(SIM.tex), FadeOut(C.tex), FadeOut(D.tex), *[FadeOut(r_) for r_ in rot_c + rot_d],
                  F.tex.animate.move_to([0, 0.6, 0]), run_time=0.8)
        
        # el escalar a la derecha del segundo vector (encargo del 2026-12-02, primera aplicación del convenio de L01-V15,
        # bλ = λb): x·(λz) se copia debajo, λ pasa al otro lado de z y, al desplazar los paréntesis, nace (x·z)λ.
        # Sin cadena ni panel: no es una propiedad nueva. Una MathTex por estado: S1 = x·(λz) y S3 = x·(zλ) = (x·z)λ
        S1 = Linea([VX, PUNTO, "(", LAM, VZ, ")"], 44)
        S3 = Linea([VX, PUNTO, "(", VZ, LAM, ")", "=", "(", VX, PUNTO, VZ, ")", LAM], 44)
        S3.tex.move_to([0, -0.6, 0])   # F ya está en su sitio final (y = 0,6): 1,2 por debajo
        S3.tex.shift((F.g[F.ini[14]].get_left()[0] - S3.g[S3.ini[0]].get_left()[0])*RIGHT)   # bajo x·(λz)
        S1.tex.shift(S3.g[S3.ini[0]].get_center() - S1.g[S1.ini[0]].get_center())
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado del vector. <bookmark mark='d'/> Si lo escribimos a la derecha del segundo vector, <bookmark mark='p'/> basta desplazar los paréntesis.""",
                                    """Remember that the scalar may be written on either side of the vector. <bookmark mark='d'/> If we write it on the right of the second vector, <bookmark mark='p'/> we only need to move the parentheses.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[TransformFromCopy(F.g[F.ini[14 + k]], S1.g[S1.ini[k]]) for k in range(6)], run_time=0.9)
            self.wait_until_bookmark("d")
            # λ pasa al otro lado de z (por encima) y z ocupa su sitio; x, el punto y los paréntesis se ajustan a S3
            self.play(*[ReplacementTransform(S1.g[S1.ini[o]], S3.g[S3.ini[d]], path_arc=(0.9 if o == 3 else 0))
                        for o, d in ((0, 0), (1, 1), (2, 2), (3, 4), (4, 3), (5, 5))], run_time=0.9)
            self.wait_until_bookmark("p")
            # (x·z)λ: los paréntesis viajan desde su sitio a la izquierda y lo demás se copia
            self.play(FadeIn(S3.g[S3.ini[6]]),
                      *[TransformFromCopy(S3.g[S3.ini[o]], S3.g[S3.ini[d]]) for o, d in ((0, 8), (1, 9), (3, 10), (4, 12))],
                      *[TransformFromCopy(S3.g[S3.ini[o]], S3.g[S3.ini[d]], path_arc=-0.6) for o, d in ((2, 7), (5, 11))],
                      run_time=1.2)
            entera(self, S3)
        self.wait(1.2)
        self.play(FadeOut(S3.tex), run_time=0.4)   # la escena 6 arranca con la línea de antes
        
        self.pausa_media()

class L02_V02_E06_TresVectores(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Tres vectores", "Three vectors"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")", "=", VX, PUNTO, "(", LAM, VZ, ")"], 44)
        F.tex.move_to([0, 2.15, 0])
        QA = Linea(["(", VA, PUNTO, VB, ")", VC], 44).tex
        QB = Linea([VA, "(", VB, PUNTO, VC, ")"], 44).tex
        interroga = icono("pregunta", alto=0.55)
        Q = VGroup(QA, interroga, QB).arrange(RIGHT, buff=0.45).move_to([0, 2.15, 0])
        distinto = MathTex(r"\neq", font_size=52).move_to(interroga)
        nota = Tex(tr("en general", "in general"), font_size=32).set_color(GRAY_A).next_to(Q, RIGHT, buff=0.5)
        a, b, c = vector_col(A3_EJ, COLOR_A), vector_col(B3_EJ, COLOR_B), vector_col(C3_EJ, COLOR_C)
        na, nb, nc = con_nombre(VA + "=", a), con_nombre(VB + "=", b), con_nombre(VC + "=", c)
        for n_, col in ((na, COLOR_A), (nb, COLOR_B), (nc, COLOR_C)):
            n_[0].set_color(col)
        VGroup(na, nb, nc).arrange(RIGHT, buff=1.4).move_to([0, 0.55, 0])
        COL = {VA: COLOR_A, VB: COLOR_B, VC: COLOR_C}
        
        
        def cuenta(trozos, resultado, y):
            m = MathTex(*trozos, tex_template=myTemplate, font_size=44)
            for k, t in enumerate(trozos):
                m[k].set_color(COL.get(t, WHITE))
            v = vector_col(resultado, escala=0.8)   # H3 de la cuarta auditoría: al tamaño de los datos
            return VGroup(m, v).arrange(RIGHT, buff=0.2).move_to([0, y, 0])
        
        
        uno = cuenta(["(", VA, PUNTO, VB, ")", VC, "=", "2", VC, "="], [0, 2], -1.25)
        dos = cuenta([VA, "(", VB, PUNTO, VC, ")", "=", VA, "3", "="], [3, 0], -2.75)
        dos.shift((uno[0][6].get_x() - dos[0][6].get_x())*RIGHT)   # los iguales, en columna
        u, d_ = uno[0], dos[0]
        
        with self.voiceover(text=tr("""Con un escalar, <bookmark mark='d'/> los paréntesis se pueden desplazar. <bookmark mark='t'/> Con un tercer vector en el lugar del escalar, no.""",
                                    """With a scalar, <bookmark mark='d'/> the parentheses can be moved. <bookmark mark='t'/> With a third vector in place of the scalar, they cannot.""")) as tracker:
            self.play(Write(cabecera), FadeIn(F.tex), run_time=1)
            self.wait_until_bookmark("d")
            self.play(Transform(F.g[F.ini[0]], F.g[F.ini[8]].copy(), rate_func=there_and_back_with_pause),
                      Transform(F.g[F.ini[3]], F.g[F.ini[12]].copy(), rate_func=there_and_back_with_pause), run_time=2)
            self.wait_until_bookmark("t")
            self.play(FadeOut(F.tex), FadeIn(QA), FadeIn(QB), run_time=0.8)
            self.play(FadeIn(interroga, scale=0.5), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Tomemos estos tres vectores.""",
                                    """Take these three vectors.""")) as tracker:
            self.play(FadeIn(na), FadeIn(nb), FadeIn(nc), run_time=0.8)
        self.wait(0.6)
        
        # tiradas v2 de las dos frases (la 'a' salía corta en la primera tirada; 2026-12-02)
        with self.voiceover(text=tr("""Si calculamos primero el producto punto del vector 'a' por b, <bookmark mark='ab'/> obtenemos dos, <bookmark mark='c'/> y dos por c es este vector.<bookmark mark='v2'/>""",
                                    """If we first calculate the dot product of the first two vectors, <bookmark mark='ab'/> we get two, <bookmark mark='c'/> and two times c is this vector.""")) as tracker:
            self.play(*[FadeIn(u[k]) for k in range(5)], run_time=0.6)
            self.wait_until_bookmark("ab")
            # H1 de la quinta auditoría: el 2 nace solo (sin «c =», que daría (a·b)c = 2, un vector igual a un número)
            self.play(TransformFromCopy(VGroup(*u[0:5]), u[7]), run_time=0.7)
            self.wait_until_bookmark("c")
            self.play(FadeIn(u[5]), FadeIn(u[6]), run_time=0.3)
            self.play(TransformFromCopy(u[5], u[8]), run_time=0.4)
            self.play(FadeIn(u[9]), FadeIn(uno[1]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Si calculamos primero el de b por c, <bookmark mark='bc'/> obtenemos tres, <bookmark mark='a'/> y el producto del vector 'a' por tres es este otro.<bookmark mark='v2'/>""",
                                    """If we first calculate the dot product of the last two vectors, <bookmark mark='bc'/> we get three, <bookmark mark='a'/> and the vector 'a' times three is this other vector.""")) as tracker:
            self.play(*[FadeIn(d_[k]) for k in range(1, 6)], run_time=0.6)
            self.wait_until_bookmark("bc")
            self.play(TransformFromCopy(VGroup(*d_[1:6]), d_[8]), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(FadeIn(d_[0]), FadeIn(d_[6]), run_time=0.3)
            self.play(TransformFromCopy(d_[0], d_[7]), run_time=0.4)
            self.play(FadeIn(d_[9]), FadeIn(dos[1]), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los dos resultados <bookmark mark='n'/> son distintos.<bookmark mark='v3'/>""",
                                    """The two results <bookmark mark='n'/> are different.""")) as tracker:
            resalta(self, [uno[1], dos[1]], factor=1.2)
            self.wait_until_bookmark("n")
            self.play(FadeTransform(interroga, distinto), FadeIn(nota), run_time=0.6)
        self.wait(0.8)
        apaga(self, [uno[1], dos[1]], factor=1.2)
        
        # H6 (auditoría del 2026-12-02): la causa entera, sin «por eso»: el número multiplica después al vector que queda
        with self.voiceover(text=tr("""El producto punto toma dos vectores <bookmark mark='u'/> y devuelve un número, <bookmark mark='m'/> que después multiplica al vector que queda. <bookmark mark='p'/> Así pues, con tres vectores, <bookmark mark='q'/> los paréntesis no se pueden quitar: indican <bookmark mark='d'/> los dos vectores que se multiplican entre sí.""",
                                    """The dot product takes two vectors <bookmark mark='u'/> and returns a number, <bookmark mark='m'/> which then multiplies the remaining vector. <bookmark mark='p'/> So, with three vectors, <bookmark mark='q'/> the parentheses cannot be dropped: they show <bookmark mark='d'/> the two vectors that are multiplied together.""")) as tracker:
            self.wait_until_bookmark("u")
            resalta(self, [u[7], d_[8]], factor=1.4)
            self.wait_until_bookmark("m")
            apaga(self, [u[7], d_[8]], factor=1.4)
            resalta(self, [VGroup(u[7], u[8]), VGroup(d_[7], d_[8])], factor=1.15)
            self.wait_until_bookmark("p")
            apaga(self, [VGroup(u[7], u[8]), VGroup(d_[7], d_[8])], factor=1.15)
            for m_, col in ((u[8], COLOR_C), (d_[7], COLOR_A)):   # los vectores recuperan su color
                m_.set_color(col)
            # 2026-12-05: cada cosa en su palabra (marcas q, d injertadas): los paréntesis y, después, los dos vectores de dentro
            parentesis = [QA[0][0], QA[0][4], QB[0][1], QB[0][5]]
            self.wait_until_bookmark("q")
            self.play(*[Indicate(x, color=COLOR_ESCALAR, scale_factor=1.6) for x in parentesis], run_time=1.2)
            self.wait_until_bookmark("d")
            self.play(*[x.animate.scale(1.3) for x in (QA[0][1], QA[0][3], QB[0][2], QB[0][4])],
                      rate_func=there_and_back_with_pause, run_time=1.6)
        self.wait(1.2)
        
        self.pausa_media()

class L02_V02_E07_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = VGroup(Linea(["(", VX, "+", VY, ")", PUNTO, VZ, "=", VX, PUNTO, VZ, "+", VY, PUNTO, VZ], 40).tex,
                    Linea([VX, PUNTO, "(", VY, "+", VZ, ")", "=", VX, PUNTO, VY, "+", VX, PUNTO, VZ], 40).tex).arrange(RIGHT, buff=0.9)
        f2 = Linea(["(", LAM, VX, ")", PUNTO, VZ, "=", LAM, "(", VX, PUNTO, VZ, ")", "=", VX, PUNTO, "(", LAM, VZ, ")"], 40).tex
        f3 = Linea(["(", VA, PUNTO, VB, ")", VC, r"\neq", VA, "(", VB, PUNTO, VC, ")"], 40).tex
        rotulos = [tr("se distribuye en las sumas", "it distributes over sums"),
                   tr("un escalar se puede sacar de cualquiera de los dos vectores", "a scalar can be factored out of either vector"),
                   tr("con tres vectores, los paréntesis no se quitan", "with three vectors, the parentheses stay")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.2)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.65)   # H5: rótulos a 36 pt, repartidos
        # «lineal en sus dos argumentos» encima de las dos primeras filas, en horizontal (vertical no se lee en un móvil)
        lineal = Tex(tr("Lineal en sus dos argumentos", "Linear in both arguments"), font_size=36).set_color(COLOR_ESCALAR)
        VGroup(lineal, filas).arrange(DOWN, buff=0.4).move_to([0, -0.5, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto punto es lineal en sus dos argumentos: <bookmark mark='s'/> se distribuye en las sumas <bookmark mark='p'/> y podemos sacar un escalar de cualquiera de los dos vectores.""",
                                    """Let us sum up. The dot product is linear in both arguments: <bookmark mark='s'/> it distributes over sums <bookmark mark='p'/> and we can factor a scalar out of either of the two vectors.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con tres vectores, los paréntesis no se pueden quitar: necesitamos saber qué vectores se multiplican entre sí.""",
                                    """With three vectors, the parentheses cannot be dropped: we need to know which vectors are multiplied together.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las combinaciones lineales de vectores.""",
                                    """In the next video we will look at linear combinations of vectors.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
