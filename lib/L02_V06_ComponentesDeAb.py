from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Matriz por vector, componente a componente", "Matrix times vector, component by component")   # Marcos, 2026-12-22

PARCIAL = [3, 4, 5]     # las notas del curso de L02-V05 (2026-12-09: sustituyen a la cena; cambiadas ese día por L02-V09)
FINAL = [8, 9, 10]
PESOS = [0.4, 0.6]      # nota del curso (6, 7, 8)
A_COLS = [[1, 1, 1], [1, 0, 1], [-2, 2, 1]]   # la matriz del ejemplo de L02-V05 (el del libro), por columnas
B_EJ = [1, 2, -3]                             # y el vector; A b = (9, -5, 0)
# Marcos, 2026-12-22: cada columna de A_COLS con su color, que conservan sus componentes en lo que sigue (escenas 2 y 4)
COLS3 = [COLOR_A, COLOR_B, COLOR_C]


def vector_col(valores, color=WHITE, escala=0.8, v_buff=0.62):
    v = IntegerMatrix([[x] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")")
    v.get_entries().set_color(color)
    return v.scale(escala)


def matriz(columnas, colores=None, escala=0.8, h_buff=0.95, v_buff=0.62):
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    for col, c in zip(m.get_columns(), colores or []):
        col.set_color(c)
    return m.scale(escala)


def con_nombre(tex, mob, font_size=48):
    return VGroup(MathTex(tex, tex_template=myTemplate, font_size=font_size), mob).arrange(RIGHT, buff=0.2)


def leyenda(rotulos, entradas, x_der, font_size=30):
    """Rótulos alineados a la derecha en x_der, cada uno a la altura de su componente (entradas)."""
    filas = VGroup(*[Tex(r, font_size=font_size) for r in rotulos])
    for f, e in zip(filas, entradas):
        f.move_to([x_der - f.width/2, e.get_y(), 0])
    return filas


def marco(mob, color=COLOR_ESCALAR, buff=0.1):
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.08, stroke_width=3)


def resalta(escena, mobs, color=COLOR_ESCALAR, factor=1.3, run_time=0.3):
    escena.play(*[x.animate.set_color(color).scale(factor) for x in mobs], run_time=run_time)


def apaga(escena, mobs, color=WHITE, factor=1.3, run_time=0.3):
    escena.play(*[x.animate.set_color(color).scale(1/factor) for x in mobs], run_time=run_time)


def senala(escena, mobs, factor=1.3, run_time=0.25):
    """La indicación habitual (más grande y en amarillo, sin recuadro; L02-V05). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def decimal(v):
    """Un entero sin decimales (8, no 8,0); si no, una cifra decimal, en español con coma (0,4), en inglés con punto."""
    if abs(v - round(v)) < 0.05:
        return str(int(round(v)))
    t = f"{v:.1f}"
    return t.replace(".", "{,}") if LANG == "es" else t


def nota(pesos):
    return [int(round(pesos[0]*a + pesos[1]*b_)) for a, b_ in zip(PARCIAL, FINAL)]


def vector_dec(valores, color=WHITE, escala=0.8, v_buff=0.62):
    """Un vector de números con decimales (los pesos) en vertical, entre paréntesis, como vector_col."""
    v = Matrix([[decimal(x)] for x in valores], v_buff=v_buff, left_bracket="(", right_bracket=")",
               element_to_mobject=lambda t: MathTex(t, tex_template=myTemplate))
    v.get_entries().set_color(color)
    return v.scale(escala)


def coef(k, font_size=48):
    return tx(decimal(k) if k >= 0 else rf"({decimal(k)})", COLOR_ESCALAR, font_size)


def num(k):
    return decimal(k) if k >= 0 else rf"({decimal(k)})"


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.06):
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:
        p.set_y(piezas[0].get_y())
    return g


def bajo(piezas, ref, y):
    g = VGroup(*piezas).set_y(y)
    g.shift((ref.get_x() - piezas[0].get_x())*RIGHT)
    return g


def nace_vector(origenes, destino):
    return [FadeIn(destino.get_brackets())] + [TransformFromCopy(VGroup(*o), d)
                                               for o, d in zip(origenes, destino.get_entries())]


def alumnos(entradas, x_der, alto=0.45):
    """Omega y sus dos amigos (Δ y Θ, Comunes.org) como rótulos de las filas: cada uno alineado a la derecha en x_der,
    a la altura de su componente. No dependen del idioma (2026-12-09, elegidos por Marcos)."""
    g = VGroup(omega(alto=alto), delta(alto=alto), theta(alto=alto))
    for c, e in zip(g, entradas):
        c.move_to([x_der - c[0].width/2, e.get_y(), 0])
    return g


def saluda(escena, criaturas, run_time=0.6):
    """Las criaturas crecen un instante y vuelven (sin cambiar de color: el amarillo es de la indicación habitual)."""
    escena.play(*[c.animate(rate_func=there_and_back).scale(1.3) for c in criaturas], run_time=run_time)


def punto_fila(fila_, vector, colores=None, font_size=44):
    """a1·v1 + a2·v2 + ... = resultado, en piezas: [a1, ·, v1, +, a2, ·, v2, ..., =, resultado].
    Índices: el término k ocupa 4k..4k+2; el igual y el resultado son las dos últimas piezas."""
    piezas = []
    for k, (a, v) in enumerate(zip(fila_, vector)):
        if k:
            piezas.append("+")
        piezas += [num(a), r"\cdot", num(v)]
    piezas += ["=", decimal(sum(a*v for a, v in zip(fila_, vector)))]
    m = MathTex(*piezas, tex_template=myTemplate, font_size=font_size)
    for k in range(len(fila_)):
        m[4*k + 2].set_color(COLOR_ESCALAR)
        if colores:
            m[4*k].set_color(colores[k])
    return m


def alinea_sumas(filas, n, ancla="izq"):
    """Coloca en columnas los sumandos de varias filas hechas con punto_fila o suma_puntos (Marcos, 2026-12-22: los «+»
    unos encima de otros, como en la combinación lineal): cada sumando, ajustado a la derecha en una casilla del ancho del
    mayor de su columna; detrás, si lo hay, el «=» y el resultado (ajustado a la izquierda). ancla="izq" conserva el borde
    izquierdo del grupo; "der", el derecho (filas ya alineadas a la derecha, como en una Matrix)."""
    m0 = filas[0]
    hueco = m0[3].get_left()[0] - m0[2].get_right()[0]
    termino = lambda m, k: VGroup(m[4*k], m[4*k + 1], m[4*k + 2])
    anchos = [max(termino(m, k).width for m in filas) for k in range(n)]
    mas = max(m[3].width for m in filas)
    total = sum(anchos) + (n - 1)*(mas + 2*hueco)
    x0 = (min(m.get_left()[0] for m in filas) if ancla == "izq"
          else max(termino(m, n - 1).get_right()[0] for m in filas) - total)
    for m in filas:
        x = x0
        for k in range(n):
            t = termino(m, k)
            t.shift((x + anchos[k] - t.get_right()[0])*RIGHT)
            x += anchos[k] + hueco
            if k < n - 1:
                m[4*k + 3].move_to([x + mas/2, m[4*k + 3].get_y(), 0])
                x += mas + hueco
        if len(m) > 4*n - 1:   # «=» y resultado
            m[4*n - 1].shift((x - m[4*n - 1].get_left()[0])*RIGHT)
            m[4*n].shift((m[4*n - 1].get_right()[0] + hueco - m[4*n].get_left()[0])*RIGHT)
    return filas


def suma_puntos(fila_, vector, colores=None, font_size=48):
    """a1·v1 + a2·v2 + ..., sin el resultado, con los mismos colores que punto_fila."""
    piezas = []
    for k, (a, v) in enumerate(zip(fila_, vector)):
        if k:
            piezas.append("+")
        piezas += [num(a), r"\cdot", num(v)]
    m = MathTex(*piezas, tex_template=myTemplate, font_size=font_size)
    for k in range(len(fila_)):
        m[4*k + 2].set_color(COLOR_ESCALAR)
        if colores:
            m[4*k].set_color(colores[k])
    return m


CAMPANITA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonidos", "campanita.wav")

# trozos de la cadena de la demostración (glifos contados con una imagen numerada, 2026-12-02)
LI = r"\elemLp{\MV{A}{b}}{i}"                                        # i|(Ab): i | ( A b )
FI = r"\VectFpE{A}{i}"                                               # (i|A): ( i | A )
# componentes del vector con subíndice, b_j (Marcos, 2026-12-05 por la tarde: con el selector la cadena tenía demasiados
# paréntesis; vuelve la escritura del libro). Solo los paréntesis exteriores del primer paso van con \Big.
T1 = r"\elemL{\big(\VectC{A}{1}b_1+\cdots+\VectC{A}{n}b_n\big)}{i}"   # i | ( A | 1 b 1 + ... + A | n b n ): 19 glifos; definición sin paréntesis (Marcos, 2026-12-05)
def S2(j): return rf"\elemL{{\big(\VectCpE*{{A}}{{{j}}}b_{j}\big)}}{{i}}"   # i | ( ( A | j ) b j )
def S3(j): return rf"\big(\elemL{{\VectCpE*{{A}}{{{j}}}}}{{i}}\big)b_{j}"    # ( i | ( A | j ) ) b j
def S4(j): return rf"\big(\elemR{{\VectFpE*{{A}}{{i}}}}{{{j}}}\big)b_{j}"    # ( ( i | A ) | j ) b j
def S5(j): return rf"\eleM{{A}}{{i}}{{{j}}}b_{j}"                               # i | A | j b j, sin paréntesis
def S6(j): return rf"\elemR{{\VectFpE*{{A}}{{i}}}}{{{j}}}b_{j}"                    # ( i | A ) | j b j: los paréntesis, en la fila
PUNTO, CD, VB = r"\cdot", r"\cdots", r"\Vect{b}"

# Colores de las letras, como en las demostraciones de L02-V07 (Marcos, 2026-12-09): la matriz en naranja y el vector, con
# sus componentes, en azul; así se sigue a dónde va cada uno en la cadena.
COLOR_MAT, COLOR_VEC = COLOR_B, COLOR_A
COLORES = {LI: {3: COLOR_MAT, 4: COLOR_VEC}, FI: {3: COLOR_MAT}, VB: {0: COLOR_VEC},
           T1: {3: COLOR_MAT, 13: COLOR_MAT, 6: COLOR_VEC, 7: COLOR_VEC, 16: COLOR_VEC, 17: COLOR_VEC}}
for _j in (1, "n"):
    COLORES[S5(_j)] = {2: COLOR_MAT, 5: COLOR_VEC, 6: COLOR_VEC}
    COLORES[S6(_j)] = {3: COLOR_MAT, 7: COLOR_VEC, 8: COLOR_VEC}
C_AB, C_LI, C_FB = {0: COLOR_MAT, 1: COLOR_VEC}, {3: COLOR_MAT, 4: COLOR_VEC}, {3: COLOR_MAT, 6: COLOR_VEC}


def tx_c(t, colores, font_size=48):
    """Como tx, con algunos glifos de color (los mismos colores que las líneas de la cadena)."""
    m = tx(t, font_size=font_size)
    for k, c in colores.items():
        m[0][k].set_color(c)
    return m
for j in ("1", "n"):   # piezas de cadenas anteriores, que ya no se usan
    COLORES.update({S2(j): {8: COLOR_VEC, 9: COLOR_VEC}, S3(j): {9: COLOR_VEC, 10: COLOR_VEC}, S4(j): {9: COLOR_VEC, 10: COLOR_VEC}})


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


def igual_trozo(lo, to, ld, td):
    return list(zip(lo(to), ld(td)))


def nace_l(escena, lo, ld, fijos=(), moviles=(), aparecen=(), marca=None, extra=(), t_fijos=0.8, t_moviles=0.9,
           tenue=False):
    """Una línea nace de la anterior (L02-V02, sin los dos tiempos): primero el igual y lo que no cambia; en la marca,
    lo que el paso mueve y lo nuevo. Comprueba que cada glifo del destino tiene origen o aparece. Con tenue=True (L02-V02,
    L01-V14/V15), lo que no cambia baja atenuado y sin el igual, que aparece (y lo fijo se enciende) cuando llega lo que el
    paso mueve: lo fijo solo no se lee como una igualdad falsa."""
    destino = list(range(len(ld.g)))
    igual = ld(0)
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
    escena.remove(*linea.g); escena.add(linea.tex)


def coloca_cadena(lineas, y_sup=0.15, salto=0.66, sangria=0.6, ancho_max=12.6):
    ancho = max(max(l.tex.width for l in lineas[1:]) + sangria, lineas[0].tex.width)
    if ancho > ancho_max:
        for l in lineas:
            l.tex.scale(ancho_max/ancho)
        sangria *= ancho_max/ancho; ancho = ancho_max
    for k, l in enumerate(lineas):
        l.tex.move_to([0, y_sup - k*salto, 0]).align_to([-ancho/2 + (sangria if k else 0), 0, 0], LEFT)


PIEZAS = {"mv":      r"\MV{A}{b}=\VectC{A}{1}b_1+\cdots+\VectC{A}{n}b_n",
          "suma":    r"\elemLp{\Vect{x}+\Vect{y}}{i}=\eleVL{x}{i}+\eleVL{y}{i}",
          "punto":   r"\Vect{x}\cdot\Vect{y}=x_1y_1+\cdots+x_ny_n",
          "escalar": r"\elemLp{\Vect{x}\lambda}{i}=\eleVLpE{x}{i}\lambda",
          "orden":   r"\elemL{\VectCpE{A}{j}}{i}=\elemR{\VectFpE{A}{i}}{j}"}


class Panel:
    """Panel de herramientas (V06, L02-V02) con dos columnas: las definiciones y las reglas del selector. Cada uso se
    cuenta con una insignia y la campanita."""
    def __init__(self, escena, izquierda, derecha, y_sup=2.95, font_size=28):
        self.escena, self.piezas, self.usos, self.contadores, self.cajas = escena, {}, {}, {}, {}
        cols = []
        for claves, titulo in ((izquierda, tr("Definiciones", "Definitions")), (derecha, tr("Regla del selector", "Selector rule"))):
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
        return Indicate(self.piezas[clave], color=COLOR_ESCALAR, scale_factor=1.12, run_time=run_time)

    def senala(self, clave):
        return Indicate(self.piezas[clave], color=COLOR_RESULTADO, scale_factor=1.12)

    def sostiene(self, claves, factor=1.1, run_time=0.25):
        """Señala las piezas de forma sostenida (amarillas y algo mayores, creciendo desde su borde izquierdo para no
        salirse de la pantalla). Devuelve copias del estado anterior, para `suelta`."""
        antes = [self.piezas[c].copy() for c in claves]
        self.escena.play(*[self.piezas[c].animate.set_color(COLOR_ESCALAR).scale(factor, about_edge=LEFT) for c in claves],
                         run_time=run_time)
        return antes

    def suelta(self, claves, antes, run_time=0.25):
        self.escena.play(*[Transform(self.piezas[c], a) for c, a in zip(claves, antes)], run_time=run_time)

    def pista(self, *claves):
        for c in claves:
            self.cajas[c] = marco(self.piezas[c])
        self.escena.play(*[self.piezas[c].animate.set_color(COLOR_ESCALAR) for c in claves],
                         *[Create(self.cajas[c]) for c in claves], run_time=0.8)

    def quita_pista(self):
        self.escena.play(*[self.piezas[c].animate.set_color(WHITE) for c in self.cajas],
                         *[FadeOut(b) for b in self.cajas.values()], run_time=0.5)
        self.cajas = {}

    def cuenta(self, clave, run_time=0.5):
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
         t_fijos=0.8, extra=(), nombra=None):
    """Un paso con panel. La pieza del panel queda señalada (amarilla y algo mayor) todo el tiempo que la voz habla de
    ella (Marcos, 2026-12-14: un parpadeo al empezar la frase era un instante y llegaba antes de usarla): desde la marca
    `nombra` (o desde ya) hasta que la línea está completa; mientras, se copia lo que no cambia, en `marca` viaja lo que
    el paso mueve y, con la línea completa, la pieza vuelve y suben los contadores con la campanita."""
    if nombra is not None:
        escena.wait_until_bookmark(nombra)
    antes = panel.sostiene(claves)
    nace_l(escena, lo, ld, fijos, moviles, aparecen, marca=marca, extra=list(extra), t_moviles=t_moviles, tenue=tenue,
           t_fijos=t_fijos)
    entera(escena, ld)
    escena.wait(max(0.1, escena.current_tracker.get_remaining_duration()))   # la pieza sigue señalada hasta que la voz acaba
    panel.suelta(claves, antes)
    for c in claves:
        panel.cuenta(c)

class L02_V06_ComponentesDeAb(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        # en dos líneas, partido por la coma (2026-12-22: en una sola, el título inglés llegaba a la marca del copyright)
        cabeza, cola = TITULO.split(", ", 1)
        portada = VGroup(Tex(cabeza + ",", tex_template=myTemplate, font_size=60),
                         Tex(cola, tex_template=myTemplate, font_size=60)).arrange(DOWN, buff=0.3).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VB_ = 0.8   # filas algo más separadas que en las demás escenas: caben los personajes como rótulos
        R = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=VB_); v23 = vector_dec(PESOS, COLOR_ESCALAR, v_buff=VB_)
        ct, ce = vector_col(PARCIAL, COLOR_A, v_buff=VB_), vector_col(FINAL, COLOR_B, v_buff=VB_)
        res = vector_col(nota(PESOS), v_buff=VB_)
        P = [R, v23, tx("="), ct, coef(PESOS[0]), tx("+"), ce, coef(PESOS[1]), tx("="), res]
        fila(P, pegados=(0, 3, 6)).move_to([0.45, 0.75, 0])
        ley = alumnos(R.get_columns()[0], R.get_left()[0] - 0.3, alto=0.55)   # Omega, Δ y Θ como rótulos de fila
        rot_t = Tex(tr("parcial", "midterm"), font_size=36).set_color(COLOR_A).next_to(R.get_columns()[0], UP, buff=0.3)
        rot_e = Tex(tr("final", "final"), font_size=36).set_color(COLOR_B).next_to(R.get_columns()[1], UP, buff=0.3)
        rot_t.set_y(R.get_top()[1] + 0.3); rot_e.set_y(rot_t.get_y() + 0.45)   # dos alturas: las columnas están juntas
        rot_ing = Tex(tr("nota del curso", "course mark"), font_size=36).next_to(P[9], UP, buff=0.35)
        rot_p = Tex(tr("pesos", "weights"), font_size=36).set_color(COLOR_ESCALAR).next_to(v23, DOWN, buff=0.28)   # auditoría 4, H4
        filas = [[PARCIAL[i], FINAL[i]] for i in range(3)]
        D = VGroup(*[punto_fila(f, PESOS, colores=[COLOR_A, COLOR_B]) for f in filas]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        D.move_to([0.3, -1.95, 0])
        
        def nace_punto(i):
            fila_R = R.get_rows()[i]
            return [TransformFromCopy(fila_R[0], D[i][0]), TransformFromCopy(v23.get_entries()[0], D[i][2]),
                    TransformFromCopy(fila_R[1], D[i][4]), TransformFromCopy(v23.get_entries()[1], D[i][6]),
                    FadeIn(D[i][1]), FadeIn(D[i][3]), FadeIn(D[i][5])]
        
        with self.voiceover(text=tr("""En este vídeo veremos otra manera de calcular el producto de una matriz por un vector: componente a componente.""",
                                    """In this video we will see another way of calculating the product of a matrix by a vector: component by component.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Como vimos en el vídeo anterior, Omega y sus dos amigos han hecho un examen parcial y otro final. <bookmark mark='m'/> Las notas de cada examen son una columna de esta matriz, <bookmark mark='p'/> y su producto por el vector de pesos da la nota del curso de cada alumno.""",
                                    """As we saw in the previous video, Omega and two friends have taken a midterm exam and a final exam. <bookmark mark='m'/> The marks of each exam are a column of this matrix, <bookmark mark='p'/> and the product of the matrix by the vector of weights gives each student's course mark.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(c, shift=0.3*UP) for c in ley], lag_ratio=0.3), run_time=1.0)
            parpadea(self, ley[0])
            self.wait_until_bookmark("m")
            self.play(FadeIn(R), FadeIn(rot_t), FadeIn(rot_e), FadeIn(v23), FadeIn(rot_p), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(P[2]), FadeIn(P[5]), *nace_vector([[x] for x in R.get_columns()[0]], ct),
                      *nace_vector([[x] for x in R.get_columns()[1]], ce),
                      TransformFromCopy(v23.get_entries()[0], P[4]), TransformFromCopy(v23.get_entries()[1], P[7]), run_time=1.0)
            self.play(FadeIn(P[8]), FadeIn(rot_ing), *nace_vector([[ct.get_entries()[i], ce.get_entries()[i], P[4], P[7]] for i in range(3)], res), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Fijémonos solo en Omega.<bookmark mark='v3'/>""",
                                    """Let us look only at Omega.""")) as tracker:
            cajas = [marco(VGroup(ley[0], R.get_rows()[0])), marco(res.get_entries()[0], color=WHITE)]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.5)
        self.wait(0.6)
        
        # cada término nace en su palabra: la nota del parcial y su peso, después la del final y su peso
        with self.voiceover(text=tr("""Su nota del curso es <bookmark mark='c'/> su nota del parcial por el peso del parcial, <bookmark mark='u'/> más su nota del final por el peso del final.""",
                                    """Omega's course mark is <bookmark mark='c'/> the mark in the midterm times the weight of the midterm, <bookmark mark='u'/> plus the mark in the final times the weight of the final.""")) as tracker:
            self.wait_until_bookmark("c")
            fila_R = R.get_rows()[0]
            self.play(TransformFromCopy(fila_R[0], D[0][0]), TransformFromCopy(v23.get_entries()[0], D[0][2]), FadeIn(D[0][1]), run_time=0.9)
            self.wait_until_bookmark("u")
            self.play(FadeIn(D[0][3]), TransformFromCopy(fila_R[1], D[0][4]), TransformFromCopy(v23.get_entries()[1], D[0][6]),
                      FadeIn(D[0][5]), run_time=0.9)
            self.play(FadeIn(D[0][-2]), TransformFromCopy(res.get_entries()[0], D[0][-1]), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es el producto punto de su fila de la matriz <bookmark mark='v'/> por el vector de pesos.<bookmark mark='v2'/>""",
                                    """It is the dot product of Omega's row of the matrix <bookmark mark='v'/> and the vector of weights.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("v")
            caja_v = marco(VGroup(*v23.get_entries()), color=WHITE)   # no verde: es el color de la tercera columna (auditoría 5, C2)
            self.play(Create(caja_v), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con los otros dos alumnos ocurre lo mismo, <bookmark mark='h'/> cada uno con su fila.<bookmark mark='v3'/>""",
                                    """The same happens with the other two students, <bookmark mark='h'/> each with their own row.""")) as tracker:
            for i, marca in ((1, None), (2, "h")):
                if marca:
                    self.wait_until_bookmark(marca)
                nuevas = [marco(VGroup(ley[i], R.get_rows()[i])), marco(res.get_entries()[i], color=WHITE)]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.play(*nace_punto(i), FadeIn(D[i][-2]), TransformFromCopy(res.get_entries()[i], D[i][-1]), run_time=1.0)
        self.wait(0.8)
        self.play(*[FadeOut(c_) for c_ in cajas + [caja_v]], run_time=0.3)
        
        # Marcos, 2026-12-09: sin «Este ejemplo ilustra una regla general, que vamos a demostrar» (anunciaba una demostración y lo
        # que sigue es otro ejemplo); la escena 2 anuncia el segundo ejemplo
        self.wait(0.9)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Componente a componente", "Component by component"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, COLS3); b = vector_col(B_EJ, COLOR_ESCALAR)
        c = [vector_col(col, cc) for col, cc in zip(A_COLS, COLS3)]; k = [coef(x) for x in B_EJ]
        AB = [sum(col[i]*x for col, x in zip(A_COLS, B_EJ)) for i in range(3)]
        res = vector_col(AB)
        P = [A, b, tx("="), c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2], tx("="), res]
        g = fila(P, pegados=(0, 3, 6, 9))
        g.scale_to_fit_width(min(g.width, 13.4)).move_to([0, 1.65, 0])   # algo mayor (auditoría 3, H7)
        filas = [[col[i] for col in A_COLS] for i in range(3)]
        D = VGroup(*[punto_fila(f, B_EJ, colores=COLS3) for f in filas]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        alinea_sumas(list(D), 3); D.move_to([0, -1.6, 0])   # los «+» unos encima de otros (Marcos, 2026-12-22)
        GL = Linea([LI, "=", FI, PUNTO, VB], 48); G = GL.tex.move_to([0, -1.3, 0])
        # los órdenes en pantalla, con la fórmula (la voz no los repite; auditoría 3, H5)
        ORD = tx(r"\Mat{A}\in\R[m\times n],\ \Vect{b}\in\R[n],\ i=1:m", font_size=38).next_to(G, DOWN, buff=0.55)
        
        def nace_punto(i):
            fila_A = A.get_rows()[i]
            return ([TransformFromCopy(fila_A[j], D[i][4*j]) for j in range(3)] +
                    [TransformFromCopy(b.get_entries()[j], D[i][4*j + 2]) for j in range(3)] +
                    [FadeIn(D[i][m]) for m in (1, 3, 5, 7, 9, 11)] + [TransformFromCopy(res.get_entries()[i], D[i][12])])
        
        with self.voiceover(text=tr("""Veamos otro ejemplo.<bookmark mark='v3'/>""",
                                    """Let us look at another example.<bookmark mark='v3'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
        self.wait(0.3)
        
        with self.voiceover(text=tr("""Tomemos esta matriz y este vector. <bookmark mark='c'/> Su producto es esta combinación lineal de las columnas de la matriz.""",
                                    """Take this matrix and this vector. <bookmark mark='c'/> Their product is this linear combination of the columns of the matrix.""")) as tracker:
            self.play(FadeIn(A), FadeIn(b), run_time=1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(P[2]), FadeIn(P[5]), FadeIn(P[8]),
                      *sum([nace_vector([[x] for x in A.get_columns()[j]], c[j]) for j in range(3)], []),
                      *[TransformFromCopy(b.get_entries()[j], k[j]) for j in range(3)], run_time=1.1)
            self.play(FadeIn(P[11]), *nace_vector([[c[j].get_entries()[i] for j in range(3)] + k for i in range(3)], res), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La primera componente del resultado <bookmark mark='f'/> es el producto punto de la primera fila de la matriz <bookmark mark='v'/> por el vector.""",
                                    """The first component of the result <bookmark mark='f'/> is the dot product of the first row of the matrix <bookmark mark='v'/> and the vector.""")) as tracker:
            cajas = [marco(res.get_entries()[0], color=WHITE)]
            self.play(Create(cajas[0]), run_time=0.4)
            self.wait_until_bookmark("f")
            cajas.append(marco(A.get_rows()[0]))
            self.play(Create(cajas[1]), run_time=0.4)
            self.wait_until_bookmark("v")
            caja_b = marco(VGroup(*b.get_entries()), color=WHITE)   # no verde: es el color de la tercera columna
            self.play(Create(caja_b), run_time=0.4)
            self.play(*nace_punto(0), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda, el de la segunda fila; <bookmark mark='t'/> y la tercera, el de la tercera.""",
                                    """For the second component we use the second row; <bookmark mark='t'/> and for the third, the third row.""")) as tracker:
            for i, marca in ((1, None), (2, "t")):
                if marca:
                    self.wait_until_bookmark(marca)
                nuevas = [marco(res.get_entries()[i], color=WHITE), marco(A.get_rows()[i])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.play(*nace_punto(i), run_time=1.0)
        self.wait(1.0)
        
        # sin «En general» (Marcos, 2026-12-09: lo que se dice ocurre siempre); el lado izquierdo nace con «La componente» y el
        # derecho en «es el producto punto», como en el resumen
        # el ejemplo se atenúa al nacer la fórmula general: su azul es la primera columna, y el de la fórmula, el vector
        # (auditoría 5, O1)
        # Lo que hay del ejemplo en pantalla son en parte copias de TransformFromCopy, y bajo cada componente del resultado quedan
        # unas quince copias invisibles: se atenúan solo los trazos visibles de la franja de arriba (sin la marca del copyright),
        # porque con todas al 35 % se sumaban y el resultado seguía brillando.
        fuera = {id(x) for m in cajas + [caja_b, D, cabecera] for x in m.get_family()}
        ejemplo = VGroup(*{id(x): x for m in self.mobjects for x in m.get_family()
                           if not x.submobjects and id(x) not in fuera and x.has_points() and x.get_fill_opacity() > 0.01
                           and 0.8 < x.get_center()[1] < 3 and x.get_center()[0] < 6.5}.values())
        self.play(*[FadeOut(c_) for c_ in cajas + [caja_b]], FadeOut(D), ejemplo.animate.set_opacity(0.35), run_time=0.5)
        with self.voiceover(text=tr("""La componente i-ésima del producto de una matriz por un vector <bookmark mark='d'/> es el producto punto de la fila correspondiente de la matriz por el vector.<bookmark mark='v3'/>""",
                                    """The i-th component of the product of a matrix by a vector <bookmark mark='d'/> is the dot product of the corresponding row of the matrix and the vector.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(VGroup(*[GL.g[k] for k in GL(0)])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*[GL.g[k] for t_ in range(1, 5) for k in GL(t_)])), FadeIn(ORD), run_time=0.8)
            self.play(Create(marco(G)), run_time=0.5)
        self.wait(1.2)   # entre escenas, 1,2 s (antes 3 s; Marcos, 2026-12-09)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Demostración", "Proof"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["mv", "suma", "punto"], ["orden"])   # de las reglas del selector, solo el orden de selección es un paso
        E = Linea([LI, "=", FI, PUNTO, VB], 42)
        E.tex.move_to([0, 2.1, 0])   # arriba y centrado, en el hueco entre los paneles, como en L02-V07 (Marcos, 2026-12-22: estaba bajo y a la derecha)
        B0 = Linea([LI], 44)   # cadena a 44 pt (2026-12-05)
        B1 = Linea(["=", T1], 44)
        B2 = Linea(["=", S5(1), "+", CD, "+", S5("n")], 44)   # i|A|1 b_1 + ... : sin paréntesis
        B3 = Linea(["=", S6(1), "+", CD, "+", S6("n")], 44)   # (i|A)|1 b_1 + ... : los paréntesis, en la fila
        B5 = Linea(["=", FI, PUNTO, VB], 44)
        coloca_cadena([B0, B1, B2, B3, B5], y_sup=-0.15, salto=0.78)
        
        # B0 -> B1 (matriz por vector): i, | y los paréntesis se quedan; A y b viajan a los dos sumandos
        f01 = [(0, B1(1, 0)), (1, B1(1, 1)), (2, B1(1, 2)), (5, B1(1, 18))]
        m01 = [(3, B1(1, 3)), (3, B1(1, 13)), (4, B1(1, 6)), (4, B1(1, 16))]
        a01 = [B1(1, k) for k in (4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 17)]
        # B1 -> B2 (suma: distribuir el selector): i y la barra viajan a cada sumando; no queda ningún paréntesis
        f12 = ([(B1(1, 3 + k), B2(1, 2 + k)) for k in range(5)] + [(B1(1, 13 + k), B2(5, 2 + k)) for k in range(5)] +
               [(B1(1, 8), B2(2, 0))] + [(B1(1, 9 + k), B2(3, k)) for k in range(3)] + [(B1(1, 12), B2(4, 0))])
        m12 = [(B1(1, o), B2(t, o)) for t in (1, 5) for o in (0, 1)]
        # B2 -> B3 (orden de selección): nada se mueve salvo para hacer sitio; aparecen los paréntesis de la fila (i|A)
        f23 = [(B2(t, o), B3(t, d)) for t in (1, 5) for o, d in ((0, 1), (1, 2), (2, 3), (3, 5), (4, 6), (5, 7), (6, 8))]
        f23 += igual_trozo(B2, 2, B3, 2) + igual_trozo(B2, 3, B3, 3) + igual_trozo(B2, 4, B3, 4)
        a23 = [B3(t, k) for t in (1, 5) for k in (0, 4)]
        # B3 -> B5 (producto punto): la fila (i|A) y las componentes b_j se reúnen
        m45 = [(B3(t, k), B5(1, k)) for t in (1, 5) for k in range(5)] + [(B3(t, 7), B5(3, 0)) for t in (1, 5)]
        a45 = [B5(2, 0)]
        
        # Marcos, 2026-12-14 (auditoría 4, H6): el panel se presenta sin recitar sus piezas; cada paso nombra la suya
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='d'/> Contamos con tres definiciones <bookmark mark='r'/> y con una regla del selector.<bookmark mark='v2'/>""",
                                    """Let us prove it. <bookmark mark='d'/> We can use three definitions <bookmark mark='r'/> and one selector rule.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E.tex), run_time=1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(panel.izq), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(panel.der), run_time=0.6)
        self.wait(1.0)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\elemLp{\MV{A}{b}}{i}=\VectFpE{A}{i}\cdot\Vect{b}$.",
                                             r"Prove that $\elemLp{\MV{A}{b}}{i}=\VectFpE{A}{i}\cdot\Vect{b}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la componente i-ésima del producto es el producto punto de la fila correspondiente de la matriz por el vector.",
                                                 "Pause the video and try to prove that the i-th component of the product is the dot product of the corresponding row of the matrix and the vector."),
                               al_invitar=lambda: panel.pista("mv", "suma", "punto", "orden"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Partimos del lado izquierdo. <bookmark mark='n'/> Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de las columnas de la matriz.""",
                                    """We start from the left-hand side. <bookmark mark='n'/> By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of the columns of the matrix.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[i], B0.g[i]) for i in range(len(B0.g))], run_time=0.9)
            entera(self, B0)
            paso(self, panel, ["mv"], B0, B1, f01, m01, a01, marca="l1", nombra="n")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad distributiva del selector, que sale de la definición de la suma de vectores, <bookmark mark='l2'/> seleccionamos en cada sumando.<bookmark mark='v2'/>""",
                                    """By the distributive property of the selector, which follows from the definition of vector addition, <bookmark mark='l2'/> we select in each term.""")) as tracker:
            paso(self, panel, ["suma"], B1, B2, f12, m12, marca="l2", tenue=True)   # sin igualdad falsa (auditoría 3, H2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como da igual el orden de selección, <bookmark mark='l3'/> seleccionamos la fila primero.""",
                                    """And since the order of selection does not matter, <bookmark mark='l3'/> we select the row first.""")) as tracker:
            paso(self, panel, ["orden"], B2, B3, f23, [], a23, marca="l3")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo que queda es una suma de productos de componentes: <bookmark mark='c'/> las de esa fila de la matriz <bookmark mark='v'/> por las del vector. <bookmark mark='n'/> Por la definición, <bookmark mark='l5'/> es su producto punto.""",
                                    """What is left is a sum of products: <bookmark mark='c'/> the components of that row of the matrix <bookmark mark='v'/> times the components of the vector. <bookmark mark='n'/> By the definition, <bookmark mark='l5'/> it is their dot product.""")) as tracker:
            self.wait_until_bookmark("c")
            # sin recuadros, que se pisaban (Marcos, 2026-12-05): cada grupo crece en su palabra, a la manera habitual
            # los paréntesis de (i|A) no se destacan (Marcos, 2026-12-09): solo i|A y el índice de la componente
            # solo la fila i|A y solo las b, sin índices: son los símbolos que aparecen en la línea siguiente (Marcos, 2026-12-09)
            fila_ = [B3.g[B3(t, k)] for t in (1, 5) for k in (1, 2, 3)]
            vec_ = [B3.g[B3(t, k)] for t in (1, 5) for k in (7,)]
            a_f = senala(self, fila_, factor=1.12)
            self.wait_until_bookmark("v")
            self.play(*[Transform(x, a_) for x, a_ in zip(fila_, a_f)], *[x.animate.set_color(COLOR_ESCALAR).scale(1.3) for x in vec_], run_time=0.25)
            # auditoría 4, H5: la línea se escribe mientras la voz dice «es su producto punto», y el igual llega con ella;
            # la definición del panel queda señalada desde «Por la definición» (marca n injertada)
            paso(self, panel, ["punto"], B3, B5, [], m45, a45, marca="l5", nombra="n", tenue=True, t_fijos=0.3, t_moviles=0.9,
                 extra=[x.animate.set_color(COLOR_VEC).scale(1 / 1.3) for x in vec_])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, cada componente del producto es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """So each component of the product is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(Indicate(B0.tex, color=COLOR_ESCALAR), Indicate(B5.tex, color=COLOR_ESCALAR), Create(marco(E.tex)), run_time=1.4)
        self.wait(1.0)
        
        # la igualdad como regla asociativa nueva (Marcos, 2026-12-05): los paréntesis se desplazan y aparece el punto
        with self.voiceover(text=tr("""Es una nueva regla asociativa: <bookmark mark='p'/> podemos desplazar los paréntesis, y <bookmark mark='d'/> escribimos el punto para indicar el producto punto de los dos vectores.<bookmark mark='v3'/>""",
                                    """It is a new associative rule: <bookmark mark='p'/> we can move the parentheses, and <bookmark mark='d'/> we write the dot to indicate the dot product of the two vectors.""")) as tracker:
            # la cadena se retira y, bajo el enunciado, una copia del lado izquierdo: los paréntesis viajan y aparece el punto
            R0 = Linea([LI], 60); R1 = Linea([FI, PUNTO, VB], 60)
            R0.tex.move_to([0, -1.3, 0]); R1.tex.move_to([0, -1.3, 0])
            self.play(*[FadeOut(B_.tex) for B_ in (B0, B1, B2, B3, B5)], run_time=0.5)
            self.play(*[TransformFromCopy(E.g[E(0, k)], R0.g[k]) for k in range(6)], run_time=0.8)
            self.wait_until_bookmark("p")
            viaje = [(0, 1), (1, 2), (3, 3), (4, R1(2, 0)), (2, 0), (5, 4)]   # i, |, A, b; ( y ) pasan a rodear i|A
            for k in (2, 5): R0.g[k].set_color(COLOR_ESCALAR)
            self.play(*[Transform(R0.g[o], R1.g[d].copy().set_color(COLOR_ESCALAR) if o in (2, 5) else R1.g[d].copy()) for o, d in viaje], run_time=1.2)
            self.wait_until_bookmark("d")
            pt_ = R1.g[R1(1, 0)].copy().set_color(COLOR_ESCALAR).scale(2.2)
            self.play(FadeIn(pt_, scale=3), run_time=0.4)
            self.wait(max(0.1, tracker.get_remaining_duration()))
            self.play(pt_.animate.scale(1 / 2.2).set_color(WHITE), *[R0.g[k].animate.set_color(WHITE) for k in (2, 5)], run_time=0.3)
        self.wait(1.5)   # tras la demostración, 1,5 s (antes 3 s)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Por columnas o por filas", "By columns or by rows"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, COLS3, escala=0.7); b = vector_col(B_EJ, COLOR_ESCALAR, escala=0.7)
        VGroup(A, b).arrange(RIGHT, buff=0.08).move_to([0, 2.05, 0])
        AB = [sum(col[i]*x for col, x in zip(A_COLS, B_EJ)) for i in range(3)]
        c = [vector_col(col, cc) for col, cc in zip(A_COLS, COLS3)]; k = [coef(x) for x in B_EJ]
        res1 = vector_col(AB)
        LC = [c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2], tx("="), res1]
        fila(LC, pegados=(0, 3, 6)).move_to([1.0, -0.05, 0])
        filas = [[col[i] for col in A_COLS] for i in range(3)]
        Mf = Matrix([[str(i)] for i in range(3)], v_buff=0.62, left_bracket="(", right_bracket=")",
                    element_to_mobject=lambda t: suma_puntos(filas[int(t)], B_EJ, COLS3)).scale(0.8)
        alinea_sumas(list(Mf.get_entries()), 3, ancla="der")   # los «+» unos encima de otros (Marcos, 2026-12-22)
        res2 = vector_col(AB)
        LF = [Mf, tx("="), res2]
        fila(LF).move_to([1.0, -2.35, 0])
        rot_c = Tex(tr("por columnas", "by columns"), font_size=40).move_to([-5.0, LC[0].get_y(), 0])
        rot_f = Tex(tr("por filas", "by rows"), font_size=40).move_to([-5.0, LF[0].get_y(), 0])
        
        with self.voiceover(text=tr("""Tenemos entonces dos maneras de calcular el mismo producto.""",
                                    """So we have two ways of calculating the same product.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(b), run_time=1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por columnas, <bookmark mark='c'/> es una combinación lineal de las columnas de la matriz.""",
                                    """By columns, <bookmark mark='c'/> it is a linear combination of the columns of the matrix.""")) as tracker:
            self.play(FadeIn(rot_c), run_time=0.5)
            self.wait_until_bookmark("c")
            cajas = [marco(col, color=cc) for col, cc in zip(A.get_columns(), COLS3)]
            self.play(*[Create(c_) for c_ in cajas], FadeIn(LC[2]), FadeIn(LC[5]),
                      *sum([nace_vector([[x] for x in A.get_columns()[j]], c[j]) for j in range(3)], []),
                      *[TransformFromCopy(b.get_entries()[j], k[j]) for j in range(3)], run_time=1.1)
            self.play(FadeIn(LC[8]), *nace_vector([[c[j].get_entries()[i] for j in range(3)] + k for i in range(3)], res1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por filas, <bookmark mark='f'/> cada componente es el producto punto de la fila correspondiente por el vector.""",
                                    """By rows, <bookmark mark='f'/> each component is the dot product of the corresponding row and the vector.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(rot_f), *[FadeOut(c_) for c_ in cajas], run_time=0.5)
            self.wait_until_bookmark("f")
            cajas = [marco(fila_) for fila_ in A.get_rows()]
            self.play(*[Create(c_) for c_ in cajas], FadeIn(Mf.get_brackets()),
                      *[TransformFromCopy(VGroup(A.get_rows()[i], b), Mf.get_entries()[i]) for i in range(3)], run_time=1.2)
            self.play(FadeIn(LF[1]), *nace_vector([[Mf.get_entries()[i]] for i in range(3)], res2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos dan el mismo vector. <bookmark mark='p'/> La primera es la definición del producto; <bookmark mark='s'/> la segunda es una forma alternativa, en la que <bookmark mark='cp'/> cada componente se calcula con un producto punto.""",
                                    """Both give the same vector. <bookmark mark='p'/> The first is the definition of the product; <bookmark mark='s'/> the second is an alternative form, in which <bookmark mark='cp'/> each component is calculated with a dot product.""")) as tracker:
            nuevas = [marco(res1, color=WHITE), marco(res2, color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
            cajas = nuevas
            self.wait_until_bookmark("p")
            nuevas = [marco(VGroup(*LC), color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
            cajas = nuevas
            self.wait_until_bookmark("s")
            nuevas = [marco(VGroup(*LF), color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
            cajas = nuevas
            # Marcos, 2026-12-23: a modo de ejemplo, la primera componente: la primera fila, el vector y la primera suma de
            # productos, recuadrados en «cada componente» (marca injertada, sin toma nueva)
            self.wait_until_bookmark("cp")
            nuevas = [marco(A.get_rows()[0]), marco(VGroup(*b.get_entries())), marco(Mf.get_entries()[0], buff=0.05)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
        self.wait(1.9)   # Marcos, 2026-12-23: tiempo para ver lo recuadrado antes de cambiar de escena (antes 1,2 s; 2,2 era demasiado)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Una sola fila", "A single row"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F1, B1V = [1, 2, 3], [2, 1, 1]          # A = [1 2 3], b = (2, 1, 1); A b = (7,)
        A = matriz([[x] for x in F1], escala=0.8); b = vector_col(B1V, COLOR_ESCALAR, escala=0.7)
        nA = con_nombre(r"\Mat{A}=", A); nb = con_nombre(r"\Vect{b}=", b)
        nA[0][0][0].set_color(COLOR_MAT); nb[0][0][0].set_color(COLOR_VEC)   # las letras, como en las fórmulas de debajo (auditoría 4, H3)
        VGroup(nA, nb).arrange(RIGHT, buff=1.6).move_to([0, 2.0, 0])
        orden = tx_c(r"\Mat{A}\in\R[1\times 3]", {0: COLOR_MAT}, font_size=40).next_to(A, DOWN, buff=0.35)
        # Ab = (1,)2 + (2,)1 + (3,)1 = (7,)
        cs = [tx(rf"({x},)") for x in F1]; ks = [coef(x) for x in B1V]
        res = tx(r"(7,)")
        LC = [tx_c(r"\MV{A}{b}", C_AB), tx("="), cs[0], ks[0], tx("+"), cs[1], ks[1], tx("+"), cs[2], ks[2], tx("="), res]
        fila(LC, pegados=(2, 5, 8)).move_to([0, 0.15, 0])
        # 1|(Ab) = (1|A)·b = 1·2 + 2·1 + 3·1 = 7
        pf = punto_fila(F1, B1V)
        LP = [tx_c(r"\elemLp{\MV{A}{b}}{1}", C_LI, font_size=44), tx("=", font_size=44), tx_c(r"\VectFpE{A}{1}\cdot\Vect{b}", C_FB, font_size=44),
              tx("=", font_size=44), pf]
        fila(LP).move_to([0, -1.05, 0])
        # la comparación: el vector (7,) frente al número 7
        izq = tx_c(r"\MV{A}{b}", C_AB); dif = tx(r"\neq", COLOR_ESCALAR); der = tx_c(r"\VectFpE{A}{1}\cdot\Vect{b}", C_FB)
        fila([izq, dif, der], buff=0.5).move_to([0, -2.3, 0])
        izq_sel = tx_c(r"\elemLp{\MV{A}{b}}{1}", C_LI).move_to(izq, aligned_edge=RIGHT)
        igual = tx("=").move_to(dif)
        val_i = VGroup(tx(r"(7,)", font_size=44), Tex(tr("vector", "vector"), font_size=38).set_color(GRAY_B)).arrange(RIGHT, buff=0.3)
        val_d = VGroup(tx("7", font_size=44), Tex(tr("número", "number"), font_size=38).set_color(GRAY_B)).arrange(RIGHT, buff=0.3)
        val_i.next_to(izq, DOWN, buff=0.3); val_d.next_to(der, DOWN, buff=0.3)
        # la matriz como sistema de vectores, [(1,); (2,); (3,);] (L01-V09; Marcos, 2026-12-14): se ve de dónde salen los vectores
        # de una componente; la matriz vuelve después a su forma. Los destinos son copias: A sigue siendo el objeto en pantalla.
        SIS = MathTex(r"\big[", *[x for k in F1 for x in (rf"({k},)", r";\,")], r"\big]", tex_template=myTemplate, font_size=40)
        SIS.move_to(A, aligned_edge=LEFT)
        A_num = A.copy()
        
        with self.voiceover(text=tr("""Veamos un caso particular: <bookmark mark='u'/> una matriz con una sola fila. Su producto por un vector se parece mucho al producto punto, y conviene no confundirlos.<bookmark mark='v2'/>""",
                                    """Let us look at a special case: <bookmark mark='u'/> a matrix with a single row. Its product by a vector looks very much like a dot product, and the two should not be confused.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nb), run_time=1)
            self.wait_until_bookmark("u")
            caja = marco(A.get_rows()[0])
            self.play(Create(caja), FadeIn(orden), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sus columnas son vectores de una sola componente, <bookmark mark='c'/> así que la combinación lineal también lo es.""",
                                    """Its columns are vectors with a single component, <bookmark mark='c'/> so the linear combination is also a vector with a single component.""")) as tracker:
            # «Ab =» llega con los coeficientes: con las columnas sueltas se leería una igualdad falsa (auditoría 3, H3)
            self.play(FadeOut(caja), Transform(A.get_brackets()[0], SIS[0].copy()), Transform(A.get_brackets()[1], SIS[-1].copy()),
                      *[Transform(A.get_entries()[j], SIS[1 + 2*j].copy()) for j in range(3)],
                      *[FadeIn(SIS[2 + 2*j]) for j in range(3)], run_time=0.9)
            self.play(*[TransformFromCopy(A.get_entries()[j], cs[j]) for j in range(3)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(LC[0]), FadeIn(LC[1]), FadeIn(LC[4]), FadeIn(LC[7]),
                      *[TransformFromCopy(b.get_entries()[j], ks[j]) for j in range(3)], run_time=0.8)
            self.play(FadeIn(LC[10]), TransformFromCopy(VGroup(*cs, *ks), res), run_time=0.8)
        self.play(Transform(A.get_brackets()[0], A_num.get_brackets()[0]), Transform(A.get_brackets()[1], A_num.get_brackets()[1]),
                  *[Transform(A.get_entries()[j], A_num.get_entries()[j]) for j in range(3)],
                  *[FadeOut(SIS[2 + 2*j]) for j in range(3)], run_time=0.7)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Esa única componente <bookmark mark='f'/> es el producto punto de la fila de la matriz <bookmark mark='v'/> por el vector.""",
                                    """That single component <bookmark mark='f'/> is the dot product of the row of the matrix <bookmark mark='v'/> and the vector.""")) as tracker:
            # solo el 7 de dentro de (7,), no el vector (auditoría 3, H7)
            siete = [res[0][1]]; a7 = senala(self, siete)
            self.wait_until_bookmark("f")
            suelta(self, siete, a7)
            cajas = [marco(A.get_rows()[0])]
            self.play(Create(cajas[-1]), FadeIn(LP[0]), FadeIn(LP[1]), FadeIn(LP[2]), run_time=0.5)
            self.wait_until_bookmark("v")
            cajas.append(marco(VGroup(*b.get_entries()), color=WHITE, buff=0.08))   # por dentro de los paréntesis, como la fila; blanco, no verde (auditoría 5, C2)
            self.play(Create(cajas[-1]), run_time=0.4)
            self.play(FadeIn(LP[3]), *[TransformFromCopy(A.get_entries()[j], pf[4*j]) for j in range(3)],
                      *[TransformFromCopy(b.get_entries()[j], pf[4*j + 2]) for j in range(3)],
                      *[FadeIn(pf[m]) for m in (1, 3, 5, 7, 9, 11)], FadeIn(pf[12]), run_time=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Atención: <bookmark mark='p'/> el producto de la matriz por el vector es un vector con una componente; <bookmark mark='n'/> el producto punto es un número.""",
                                    """Note: <bookmark mark='p'/> the product of the matrix by the vector is a vector with one component; <bookmark mark='n'/> the dot product is a number.<bookmark mark='v3'/>""")) as tracker:
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.4)
            self.wait_until_bookmark("p")
            cajas = [marco(res, color=WHITE)]
            self.play(Create(cajas[0]), TransformFromCopy(LC[0], izq), TransformFromCopy(res, val_i[0]), FadeIn(val_i[1]), run_time=0.9)
            self.wait_until_bookmark("n")
            nuevas = [marco(pf[12], color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas],
                      TransformFromCopy(LP[2], der), TransformFromCopy(pf[12], val_d[0]), FadeIn(val_d[1]), run_time=0.9)
            cajas = nuevas
            self.play(FadeIn(dif, scale=1.3), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Para pasar del vector al número, <bookmark mark='s'/> seleccionamos su única componente.<bookmark mark='v3'/>""",
                                    """To go from the vector to the number, <bookmark mark='s'/> we select its only component.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(FadeTransform(izq, izq_sel), FadeTransform(dif, igual), FadeOut(val_i), FadeOut(val_d), run_time=0.8)
            self.play(Create(marco(VGroup(izq_sel, der), color=COLOR_ESCALAR)), run_time=0.5)
        self.wait(1.2)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # repartido en altura, como el resumen de L02-V02 (auditoría 3, H6)
        GL = Linea([LI, "=", FI, PUNTO, VB], 52); G = GL.tex.move_to([0, 1.85, 0])
        ORD = tx(r"\Mat{A}\in\R[m\times n],\ \Vect{b}\in\R[n],\ i=1:m", font_size=38).next_to(G, DOWN, buff=0.4)
        rot = Tex(tr("cada componente: el producto punto de la fila correspondiente por el vector",
                     "each component: the dot product of the corresponding row and the vector"), font_size=36)
        rot.set_color(COLOR_ESCALAR).next_to(ORD, DOWN, buff=0.4)
        # con una sola fila, el ejemplo de la escena 5 en vez del caso i = 1 de la fórmula de arriba (Marcos, 2026-12-14); la voz
        # no lo describe
        EJ = [matriz([[x] for x in (1, 2, 3)], escala=0.8), vector_col([2, 1, 1], COLOR_ESCALAR, escala=0.7), tx("="), tx(r"(7,)")]
        G1 = fila(EJ, pegados=(0,)).move_to([0, -1.7, 0])
        rot1 = Tex(tr(r"una sola fila: un vector de $\R[1]$", r"a single row: a vector of $\R[1]$"), tex_template=myTemplate, font_size=36)
        rot1.set_color(COLOR_ESCALAR).next_to(G1, DOWN, buff=0.35)
        
        # el lado izquierdo en «La componente», el derecho en «es el producto punto» (marca i injertada sin sintetizar)
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='i'/> La componente i-ésima del producto de una matriz por un vector <bookmark mark='d'/> es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """Let us sum up. <bookmark mark='i'/> The i-th component of the product of a matrix by a vector <bookmark mark='d'/> is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*[GL.g[k] for k in GL(0)])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*[GL.g[k] for t in range(1, 5) for k in GL(t)])), FadeIn(ORD), FadeIn(rot), run_time=0.8)
        self.wait(1.0)
        
        # la regla asociativa, también en el resumen (Marcos, 2026-12-05)
        with self.voiceover(text=tr("""Es una regla asociativa. <bookmark mark='p'/> Al desplazar los paréntesis, <bookmark mark='d'/> escribimos el punto para indicar el producto punto de la fila por el vector.<bookmark mark='v2'/>""",
                                    """It is an associative rule. <bookmark mark='p'/> When we move the parentheses, <bookmark mark='d'/> we write the dot to indicate the dot product of the row and the vector.""")) as tracker:
            self.wait_until_bookmark("p")
            par_ = [GL.g[GL(0, 2)], GL.g[GL(0, 5)], GL.g[GL(2, 0)], GL.g[GL(2, 4)]]
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.25) for x in par_], run_time=0.25)
            self.wait_until_bookmark("d")
            pt_ = GL.g[GL(3, 0)]
            self.play(*[x.animate.set_color(WHITE).scale(1 / 1.25) for x in par_], pt_.animate.set_color(COLOR_ESCALAR).scale(2.2), run_time=0.25)
            self.wait(max(0.1, tracker.get_remaining_duration()))
            self.play(pt_.animate.set_color(WHITE).scale(1 / 2.2), run_time=0.25)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con una sola fila, <bookmark mark='u'/> el producto de la matriz por el vector es un vector de R uno: una lista con un solo número.""",
                                    """With a single row, <bookmark mark='u'/> the product of the matrix by the vector is a vector of R one: a list with a single number.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(G1), FadeIn(rot1), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las propiedades del producto de una matriz por un vector.<bookmark mark='v3'/>""",
                                    """In the next video we will see the properties of the product of a matrix by a vector.""")) as tracker:
            pass
        
        self.pausa_media()

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V06_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        # en dos líneas, partido por la coma (2026-12-22: en una sola, el título inglés llegaba a la marca del copyright)
        cabeza, cola = TITULO.split(", ", 1)
        portada = VGroup(Tex(cabeza + ",", tex_template=myTemplate, font_size=60),
                         Tex(cola, tex_template=myTemplate, font_size=60)).arrange(DOWN, buff=0.3).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V06_E01_Notas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        VB_ = 0.8   # filas algo más separadas que en las demás escenas: caben los personajes como rótulos
        R = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=VB_); v23 = vector_dec(PESOS, COLOR_ESCALAR, v_buff=VB_)
        ct, ce = vector_col(PARCIAL, COLOR_A, v_buff=VB_), vector_col(FINAL, COLOR_B, v_buff=VB_)
        res = vector_col(nota(PESOS), v_buff=VB_)
        P = [R, v23, tx("="), ct, coef(PESOS[0]), tx("+"), ce, coef(PESOS[1]), tx("="), res]
        fila(P, pegados=(0, 3, 6)).move_to([0.45, 0.75, 0])
        ley = alumnos(R.get_columns()[0], R.get_left()[0] - 0.3, alto=0.55)   # Omega, Δ y Θ como rótulos de fila
        rot_t = Tex(tr("parcial", "midterm"), font_size=36).set_color(COLOR_A).next_to(R.get_columns()[0], UP, buff=0.3)
        rot_e = Tex(tr("final", "final"), font_size=36).set_color(COLOR_B).next_to(R.get_columns()[1], UP, buff=0.3)
        rot_t.set_y(R.get_top()[1] + 0.3); rot_e.set_y(rot_t.get_y() + 0.45)   # dos alturas: las columnas están juntas
        rot_ing = Tex(tr("nota del curso", "course mark"), font_size=36).next_to(P[9], UP, buff=0.35)
        rot_p = Tex(tr("pesos", "weights"), font_size=36).set_color(COLOR_ESCALAR).next_to(v23, DOWN, buff=0.28)   # auditoría 4, H4
        filas = [[PARCIAL[i], FINAL[i]] for i in range(3)]
        D = VGroup(*[punto_fila(f, PESOS, colores=[COLOR_A, COLOR_B]) for f in filas]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        D.move_to([0.3, -1.95, 0])
        
        def nace_punto(i):
            fila_R = R.get_rows()[i]
            return [TransformFromCopy(fila_R[0], D[i][0]), TransformFromCopy(v23.get_entries()[0], D[i][2]),
                    TransformFromCopy(fila_R[1], D[i][4]), TransformFromCopy(v23.get_entries()[1], D[i][6]),
                    FadeIn(D[i][1]), FadeIn(D[i][3]), FadeIn(D[i][5])]
        
        with self.voiceover(text=tr("""En este vídeo veremos otra manera de calcular el producto de una matriz por un vector: componente a componente.""",
                                    """In this video we will see another way of calculating the product of a matrix by a vector: component by component.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Como vimos en el vídeo anterior, Omega y sus dos amigos han hecho un examen parcial y otro final. <bookmark mark='m'/> Las notas de cada examen son una columna de esta matriz, <bookmark mark='p'/> y su producto por el vector de pesos da la nota del curso de cada alumno.""",
                                    """As we saw in the previous video, Omega and two friends have taken a midterm exam and a final exam. <bookmark mark='m'/> The marks of each exam are a column of this matrix, <bookmark mark='p'/> and the product of the matrix by the vector of weights gives each student's course mark.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(c, shift=0.3*UP) for c in ley], lag_ratio=0.3), run_time=1.0)
            parpadea(self, ley[0])
            self.wait_until_bookmark("m")
            self.play(FadeIn(R), FadeIn(rot_t), FadeIn(rot_e), FadeIn(v23), FadeIn(rot_p), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(P[2]), FadeIn(P[5]), *nace_vector([[x] for x in R.get_columns()[0]], ct),
                      *nace_vector([[x] for x in R.get_columns()[1]], ce),
                      TransformFromCopy(v23.get_entries()[0], P[4]), TransformFromCopy(v23.get_entries()[1], P[7]), run_time=1.0)
            self.play(FadeIn(P[8]), FadeIn(rot_ing), *nace_vector([[ct.get_entries()[i], ce.get_entries()[i], P[4], P[7]] for i in range(3)], res), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Fijémonos solo en Omega.<bookmark mark='v3'/>""",
                                    """Let us look only at Omega.""")) as tracker:
            cajas = [marco(VGroup(ley[0], R.get_rows()[0])), marco(res.get_entries()[0], color=WHITE)]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.5)
        self.wait(0.6)
        
        # cada término nace en su palabra: la nota del parcial y su peso, después la del final y su peso
        with self.voiceover(text=tr("""Su nota del curso es <bookmark mark='c'/> su nota del parcial por el peso del parcial, <bookmark mark='u'/> más su nota del final por el peso del final.""",
                                    """Omega's course mark is <bookmark mark='c'/> the mark in the midterm times the weight of the midterm, <bookmark mark='u'/> plus the mark in the final times the weight of the final.""")) as tracker:
            self.wait_until_bookmark("c")
            fila_R = R.get_rows()[0]
            self.play(TransformFromCopy(fila_R[0], D[0][0]), TransformFromCopy(v23.get_entries()[0], D[0][2]), FadeIn(D[0][1]), run_time=0.9)
            self.wait_until_bookmark("u")
            self.play(FadeIn(D[0][3]), TransformFromCopy(fila_R[1], D[0][4]), TransformFromCopy(v23.get_entries()[1], D[0][6]),
                      FadeIn(D[0][5]), run_time=0.9)
            self.play(FadeIn(D[0][-2]), TransformFromCopy(res.get_entries()[0], D[0][-1]), run_time=0.7)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es el producto punto de su fila de la matriz <bookmark mark='v'/> por el vector de pesos.<bookmark mark='v2'/>""",
                                    """It is the dot product of Omega's row of the matrix <bookmark mark='v'/> and the vector of weights.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("v")
            caja_v = marco(VGroup(*v23.get_entries()), color=WHITE)   # no verde: es el color de la tercera columna (auditoría 5, C2)
            self.play(Create(caja_v), run_time=0.4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con los otros dos alumnos ocurre lo mismo, <bookmark mark='h'/> cada uno con su fila.<bookmark mark='v3'/>""",
                                    """The same happens with the other two students, <bookmark mark='h'/> each with their own row.""")) as tracker:
            for i, marca in ((1, None), (2, "h")):
                if marca:
                    self.wait_until_bookmark(marca)
                nuevas = [marco(VGroup(ley[i], R.get_rows()[i])), marco(res.get_entries()[i], color=WHITE)]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.play(*nace_punto(i), FadeIn(D[i][-2]), TransformFromCopy(res.get_entries()[i], D[i][-1]), run_time=1.0)
        self.wait(0.8)
        self.play(*[FadeOut(c_) for c_ in cajas + [caja_v]], run_time=0.3)
        
        # Marcos, 2026-12-09: sin «Este ejemplo ilustra una regla general, que vamos a demostrar» (anunciaba una demostración y lo
        # que sigue es otro ejemplo); la escena 2 anuncia el segundo ejemplo
        self.wait(0.9)

class L02_V06_E02_FilaAFila(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Componente a componente", "Component by component"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, COLS3); b = vector_col(B_EJ, COLOR_ESCALAR)
        c = [vector_col(col, cc) for col, cc in zip(A_COLS, COLS3)]; k = [coef(x) for x in B_EJ]
        AB = [sum(col[i]*x for col, x in zip(A_COLS, B_EJ)) for i in range(3)]
        res = vector_col(AB)
        P = [A, b, tx("="), c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2], tx("="), res]
        g = fila(P, pegados=(0, 3, 6, 9))
        g.scale_to_fit_width(min(g.width, 13.4)).move_to([0, 1.65, 0])   # algo mayor (auditoría 3, H7)
        filas = [[col[i] for col in A_COLS] for i in range(3)]
        D = VGroup(*[punto_fila(f, B_EJ, colores=COLS3) for f in filas]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        alinea_sumas(list(D), 3); D.move_to([0, -1.6, 0])   # los «+» unos encima de otros (Marcos, 2026-12-22)
        GL = Linea([LI, "=", FI, PUNTO, VB], 48); G = GL.tex.move_to([0, -1.3, 0])
        # los órdenes en pantalla, con la fórmula (la voz no los repite; auditoría 3, H5)
        ORD = tx(r"\Mat{A}\in\R[m\times n],\ \Vect{b}\in\R[n],\ i=1:m", font_size=38).next_to(G, DOWN, buff=0.55)
        
        def nace_punto(i):
            fila_A = A.get_rows()[i]
            return ([TransformFromCopy(fila_A[j], D[i][4*j]) for j in range(3)] +
                    [TransformFromCopy(b.get_entries()[j], D[i][4*j + 2]) for j in range(3)] +
                    [FadeIn(D[i][m]) for m in (1, 3, 5, 7, 9, 11)] + [TransformFromCopy(res.get_entries()[i], D[i][12])])
        
        with self.voiceover(text=tr("""Veamos otro ejemplo.<bookmark mark='v3'/>""",
                                    """Let us look at another example.<bookmark mark='v3'/>""")) as tracker:
            self.play(Write(cabecera), run_time=1)
        self.wait(0.3)
        
        with self.voiceover(text=tr("""Tomemos esta matriz y este vector. <bookmark mark='c'/> Su producto es esta combinación lineal de las columnas de la matriz.""",
                                    """Take this matrix and this vector. <bookmark mark='c'/> Their product is this linear combination of the columns of the matrix.""")) as tracker:
            self.play(FadeIn(A), FadeIn(b), run_time=1)
            self.wait_until_bookmark("c")
            self.play(FadeIn(P[2]), FadeIn(P[5]), FadeIn(P[8]),
                      *sum([nace_vector([[x] for x in A.get_columns()[j]], c[j]) for j in range(3)], []),
                      *[TransformFromCopy(b.get_entries()[j], k[j]) for j in range(3)], run_time=1.1)
            self.play(FadeIn(P[11]), *nace_vector([[c[j].get_entries()[i] for j in range(3)] + k for i in range(3)], res), run_time=0.9)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""La primera componente del resultado <bookmark mark='f'/> es el producto punto de la primera fila de la matriz <bookmark mark='v'/> por el vector.""",
                                    """The first component of the result <bookmark mark='f'/> is the dot product of the first row of the matrix <bookmark mark='v'/> and the vector.""")) as tracker:
            cajas = [marco(res.get_entries()[0], color=WHITE)]
            self.play(Create(cajas[0]), run_time=0.4)
            self.wait_until_bookmark("f")
            cajas.append(marco(A.get_rows()[0]))
            self.play(Create(cajas[1]), run_time=0.4)
            self.wait_until_bookmark("v")
            caja_b = marco(VGroup(*b.get_entries()), color=WHITE)   # no verde: es el color de la tercera columna
            self.play(Create(caja_b), run_time=0.4)
            self.play(*nace_punto(0), run_time=1.2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La segunda, el de la segunda fila; <bookmark mark='t'/> y la tercera, el de la tercera.""",
                                    """For the second component we use the second row; <bookmark mark='t'/> and for the third, the third row.""")) as tracker:
            for i, marca in ((1, None), (2, "t")):
                if marca:
                    self.wait_until_bookmark(marca)
                nuevas = [marco(res.get_entries()[i], color=WHITE), marco(A.get_rows()[i])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.play(*nace_punto(i), run_time=1.0)
        self.wait(1.0)
        
        # sin «En general» (Marcos, 2026-12-09: lo que se dice ocurre siempre); el lado izquierdo nace con «La componente» y el
        # derecho en «es el producto punto», como en el resumen
        # el ejemplo se atenúa al nacer la fórmula general: su azul es la primera columna, y el de la fórmula, el vector
        # (auditoría 5, O1)
        # Lo que hay del ejemplo en pantalla son en parte copias de TransformFromCopy, y bajo cada componente del resultado quedan
        # unas quince copias invisibles: se atenúan solo los trazos visibles de la franja de arriba (sin la marca del copyright),
        # porque con todas al 35 % se sumaban y el resultado seguía brillando.
        fuera = {id(x) for m in cajas + [caja_b, D, cabecera] for x in m.get_family()}
        ejemplo = VGroup(*{id(x): x for m in self.mobjects for x in m.get_family()
                           if not x.submobjects and id(x) not in fuera and x.has_points() and x.get_fill_opacity() > 0.01
                           and 0.8 < x.get_center()[1] < 3 and x.get_center()[0] < 6.5}.values())
        self.play(*[FadeOut(c_) for c_ in cajas + [caja_b]], FadeOut(D), ejemplo.animate.set_opacity(0.35), run_time=0.5)
        with self.voiceover(text=tr("""La componente i-ésima del producto de una matriz por un vector <bookmark mark='d'/> es el producto punto de la fila correspondiente de la matriz por el vector.<bookmark mark='v3'/>""",
                                    """The i-th component of the product of a matrix by a vector <bookmark mark='d'/> is the dot product of the corresponding row of the matrix and the vector.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(VGroup(*[GL.g[k] for k in GL(0)])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*[GL.g[k] for t_ in range(1, 5) for k in GL(t_)])), FadeIn(ORD), run_time=0.8)
            self.play(Create(marco(G)), run_time=0.5)
        self.wait(1.2)   # entre escenas, 1,2 s (antes 3 s; Marcos, 2026-12-09)

class L02_V06_E03_Demostracion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Demostración", "Proof"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        panel = Panel(self, ["mv", "suma", "punto"], ["orden"])   # de las reglas del selector, solo el orden de selección es un paso
        E = Linea([LI, "=", FI, PUNTO, VB], 42)
        E.tex.move_to([0, 2.1, 0])   # arriba y centrado, en el hueco entre los paneles, como en L02-V07 (Marcos, 2026-12-22: estaba bajo y a la derecha)
        B0 = Linea([LI], 44)   # cadena a 44 pt (2026-12-05)
        B1 = Linea(["=", T1], 44)
        B2 = Linea(["=", S5(1), "+", CD, "+", S5("n")], 44)   # i|A|1 b_1 + ... : sin paréntesis
        B3 = Linea(["=", S6(1), "+", CD, "+", S6("n")], 44)   # (i|A)|1 b_1 + ... : los paréntesis, en la fila
        B5 = Linea(["=", FI, PUNTO, VB], 44)
        coloca_cadena([B0, B1, B2, B3, B5], y_sup=-0.15, salto=0.78)
        
        # B0 -> B1 (matriz por vector): i, | y los paréntesis se quedan; A y b viajan a los dos sumandos
        f01 = [(0, B1(1, 0)), (1, B1(1, 1)), (2, B1(1, 2)), (5, B1(1, 18))]
        m01 = [(3, B1(1, 3)), (3, B1(1, 13)), (4, B1(1, 6)), (4, B1(1, 16))]
        a01 = [B1(1, k) for k in (4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 17)]
        # B1 -> B2 (suma: distribuir el selector): i y la barra viajan a cada sumando; no queda ningún paréntesis
        f12 = ([(B1(1, 3 + k), B2(1, 2 + k)) for k in range(5)] + [(B1(1, 13 + k), B2(5, 2 + k)) for k in range(5)] +
               [(B1(1, 8), B2(2, 0))] + [(B1(1, 9 + k), B2(3, k)) for k in range(3)] + [(B1(1, 12), B2(4, 0))])
        m12 = [(B1(1, o), B2(t, o)) for t in (1, 5) for o in (0, 1)]
        # B2 -> B3 (orden de selección): nada se mueve salvo para hacer sitio; aparecen los paréntesis de la fila (i|A)
        f23 = [(B2(t, o), B3(t, d)) for t in (1, 5) for o, d in ((0, 1), (1, 2), (2, 3), (3, 5), (4, 6), (5, 7), (6, 8))]
        f23 += igual_trozo(B2, 2, B3, 2) + igual_trozo(B2, 3, B3, 3) + igual_trozo(B2, 4, B3, 4)
        a23 = [B3(t, k) for t in (1, 5) for k in (0, 4)]
        # B3 -> B5 (producto punto): la fila (i|A) y las componentes b_j se reúnen
        m45 = [(B3(t, k), B5(1, k)) for t in (1, 5) for k in range(5)] + [(B3(t, 7), B5(3, 0)) for t in (1, 5)]
        a45 = [B5(2, 0)]
        
        # Marcos, 2026-12-14 (auditoría 4, H6): el panel se presenta sin recitar sus piezas; cada paso nombra la suya
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='d'/> Contamos con tres definiciones <bookmark mark='r'/> y con una regla del selector.<bookmark mark='v2'/>""",
                                    """Let us prove it. <bookmark mark='d'/> We can use three definitions <bookmark mark='r'/> and one selector rule.""")) as tracker:
            self.play(Write(cabecera), FadeIn(E.tex), run_time=1)
            self.wait_until_bookmark("d")
            self.play(FadeIn(panel.izq), run_time=0.6)
            self.wait_until_bookmark("r")
            self.play(FadeIn(panel.der), run_time=0.6)
        self.wait(1.0)
        
        self.pausa_para_pensar(invitacion=tr(r"Demuestre que $\elemLp{\MV{A}{b}}{i}=\VectFpE{A}{i}\cdot\Vect{b}$.",
                                             r"Prove that $\elemLp{\MV{A}{b}}{i}=\VectFpE{A}{i}\cdot\Vect{b}$."),
                               invitacion_voz=tr("Pause el vídeo e intente demostrar que la componente i-ésima del producto es el producto punto de la fila correspondiente de la matriz por el vector.",
                                                 "Pause the video and try to prove that the i-th component of the product is the dot product of the corresponding row of the matrix and the vector."),
                               al_invitar=lambda: panel.pista("mv", "suma", "punto", "orden"))
        panel.quita_pista()
        
        with self.voiceover(text=tr("""Partimos del lado izquierdo. <bookmark mark='n'/> Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> lo que hay entre paréntesis es una combinación lineal de las columnas de la matriz.""",
                                    """We start from the left-hand side. <bookmark mark='n'/> By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> what is inside the parentheses is a linear combination of the columns of the matrix.""")) as tracker:
            self.play(*[TransformFromCopy(E.g[i], B0.g[i]) for i in range(len(B0.g))], run_time=0.9)
            entera(self, B0)
            paso(self, panel, ["mv"], B0, B1, f01, m01, a01, marca="l1", nombra="n")
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por la propiedad distributiva del selector, que sale de la definición de la suma de vectores, <bookmark mark='l2'/> seleccionamos en cada sumando.<bookmark mark='v2'/>""",
                                    """By the distributive property of the selector, which follows from the definition of vector addition, <bookmark mark='l2'/> we select in each term.""")) as tracker:
            paso(self, panel, ["suma"], B1, B2, f12, m12, marca="l2", tenue=True)   # sin igualdad falsa (auditoría 3, H2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como da igual el orden de selección, <bookmark mark='l3'/> seleccionamos la fila primero.""",
                                    """And since the order of selection does not matter, <bookmark mark='l3'/> we select the row first.""")) as tracker:
            paso(self, panel, ["orden"], B2, B3, f23, [], a23, marca="l3")
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Lo que queda es una suma de productos de componentes: <bookmark mark='c'/> las de esa fila de la matriz <bookmark mark='v'/> por las del vector. <bookmark mark='n'/> Por la definición, <bookmark mark='l5'/> es su producto punto.""",
                                    """What is left is a sum of products: <bookmark mark='c'/> the components of that row of the matrix <bookmark mark='v'/> times the components of the vector. <bookmark mark='n'/> By the definition, <bookmark mark='l5'/> it is their dot product.""")) as tracker:
            self.wait_until_bookmark("c")
            # sin recuadros, que se pisaban (Marcos, 2026-12-05): cada grupo crece en su palabra, a la manera habitual
            # los paréntesis de (i|A) no se destacan (Marcos, 2026-12-09): solo i|A y el índice de la componente
            # solo la fila i|A y solo las b, sin índices: son los símbolos que aparecen en la línea siguiente (Marcos, 2026-12-09)
            fila_ = [B3.g[B3(t, k)] for t in (1, 5) for k in (1, 2, 3)]
            vec_ = [B3.g[B3(t, k)] for t in (1, 5) for k in (7,)]
            a_f = senala(self, fila_, factor=1.12)
            self.wait_until_bookmark("v")
            self.play(*[Transform(x, a_) for x, a_ in zip(fila_, a_f)], *[x.animate.set_color(COLOR_ESCALAR).scale(1.3) for x in vec_], run_time=0.25)
            # auditoría 4, H5: la línea se escribe mientras la voz dice «es su producto punto», y el igual llega con ella;
            # la definición del panel queda señalada desde «Por la definición» (marca n injertada)
            paso(self, panel, ["punto"], B3, B5, [], m45, a45, marca="l5", nombra="n", tenue=True, t_fijos=0.3, t_moviles=0.9,
                 extra=[x.animate.set_color(COLOR_VEC).scale(1 / 1.3) for x in vec_])
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Así pues, cada componente del producto es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """So each component of the product is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(Indicate(B0.tex, color=COLOR_ESCALAR), Indicate(B5.tex, color=COLOR_ESCALAR), Create(marco(E.tex)), run_time=1.4)
        self.wait(1.0)
        
        # la igualdad como regla asociativa nueva (Marcos, 2026-12-05): los paréntesis se desplazan y aparece el punto
        with self.voiceover(text=tr("""Es una nueva regla asociativa: <bookmark mark='p'/> podemos desplazar los paréntesis, y <bookmark mark='d'/> escribimos el punto para indicar el producto punto de los dos vectores.<bookmark mark='v3'/>""",
                                    """It is a new associative rule: <bookmark mark='p'/> we can move the parentheses, and <bookmark mark='d'/> we write the dot to indicate the dot product of the two vectors.""")) as tracker:
            # la cadena se retira y, bajo el enunciado, una copia del lado izquierdo: los paréntesis viajan y aparece el punto
            R0 = Linea([LI], 60); R1 = Linea([FI, PUNTO, VB], 60)
            R0.tex.move_to([0, -1.3, 0]); R1.tex.move_to([0, -1.3, 0])
            self.play(*[FadeOut(B_.tex) for B_ in (B0, B1, B2, B3, B5)], run_time=0.5)
            self.play(*[TransformFromCopy(E.g[E(0, k)], R0.g[k]) for k in range(6)], run_time=0.8)
            self.wait_until_bookmark("p")
            viaje = [(0, 1), (1, 2), (3, 3), (4, R1(2, 0)), (2, 0), (5, 4)]   # i, |, A, b; ( y ) pasan a rodear i|A
            for k in (2, 5): R0.g[k].set_color(COLOR_ESCALAR)
            self.play(*[Transform(R0.g[o], R1.g[d].copy().set_color(COLOR_ESCALAR) if o in (2, 5) else R1.g[d].copy()) for o, d in viaje], run_time=1.2)
            self.wait_until_bookmark("d")
            pt_ = R1.g[R1(1, 0)].copy().set_color(COLOR_ESCALAR).scale(2.2)
            self.play(FadeIn(pt_, scale=3), run_time=0.4)
            self.wait(max(0.1, tracker.get_remaining_duration()))
            self.play(pt_.animate.scale(1 / 2.2).set_color(WHITE), *[R0.g[k].animate.set_color(WHITE) for k in (2, 5)], run_time=0.3)
        self.wait(1.5)   # tras la demostración, 1,5 s (antes 3 s)

class L02_V06_E04_DosManeras(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Por columnas o por filas", "By columns or by rows"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        A = matriz(A_COLS, COLS3, escala=0.7); b = vector_col(B_EJ, COLOR_ESCALAR, escala=0.7)
        VGroup(A, b).arrange(RIGHT, buff=0.08).move_to([0, 2.05, 0])
        AB = [sum(col[i]*x for col, x in zip(A_COLS, B_EJ)) for i in range(3)]
        c = [vector_col(col, cc) for col, cc in zip(A_COLS, COLS3)]; k = [coef(x) for x in B_EJ]
        res1 = vector_col(AB)
        LC = [c[0], k[0], tx("+"), c[1], k[1], tx("+"), c[2], k[2], tx("="), res1]
        fila(LC, pegados=(0, 3, 6)).move_to([1.0, -0.05, 0])
        filas = [[col[i] for col in A_COLS] for i in range(3)]
        Mf = Matrix([[str(i)] for i in range(3)], v_buff=0.62, left_bracket="(", right_bracket=")",
                    element_to_mobject=lambda t: suma_puntos(filas[int(t)], B_EJ, COLS3)).scale(0.8)
        alinea_sumas(list(Mf.get_entries()), 3, ancla="der")   # los «+» unos encima de otros (Marcos, 2026-12-22)
        res2 = vector_col(AB)
        LF = [Mf, tx("="), res2]
        fila(LF).move_to([1.0, -2.35, 0])
        rot_c = Tex(tr("por columnas", "by columns"), font_size=40).move_to([-5.0, LC[0].get_y(), 0])
        rot_f = Tex(tr("por filas", "by rows"), font_size=40).move_to([-5.0, LF[0].get_y(), 0])
        
        with self.voiceover(text=tr("""Tenemos entonces dos maneras de calcular el mismo producto.""",
                                    """So we have two ways of calculating the same product.""")) as tracker:
            self.play(Write(cabecera), FadeIn(A), FadeIn(b), run_time=1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por columnas, <bookmark mark='c'/> es una combinación lineal de las columnas de la matriz.""",
                                    """By columns, <bookmark mark='c'/> it is a linear combination of the columns of the matrix.""")) as tracker:
            self.play(FadeIn(rot_c), run_time=0.5)
            self.wait_until_bookmark("c")
            cajas = [marco(col, color=cc) for col, cc in zip(A.get_columns(), COLS3)]
            self.play(*[Create(c_) for c_ in cajas], FadeIn(LC[2]), FadeIn(LC[5]),
                      *sum([nace_vector([[x] for x in A.get_columns()[j]], c[j]) for j in range(3)], []),
                      *[TransformFromCopy(b.get_entries()[j], k[j]) for j in range(3)], run_time=1.1)
            self.play(FadeIn(LC[8]), *nace_vector([[c[j].get_entries()[i] for j in range(3)] + k for i in range(3)], res1), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por filas, <bookmark mark='f'/> cada componente es el producto punto de la fila correspondiente por el vector.""",
                                    """By rows, <bookmark mark='f'/> each component is the dot product of the corresponding row and the vector.<bookmark mark='v3'/>""")) as tracker:
            self.play(FadeIn(rot_f), *[FadeOut(c_) for c_ in cajas], run_time=0.5)
            self.wait_until_bookmark("f")
            cajas = [marco(fila_) for fila_ in A.get_rows()]
            self.play(*[Create(c_) for c_ in cajas], FadeIn(Mf.get_brackets()),
                      *[TransformFromCopy(VGroup(A.get_rows()[i], b), Mf.get_entries()[i]) for i in range(3)], run_time=1.2)
            self.play(FadeIn(LF[1]), *nace_vector([[Mf.get_entries()[i]] for i in range(3)], res2), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las dos dan el mismo vector. <bookmark mark='p'/> La primera es la definición del producto; <bookmark mark='s'/> la segunda es una forma alternativa, en la que <bookmark mark='cp'/> cada componente se calcula con un producto punto.""",
                                    """Both give the same vector. <bookmark mark='p'/> The first is the definition of the product; <bookmark mark='s'/> the second is an alternative form, in which <bookmark mark='cp'/> each component is calculated with a dot product.""")) as tracker:
            nuevas = [marco(res1, color=WHITE), marco(res2, color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
            cajas = nuevas
            self.wait_until_bookmark("p")
            nuevas = [marco(VGroup(*LC), color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
            cajas = nuevas
            self.wait_until_bookmark("s")
            nuevas = [marco(VGroup(*LF), color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
            cajas = nuevas
            # Marcos, 2026-12-23: a modo de ejemplo, la primera componente: la primera fila, el vector y la primera suma de
            # productos, recuadrados en «cada componente» (marca injertada, sin toma nueva)
            self.wait_until_bookmark("cp")
            nuevas = [marco(A.get_rows()[0]), marco(VGroup(*b.get_entries())), marco(Mf.get_entries()[0], buff=0.05)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.5)
        self.wait(1.9)   # Marcos, 2026-12-23: tiempo para ver lo recuadrado antes de cambiar de escena (antes 1,2 s; 2,2 era demasiado)

class L02_V06_E05_UnaFila(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Una sola fila", "A single row"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        F1, B1V = [1, 2, 3], [2, 1, 1]          # A = [1 2 3], b = (2, 1, 1); A b = (7,)
        A = matriz([[x] for x in F1], escala=0.8); b = vector_col(B1V, COLOR_ESCALAR, escala=0.7)
        nA = con_nombre(r"\Mat{A}=", A); nb = con_nombre(r"\Vect{b}=", b)
        nA[0][0][0].set_color(COLOR_MAT); nb[0][0][0].set_color(COLOR_VEC)   # las letras, como en las fórmulas de debajo (auditoría 4, H3)
        VGroup(nA, nb).arrange(RIGHT, buff=1.6).move_to([0, 2.0, 0])
        orden = tx_c(r"\Mat{A}\in\R[1\times 3]", {0: COLOR_MAT}, font_size=40).next_to(A, DOWN, buff=0.35)
        # Ab = (1,)2 + (2,)1 + (3,)1 = (7,)
        cs = [tx(rf"({x},)") for x in F1]; ks = [coef(x) for x in B1V]
        res = tx(r"(7,)")
        LC = [tx_c(r"\MV{A}{b}", C_AB), tx("="), cs[0], ks[0], tx("+"), cs[1], ks[1], tx("+"), cs[2], ks[2], tx("="), res]
        fila(LC, pegados=(2, 5, 8)).move_to([0, 0.15, 0])
        # 1|(Ab) = (1|A)·b = 1·2 + 2·1 + 3·1 = 7
        pf = punto_fila(F1, B1V)
        LP = [tx_c(r"\elemLp{\MV{A}{b}}{1}", C_LI, font_size=44), tx("=", font_size=44), tx_c(r"\VectFpE{A}{1}\cdot\Vect{b}", C_FB, font_size=44),
              tx("=", font_size=44), pf]
        fila(LP).move_to([0, -1.05, 0])
        # la comparación: el vector (7,) frente al número 7
        izq = tx_c(r"\MV{A}{b}", C_AB); dif = tx(r"\neq", COLOR_ESCALAR); der = tx_c(r"\VectFpE{A}{1}\cdot\Vect{b}", C_FB)
        fila([izq, dif, der], buff=0.5).move_to([0, -2.3, 0])
        izq_sel = tx_c(r"\elemLp{\MV{A}{b}}{1}", C_LI).move_to(izq, aligned_edge=RIGHT)
        igual = tx("=").move_to(dif)
        val_i = VGroup(tx(r"(7,)", font_size=44), Tex(tr("vector", "vector"), font_size=38).set_color(GRAY_B)).arrange(RIGHT, buff=0.3)
        val_d = VGroup(tx("7", font_size=44), Tex(tr("número", "number"), font_size=38).set_color(GRAY_B)).arrange(RIGHT, buff=0.3)
        val_i.next_to(izq, DOWN, buff=0.3); val_d.next_to(der, DOWN, buff=0.3)
        # la matriz como sistema de vectores, [(1,); (2,); (3,);] (L01-V09; Marcos, 2026-12-14): se ve de dónde salen los vectores
        # de una componente; la matriz vuelve después a su forma. Los destinos son copias: A sigue siendo el objeto en pantalla.
        SIS = MathTex(r"\big[", *[x for k in F1 for x in (rf"({k},)", r";\,")], r"\big]", tex_template=myTemplate, font_size=40)
        SIS.move_to(A, aligned_edge=LEFT)
        A_num = A.copy()
        
        with self.voiceover(text=tr("""Veamos un caso particular: <bookmark mark='u'/> una matriz con una sola fila. Su producto por un vector se parece mucho al producto punto, y conviene no confundirlos.<bookmark mark='v2'/>""",
                                    """Let us look at a special case: <bookmark mark='u'/> a matrix with a single row. Its product by a vector looks very much like a dot product, and the two should not be confused.""")) as tracker:
            self.play(Write(cabecera), FadeIn(nA), FadeIn(nb), run_time=1)
            self.wait_until_bookmark("u")
            caja = marco(A.get_rows()[0])
            self.play(Create(caja), FadeIn(orden), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Sus columnas son vectores de una sola componente, <bookmark mark='c'/> así que la combinación lineal también lo es.""",
                                    """Its columns are vectors with a single component, <bookmark mark='c'/> so the linear combination is also a vector with a single component.""")) as tracker:
            # «Ab =» llega con los coeficientes: con las columnas sueltas se leería una igualdad falsa (auditoría 3, H3)
            self.play(FadeOut(caja), Transform(A.get_brackets()[0], SIS[0].copy()), Transform(A.get_brackets()[1], SIS[-1].copy()),
                      *[Transform(A.get_entries()[j], SIS[1 + 2*j].copy()) for j in range(3)],
                      *[FadeIn(SIS[2 + 2*j]) for j in range(3)], run_time=0.9)
            self.play(*[TransformFromCopy(A.get_entries()[j], cs[j]) for j in range(3)], run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(LC[0]), FadeIn(LC[1]), FadeIn(LC[4]), FadeIn(LC[7]),
                      *[TransformFromCopy(b.get_entries()[j], ks[j]) for j in range(3)], run_time=0.8)
            self.play(FadeIn(LC[10]), TransformFromCopy(VGroup(*cs, *ks), res), run_time=0.8)
        self.play(Transform(A.get_brackets()[0], A_num.get_brackets()[0]), Transform(A.get_brackets()[1], A_num.get_brackets()[1]),
                  *[Transform(A.get_entries()[j], A_num.get_entries()[j]) for j in range(3)],
                  *[FadeOut(SIS[2 + 2*j]) for j in range(3)], run_time=0.7)
        self.wait(0.5)
        
        with self.voiceover(text=tr("""Esa única componente <bookmark mark='f'/> es el producto punto de la fila de la matriz <bookmark mark='v'/> por el vector.""",
                                    """That single component <bookmark mark='f'/> is the dot product of the row of the matrix <bookmark mark='v'/> and the vector.""")) as tracker:
            # solo el 7 de dentro de (7,), no el vector (auditoría 3, H7)
            siete = [res[0][1]]; a7 = senala(self, siete)
            self.wait_until_bookmark("f")
            suelta(self, siete, a7)
            cajas = [marco(A.get_rows()[0])]
            self.play(Create(cajas[-1]), FadeIn(LP[0]), FadeIn(LP[1]), FadeIn(LP[2]), run_time=0.5)
            self.wait_until_bookmark("v")
            cajas.append(marco(VGroup(*b.get_entries()), color=WHITE, buff=0.08))   # por dentro de los paréntesis, como la fila; blanco, no verde (auditoría 5, C2)
            self.play(Create(cajas[-1]), run_time=0.4)
            self.play(FadeIn(LP[3]), *[TransformFromCopy(A.get_entries()[j], pf[4*j]) for j in range(3)],
                      *[TransformFromCopy(b.get_entries()[j], pf[4*j + 2]) for j in range(3)],
                      *[FadeIn(pf[m]) for m in (1, 3, 5, 7, 9, 11)], FadeIn(pf[12]), run_time=1.2)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Atención: <bookmark mark='p'/> el producto de la matriz por el vector es un vector con una componente; <bookmark mark='n'/> el producto punto es un número.""",
                                    """Note: <bookmark mark='p'/> the product of the matrix by the vector is a vector with one component; <bookmark mark='n'/> the dot product is a number.<bookmark mark='v3'/>""")) as tracker:
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.4)
            self.wait_until_bookmark("p")
            cajas = [marco(res, color=WHITE)]
            self.play(Create(cajas[0]), TransformFromCopy(LC[0], izq), TransformFromCopy(res, val_i[0]), FadeIn(val_i[1]), run_time=0.9)
            self.wait_until_bookmark("n")
            nuevas = [marco(pf[12], color=WHITE)]
            self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas],
                      TransformFromCopy(LP[2], der), TransformFromCopy(pf[12], val_d[0]), FadeIn(val_d[1]), run_time=0.9)
            cajas = nuevas
            self.play(FadeIn(dif, scale=1.3), run_time=0.5)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""Para pasar del vector al número, <bookmark mark='s'/> seleccionamos su única componente.<bookmark mark='v3'/>""",
                                    """To go from the vector to the number, <bookmark mark='s'/> we select its only component.<bookmark mark='v2'/>""")) as tracker:
            self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
            self.wait_until_bookmark("s")
            self.play(FadeTransform(izq, izq_sel), FadeTransform(dif, igual), FadeOut(val_i), FadeOut(val_d), run_time=0.8)
            self.play(Create(marco(VGroup(izq_sel, der), color=COLOR_ESCALAR)), run_time=0.5)
        self.wait(1.2)

class L02_V06_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        # repartido en altura, como el resumen de L02-V02 (auditoría 3, H6)
        GL = Linea([LI, "=", FI, PUNTO, VB], 52); G = GL.tex.move_to([0, 1.85, 0])
        ORD = tx(r"\Mat{A}\in\R[m\times n],\ \Vect{b}\in\R[n],\ i=1:m", font_size=38).next_to(G, DOWN, buff=0.4)
        rot = Tex(tr("cada componente: el producto punto de la fila correspondiente por el vector",
                     "each component: the dot product of the corresponding row and the vector"), font_size=36)
        rot.set_color(COLOR_ESCALAR).next_to(ORD, DOWN, buff=0.4)
        # con una sola fila, el ejemplo de la escena 5 en vez del caso i = 1 de la fórmula de arriba (Marcos, 2026-12-14); la voz
        # no lo describe
        EJ = [matriz([[x] for x in (1, 2, 3)], escala=0.8), vector_col([2, 1, 1], COLOR_ESCALAR, escala=0.7), tx("="), tx(r"(7,)")]
        G1 = fila(EJ, pegados=(0,)).move_to([0, -1.7, 0])
        rot1 = Tex(tr(r"una sola fila: un vector de $\R[1]$", r"a single row: a vector of $\R[1]$"), tex_template=myTemplate, font_size=36)
        rot1.set_color(COLOR_ESCALAR).next_to(G1, DOWN, buff=0.35)
        
        # el lado izquierdo en «La componente», el derecho en «es el producto punto» (marca i injertada sin sintetizar)
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='i'/> La componente i-ésima del producto de una matriz por un vector <bookmark mark='d'/> es el producto punto de la fila correspondiente de la matriz por el vector.""",
                                    """Let us sum up. <bookmark mark='i'/> The i-th component of the product of a matrix by a vector <bookmark mark='d'/> is the dot product of the corresponding row of the matrix and the vector.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("i")
            self.play(FadeIn(VGroup(*[GL.g[k] for k in GL(0)])), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*[GL.g[k] for t in range(1, 5) for k in GL(t)])), FadeIn(ORD), FadeIn(rot), run_time=0.8)
        self.wait(1.0)
        
        # la regla asociativa, también en el resumen (Marcos, 2026-12-05)
        with self.voiceover(text=tr("""Es una regla asociativa. <bookmark mark='p'/> Al desplazar los paréntesis, <bookmark mark='d'/> escribimos el punto para indicar el producto punto de la fila por el vector.<bookmark mark='v2'/>""",
                                    """It is an associative rule. <bookmark mark='p'/> When we move the parentheses, <bookmark mark='d'/> we write the dot to indicate the dot product of the row and the vector.""")) as tracker:
            self.wait_until_bookmark("p")
            par_ = [GL.g[GL(0, 2)], GL.g[GL(0, 5)], GL.g[GL(2, 0)], GL.g[GL(2, 4)]]
            self.play(*[x.animate.set_color(COLOR_ESCALAR).scale(1.25) for x in par_], run_time=0.25)
            self.wait_until_bookmark("d")
            pt_ = GL.g[GL(3, 0)]
            self.play(*[x.animate.set_color(WHITE).scale(1 / 1.25) for x in par_], pt_.animate.set_color(COLOR_ESCALAR).scale(2.2), run_time=0.25)
            self.wait(max(0.1, tracker.get_remaining_duration()))
            self.play(pt_.animate.set_color(WHITE).scale(1 / 2.2), run_time=0.25)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Con una sola fila, <bookmark mark='u'/> el producto de la matriz por el vector es un vector de R uno: una lista con un solo número.""",
                                    """With a single row, <bookmark mark='u'/> the product of the matrix by the vector is a vector of R one: a list with a single number.""")) as tracker:
            self.wait_until_bookmark("u")
            self.play(FadeIn(G1), FadeIn(rot1), run_time=0.8)
        self.wait(1.0)
        
        with self.voiceover(text=tr("""En el próximo vídeo veremos las propiedades del producto de una matriz por un vector.<bookmark mark='v3'/>""",
                                    """In the next video we will see the properties of the product of a matrix by a vector.""")) as tracker:
            pass
        
        self.pausa_media()


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
