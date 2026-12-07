from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matriz por vector: linealidad", "Matrix times vector: linearity")

T_EJ = [2, 1, 3]    # una ración de tortilla: patatas, huevos, cucharadas de aceite (V03, V05, V06)
E_EJ = [1, 1, 2]    # una ración de ensalada campera
B_EJ = [2, 3]       # raciones del sábado
C_EJ = [1, 1]       # raciones del domingo


def por_R(v):
    """La matriz de recetas por un vector de raciones."""
    return [t*v[0] + e*v[1] for t, e in zip(T_EJ, E_EJ)]


BC_EJ = [x + y for x, y in zip(B_EJ, C_EJ)]      # (3, 4)
DOS_B = [2*x for x in B_EJ]                      # (4, 6)
RB, RC, RBC, R2B = por_R(B_EJ), por_R(C_EJ), por_R(BC_EJ), por_R(DOS_B)   # (7,5,12), (3,2,5), (10,7,17), (14,10,24)
MES = [2*x + 3*y for x, y in zip(B_EJ, C_EJ)]    # (7, 9): dos cenas como la del sábado y tres como la del domingo
RMES = por_R(MES)                                # (23, 16, 39)
assert RBC == [x + y for x, y in zip(RB, RC)] and R2B == [2*x for x in RB] and RMES == [2*x + 3*y for x, y in zip(RB, RC)]
COLOR_LAMBDA = COLOR_ESCALAR
COLOR_M = COLOR_B   # la matriz, que está fija (como el vector fijo de L02-V02)


def vector_col(valores, color=WHITE, escala=0.8):
    """Un vector numérico en vertical, entre paréntesis, con sus componentes accesibles."""
    v = IntegerMatrix([[x] for x in valores], v_buff=0.62, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, color=WHITE, escala=0.8, h_buff=0.95):
    """Una matriz numérica dada por sus columnas, entre corchetes."""
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=0.62, h_buff=h_buff, left_bracket="[", right_bracket="]")
    m.get_entries().set_color(color)
    return m.scale(escala)


def con_nombre(tex, mob, font_size=48):
    return VGroup(MathTex(tex, tex_template=myTemplate, font_size=font_size), mob).arrange(RIGHT, buff=0.2)


def leyenda(rotulos, entradas, x_der, font_size=32):
    """Rótulos alineados a la derecha en x_der, cada uno a la altura de su componente (entradas)."""
    filas = VGroup(*[Tex(r, font_size=font_size) for r in rotulos])
    for f, e in zip(filas, entradas):
        f.move_to([x_der - f.width/2, e.get_y(), 0])
    return filas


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


def coef(k, font_size=48):
    return tx(str(k), COLOR_ESCALAR, font_size)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.12):
    """Las piezas en fila; entre la pieza k y la k+1 poco espacio si k está en pegados."""
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:
        p.set_y(piezas[0].get_y())
    return g


CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")   # suena al subir un contador

# trozos de las fórmulas (glifos contados con una imagen numerada, 2026-12-07)
MA, MB, MR, VB, VC, LAM, PUNTO, CD = r"\Mat{A}", r"\Mat{B}", r"\Mat{R}", r"\Vect{b}", r"\Vect{c}", r"\lambda", r"\cdot", r"\cdots"
VK = r"{\Vect{c}}"                                               # el vector de coeficientes de la escena 5 (amarillo)
BL, BR = r"\big(", r"\big)"                                      # paréntesis de fuera
FI = r"\VectFpE{A}{i}"                                           # ( i | A ): 5 glifos
FIs = r"\VectFpE*{A}{i}"                                         # el mismo, con paréntesis pequeños (dentro de otros)
def LI(v): return rf"\elemLp{{\MV{{A}}{{{v}}}}}{{i}}"            # i | ( A v ): 6 glifos
P0 = r"\elemL{\big(\Mat{A}(\Vect{b}+\Vect{c})\big)}{i}"          # i | ( A ( b + c ) ): 10 glifos
P4 = r"\elemLp{\MV{A}{b}+\MV{A}{c}}{i}"                          # i | ( A b + A c ): 9 glifos
Q0 = r"\elemL{\big(\Mat{A}(\lambda\Vect{b})\big)}{i}"            # i | ( A ( λ b ) ): 9 glifos
Q3 = r"\lambda\big(\elemLp*{\MV{A}{b}}{i}\big)"                  # λ ( i | ( A b ) ): 9 glifos
Q4 = r"\elemL{\big(\lambda(\MV{A}{b})\big)}{i}"                  # i | ( λ ( A b ) ): 9 glifos
C1 = r"\Mat{A}\big(\VectC{B}{1}c_1+\cdots+\VectC{B}{n}c_n\big)"  # A ( B | 1 c 1 + ... + B | n c n ): 18 glifos
def C2(j): return rf"\Mat{{A}}\big(\VectC{{B}}{{{j}}}c_{j}\big)"         # A ( B | j c j ): 8 glifos
def C3(j): return rf"\big(\Mat{{A}}\VectCpE*{{B}}{{{j}}}\big)c_{j}"      # ( A ( B | j ) ) c j: 10 glifos
C4 = r"\begin{bmatrix}\Mat{A}\VectCpE*{B}{1};&\cdots&\Mat{A}\VectCpE*{B}{n};\end{bmatrix}\Vect{c}"   # [ A ( B | 1 ) ; ... A ( B | n ) ; ] c: 20 glifos

# color de cada glifo de cada trozo, por papel (como en L02-V02): la matriz, fija, naranja; b azul; c verde; el escalar
# y los coeficientes, amarillo
COLORES = {MA: {0: COLOR_M}, MR: {0: COLOR_M}, VB: {0: COLOR_A}, VC: {0: COLOR_C}, LAM: {0: COLOR_LAMBDA}, "2": {0: COLOR_LAMBDA},
           VK: {0: COLOR_ESCALAR}, FI: {3: COLOR_M}, FIs: {3: COLOR_M}, LI("b"): {3: COLOR_M, 4: COLOR_A}, LI("c"): {3: COLOR_M, 4: COLOR_C},
           P0: {3: COLOR_M, 5: COLOR_A, 7: COLOR_C}, P4: {3: COLOR_M, 4: COLOR_A, 6: COLOR_M, 7: COLOR_C},
           Q0: {3: COLOR_M, 5: COLOR_LAMBDA, 6: COLOR_A}, Q3: {0: COLOR_LAMBDA, 5: COLOR_M, 6: COLOR_A},
           Q4: {3: COLOR_LAMBDA, 5: COLOR_M, 6: COLOR_A},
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
    escena.play(*extra, *[FadeIn(ld.g[j]) for j in ([] if tenue else igual)],
                *[TransformFromCopy(lo.g[i], ld.g[j]) for i, j in fijos], run_time=t_fijos)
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


PIEZAS = {"filas":      r"\elemLp{\MV{A}{b}}{i}=\VectFpE{A}{i}\cdot\Vect{b}",
          "punto_suma": r"\Vect{x}\cdot(\Vect{y}+\Vect{z})=\Vect{x}\cdot\Vect{y}+\Vect{x}\cdot\Vect{z}",
          "punto_esc":  r"\Vect{x}\cdot(\lambda\Vect{z})=\lambda(\Vect{x}\cdot\Vect{z})",
          "suma":       r"\elemLp{\Vect{x}+\Vect{y}}{i}=\eleVL{x}{i}+\eleVL{y}{i}",
          "producto":   r"\elemLp{\lambda\Vect{x}}{i}=\lambda\eleVLpE{x}{i}"}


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

    def senala(self, clave):
        return Indicate(self.piezas[clave], color=COLOR_RESULTADO, scale_factor=1.12)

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


def paso(escena, panel, claves, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, t_moviles=1.1, tenue=False):
    """Un paso con panel (orden de V06): la pieza parpadea mientras se copia lo que no cambia, en la marca viaja lo
    que el paso mueve y, con la línea completa, suben los contadores con la campanita."""
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, extra=[panel.senala(c) for c in claves],
           t_moviles=t_moviles, tenue=tenue)
    entera(escena, ld)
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


# los dos enunciados, por trozos de un glifo
def ley_suma(m=MA, font_size=44):       # A ( b + c ) = A b + A c
    return Linea([m, "(", VB, "+", VC, ")", "=", m, VB, "+", m, VC], font_size)


def ley_escalar(m=MA, k=LAM, font_size=44):   # A ( λ b ) = λ ( A b )
    return Linea([m, "(", k, VB, ")", "=", k, "(", m, VB, ")"], font_size)


REPARTE = [(0, 7), (2, 8), (3, 9), (0, 10), (4, 11)]   # A(b+c) = Ab + Ac: la matriz viaja a los dos sumandos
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
        R = matriz([T_EJ, E_EJ], COLOR_M, h_buff=1.5)
        nR = con_nombre(MR + "=", R); nR[0].set_color(COLOR_M)
        b, c, bc, dosb = vector_col(B_EJ, COLOR_A), vector_col(C_EJ, COLOR_C), vector_col(BC_EJ), vector_col(DOS_B, COLOR_A)
        nb, nc, nbc = con_nombre(VB + "=", b), con_nombre(VC + "=", c), con_nombre(VB + "+" + VC + "=", bc)
        ndosb = con_nombre("2" + VB + "=", dosb)
        nb[0].set_color(COLOR_A); nc[0].set_color(COLOR_C)
        nbc[0][0][0].set_color(COLOR_A); nbc[0][0][2].set_color(COLOR_C)
        ndosb[0][0][0].set_color(COLOR_LAMBDA); ndosb[0][0][1].set_color(COLOR_A)
        arriba = VGroup(nR, nb, nc, nbc).arrange(RIGHT, buff=0.5)
        ley = leyenda([tr("patatas", "potatoes"), tr("huevos", "eggs"), tr("aceite (cucharadas)", "oil (tablespoons)")],
                      R.get_columns()[0], nR.get_left()[0] - 0.25)
        todo = VGroup(ley, arriba)
        esc = min(1, 13.0/todo.width)
        todo.scale(esc).move_to([-0.2, 1.0, 0])
        ndosb.scale(esc).move_to(nc).align_to(nc, LEFT)
        # cada receta, con sus paréntesis de vector, en el sitio que ocupa en la matriz
        pars = []
        for col in R.get_columns():
            v = vector_col([0, 0, 0]); v.scale(col.height/v.get_entries().height)
            v.shift(col.get_center() - v.get_entries().get_center())
            pars.append(v.get_brackets())
        rot_t = Tex(tr("tortilla", "Spanish tortilla"), font_size=32).next_to(R.get_columns()[0], UP, buff=0.3)
        rot_e = Tex(tr("ensalada campera", "potato salad"), font_size=32).next_to(R.get_columns()[1], UP, buff=0.3)
        rot_t.set_y(R.get_top()[1] + 0.3); rot_e.set_y(rot_t.get_y() + 0.45)
        por_r = Tex(tr("por ración", "per serving"), font_size=32).next_to(R, DOWN, buff=0.25)
        rot_b = Tex(tr("sábado", "Saturday"), font_size=32).set_color(COLOR_A).next_to(b, UP, buff=0.25)
        rot_c = Tex(tr("domingo", "Sunday"), font_size=32).set_color(COLOR_C).next_to(c, UP, buff=0.25)
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        COL = {MR: COLOR_M, VB: COLOR_A, VC: COLOR_C, "2": COLOR_LAMBDA}
        
        
        def letras(*trozos, font_size=44):
            m = MathTex(*trozos, tex_template=myTemplate, font_size=font_size)
            for k, t in enumerate(trozos):
                m[k].set_color(COL.get(t, WHITE))
            return m
        
        
        E7 = 0.7   # escala de los vectores de ingredientes
        # fila de arriba: R b = (7, 5, 12) y R c = (3, 2, 5); fila de abajo: R(b + c) = (10, 7, 17) = (7, 5, 12) + (3, 2, 5)
        F1 = [letras(MR, VB), tx("="), vector_col(RB, escala=E7)]
        F2 = [letras(MR, VC), tx("="), vector_col(RC, escala=E7)]
        fila(F1); fila(F2)
        VGroup(VGroup(*F1), VGroup(*F2)).arrange(RIGHT, buff=1.3).move_to([-0.3, -1.3, 0])
        rot_ing = Tex(tr("ingredientes", "ingredients"), font_size=32).set_color(GRAY_A).next_to(F1[0], LEFT, buff=0.5)
        FS = [letras(MR, "(", VB, "+", VC, ")"), tx("="), vector_col(RBC, escala=E7), tx("="), vector_col(RB, escala=E7), tx("+"),
              vector_col(RC, escala=E7)]
        fila(FS); VGroup(*FS).move_to([-1.0, -2.95, 0])
        # el doble: R(2b) = (14, 10, 24) = 2 (7, 5, 12)
        F2B = [letras(MR, "(", "2", VB, ")"), tx("="), vector_col(R2B, escala=E7), tx("="), coef(2), vector_col(RB, escala=E7)]
        fila(F2B, pegados=(4,)); VGroup(*F2B).move_to([-1.0, -2.95, 0])
        # las dos igualdades con letras del cierre (puente a la escena 2), con los iguales en columna
        LS, L2 = ley_suma(MR), ley_escalar(MR, "2")
        LS.tex.move_to([-0.6, -1.5, 0]); L2.tex.move_to([-0.6, -2.6, 0])
        L2.tex.shift((LS.g[LS.ini[6]].get_x() - L2.g[L2.ini[5]].get_x())*RIGHT)
        
        # en el arranque, las dos expresiones que el vídeo estudia, cada una en su palabra
        A1, A2 = Linea([MA, "(", VB, "+", VC, ")"], 56), Linea([MA, "(", LAM, VB, ")"], 56)
        VGroup(A1.tex, A2.tex).arrange(RIGHT, buff=2.0).move_to([0, 0.3, 0])
        with self.voiceover(text=tr("""En este vídeo veremos lo que ocurre al combinar el producto de una matriz por un vector <bookmark mark='s'/> con la suma de vectores <bookmark mark='p'/> y con el producto por un escalar.""",
                                    """In this video we will see what happens when we combine the product of a matrix and a vector <bookmark mark='s'/> with vector addition <bookmark mark='p'/> and with scalar multiplication.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            entra(self, om)
            self.wait_until_bookmark("s")
            self.play(FadeIn(A1.tex), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(A2.tex), run_time=0.6)
        self.wait(0.8)   # respiro tras el arranque
        self.play(FadeOut(A1.tex), FadeOut(A2.tex), run_time=0.5)
        
        # la misma locución que en L02-V03 y L02-V05, palabra por palabra (reutiliza su toma)
        with self.voiceover(text=tr("""Omega y sus amigos preparan una cena con dos platos: <bookmark mark='t'/> tortilla de patatas <bookmark mark='e'/> y ensalada campera. <bookmark mark='v'/> Cada receta es un vector, con la cantidad de cada ingrediente <bookmark mark='r'/> para una ración.<bookmark mark='v2'/>""",
                                    """Omega and friends are cooking a dinner with two dishes: <bookmark mark='t'/> Spanish tortilla <bookmark mark='e'/> and potato salad. <bookmark mark='v'/> Each recipe is a vector, with the quantity of each ingredient <bookmark mark='r'/> for one serving.""")) as tracker:
            cambia(self, om, "alegria")   # se alegra de la cena al nombrarla
            self.wait_until_bookmark("t")
            self.play(FadeIn(R.get_columns()[0]), FadeIn(pars[0]), FadeIn(rot_t), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(R.get_columns()[1]), FadeIn(pars[1]), FadeIn(rot_e), run_time=0.8)
            self.wait_until_bookmark("v")
            cambia(self, om, "normal", mira=UL)
            self.play(FadeIn(ley), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(por_r), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos recetas son <bookmark mark='m'/> las columnas de esta matriz.""",
                                    """The two recipes are <bookmark mark='m'/> the columns of this matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            # los paréntesis de fuera pasan a ser los corchetes; los de dentro se van
            self.play(FadeOut(pars[0][1]), FadeOut(pars[1][0]), ReplacementTransform(pars[0][0], R.get_brackets()[0]),
                      ReplacementTransform(pars[1][1], R.get_brackets()[1]), FadeIn(nR[0]), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El sábado preparan <bookmark mark='b'/> dos raciones de tortilla y tres de ensalada, <bookmark mark='c'/> y el domingo, una ración de cada plato.""",
                                    """On Saturday they make <bookmark mark='b'/> two servings of tortilla and three of salad, <bookmark mark='c'/> and on Sunday, one serving of each dish.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(nb), FadeIn(rot_b), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nc), FadeIn(rot_c), run_time=0.8)
        self.wait(0.8)
        
        # la definición del producto, recordada en una frase (V05): cada columna con su componente, por parejas
        with self.voiceover(text=tr("""Los ingredientes de una cena son el producto de la matriz por el vector de raciones: <bookmark mark='p'/> cada receta se multiplica <bookmark mark='q'/> por su número de raciones, y se suman los resultados.""",
                                    """The ingredients for a dinner are the product of the matrix and the vector of servings: <bookmark mark='p'/> each recipe is multiplied <bookmark mark='q'/> by its number of servings, and the results are added.""")) as tracker:
            self.wait_until_bookmark("p")
            cajas = [marco(R.get_columns()[0]), marco(b.get_entries()[0])]
            self.play(*[Create(x) for x in cajas], run_time=0.4)
            self.wait_until_bookmark("q")
            nuevas = [marco(R.get_columns()[1]), marco(b.get_entries()[1])]
            self.play(*[FadeOut(x) for x in cajas], *[Create(x) for x in nuevas], run_time=0.4)
            self.wait(1.0)
            self.play(*[FadeOut(x) for x in nuevas], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El sábado necesitan estos ingredientes, <bookmark mark='c'/> y el domingo, estos otros.""",
                                    """On Saturday they need these ingredients, <bookmark mark='c'/> and on Sunday, these other ingredients.""")) as tracker:
            self.play(TransformFromCopy(nR[0][0][0], F1[0][0]), TransformFromCopy(nb[0][0][0], F1[0][1]), FadeIn(F1[1]), run_time=0.6)
            self.play(FadeIn(F1[2]), FadeIn(rot_ing), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(nR[0][0][0], F2[0][0]), TransformFromCopy(nc[0][0][0], F2[0][1]), FadeIn(F2[1]), run_time=0.6)
            self.play(FadeIn(F2[2]), run_time=0.5)
        self.wait(1.0)
        
        # la cena total: el vector de raciones nace de los dos; sus ingredientes, de los de cada cena
        with self.voiceover(text=tr("""Si prepararan las dos cenas de una vez, <bookmark mark='s'/> el vector de raciones sería la suma de los dos. <bookmark mark='t'/> Necesitarían estos ingredientes: <bookmark mark='u'/> los mismos que al sumar los de las dos cenas.""",
                                    """If they made both dinners at once, <bookmark mark='s'/> the vector of servings would be the sum of the two vectors. <bookmark mark='t'/> They would need these ingredients: <bookmark mark='u'/> the same as the sum of the ingredients for the two dinners.""")) as tracker:
            self.wait_until_bookmark("s")
            eb, ec, ebc = b.get_entries(), c.get_entries(), bc.get_entries()
            self.play(FadeIn(nbc[0]), FadeIn(bc.get_brackets()),
                      *[TransformFromCopy(VGroup(eb[k], ec[k]), ebc[k]) for k in range(2)], run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(FS[0]), run_time=0.6)
            self.play(FadeIn(FS[1]), FadeIn(FS[2]), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(FS[3]), TransformFromCopy(F1[2], FS[4]), FadeIn(FS[5]), TransformFromCopy(F2[2], FS[6]), run_time=0.9)
        self.wait(1.0)
        
        # la cantinela de V14 y L02-V02: en cada verbo, la expresión que nombra
        with self.voiceover(text=tr("""Da igual <bookmark mark='a1'/> sumar primero las raciones y <bookmark mark='a2'/> calcular después los ingredientes, que <bookmark mark='a3'/> calcular primero los ingredientes de cada cena y <bookmark mark='a4'/> sumarlos después.<bookmark mark='v2'/>""",
                                    """We can <bookmark mark='a1'/> add the servings first and <bookmark mark='a2'/> then calculate the ingredients. Or we can <bookmark mark='a3'/> calculate the ingredients for each dinner first and <bookmark mark='a4'/> then add them. The result is the same.""")) as tracker:
            cantinela(self, (("a1", [FS[0][2:5]]), ("a2", [FS[0]]), ("a3", [F1[0], F2[0]]), ("a4", [VGroup(FS[4], FS[5], FS[6])])))
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ahora, si el sábado <bookmark mark='d'/> prepararan el doble de raciones de cada plato, <bookmark mark='e'/> necesitarían el doble de cada ingrediente.""",
                                    """Now, if on Saturday <bookmark mark='d'/> they made twice as many servings of each dish, <bookmark mark='e'/> they would need twice as much of each ingredient.""")) as tracker:
            self.play(*[FadeOut(x) for x in (nc, rot_c, nbc, *F2, *FS)], run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(ndosb[0]), FadeIn(dosb.get_brackets()),
                      *[TransformFromCopy(b.get_entries()[k], dosb.get_entries()[k]) for k in range(2)], run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(F2B[0]), run_time=0.5)
            self.play(FadeIn(F2B[1]), FadeIn(F2B[2]), run_time=0.5)
            self.play(FadeIn(F2B[3]), FadeIn(F2B[4]), TransformFromCopy(F1[2], F2B[5]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Da igual <bookmark mark='b1'/> multiplicar primero las raciones por dos y <bookmark mark='b2'/> calcular después los ingredientes, que <bookmark mark='b3'/> calcular primero los ingredientes y <bookmark mark='b4'/> multiplicarlos después por dos.""",
                                    """We can <bookmark mark='b1'/> multiply the servings by two first and <bookmark mark='b2'/> then calculate the ingredients. Or we can <bookmark mark='b3'/> calculate the ingredients first and <bookmark mark='b4'/> then multiply them by two. The result is the same.""")) as tracker:
            cantinela(self, (("b1", [F2B[0][2:4]]), ("b2", [F2B[0]]), ("b3", [F1[0]]), ("b4", [VGroup(F2B[4], F2B[5])])))
        self.wait(1.0)
        
        # «estas dos igualdades»: las dos, juntas y con letras; las cuentas numéricas se retiran
        with self.voiceover(text=tr("""Este ejemplo ilustra que el producto de una matriz por un vector cumple <bookmark mark='i'/> estas dos igualdades. <bookmark mark='e'/> Son dos reglas generales, que vamos a demostrar.""",
                                    """This example illustrates that the product of a matrix and a vector satisfies <bookmark mark='i'/> these two equalities. <bookmark mark='e'/> They are two general rules, and we are going to prove them.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(*[FadeOut(x) for x in (*F1, *F2B, rot_ing)], run_time=0.5)
            self.play(FadeIn(LS.tex), FadeIn(L2.tex), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(Create(marco(VGroup(LS.tex, L2.tex))), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Dos reglas", "Two rules"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cab_lineal = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES, E2 = ley_suma(MR), ley_escalar(MR, "2")     # del ejemplo
        GS, GE = ley_suma(), ley_escalar()              # generales
        for L, y in ((ES, 1.1), (GS, 1.1), (E2, -0.2), (GE, -0.2)):
            L.tex.move_to([0, y, 0])
        for a_ in (GS, E2, GE):   # los iguales en columna
            a_.tex.shift((ES.g[ES.ini[6]].get_x() - a_.g[a_.ini[6 if a_ is GS else 5]].get_x())*RIGHT)
        fijo = Tex(tr("la matriz, fija", "the matrix fixed"), font_size=32).set_color(COLOR_M).next_to(E2.tex, DOWN, buff=0.6).set_x(0)
        ORD = tx(r"\Mat{A}\in\R[m\times n],\quad\Vect{b},\,\Vect{c}\in\R[n]", font_size=36).next_to(fijo, DOWN, buff=0.45)
        
        with self.voiceover(text=tr("""En el ejemplo, <bookmark mark='pp'/> la matriz de recetas estaba fija <bookmark mark='cc'/> y cambiaba el vector de raciones. <bookmark mark='f'/> Dejemos fija la matriz. <bookmark mark='s'/> La primera igualdad dice que el producto de una matriz por un vector se distribuye en las sumas de vectores. <bookmark mark='p'/> La segunda, que es asociativo respecto al producto por un escalar: <bookmark mark='e'/> podemos sacar el escalar.<bookmark mark='v3'/>""",
                                    """In the example, <bookmark mark='pp'/> the matrix of recipes was fixed <bookmark mark='cc'/> and the vector of servings changed. <bookmark mark='f'/> Let us keep the matrix fixed. <bookmark mark='s'/> The first equality says that the product of a matrix and a vector distributes over sums of vectors. <bookmark mark='p'/> The second equality says that it is associative with respect to scalar multiplication: <bookmark mark='e'/> we can factor out the scalar.""")) as tracker:
            ms = [ES.g[ES.ini[t]] for t in (0, 7, 10)] + [E2.g[E2.ini[t]] for t in (0, 8)]
            vecs = [ES.tex[0][1:6], E2.tex[0][1:5]]
            guarda = [m.copy() for m in vecs]
            self.play(Write(cabecera), FadeIn(ES.tex), FadeIn(E2.tex), run_time=1)
            self.wait_until_bookmark("pp")
            resalta(self, ms, color=COLOR_M, factor=1.3, run_time=0.25)
            self.wait_until_bookmark("cc")
            apaga(self, ms, color=COLOR_M, factor=1.3, run_time=0.2)
            self.play(*[m.animate.set_color(COLOR_ESCALAR).scale(1.12) for m in vecs], run_time=0.25)
            self.wait_until_bookmark("f")
            self.play(*[Transform(m, g) for m, g in zip(vecs, guarda)], run_time=0.25)
            # las dos igualdades pasan a generales: solo cambian la matriz y el escalar
            self.play(*[FadeTransform(ES.g[i], GS.g[j]) if t in (0, 7, 10) else Transform(ES.g[i], GS.g[j].copy())
                        for t in range(len(ES.trozos)) for i, j in zip(ES(t), GS(t))],
                      *[FadeTransform(E2.g[i], GE.g[j]) if t in (0, 2, 6, 8) else Transform(E2.g[i], GE.g[j].copy())
                        for t in range(len(E2.trozos)) for i, j in zip(E2(t), GE(t))], run_time=0.9)
            self.remove(ES.tex, *ES.g, E2.tex, *E2.g); self.add(GS.tex, GE.tex)
            As = [GS.g[GS.ini[t]] for t in (0, 7, 10)] + [GE.g[GE.ini[t]] for t in (0, 8)]
            self.play(FadeIn(fijo), FadeIn(ORD), *[z.animate.scale(1.3) for z in As], run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(*[z.animate.scale(1/1.3) for z in As], run_time=0.2)
            rehace(self, GS, REPARTE)
            self.wait_until_bookmark("p")
            rehace(self, GE, SACA)
            self.wait_until_bookmark("e")
            resalta(self, [GE.g[GE.ini[6]]], factor=1.5)
        self.wait(0.8)
        apaga(self, [GE.g[GE.ini[6]]], color=COLOR_LAMBDA, factor=1.5)
        
        with self.voiceover(text=tr("""De una operación que cumple estas dos reglas se dice que es lineal. <bookmark mark='n'/> Vamos a demostrar que este producto es lineal en el vector.""",
                                    """An operation that satisfies these two rules is said to be linear. <bookmark mark='n'/> We are going to prove that this product is linear in the vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeTransform(cabecera, cab_lineal), run_time=0.6)
            # (b+c) y (λb), el vector de cada igualdad, en un recuadro blanco
            cajas = [marco(GS.tex[0][1:6], color=WHITE), marco(GE.tex[0][1:5], color=WHITE)]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
        self.wait(1.2)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.3)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas", "Distributive over addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "punto_suma"], ["suma"])
        E = ley_suma(font_size=42)
        E.tex.move_to([0, 1.0, 0])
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
                                    """Let us start with vector addition. <bookmark mark='e'/> We want to prove that the product of a matrix and a vector <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE)
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente
        with self.voiceover(text=tr("""A cada lado del igual hay un vector. <bookmark mark='c'/> Para demostrar que los dos vectores son iguales, veremos que lo son componente a componente.<bookmark mark='v3'/>""",
                                    """There is a vector on each side of the equals sign. <bookmark mark='c'/> To prove that the two vectors are equal, we will show that they are equal component by component.""")) as tracker:
            lados = [E.tex[0][0:6], E.tex[0][7:12]]
            antes = senala(self, lados, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con dos reglas ya demostradas. <bookmark mark='r1'/> La primera dice que cada componente del producto de una matriz por un vector es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """We can use two rules that we have already proved. <bookmark mark='r1'/> The first rule says that each component of the product of a matrix and a vector is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            self.wait_until_bookmark("r1")
            self.play(panel.enciende("filas"))
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La segunda, que <bookmark mark='r2'/> el producto punto se distribuye en las sumas. <bookmark mark='d1'/> Y contamos también con la definición de la suma de vectores.""",
                                    """The second rule says that <bookmark mark='r2'/> the dot product distributes over sums. <bookmark mark='d1'/> And we can also use the definition of vector addition.""")) as tracker:
            self.wait_until_bookmark("r2")
            self.play(panel.enciende("punto_suma"))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("suma"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$.",
                                             r"Prove that $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de una matriz por un vector se distribuye en la suma de vectores.",
                                                 "Pause the video and try to prove that the product of a matrix and a vector distributes over vector addition."),
                               al_invitar=lambda: panel.pista("filas", "punto_suma", "suma"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> Es una componente del producto de una matriz por un vector, <bookmark mark='l1'/> así que es el producto punto de la fila correspondiente por ese vector.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> It is a component of the product of a matrix and a vector, <bookmark mark='l1'/> so it is the dot product of the corresponding row and that vector.""")) as tracker:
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
                                    """Each of those dot products is, again, <bookmark mark='l3'/> a component of the product of the matrix and a vector.""")) as tracker:
            paso(self, panel, ["filas"], S2, S3, [], m23, [], marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición de la suma de vectores <bookmark mark='l4'/> podemos sacar el selector como factor común.""",
                                    """And by the definition of vector addition <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma"], S3, S4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hemos llegado a la misma componente del lado derecho. <bookmark mark='c'/> Como esto es cierto para cualquier componente, los dos vectores son iguales.""",
                                    """We have reached the same component of the right-hand side. <bookmark mark='c'/> Since this holds for any component, the two vectors are equal.""")) as tracker:
            der = [S4.tex[0][1:], E.tex[0][7:12]]
            antes = senala(self, der, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, der, antes)
            self.play(Indicate(S0.tex, color=COLOR_ESCALAR), Indicate(S4.tex, color=COLOR_ESCALAR), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector se distribuye en la suma de vectores.""",
                                    """So the product of a matrix and a vector distributes over vector addition.""")) as tracker:
            self.play(Create(marco(E.tex)), run_time=0.8)
        self.wait(1.0)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Asociativo respecto al producto por un escalar", "Associative with respect to scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "punto_esc"], ["producto"])
        E = ley_escalar(font_size=42)
        E.tex.move_to([0, 1.0, 0])
        T0 = Linea([Q0])
        T1 = Linea(["=", FI, PUNTO, "(", LAM, VB, ")"])
        T2 = Linea(["=", LAM, BL, FIs, PUNTO, VB, BR])
        T3 = Linea(["=", Q3])
        T4 = Linea(["=", Q4])
        coloca_cadena([T0, T1, T2, T3, T4], y_sup=0.2)
        
        # T0 -> T1 (las filas): (λb) se queda; los paréntesis de fuera rodean la fila y aparece el punto
        f01 = [(4 + k, S) for k, S in enumerate((T1(3, 0), T1(4, 0), T1(5, 0), T1(6, 0)))]
        m01 = [(0, T1(1, 1)), (1, T1(1, 2)), (3, T1(1, 3)), (2, T1(1, 0)), (8, T1(1, 4))]
        a01 = [T1(2, 0)]
        # T1 -> T2 (sacar el escalar del producto punto): el escalar sale delante y los paréntesis rodean el producto punto
        m12 = (igual_trozo(T1, 1, T2, 3) + [(T1(4, 0), T2(1, 0)), (T1(3, 0), T2(2, 0)), (T1(2, 0), T2(4, 0)), (T1(5, 0), T2(5, 0)),
               (T1(6, 0), T2(6, 0))])
        # T2 -> T3 (las filas, de derecha a izquierda): el escalar y los paréntesis de fuera se quedan
        f23 = [(T2(1, 0), T3(1, 0)), (T2(2, 0), T3(1, 1)), (T2(6, 0), T3(1, 8))]
        m23 = [(T2(3, 1), T3(1, 2)), (T2(3, 2), T3(1, 3)), (T2(3, 0), T3(1, 4)), (T2(3, 3), T3(1, 5)), (T2(5, 0), T3(1, 6)), (T2(3, 4), T3(1, 7))]
        # T3 -> T4 (definición del producto de un vector por un escalar, de derecha a izquierda): desplazar los paréntesis
        m34 = [(T3(1, 2), T4(1, 0)), (T3(1, 3), T4(1, 1)), (T3(1, 1), T4(1, 2)), (T3(1, 0), T4(1, 3)), (T3(1, 4), T4(1, 4)),
               (T3(1, 5), T4(1, 5)), (T3(1, 6), T4(1, 6)), (T3(1, 7), T4(1, 7)), (T3(1, 8), T4(1, 8))]
        # el escalar a la derecha: A(λb) se copia debajo, λ pasa al otro lado de b y, al desplazar los paréntesis, nace (Ab)λ
        GS, GE = ley_suma(), ley_escalar()
        GS.tex.move_to([0, 1.7, 0]); GE.tex.move_to([0, 0.5, 0])
        GS.tex.shift((GE.g[GE.ini[5]].get_x() - GS.g[GS.ini[6]].get_x())*RIGHT)
        D1 = Linea([MA, "(", LAM, VB, ")"], 44)
        D3 = Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 44)
        D3.tex.move_to([0, -0.8, 0])
        D3.tex.shift((GE.g[GE.ini[0]].get_left()[0] - D3.g[D3.ini[0]].get_left()[0])*RIGHT)
        D1.tex.shift(D3.g[D3.ini[0]].get_center() - D1.g[D1.ini[0]].get_center())
        
        with self.voiceover(text=tr("""Ahora, el producto por un escalar. <bookmark mark='e'/> Queremos demostrar que podemos <bookmark mark='r'/> sacar el escalar del producto de la matriz por el vector.""",
                                    """Next, scalar multiplication. <bookmark mark='e'/> We want to prove that we can <bookmark mark='r'/> factor the scalar out of the product of the matrix and the vector.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, SACA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son los mismos. <bookmark mark='p'/> Esta vez contamos con que <bookmark mark='r2'/> podemos sacar el escalar del producto punto, <bookmark mark='d1'/> y con la definición del producto de un vector por un escalar.""",
                                    """The steps are the same. <bookmark mark='p'/> This time we use that <bookmark mark='r2'/> we can factor the scalar out of the dot product, <bookmark mark='d1'/> and the definition of the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            self.wait_until_bookmark("r2")
            self.play(panel.enciende("punto_esc"))
            self.wait_until_bookmark("d1")
            self.play(panel.enciende("producto"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\lambda\Vect{b})=\lambda(\Mat{A}\Vect{b})$.",
                                             r"Prove that $\Mat{A}(\lambda\Vect{b})=\lambda(\Mat{A}\Vect{b})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar, con los mismos pasos, que podemos sacar el escalar.",
                                                 "Pause the video and try to prove, with the same steps, that we can factor out the scalar."),
                               al_invitar=lambda: panel.pista("filas", "punto_esc", "producto"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='l1'/> Es el producto punto de la fila correspondiente por el vector. <bookmark mark='k'/> Y del producto punto <bookmark mark='l2'/> podemos sacar el escalar.""",
                                    """We select any component of the left-hand side. <bookmark mark='l1'/> It is the dot product of the corresponding row and the vector. <bookmark mark='k'/> And we can factor the scalar <bookmark mark='l2'/> out of the dot product.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[3 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 1, 2, 8)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["filas"], T0, T1, f01, m01, a01, marca="l1", tenue=True)
            self.wait_until_bookmark("k")
            paso(self, panel, ["punto_esc"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo que queda entre paréntesis es <bookmark mark='l3'/> una componente del producto de la matriz por el vector. <bookmark mark='k'/> Y por la definición del producto de un vector por un escalar, <bookmark mark='l4'/> el escalar y el selector intercambian sus posiciones.""",
                                    """What is left inside the parentheses is <bookmark mark='l3'/> a component of the product of the matrix and the vector. <bookmark mark='k'/> And by the definition of the product of a vector by a scalar, <bookmark mark='l4'/> the scalar and the selector interchange their positions.""")) as tracker:
            paso(self, panel, ["filas"], T2, T3, f23, m23, [], marca="l3")
            self.wait_until_bookmark("k")
            paso(self, panel, ["producto"], T3, T4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Como esto es cierto para cualquier componente, los dos vectores son iguales: <bookmark mark='c'/> el producto de una matriz por un vector es asociativo respecto al producto por un escalar.""",
                                    """Since this holds for any component, the two vectors are equal: <bookmark mark='c'/> the product of a matrix and a vector is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Indicate(T0.tex, color=COLOR_ESCALAR), Indicate(T4.tex, color=COLOR_ESCALAR), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(Create(marco(E.tex)), run_time=0.8)
        self.wait(1.0)
        # en el silencio se retira la demostración y queda la regla, en el centro
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        self.play(FadeIn(GE.tex), run_time=0.6)
        
        # el escalar a la derecha (recuadro del libro; la frase de L02-V02)
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado del vector. <bookmark mark='d'/> Si lo escribimos a la derecha, <bookmark mark='p'/> basta desplazar los paréntesis.""",
                                    """Remember that the scalar may be written on either side of the vector. <bookmark mark='d'/> If we write it on the right, <bookmark mark='p'/> we only need to move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(GE.g[GE.ini[k]], D1.g[D1.ini[k]]) for k in range(5)], run_time=0.9)
            self.wait_until_bookmark("d")
            # λ pasa al otro lado de b (por encima) y b ocupa su sitio
            self.play(*[ReplacementTransform(D1.g[D1.ini[o]], D3.g[D3.ini[d]], path_arc=(0.9 if o == 2 else 0))
                        for o, d in ((0, 0), (1, 1), (2, 3), (3, 2), (4, 4))], run_time=0.9)
            self.wait_until_bookmark("p")
            # (Ab)λ: los paréntesis viajan desde su sitio a rodear Ab y lo demás se copia
            self.play(FadeIn(D3.g[D3.ini[5]]),
                      *[TransformFromCopy(D3.g[D3.ini[o]], D3.g[D3.ini[d]]) for o, d in ((0, 7), (2, 8), (3, 10))],
                      *[TransformFromCopy(D3.g[D3.ini[o]], D3.g[D3.ini[d]], path_arc=-0.6) for o, d in ((1, 6), (4, 9))],
                      run_time=1.2)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas. <bookmark mark='l'/> Por tanto, el producto de una matriz por un vector es lineal en el vector.""",
                                    """We have now proved <bookmark mark='a'/> both rules. <bookmark mark='l'/> Therefore, the product of a matrix and a vector is linear in the vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(GS.tex), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)
        self.wait(1.0)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Matriz por una combinación lineal", "A matrix times a linear combination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E7 = 0.7
        Rm = matriz([T_EJ, E_EJ], COLOR_M, escala=E7)
        alto = vector_col([0, 0, 0], escala=0.85).get_brackets()   # los paréntesis de fuera, algo mayores
        X = [Rm, alto[0], vector_col(B_EJ, COLOR_A, E7), coef(2), tx("+"), vector_col(C_EJ, COLOR_C, E7), coef(3), alto[1],
             tx("="), vector_col(RB, escala=E7), coef(2), tx("+"), vector_col(RC, escala=E7), coef(3)]
        fila(X, pegados=(0, 1, 2, 5, 6, 9, 12)); VGroup(*X).move_to([0, 0.9, 0])
        rots = [Tex(t, font_size=32).set_color(c_).next_to(X[k], UP, buff=0.25)
                for k, t, c_ in ((2, tr("sábado", "Saturday"), COLOR_A), (5, tr("domingo", "Sunday"), COLOR_C),
                                 (9, tr("sábado", "Saturday"), COLOR_A), (12, tr("domingo", "Sunday"), COLOR_C))]
        for r_ in rots:
            r_.set_y(X[9].get_top()[1] + 0.3)
        rot_rac = Tex(tr("raciones", "servings"), font_size=32).set_color(GRAY_A).next_to(VGroup(*X[2:7]), DOWN, buff=0.3)
        rot_ing = Tex(tr("ingredientes", "ingredients"), font_size=32).set_color(GRAY_A).next_to(VGroup(*X[9:]), DOWN, buff=0.3)
        rot_rac.set_y(rot_ing.get_y())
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
        
        with self.voiceover(text=tr("""Volvamos a las cenas. <bookmark mark='a'/> Si en un mes preparan dos cenas como la del sábado <bookmark mark='b'/> y tres como la del domingo, las raciones del mes son esta combinación lineal de los dos vectores de raciones.""",
                                    """Let us go back to the dinners. <bookmark mark='a'/> If in one month they make two dinners like Saturday's <bookmark mark='b'/> and three like Sunday's, the servings for the month are this linear combination of the two vectors of servings.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(X[2]), FadeIn(X[3]), FadeIn(rots[0]), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(X[4]), FadeIn(X[5]), FadeIn(X[6]), FadeIn(rots[1]), run_time=0.7)
            self.play(FadeIn(rot_rac), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para calcular los ingredientes del mes, <bookmark mark='m'/> multiplicamos la matriz de recetas por esa combinación lineal. <bookmark mark='r'/> Por las dos reglas, el resultado es la combinación lineal de los ingredientes de cada cena, con los mismos coeficientes.""",
                                    """To calculate the ingredients for the month, <bookmark mark='m'/> we multiply the matrix of recipes by that linear combination. <bookmark mark='r'/> By the two rules, the result is the linear combination of the ingredients for each dinner, with the same coefficients.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(X[0]), FadeIn(X[1]), FadeIn(X[7]), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(X[8]), FadeIn(X[9]), FadeIn(X[11]), FadeIn(X[12]), FadeIn(rots[2]), FadeIn(rots[3]), FadeIn(rot_ing), run_time=0.8)
            self.play(TransformFromCopy(X[3], X[10]), TransformFromCopy(X[6], X[13]), run_time=0.9)   # los mismos coeficientes
            cs = [X[3], X[6], X[10], X[13]]
            resalta(self, cs, factor=1.3)
        self.wait(1.0)
        apaga(self, cs, color=COLOR_ESCALAR, factor=1.3)
        self.play(*[FadeOut(x) for x in (*X, *rots, rot_rac, rot_ing)], run_time=0.6)
        
        with self.voiceover(text=tr("""En general, <bookmark mark='b'/> escribimos la combinación lineal como el producto de una matriz por un vector, <bookmark mark='a'/> y la multiplicamos por otra matriz.""",
                                    """In general, <bookmark mark='b'/> we write the linear combination as the product of a matrix and a vector, <bookmark mark='a'/> and we multiply it by another matrix.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(K0.g[K0.ini[2]]), FadeIn(K0.g[K0.ini[3]]), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(*[FadeIn(K0.g[K0.ini[t]]) for t in (0, 1, 4)], run_time=0.7)
            entera(self, K0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de columnas.""",
                                    """By the definition of the product of a matrix and a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of columns.""")) as tracker:
            nace_l(self, K0, K1, f01, m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.1)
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
        
        with self.voiceover(text=tr("""Hemos obtenido otra combinación lineal, con los mismos coeficientes. <bookmark mark='k'/> De nuevo por la definición, <bookmark mark='l4'/> es el producto de una matriz por el mismo vector: la matriz que tiene por columnas esos productos.<bookmark mark='v2'/>""",
                                    """We have obtained another linear combination, with the same coefficients. <bookmark mark='k'/> By the definition again, <bookmark mark='l4'/> it is the product of a matrix and the same vector: the matrix whose columns are those products.""")) as tracker:
            cs = [VGroup(K3.g[K3(t, 8)], K3.g[K3(t, 9)]) for t in (1, 5)]
            resalta(self, cs, factor=1.3)
            self.wait_until_bookmark("k")
            apaga(self, cs, color=COLOR_ESCALAR, factor=1.3)
            nace_l(self, K3, K4, [], m34, a34, marca="l4", extra=[FadeIn(rk[3])], t_moviles=1.2)
            entera(self, K4)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, una matriz por una combinación lineal de vectores es la combinación lineal de los productos, con los mismos coeficientes.""",
                                    """So a matrix times a linear combination of vectors is the linear combination of the products, with the same coefficients.""")) as tracker:
            self.play(Indicate(K0.tex, color=COLOR_ESCALAR), Create(marco(K3.tex)), run_time=1.2)
        self.wait(1.2)
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = ley_suma(font_size=40).tex
        f2 = VGroup(ley_escalar(font_size=40).tex, Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 40).tex).arrange(RIGHT, buff=1.0)
        f3 = Linea([MA, "(", MB, VK, ")", "=", C4], 40).tex
        rotulos = [tr("se distribuye en las sumas de vectores", "it distributes over sums of vectors"),
                   tr("asociativo respecto al producto por un escalar", "associative with respect to scalar multiplication"),
                   tr("matriz por una combinación lineal: la combinación lineal de los productos",
                      "a matrix times a linear combination: the linear combination of the products")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.2)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.6)
        lineal = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=36).set_color(COLOR_ESCALAR)
        VGroup(lineal, filas).arrange(DOWN, buff=0.4).move_to([0, -0.45, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores <bookmark mark='p'/> y es asociativo respecto al producto por un escalar.""",
                                    """Let us sum up. The product of a matrix and a vector is linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors <bookmark mark='p'/> and it is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, una matriz por una combinación lineal de vectores es la combinación lineal de los productos, con los mismos coeficientes.""",
                                    """Therefore, a matrix times a linear combination of vectors is the linear combination of the products, with the same coefficients.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos lo que ocurre al sumar matrices, o al multiplicarlas por un escalar, antes de multiplicar por el vector.<bookmark mark='v3'/>""",
                                    """In the next video we will see what happens when we add matrices, or multiply them by a scalar, before multiplying by the vector.""")) as tracker:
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

class L02_V07_E01_Cenas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        R = matriz([T_EJ, E_EJ], COLOR_M, h_buff=1.5)
        nR = con_nombre(MR + "=", R); nR[0].set_color(COLOR_M)
        b, c, bc, dosb = vector_col(B_EJ, COLOR_A), vector_col(C_EJ, COLOR_C), vector_col(BC_EJ), vector_col(DOS_B, COLOR_A)
        nb, nc, nbc = con_nombre(VB + "=", b), con_nombre(VC + "=", c), con_nombre(VB + "+" + VC + "=", bc)
        ndosb = con_nombre("2" + VB + "=", dosb)
        nb[0].set_color(COLOR_A); nc[0].set_color(COLOR_C)
        nbc[0][0][0].set_color(COLOR_A); nbc[0][0][2].set_color(COLOR_C)
        ndosb[0][0][0].set_color(COLOR_LAMBDA); ndosb[0][0][1].set_color(COLOR_A)
        arriba = VGroup(nR, nb, nc, nbc).arrange(RIGHT, buff=0.5)
        ley = leyenda([tr("patatas", "potatoes"), tr("huevos", "eggs"), tr("aceite (cucharadas)", "oil (tablespoons)")],
                      R.get_columns()[0], nR.get_left()[0] - 0.25)
        todo = VGroup(ley, arriba)
        esc = min(1, 13.0/todo.width)
        todo.scale(esc).move_to([-0.2, 1.0, 0])
        ndosb.scale(esc).move_to(nc).align_to(nc, LEFT)
        # cada receta, con sus paréntesis de vector, en el sitio que ocupa en la matriz
        pars = []
        for col in R.get_columns():
            v = vector_col([0, 0, 0]); v.scale(col.height/v.get_entries().height)
            v.shift(col.get_center() - v.get_entries().get_center())
            pars.append(v.get_brackets())
        rot_t = Tex(tr("tortilla", "Spanish tortilla"), font_size=32).next_to(R.get_columns()[0], UP, buff=0.3)
        rot_e = Tex(tr("ensalada campera", "potato salad"), font_size=32).next_to(R.get_columns()[1], UP, buff=0.3)
        rot_t.set_y(R.get_top()[1] + 0.3); rot_e.set_y(rot_t.get_y() + 0.45)
        por_r = Tex(tr("por ración", "per serving"), font_size=32).next_to(R, DOWN, buff=0.25)
        rot_b = Tex(tr("sábado", "Saturday"), font_size=32).set_color(COLOR_A).next_to(b, UP, buff=0.25)
        rot_c = Tex(tr("domingo", "Sunday"), font_size=32).set_color(COLOR_C).next_to(c, UP, buff=0.25)
        om = omega("normal", mira=UL).to_corner(DR, buff=0.4)
        COL = {MR: COLOR_M, VB: COLOR_A, VC: COLOR_C, "2": COLOR_LAMBDA}
        
        
        def letras(*trozos, font_size=44):
            m = MathTex(*trozos, tex_template=myTemplate, font_size=font_size)
            for k, t in enumerate(trozos):
                m[k].set_color(COL.get(t, WHITE))
            return m
        
        
        E7 = 0.7   # escala de los vectores de ingredientes
        # fila de arriba: R b = (7, 5, 12) y R c = (3, 2, 5); fila de abajo: R(b + c) = (10, 7, 17) = (7, 5, 12) + (3, 2, 5)
        F1 = [letras(MR, VB), tx("="), vector_col(RB, escala=E7)]
        F2 = [letras(MR, VC), tx("="), vector_col(RC, escala=E7)]
        fila(F1); fila(F2)
        VGroup(VGroup(*F1), VGroup(*F2)).arrange(RIGHT, buff=1.3).move_to([-0.3, -1.3, 0])
        rot_ing = Tex(tr("ingredientes", "ingredients"), font_size=32).set_color(GRAY_A).next_to(F1[0], LEFT, buff=0.5)
        FS = [letras(MR, "(", VB, "+", VC, ")"), tx("="), vector_col(RBC, escala=E7), tx("="), vector_col(RB, escala=E7), tx("+"),
              vector_col(RC, escala=E7)]
        fila(FS); VGroup(*FS).move_to([-1.0, -2.95, 0])
        # el doble: R(2b) = (14, 10, 24) = 2 (7, 5, 12)
        F2B = [letras(MR, "(", "2", VB, ")"), tx("="), vector_col(R2B, escala=E7), tx("="), coef(2), vector_col(RB, escala=E7)]
        fila(F2B, pegados=(4,)); VGroup(*F2B).move_to([-1.0, -2.95, 0])
        # las dos igualdades con letras del cierre (puente a la escena 2), con los iguales en columna
        LS, L2 = ley_suma(MR), ley_escalar(MR, "2")
        LS.tex.move_to([-0.6, -1.5, 0]); L2.tex.move_to([-0.6, -2.6, 0])
        L2.tex.shift((LS.g[LS.ini[6]].get_x() - L2.g[L2.ini[5]].get_x())*RIGHT)
        
        # en el arranque, las dos expresiones que el vídeo estudia, cada una en su palabra
        A1, A2 = Linea([MA, "(", VB, "+", VC, ")"], 56), Linea([MA, "(", LAM, VB, ")"], 56)
        VGroup(A1.tex, A2.tex).arrange(RIGHT, buff=2.0).move_to([0, 0.3, 0])
        with self.voiceover(text=tr("""En este vídeo veremos lo que ocurre al combinar el producto de una matriz por un vector <bookmark mark='s'/> con la suma de vectores <bookmark mark='p'/> y con el producto por un escalar.""",
                                    """In this video we will see what happens when we combine the product of a matrix and a vector <bookmark mark='s'/> with vector addition <bookmark mark='p'/> and with scalar multiplication.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
            entra(self, om)
            self.wait_until_bookmark("s")
            self.play(FadeIn(A1.tex), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(A2.tex), run_time=0.6)
        self.wait(0.8)   # respiro tras el arranque
        self.play(FadeOut(A1.tex), FadeOut(A2.tex), run_time=0.5)
        
        # la misma locución que en L02-V03 y L02-V05, palabra por palabra (reutiliza su toma)
        with self.voiceover(text=tr("""Omega y sus amigos preparan una cena con dos platos: <bookmark mark='t'/> tortilla de patatas <bookmark mark='e'/> y ensalada campera. <bookmark mark='v'/> Cada receta es un vector, con la cantidad de cada ingrediente <bookmark mark='r'/> para una ración.<bookmark mark='v2'/>""",
                                    """Omega and friends are cooking a dinner with two dishes: <bookmark mark='t'/> Spanish tortilla <bookmark mark='e'/> and potato salad. <bookmark mark='v'/> Each recipe is a vector, with the quantity of each ingredient <bookmark mark='r'/> for one serving.""")) as tracker:
            cambia(self, om, "alegria")   # se alegra de la cena al nombrarla
            self.wait_until_bookmark("t")
            self.play(FadeIn(R.get_columns()[0]), FadeIn(pars[0]), FadeIn(rot_t), run_time=0.8)
            self.wait_until_bookmark("e")
            self.play(FadeIn(R.get_columns()[1]), FadeIn(pars[1]), FadeIn(rot_e), run_time=0.8)
            self.wait_until_bookmark("v")
            cambia(self, om, "normal", mira=UL)
            self.play(FadeIn(ley), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(por_r), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos recetas son <bookmark mark='m'/> las columnas de esta matriz.""",
                                    """The two recipes are <bookmark mark='m'/> the columns of this matrix.""")) as tracker:
            self.wait_until_bookmark("m")
            # los paréntesis de fuera pasan a ser los corchetes; los de dentro se van
            self.play(FadeOut(pars[0][1]), FadeOut(pars[1][0]), ReplacementTransform(pars[0][0], R.get_brackets()[0]),
                      ReplacementTransform(pars[1][1], R.get_brackets()[1]), FadeIn(nR[0]), run_time=0.9)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""El sábado preparan <bookmark mark='b'/> dos raciones de tortilla y tres de ensalada, <bookmark mark='c'/> y el domingo, una ración de cada plato.""",
                                    """On Saturday they make <bookmark mark='b'/> two servings of tortilla and three of salad, <bookmark mark='c'/> and on Sunday, one serving of each dish.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(nb), FadeIn(rot_b), run_time=0.8)
            self.wait_until_bookmark("c")
            self.play(FadeIn(nc), FadeIn(rot_c), run_time=0.8)
        self.wait(0.8)
        
        # la definición del producto, recordada en una frase (V05): cada columna con su componente, por parejas
        with self.voiceover(text=tr("""Los ingredientes de una cena son el producto de la matriz por el vector de raciones: <bookmark mark='p'/> cada receta se multiplica <bookmark mark='q'/> por su número de raciones, y se suman los resultados.""",
                                    """The ingredients for a dinner are the product of the matrix and the vector of servings: <bookmark mark='p'/> each recipe is multiplied <bookmark mark='q'/> by its number of servings, and the results are added.""")) as tracker:
            self.wait_until_bookmark("p")
            cajas = [marco(R.get_columns()[0]), marco(b.get_entries()[0])]
            self.play(*[Create(x) for x in cajas], run_time=0.4)
            self.wait_until_bookmark("q")
            nuevas = [marco(R.get_columns()[1]), marco(b.get_entries()[1])]
            self.play(*[FadeOut(x) for x in cajas], *[Create(x) for x in nuevas], run_time=0.4)
            self.wait(1.0)
            self.play(*[FadeOut(x) for x in nuevas], run_time=0.3)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El sábado necesitan estos ingredientes, <bookmark mark='c'/> y el domingo, estos otros.""",
                                    """On Saturday they need these ingredients, <bookmark mark='c'/> and on Sunday, these other ingredients.""")) as tracker:
            self.play(TransformFromCopy(nR[0][0][0], F1[0][0]), TransformFromCopy(nb[0][0][0], F1[0][1]), FadeIn(F1[1]), run_time=0.6)
            self.play(FadeIn(F1[2]), FadeIn(rot_ing), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(TransformFromCopy(nR[0][0][0], F2[0][0]), TransformFromCopy(nc[0][0][0], F2[0][1]), FadeIn(F2[1]), run_time=0.6)
            self.play(FadeIn(F2[2]), run_time=0.5)
        self.wait(1.0)
        
        # la cena total: el vector de raciones nace de los dos; sus ingredientes, de los de cada cena
        with self.voiceover(text=tr("""Si prepararan las dos cenas de una vez, <bookmark mark='s'/> el vector de raciones sería la suma de los dos. <bookmark mark='t'/> Necesitarían estos ingredientes: <bookmark mark='u'/> los mismos que al sumar los de las dos cenas.""",
                                    """If they made both dinners at once, <bookmark mark='s'/> the vector of servings would be the sum of the two vectors. <bookmark mark='t'/> They would need these ingredients: <bookmark mark='u'/> the same as the sum of the ingredients for the two dinners.""")) as tracker:
            self.wait_until_bookmark("s")
            eb, ec, ebc = b.get_entries(), c.get_entries(), bc.get_entries()
            self.play(FadeIn(nbc[0]), FadeIn(bc.get_brackets()),
                      *[TransformFromCopy(VGroup(eb[k], ec[k]), ebc[k]) for k in range(2)], run_time=1.0)
            self.wait_until_bookmark("t")
            self.play(FadeIn(FS[0]), run_time=0.6)
            self.play(FadeIn(FS[1]), FadeIn(FS[2]), run_time=0.5)
            self.wait_until_bookmark("u")
            self.play(FadeIn(FS[3]), TransformFromCopy(F1[2], FS[4]), FadeIn(FS[5]), TransformFromCopy(F2[2], FS[6]), run_time=0.9)
        self.wait(1.0)
        
        # la cantinela de V14 y L02-V02: en cada verbo, la expresión que nombra
        with self.voiceover(text=tr("""Da igual <bookmark mark='a1'/> sumar primero las raciones y <bookmark mark='a2'/> calcular después los ingredientes, que <bookmark mark='a3'/> calcular primero los ingredientes de cada cena y <bookmark mark='a4'/> sumarlos después.<bookmark mark='v2'/>""",
                                    """We can <bookmark mark='a1'/> add the servings first and <bookmark mark='a2'/> then calculate the ingredients. Or we can <bookmark mark='a3'/> calculate the ingredients for each dinner first and <bookmark mark='a4'/> then add them. The result is the same.""")) as tracker:
            cantinela(self, (("a1", [FS[0][2:5]]), ("a2", [FS[0]]), ("a3", [F1[0], F2[0]]), ("a4", [VGroup(FS[4], FS[5], FS[6])])))
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Ahora, si el sábado <bookmark mark='d'/> prepararan el doble de raciones de cada plato, <bookmark mark='e'/> necesitarían el doble de cada ingrediente.""",
                                    """Now, if on Saturday <bookmark mark='d'/> they made twice as many servings of each dish, <bookmark mark='e'/> they would need twice as much of each ingredient.""")) as tracker:
            self.play(*[FadeOut(x) for x in (nc, rot_c, nbc, *F2, *FS)], run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(ndosb[0]), FadeIn(dosb.get_brackets()),
                      *[TransformFromCopy(b.get_entries()[k], dosb.get_entries()[k]) for k in range(2)], run_time=1.0)
            self.wait_until_bookmark("e")
            self.play(FadeIn(F2B[0]), run_time=0.5)
            self.play(FadeIn(F2B[1]), FadeIn(F2B[2]), run_time=0.5)
            self.play(FadeIn(F2B[3]), FadeIn(F2B[4]), TransformFromCopy(F1[2], F2B[5]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Da igual <bookmark mark='b1'/> multiplicar primero las raciones por dos y <bookmark mark='b2'/> calcular después los ingredientes, que <bookmark mark='b3'/> calcular primero los ingredientes y <bookmark mark='b4'/> multiplicarlos después por dos.""",
                                    """We can <bookmark mark='b1'/> multiply the servings by two first and <bookmark mark='b2'/> then calculate the ingredients. Or we can <bookmark mark='b3'/> calculate the ingredients first and <bookmark mark='b4'/> then multiply them by two. The result is the same.""")) as tracker:
            cantinela(self, (("b1", [F2B[0][2:4]]), ("b2", [F2B[0]]), ("b3", [F1[0]]), ("b4", [VGroup(F2B[4], F2B[5])])))
        self.wait(1.0)
        
        # «estas dos igualdades»: las dos, juntas y con letras; las cuentas numéricas se retiran
        with self.voiceover(text=tr("""Este ejemplo ilustra que el producto de una matriz por un vector cumple <bookmark mark='i'/> estas dos igualdades. <bookmark mark='e'/> Son dos reglas generales, que vamos a demostrar.""",
                                    """This example illustrates that the product of a matrix and a vector satisfies <bookmark mark='i'/> these two equalities. <bookmark mark='e'/> They are two general rules, and we are going to prove them.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(*[FadeOut(x) for x in (*F1, *F2B, rot_ing)], run_time=0.5)
            self.play(FadeIn(LS.tex), FadeIn(L2.tex), run_time=0.7)
            self.wait_until_bookmark("e")
            self.play(Create(marco(VGroup(LS.tex, L2.tex))), run_time=0.5)
        self.wait(0.6)
        
        self.pausa_media()

class L02_V07_E02_Lineal(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Dos reglas", "Two rules"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cab_lineal = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        ES, E2 = ley_suma(MR), ley_escalar(MR, "2")     # del ejemplo
        GS, GE = ley_suma(), ley_escalar()              # generales
        for L, y in ((ES, 1.1), (GS, 1.1), (E2, -0.2), (GE, -0.2)):
            L.tex.move_to([0, y, 0])
        for a_ in (GS, E2, GE):   # los iguales en columna
            a_.tex.shift((ES.g[ES.ini[6]].get_x() - a_.g[a_.ini[6 if a_ is GS else 5]].get_x())*RIGHT)
        fijo = Tex(tr("la matriz, fija", "the matrix fixed"), font_size=32).set_color(COLOR_M).next_to(E2.tex, DOWN, buff=0.6).set_x(0)
        ORD = tx(r"\Mat{A}\in\R[m\times n],\quad\Vect{b},\,\Vect{c}\in\R[n]", font_size=36).next_to(fijo, DOWN, buff=0.45)
        
        with self.voiceover(text=tr("""En el ejemplo, <bookmark mark='pp'/> la matriz de recetas estaba fija <bookmark mark='cc'/> y cambiaba el vector de raciones. <bookmark mark='f'/> Dejemos fija la matriz. <bookmark mark='s'/> La primera igualdad dice que el producto de una matriz por un vector se distribuye en las sumas de vectores. <bookmark mark='p'/> La segunda, que es asociativo respecto al producto por un escalar: <bookmark mark='e'/> podemos sacar el escalar.<bookmark mark='v3'/>""",
                                    """In the example, <bookmark mark='pp'/> the matrix of recipes was fixed <bookmark mark='cc'/> and the vector of servings changed. <bookmark mark='f'/> Let us keep the matrix fixed. <bookmark mark='s'/> The first equality says that the product of a matrix and a vector distributes over sums of vectors. <bookmark mark='p'/> The second equality says that it is associative with respect to scalar multiplication: <bookmark mark='e'/> we can factor out the scalar.""")) as tracker:
            ms = [ES.g[ES.ini[t]] for t in (0, 7, 10)] + [E2.g[E2.ini[t]] for t in (0, 8)]
            vecs = [ES.tex[0][1:6], E2.tex[0][1:5]]
            guarda = [m.copy() for m in vecs]
            self.play(Write(cabecera), FadeIn(ES.tex), FadeIn(E2.tex), run_time=1)
            self.wait_until_bookmark("pp")
            resalta(self, ms, color=COLOR_M, factor=1.3, run_time=0.25)
            self.wait_until_bookmark("cc")
            apaga(self, ms, color=COLOR_M, factor=1.3, run_time=0.2)
            self.play(*[m.animate.set_color(COLOR_ESCALAR).scale(1.12) for m in vecs], run_time=0.25)
            self.wait_until_bookmark("f")
            self.play(*[Transform(m, g) for m, g in zip(vecs, guarda)], run_time=0.25)
            # las dos igualdades pasan a generales: solo cambian la matriz y el escalar
            self.play(*[FadeTransform(ES.g[i], GS.g[j]) if t in (0, 7, 10) else Transform(ES.g[i], GS.g[j].copy())
                        for t in range(len(ES.trozos)) for i, j in zip(ES(t), GS(t))],
                      *[FadeTransform(E2.g[i], GE.g[j]) if t in (0, 2, 6, 8) else Transform(E2.g[i], GE.g[j].copy())
                        for t in range(len(E2.trozos)) for i, j in zip(E2(t), GE(t))], run_time=0.9)
            self.remove(ES.tex, *ES.g, E2.tex, *E2.g); self.add(GS.tex, GE.tex)
            As = [GS.g[GS.ini[t]] for t in (0, 7, 10)] + [GE.g[GE.ini[t]] for t in (0, 8)]
            self.play(FadeIn(fijo), FadeIn(ORD), *[z.animate.scale(1.3) for z in As], run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(*[z.animate.scale(1/1.3) for z in As], run_time=0.2)
            rehace(self, GS, REPARTE)
            self.wait_until_bookmark("p")
            rehace(self, GE, SACA)
            self.wait_until_bookmark("e")
            resalta(self, [GE.g[GE.ini[6]]], factor=1.5)
        self.wait(0.8)
        apaga(self, [GE.g[GE.ini[6]]], color=COLOR_LAMBDA, factor=1.5)
        
        with self.voiceover(text=tr("""De una operación que cumple estas dos reglas se dice que es lineal. <bookmark mark='n'/> Vamos a demostrar que este producto es lineal en el vector.""",
                                    """An operation that satisfies these two rules is said to be linear. <bookmark mark='n'/> We are going to prove that this product is linear in the vector.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeTransform(cabecera, cab_lineal), run_time=0.6)
            # (b+c) y (λb), el vector de cada igualdad, en un recuadro blanco
            cajas = [marco(GS.tex[0][1:6], color=WHITE), marco(GE.tex[0][1:5], color=WHITE)]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.4)
        self.wait(1.2)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.3)
        
        self.pausa_media()

class L02_V07_E03_Suma(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Se distribuye en las sumas", "Distributive over addition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "punto_suma"], ["suma"])
        E = ley_suma(font_size=42)
        E.tex.move_to([0, 1.0, 0])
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
                                    """Let us start with vector addition. <bookmark mark='e'/> We want to prove that the product of a matrix and a vector <bookmark mark='r'/> distributes over the sum.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, REPARTE)
        self.wait(0.8)
        
        # la estrategia: los dos lados son vectores, y se comparan componente a componente
        with self.voiceover(text=tr("""A cada lado del igual hay un vector. <bookmark mark='c'/> Para demostrar que los dos vectores son iguales, veremos que lo son componente a componente.<bookmark mark='v3'/>""",
                                    """There is a vector on each side of the equals sign. <bookmark mark='c'/> To prove that the two vectors are equal, we will show that they are equal component by component.""")) as tracker:
            lados = [E.tex[0][0:6], E.tex[0][7:12]]
            antes = senala(self, lados, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, lados, antes)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Contamos con dos reglas ya demostradas. <bookmark mark='r1'/> La primera dice que cada componente del producto de una matriz por un vector es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """We can use two rules that we have already proved. <bookmark mark='r1'/> The first rule says that each component of the product of a matrix and a vector is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(FadeIn(panel.izq), run_time=0.8)
            self.wait_until_bookmark("r1")
            self.play(panel.enciende("filas"))
        self.wait(0.6)
        
        with self.voiceover(text=tr("""La segunda, que <bookmark mark='r2'/> el producto punto se distribuye en las sumas. <bookmark mark='d1'/> Y contamos también con la definición de la suma de vectores.""",
                                    """The second rule says that <bookmark mark='r2'/> the dot product distributes over sums. <bookmark mark='d1'/> And we can also use the definition of vector addition.""")) as tracker:
            self.wait_until_bookmark("r2")
            self.play(panel.enciende("punto_suma"))
            self.wait_until_bookmark("d1")
            self.play(FadeIn(panel.der), run_time=0.6)
            self.play(panel.enciende("suma"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$.",
                                             r"Prove that $\Mat{A}(\Vect{b}+\Vect{c})=\Mat{A}\Vect{b}+\Mat{A}\Vect{c}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que el producto de una matriz por un vector se distribuye en la suma de vectores.",
                                                 "Pause the video and try to prove that the product of a matrix and a vector distributes over vector addition."),
                               al_invitar=lambda: panel.pista("filas", "punto_suma", "suma"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='k'/> Es una componente del producto de una matriz por un vector, <bookmark mark='l1'/> así que es el producto punto de la fila correspondiente por ese vector.""",
                                    """We select any component of the left-hand side. <bookmark mark='k'/> It is a component of the product of a matrix and a vector, <bookmark mark='l1'/> so it is the dot product of the corresponding row and that vector.""")) as tracker:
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
                                    """Each of those dot products is, again, <bookmark mark='l3'/> a component of the product of the matrix and a vector.""")) as tracker:
            paso(self, panel, ["filas"], S2, S3, [], m23, [], marca="l3")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición de la suma de vectores <bookmark mark='l4'/> podemos sacar el selector como factor común.""",
                                    """And by the definition of vector addition <bookmark mark='l4'/> we can factor out the selector.""")) as tracker:
            paso(self, panel, ["suma"], S3, S4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Hemos llegado a la misma componente del lado derecho. <bookmark mark='c'/> Como esto es cierto para cualquier componente, los dos vectores son iguales.""",
                                    """We have reached the same component of the right-hand side. <bookmark mark='c'/> Since this holds for any component, the two vectors are equal.""")) as tracker:
            der = [S4.tex[0][1:], E.tex[0][7:12]]
            antes = senala(self, der, factor=1.1)
            self.wait_until_bookmark("c")
            suelta(self, der, antes)
            self.play(Indicate(S0.tex, color=COLOR_ESCALAR), Indicate(S4.tex, color=COLOR_ESCALAR), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Así pues, el producto de una matriz por un vector se distribuye en la suma de vectores.""",
                                    """So the product of a matrix and a vector distributes over vector addition.""")) as tracker:
            self.play(Create(marco(E.tex)), run_time=0.8)
        self.wait(1.0)
        
        self.pausa_media()

class L02_V07_E04_Escalar(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Asociativo respecto al producto por un escalar", "Associative with respect to scalar multiplication"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        cabecera2 = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["filas", "punto_esc"], ["producto"])
        E = ley_escalar(font_size=42)
        E.tex.move_to([0, 1.0, 0])
        T0 = Linea([Q0])
        T1 = Linea(["=", FI, PUNTO, "(", LAM, VB, ")"])
        T2 = Linea(["=", LAM, BL, FIs, PUNTO, VB, BR])
        T3 = Linea(["=", Q3])
        T4 = Linea(["=", Q4])
        coloca_cadena([T0, T1, T2, T3, T4], y_sup=0.2)
        
        # T0 -> T1 (las filas): (λb) se queda; los paréntesis de fuera rodean la fila y aparece el punto
        f01 = [(4 + k, S) for k, S in enumerate((T1(3, 0), T1(4, 0), T1(5, 0), T1(6, 0)))]
        m01 = [(0, T1(1, 1)), (1, T1(1, 2)), (3, T1(1, 3)), (2, T1(1, 0)), (8, T1(1, 4))]
        a01 = [T1(2, 0)]
        # T1 -> T2 (sacar el escalar del producto punto): el escalar sale delante y los paréntesis rodean el producto punto
        m12 = (igual_trozo(T1, 1, T2, 3) + [(T1(4, 0), T2(1, 0)), (T1(3, 0), T2(2, 0)), (T1(2, 0), T2(4, 0)), (T1(5, 0), T2(5, 0)),
               (T1(6, 0), T2(6, 0))])
        # T2 -> T3 (las filas, de derecha a izquierda): el escalar y los paréntesis de fuera se quedan
        f23 = [(T2(1, 0), T3(1, 0)), (T2(2, 0), T3(1, 1)), (T2(6, 0), T3(1, 8))]
        m23 = [(T2(3, 1), T3(1, 2)), (T2(3, 2), T3(1, 3)), (T2(3, 0), T3(1, 4)), (T2(3, 3), T3(1, 5)), (T2(5, 0), T3(1, 6)), (T2(3, 4), T3(1, 7))]
        # T3 -> T4 (definición del producto de un vector por un escalar, de derecha a izquierda): desplazar los paréntesis
        m34 = [(T3(1, 2), T4(1, 0)), (T3(1, 3), T4(1, 1)), (T3(1, 1), T4(1, 2)), (T3(1, 0), T4(1, 3)), (T3(1, 4), T4(1, 4)),
               (T3(1, 5), T4(1, 5)), (T3(1, 6), T4(1, 6)), (T3(1, 7), T4(1, 7)), (T3(1, 8), T4(1, 8))]
        # el escalar a la derecha: A(λb) se copia debajo, λ pasa al otro lado de b y, al desplazar los paréntesis, nace (Ab)λ
        GS, GE = ley_suma(), ley_escalar()
        GS.tex.move_to([0, 1.7, 0]); GE.tex.move_to([0, 0.5, 0])
        GS.tex.shift((GE.g[GE.ini[5]].get_x() - GS.g[GS.ini[6]].get_x())*RIGHT)
        D1 = Linea([MA, "(", LAM, VB, ")"], 44)
        D3 = Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 44)
        D3.tex.move_to([0, -0.8, 0])
        D3.tex.shift((GE.g[GE.ini[0]].get_left()[0] - D3.g[D3.ini[0]].get_left()[0])*RIGHT)
        D1.tex.shift(D3.g[D3.ini[0]].get_center() - D1.g[D1.ini[0]].get_center())
        
        with self.voiceover(text=tr("""Ahora, el producto por un escalar. <bookmark mark='e'/> Queremos demostrar que podemos <bookmark mark='r'/> sacar el escalar del producto de la matriz por el vector.""",
                                    """Next, scalar multiplication. <bookmark mark='e'/> We want to prove that we can <bookmark mark='r'/> factor the scalar out of the product of the matrix and the vector.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("e")
            self.play(FadeIn(E.tex), run_time=0.8)
            self.wait_until_bookmark("r")
            rehace(self, E, SACA)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Los pasos son los mismos. <bookmark mark='p'/> Esta vez contamos con que <bookmark mark='r2'/> podemos sacar el escalar del producto punto, <bookmark mark='d1'/> y con la definición del producto de un vector por un escalar.""",
                                    """The steps are the same. <bookmark mark='p'/> This time we use that <bookmark mark='r2'/> we can factor the scalar out of the dot product, <bookmark mark='d1'/> and the definition of the product of a vector by a scalar.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(FadeIn(panel.todo), run_time=0.8)
            self.wait_until_bookmark("r2")
            self.play(panel.enciende("punto_esc"))
            self.wait_until_bookmark("d1")
            self.play(panel.enciende("producto"))
        self.wait(0.8)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\Mat{A}(\lambda\Vect{b})=\lambda(\Mat{A}\Vect{b})$.",
                                             r"Prove that $\Mat{A}(\lambda\Vect{b})=\lambda(\Mat{A}\Vect{b})$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar, con los mismos pasos, que podemos sacar el escalar.",
                                                 "Pause the video and try to prove, with the same steps, that we can factor out the scalar."),
                               al_invitar=lambda: panel.pista("filas", "punto_esc", "producto"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Seleccionamos una componente cualquiera del lado izquierdo. <bookmark mark='l1'/> Es el producto punto de la fila correspondiente por el vector. <bookmark mark='k'/> Y del producto punto <bookmark mark='l2'/> podemos sacar el escalar.""",
                                    """We select any component of the left-hand side. <bookmark mark='l1'/> It is the dot product of the corresponding row and the vector. <bookmark mark='k'/> And we can factor the scalar <bookmark mark='l2'/> out of the dot product.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[k], T0.g[3 + k]) for k in range(5)], run_time=0.8)
            self.play(*[FadeIn(T0.g[k]) for k in (0, 1, 2, 8)], run_time=0.5)
            entera(self, T0)
            paso(self, panel, ["filas"], T0, T1, f01, m01, a01, marca="l1", tenue=True)
            self.wait_until_bookmark("k")
            paso(self, panel, ["punto_esc"], T1, T2, [], m12, [], marca="l2")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Lo que queda entre paréntesis es <bookmark mark='l3'/> una componente del producto de la matriz por el vector. <bookmark mark='k'/> Y por la definición del producto de un vector por un escalar, <bookmark mark='l4'/> el escalar y el selector intercambian sus posiciones.""",
                                    """What is left inside the parentheses is <bookmark mark='l3'/> a component of the product of the matrix and the vector. <bookmark mark='k'/> And by the definition of the product of a vector by a scalar, <bookmark mark='l4'/> the scalar and the selector interchange their positions.""")) as tracker:
            paso(self, panel, ["filas"], T2, T3, f23, m23, [], marca="l3")
            self.wait_until_bookmark("k")
            paso(self, panel, ["producto"], T3, T4, [], m34, [], marca="l4")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Como esto es cierto para cualquier componente, los dos vectores son iguales: <bookmark mark='c'/> el producto de una matriz por un vector es asociativo respecto al producto por un escalar.""",
                                    """Since this holds for any component, the two vectors are equal: <bookmark mark='c'/> the product of a matrix and a vector is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Indicate(T0.tex, color=COLOR_ESCALAR), Indicate(T4.tex, color=COLOR_ESCALAR), run_time=1.2)
            self.wait_until_bookmark("c")
            self.play(Create(marco(E.tex)), run_time=0.8)
        self.wait(1.0)
        # en el silencio se retira la demostración y queda la regla, en el centro
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello], run_time=0.6)
        self.play(FadeIn(GE.tex), run_time=0.6)
        
        # el escalar a la derecha (recuadro del libro; la frase de L02-V02)
        with self.voiceover(text=tr("""Recuerde que el escalar puede escribirse a cualquier lado del vector. <bookmark mark='d'/> Si lo escribimos a la derecha, <bookmark mark='p'/> basta desplazar los paréntesis.""",
                                    """Remember that the scalar may be written on either side of the vector. <bookmark mark='d'/> If we write it on the right, <bookmark mark='p'/> we only need to move the parentheses.""")) as tracker:
            self.play(*[TransformFromCopy(GE.g[GE.ini[k]], D1.g[D1.ini[k]]) for k in range(5)], run_time=0.9)
            self.wait_until_bookmark("d")
            # λ pasa al otro lado de b (por encima) y b ocupa su sitio
            self.play(*[ReplacementTransform(D1.g[D1.ini[o]], D3.g[D3.ini[d]], path_arc=(0.9 if o == 2 else 0))
                        for o, d in ((0, 0), (1, 1), (2, 3), (3, 2), (4, 4))], run_time=0.9)
            self.wait_until_bookmark("p")
            # (Ab)λ: los paréntesis viajan desde su sitio a rodear Ab y lo demás se copia
            self.play(FadeIn(D3.g[D3.ini[5]]),
                      *[TransformFromCopy(D3.g[D3.ini[o]], D3.g[D3.ini[d]]) for o, d in ((0, 7), (2, 8), (3, 10))],
                      *[TransformFromCopy(D3.g[D3.ini[o]], D3.g[D3.ini[d]], path_arc=-0.6) for o, d in ((1, 6), (4, 9))],
                      run_time=1.2)
        self.wait(1.2)
        
        with self.voiceover(text=tr("""Ya hemos demostrado <bookmark mark='a'/> las dos reglas. <bookmark mark='l'/> Por tanto, el producto de una matriz por un vector es lineal en el vector.""",
                                    """We have now proved <bookmark mark='a'/> both rules. <bookmark mark='l'/> Therefore, the product of a matrix and a vector is linear in the vector.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(GS.tex), run_time=0.6)
            self.wait_until_bookmark("l")
            self.play(FadeTransform(cabecera, cabecera2), run_time=0.8)
        self.wait(1.0)
        
        self.pausa_media()

class L02_V07_E05_Combinacion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Matriz por una combinación lineal", "A matrix times a linear combination"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        E7 = 0.7
        Rm = matriz([T_EJ, E_EJ], COLOR_M, escala=E7)
        alto = vector_col([0, 0, 0], escala=0.85).get_brackets()   # los paréntesis de fuera, algo mayores
        X = [Rm, alto[0], vector_col(B_EJ, COLOR_A, E7), coef(2), tx("+"), vector_col(C_EJ, COLOR_C, E7), coef(3), alto[1],
             tx("="), vector_col(RB, escala=E7), coef(2), tx("+"), vector_col(RC, escala=E7), coef(3)]
        fila(X, pegados=(0, 1, 2, 5, 6, 9, 12)); VGroup(*X).move_to([0, 0.9, 0])
        rots = [Tex(t, font_size=32).set_color(c_).next_to(X[k], UP, buff=0.25)
                for k, t, c_ in ((2, tr("sábado", "Saturday"), COLOR_A), (5, tr("domingo", "Sunday"), COLOR_C),
                                 (9, tr("sábado", "Saturday"), COLOR_A), (12, tr("domingo", "Sunday"), COLOR_C))]
        for r_ in rots:
            r_.set_y(X[9].get_top()[1] + 0.3)
        rot_rac = Tex(tr("raciones", "servings"), font_size=32).set_color(GRAY_A).next_to(VGroup(*X[2:7]), DOWN, buff=0.3)
        rot_ing = Tex(tr("ingredientes", "ingredients"), font_size=32).set_color(GRAY_A).next_to(VGroup(*X[9:]), DOWN, buff=0.3)
        rot_rac.set_y(rot_ing.get_y())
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
        
        with self.voiceover(text=tr("""Volvamos a las cenas. <bookmark mark='a'/> Si en un mes preparan dos cenas como la del sábado <bookmark mark='b'/> y tres como la del domingo, las raciones del mes son esta combinación lineal de los dos vectores de raciones.""",
                                    """Let us go back to the dinners. <bookmark mark='a'/> If in one month they make two dinners like Saturday's <bookmark mark='b'/> and three like Sunday's, the servings for the month are this linear combination of the two vectors of servings.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("a")
            self.play(FadeIn(X[2]), FadeIn(X[3]), FadeIn(rots[0]), run_time=0.7)
            self.wait_until_bookmark("b")
            self.play(FadeIn(X[4]), FadeIn(X[5]), FadeIn(X[6]), FadeIn(rots[1]), run_time=0.7)
            self.play(FadeIn(rot_rac), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Para calcular los ingredientes del mes, <bookmark mark='m'/> multiplicamos la matriz de recetas por esa combinación lineal. <bookmark mark='r'/> Por las dos reglas, el resultado es la combinación lineal de los ingredientes de cada cena, con los mismos coeficientes.""",
                                    """To calculate the ingredients for the month, <bookmark mark='m'/> we multiply the matrix of recipes by that linear combination. <bookmark mark='r'/> By the two rules, the result is the linear combination of the ingredients for each dinner, with the same coefficients.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(X[0]), FadeIn(X[1]), FadeIn(X[7]), run_time=0.8)
            self.wait_until_bookmark("r")
            self.play(FadeIn(X[8]), FadeIn(X[9]), FadeIn(X[11]), FadeIn(X[12]), FadeIn(rots[2]), FadeIn(rots[3]), FadeIn(rot_ing), run_time=0.8)
            self.play(TransformFromCopy(X[3], X[10]), TransformFromCopy(X[6], X[13]), run_time=0.9)   # los mismos coeficientes
            cs = [X[3], X[6], X[10], X[13]]
            resalta(self, cs, factor=1.3)
        self.wait(1.0)
        apaga(self, cs, color=COLOR_ESCALAR, factor=1.3)
        self.play(*[FadeOut(x) for x in (*X, *rots, rot_rac, rot_ing)], run_time=0.6)
        
        with self.voiceover(text=tr("""En general, <bookmark mark='b'/> escribimos la combinación lineal como el producto de una matriz por un vector, <bookmark mark='a'/> y la multiplicamos por otra matriz.""",
                                    """In general, <bookmark mark='b'/> we write the linear combination as the product of a matrix and a vector, <bookmark mark='a'/> and we multiply it by another matrix.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(K0.g[K0.ini[2]]), FadeIn(K0.g[K0.ini[3]]), run_time=0.7)
            self.wait_until_bookmark("a")
            self.play(*[FadeIn(K0.g[K0.ini[t]]) for t in (0, 1, 4)], run_time=0.7)
            entera(self, K0)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de columnas.""",
                                    """By the definition of the product of a matrix and a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of columns.""")) as tracker:
            nace_l(self, K0, K1, f01, m01, a01, marca="l1", extra=[FadeIn(rk[0])], t_moviles=1.1)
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
        
        with self.voiceover(text=tr("""Hemos obtenido otra combinación lineal, con los mismos coeficientes. <bookmark mark='k'/> De nuevo por la definición, <bookmark mark='l4'/> es el producto de una matriz por el mismo vector: la matriz que tiene por columnas esos productos.<bookmark mark='v2'/>""",
                                    """We have obtained another linear combination, with the same coefficients. <bookmark mark='k'/> By the definition again, <bookmark mark='l4'/> it is the product of a matrix and the same vector: the matrix whose columns are those products.""")) as tracker:
            cs = [VGroup(K3.g[K3(t, 8)], K3.g[K3(t, 9)]) for t in (1, 5)]
            resalta(self, cs, factor=1.3)
            self.wait_until_bookmark("k")
            apaga(self, cs, color=COLOR_ESCALAR, factor=1.3)
            nace_l(self, K3, K4, [], m34, a34, marca="l4", extra=[FadeIn(rk[3])], t_moviles=1.2)
            entera(self, K4)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, una matriz por una combinación lineal de vectores es la combinación lineal de los productos, con los mismos coeficientes.""",
                                    """So a matrix times a linear combination of vectors is the linear combination of the products, with the same coefficients.""")) as tracker:
            self.play(Indicate(K0.tex, color=COLOR_ESCALAR), Create(marco(K3.tex)), run_time=1.2)
        self.wait(1.2)
        
        self.pausa_media()

class L02_V07_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        f1 = ley_suma(font_size=40).tex
        f2 = VGroup(ley_escalar(font_size=40).tex, Linea([MA, "(", VB, LAM, ")", "=", "(", MA, VB, ")", LAM], 40).tex).arrange(RIGHT, buff=1.0)
        f3 = Linea([MA, "(", MB, VK, ")", "=", C4], 40).tex
        rotulos = [tr("se distribuye en las sumas de vectores", "it distributes over sums of vectors"),
                   tr("asociativo respecto al producto por un escalar", "associative with respect to scalar multiplication"),
                   tr("matriz por una combinación lineal: la combinación lineal de los productos",
                      "a matrix times a linear combination: the linear combination of the products")]
        filas = VGroup(*[VGroup(f, Tex(r, font_size=36, color=GRAY_A)).arrange(DOWN, buff=0.2)
                         for f, r in zip((f1, f2, f3), rotulos)]).arrange(DOWN, buff=0.6)
        lineal = Tex(tr("Lineal en el vector", "Linear in the vector"), font_size=36).set_color(COLOR_ESCALAR)
        VGroup(lineal, filas).arrange(DOWN, buff=0.4).move_to([0, -0.45, 0])
        llave = Brace(VGroup(filas[0], filas[1]), LEFT, color=COLOR_ESCALAR)
        
        with self.voiceover(text=tr("""Resumamos. El producto de una matriz por un vector es lineal en el vector: <bookmark mark='s'/> se distribuye en las sumas de vectores <bookmark mark='p'/> y es asociativo respecto al producto por un escalar.""",
                                    """Let us sum up. The product of a matrix and a vector is linear in the vector: <bookmark mark='s'/> it distributes over sums of vectors <bookmark mark='p'/> and it is associative with respect to scalar multiplication.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.play(FadeIn(lineal), run_time=0.6)
            self.wait_until_bookmark("s")
            self.play(FadeIn(filas[0]), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(filas[1]), run_time=0.8)
            self.play(GrowFromCenter(llave), run_time=0.5)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por tanto, una matriz por una combinación lineal de vectores es la combinación lineal de los productos, con los mismos coeficientes.""",
                                    """Therefore, a matrix times a linear combination of vectors is the linear combination of the products, with the same coefficients.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos lo que ocurre al sumar matrices, o al multiplicarlas por un escalar, antes de multiplicar por el vector.<bookmark mark='v3'/>""",
                                    """In the next video we will see what happens when we add matrices, or multiply them by a scalar, before multiplying by the vector.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
