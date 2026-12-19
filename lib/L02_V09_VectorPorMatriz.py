from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Vector por matriz", "Vector times matrix")

PARCIAL = [3, 4, 5]     # las notas de L02-V05 y V06: parcial y final de Omega y sus dos amigos
FINAL = [8, 9, 10]
TERCIO = r"\frac{1}{3}"
MEDIO = r"\frac{1}{2}"
MEDIA_P = "4"   # media del parcial: (3 + 4 + 5)/3
MEDIA_F = "9"   # media del final: (8 + 9 + 10)/3

def matriz(columnas, colores=None, escala=0.8, h_buff=0.95, v_buff=0.62):
    m = IntegerMatrix([list(f) for f in zip(*columnas)], v_buff=v_buff, h_buff=h_buff, left_bracket="[", right_bracket="]")
    for col, c in zip(m.get_columns(), colores or []):
        col.set_color(c)
    return m.scale(escala)


def marco(mob, color=COLOR_ESCALAR):
    return SurroundingRectangle(mob, color=color, buff=0.1, corner_radius=0.08, stroke_width=3)


def senala(escena, mobs, factor=1.3, run_time=0.25):
    """La indicación habitual (más grande y en amarillo, sin recuadro; L02-V05). Devuelve copias del estado anterior."""
    antes = [x.copy() for x in mobs]
    escena.play(*[x.animate.set_color(COLOR_ESCALAR).scale(factor) for x in mobs], run_time=run_time)
    return antes


def destaca(escena, mobs, atenua=(), factor=1.3, run_time=0.25):
    """Indicación junto a algo amarillo (Marcos, 2026-12-19): lo indicado crece con su color y lo de `atenua` se
    apaga mientras tanto; así no se ve todo amarillo a la vez. Se deshace con suelta(escena, [*mobs, *atenua], antes)."""
    antes = [x.copy() for x in [*mobs, *atenua]]
    escena.play(*[x.animate.scale(factor) for x in mobs], *[x.animate.set_opacity(0.3) for x in atenua], run_time=run_time)
    return antes


def resalta(escena, mobs, color=COLOR_ESCALAR, factor=1.4, run_time=0.3):
    """Resaltado inmediato y sostenido (color y tamaño), como en L02-V05."""
    escena.play(*[x.animate.set_color(color).scale(factor) for x in mobs], run_time=run_time)


def suelta(escena, mobs, antes, run_time=0.25):
    escena.play(*[Transform(x, a) for x, a in zip(mobs, antes)], run_time=run_time)


def franja_fila(m, i, color=COLOR_ESCALAR):
    """Franja translúcida sobre la fila i (desde 0) de la matriz m, como en L01-V10 y V11: al ser horizontal, se ve
    que se habla de filas (Marcos, 2026-12-19)."""
    fila_i = m.get_rows()[i]
    return Rectangle(width=m.width, height=fila_i.height + 0.22, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([m.get_x(), fila_i.get_y(), 0])


def franja_columna(m, j, color=COLOR_ESCALAR):
    """Franja translúcida sobre la columna j (desde 0) de la matriz m."""
    col = m.get_columns()[j]
    return Rectangle(width=col.width + 0.3, height=m.get_brackets()[0].height, stroke_width=0, fill_color=color,
                     fill_opacity=0.25).move_to([col.get_x(), m.get_y(), 0])


def recorre(escena, franjas, pausa=0.12):
    """La franja recorre las filas o las columnas: aparece en la primera, pasa a las siguientes y se va."""
    actual = franjas[0]
    escena.play(FadeIn(actual), run_time=0.25)
    for nueva in franjas[1:]:
        escena.wait(pausa)
        escena.play(ReplacementTransform(actual, nueva), run_time=0.3)
        actual = nueva
    escena.wait(pausa)
    escena.play(FadeOut(actual), run_time=0.25)


def tx(t, color=WHITE, font_size=48):
    return MathTex(t, tex_template=myTemplate, font_size=font_size).set_color(color)


def fila(piezas, pegados=(), buff=0.22, buff_pegado=0.06):
    g = VGroup(*piezas)
    for k in range(1, len(piezas)):
        piezas[k].next_to(piezas[k-1], RIGHT, buff=buff_pegado if k-1 in pegados else buff)
    for p in piezas:
        p.set_y(piezas[0].get_y())
    return g


def hvec(textos, colores=None, font_size=44, grande=False):
    """Un vector en horizontal, con coma tras cada componente (convenio del libro): ( t0, t1, ..., ). Las componentes
    son las piezas 1, 3, 5...; con fracciones (grande=True), paréntesis \\Big."""
    piezas = [r"\Big(" if grande else "("]
    for k, t in enumerate(textos):
        piezas += [t, r",\;" if k < len(textos) - 1 else ","]
    piezas += [r"\Big)" if grande else ")"]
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


def alumnos_der(entradas, x_izq, alto=0.5):
    """Omega y sus dos amigos como rótulos de las filas, a la derecha de la matriz (a la izquierda va el vector)."""
    g = VGroup(omega(alto=alto), delta(alto=alto), theta(alto=alto))
    for c, e in zip(g, entradas):
        c.move_to([x_izq + c[0].width/2, e.get_y(), 0])
    return g


def rotulos_examen(M, font_size=36):
    """«parcial» y «final» sobre las dos columnas de la matriz de notas, a dos alturas (las columnas están juntas)."""
    rp = Tex(tr("parcial", "midterm"), font_size=font_size).set_color(COLOR_A).next_to(M.get_columns()[0], UP, buff=0.3)
    rf = Tex(tr("final", "final"), font_size=font_size).set_color(COLOR_B).next_to(M.get_columns()[1], UP, buff=0.3)
    rp.set_y(M.get_top()[1] + 0.3); rf.set_y(rp.get_y() + 0.45)
    return VGroup(rp, rf)


def punto_frac(notas, color, resultado, font_size=44):
    """1/3·n1 + 1/3·n2 + 1/3·n3 = resultado, en piezas: el término k ocupa 4k..4k+2; las dos últimas, el igual y el
    resultado."""
    piezas = []
    for k, x in enumerate(notas):
        if k:
            piezas.append("+")
        piezas += [TERCIO, r"\cdot", str(x)]
    piezas += ["=", resultado]
    m = MathTex(*piezas, tex_template=myTemplate, font_size=font_size)
    for k in range(len(notas)):
        m[4*k].set_color(COLOR_ESCALAR); m[4*k + 2].set_color(color)
    return m


# Trozos de las fórmulas (glifos contados con una imagen numerada, 2026-12-09). Colores de L02-V06 y V07: la matriz en
# naranja y el vector, con sus componentes, en azul.
COLOR_MAT, COLOR_VEC = COLOR_B, COLOR_A
VA, MB, MBT, PUNTO, CD = r"\Vect{a}", r"\Mat{B}", r"\MatT{B}", r"\cdot", r"\cdots"
def AJ(j): return f"a_{j}"                                  # a j: 2 glifos
def TC(j): return rf"\VectTCpE{{B}}{{{j}}}"                 # ( ( B T ) | j ): 8 glifos (columna de la transpuesta, como el libro)
def FR(j): return rf"\VectFpE{{B}}{{{j}}}"                  # ( j | B ): 5 glifos
RS = r"\elemRp{\VM{a}{B}}{j}"      # ( a B ) | j: 6 glifos
RT = r"\elemRp{\MTV{B}{a}}{j}"     # ( B T a ) | j: 7 glifos
LT = r"\elemLp{\MTV{B}{a}}{j}"     # j | ( B T a ): 7 glifos
FT = r"\VectTFpE{B}{j}"           # ( j | ( B T ) ): 8 glifos (fila de la transpuesta, como el libro)
CJ = r"\VectCpE{B}{j}"             # ( B | j ): 5 glifos
COLORES = {VA: {0: COLOR_VEC}, MB: {0: COLOR_MAT}, MBT: {0: COLOR_MAT}, RS: {1: COLOR_VEC, 2: COLOR_MAT},
           RT: {1: COLOR_MAT, 3: COLOR_VEC}, LT: {3: COLOR_MAT, 5: COLOR_VEC}, FT: {4: COLOR_MAT}, CJ: {1: COLOR_MAT}}
for _j in (1, "m"):
    COLORES[AJ(_j)] = {0: COLOR_VEC, 1: COLOR_VEC}
    COLORES[TC(_j)] = {2: COLOR_MAT}
    COLORES[FR(_j)] = {3: COLOR_MAT}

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


def def_vm(font_size=54):     # a B = a_1 (1|B) + ... + a_m (m|B)
    return Linea([VA, MB, "=", AJ(1), FR(1), "+", CD, "+", AJ("m"), FR("m")], font_size=font_size)


def con_t(font_size=48):      # a B = B^T a
    return Linea([VA, MB, "=", MBT, VA], font_size=font_size)


def componente(font_size=48):   # (a B)|j = a · (B|j)
    return Linea([RS, "=", VA, PUNTO, CJ], font_size=font_size)


def rotulos(textos, cadena, font_size=32, x_max=6.8):
    """Un rótulo a la derecha de cada paso de la cadena (L02-V07)."""
    rk = [Tex(t, font_size=font_size).set_color(GRAY_A) for t in textos]
    x_r = max(l.tex.get_right()[0] for l in cadena) + 0.45
    for r_, l in zip(rk, cadena[1:]):
        r_.move_to([0, l.tex.get_y(), 0]).align_to([x_r, 0, 0], LEFT)
        if r_.get_right()[0] > x_max:
            r_.scale_to_fit_width(x_max - x_r)
    return rk


def cierra_cadena(escena, inicio, fin, enunciado, texto):
    """Final de una cadena (Marcos, 2026-12-09): se señalan sus dos extremos y, sin pausa, la voz concluye; el enunciado
    se destaca en la marca e, cuando la voz lo nombra. Los extremos siguen señalados hasta que acaba la frase."""
    ext = [inicio.tex, fin.tex[0][1:]]
    antes = senala(escena, ext, factor=1.1)
    with escena.voiceover(text=texto) as tracker:
        escena.wait_until_bookmark("e")
        escena.play(Indicate(enunciado.tex, color=COLOR_ESCALAR, scale_factor=1.1), Create(marco(enunciado.tex)), run_time=1.0)
    suelta(escena, ext, antes)   # los extremos, señalados mientras la voz habla de ellos (auditoría 1, H6)

class L02_V09_VectorPorMatriz(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=0.8)
        a = hvec([TERCIO]*3, [COLOR_ESCALAR]*3, grande=True)
        # segunda línea: = 1/3 (3, 8,) + 1/3 (4, 9,) + 1/3 (5, 10,) = (4, 9,)
        cs = [tx(TERCIO, COLOR_ESCALAR, font_size=44) for _ in range(3)]
        vs = [hvec([str(PARCIAL[i]), str(FINAL[i])], [COLOR_A, COLOR_B]) for i in range(3)]
        pl = [tx("+", font_size=44) for _ in range(2)]
        eq0, eq1 = tx("=", font_size=44), tx("=", font_size=44)
        res = hvec([MEDIA_P, MEDIA_F])
        LC = [eq0, cs[0], vs[0], pl[0], cs[1], vs[1], pl[1], cs[2], vs[2], eq1, res]
        fila(LC, pegados=(1, 4, 7)).move_to([0.3, -1.6, 0])
        # primera línea, sangrada como una cadena: el vector (que aparece después) y la matriz
        fila([a, N], buff=0.25)
        VGroup(a, N).shift((LC[0].get_left()[0] - 0.6 - a.get_left()[0])*RIGHT + (0.85 - N.get_y())*UP)
        ley = alumnos_der(N.get_columns()[0], N.get_right()[0] + 0.35, alto=0.55)
        rot = rotulos_examen(N)
        lab = Tex(tr("notas medias", "average marks"), font_size=32).next_to(res, DOWN, buff=0.35)
        if lab.get_right()[0] > 6.8:
            lab.shift((6.8 - lab.get_right()[0])*RIGHT)
        
        with self.voiceover(text=tr("""En este vídeo veremos el producto de un vector que multiplica a una matriz por su izquierda.<bookmark mark='v3'/>""",
                                    """In this video we will see the product of a vector by a matrix, with the vector on the left.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Omega y sus compañeros han realizado dos exámenes, un parcial y un final. <bookmark mark='m'/> Cada fila de esta matriz contiene las notas de un alumno.<bookmark mark='v3'/>""",
                                    """Omega and two classmates have taken two exams, a midterm and a final. <bookmark mark='m'/> Each row of this matrix holds the marks of one student.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(c, shift=0.3*UP) for c in ley], lag_ratio=0.3), run_time=1.0)
            parpadea(self, ley[0])
            self.wait_until_bookmark("m")
            self.play(FadeIn(N), FadeIn(rot), run_time=0.8)
            caja = marco(VGroup(N.get_rows()[0], ley[0]))
            self.play(Create(caja), run_time=0.5)
        self.wait(0.6)
        self.play(FadeOut(caja), run_time=0.3)
        
        with self.voiceover(text=tr("""Queremos calcular la nota media de la clase <bookmark mark='e'/> en cada examen.""",
                                    """We want to calculate the class average <bookmark mark='e'/> in each exam.""")) as tracker:
            self.wait_until_bookmark("e")
            recorre(self, [franja_columna(N, k) for k in range(2)], pausa=0.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para obtenerla, <bookmark mark='t'/> multiplicamos las notas de cada alumno por un tercio <bookmark mark='s'/> y sumamos los resultados.<bookmark mark='w'/>""",
                                    """To get it, <bookmark mark='t'/> we multiply the marks of each student by one third <bookmark mark='s'/> and add the results.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(LaggedStart(*[AnimationGroup(TransformFromCopy(N.get_rows()[i][0], comps(vs[i])[0]),
                                                   TransformFromCopy(N.get_rows()[i][1], comps(vs[i])[1]),
                                                   FadeIn(adorno(vs[i])), FadeIn(cs[i])) for i in range(3)], lag_ratio=0.35), run_time=2.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(pl[0]), FadeIn(pl[1]), FadeIn(eq1), FadeIn(adorno(res)),
                      *[TransformFromCopy(VGroup(*[comps(vs[i])[k] for i in range(3)]), comps(res)[k]) for k in range(2)], run_time=1.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El resultado es un vector con <bookmark mark='m'/> la nota media de cada examen.""",
                                    """The result is a vector with <bookmark mark='m'/> the average mark in each exam.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(lab, shift=0.2*UP), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es una combinación lineal de las filas de la matriz, <bookmark mark='c'/> con un tercio como coeficiente de cada una.""",
                                    """It is a linear combination of the rows of the matrix, <bookmark mark='c'/> with one third as the coefficient of each row.""")) as tracker:
            # las filas con su color y los coeficientes apagados, y al revés: nunca todo amarillo (Marcos, 2026-12-19)
            antes = destaca(self, vs, atenua=cs, factor=1.15)
            self.wait_until_bookmark("c")
            suelta(self, [*vs, *cs], antes)
            antes = destaca(self, cs, atenua=vs, factor=1.3)
        self.wait(0.6)
        suelta(self, [*cs, *vs], antes)
        
        with self.voiceover(text=tr("""Guardamos los coeficientes en un vector, <bookmark mark='v'/> y lo escribimos a la izquierda de la matriz.""",
                                    """We store the coefficients in a vector, <bookmark mark='v'/> and we write it to the left of the matrix.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(*[TransformFromCopy(cs[i], comps(a)[i]) for i in range(3)], FadeIn(adorno(a)), run_time=1.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto de este vector por la matriz <bookmark mark='c'/> es esa combinación lineal de las filas.<bookmark mark='v3'/>""",
                                    """The product of this vector by the matrix <bookmark mark='c'/> is that linear combination of the rows.""")) as tracker:
            caja = marco(VGroup(a, N))
            self.play(Create(caja), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(eq0), run_time=0.3)   # el igual, cuando la voz dice «es» (auditoría 1, H4)
            antes = destaca(self, [*vs, *cs], factor=1.15)   # cada cosa con su color
        self.wait(0.8)
        suelta(self, [*vs, *cs], antes)
        self.play(FadeOut(caja), run_time=0.3)
        self.wait(0.6)   # respiro antes de la definición (Marcos, 2026-12-18)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = def_vm(54)
        D.tex.move_to([0, 1.95, 0])
        izq = VGroup(*[D.g[k] for t in (0, 1) for k in D(t)])
        der = VGroup(*[D.g[k] for t in range(2, 10) for k in D(t)])
        filas_d = [D.trozo(4), D.trozo(9)]
        coefs_d = [D.trozo(3), D.trozo(8)]
        # las dos escrituras, con letras
        mt = lambda t: MathTex(t, tex_template=myTemplate)
        av = Matrix([["a_1,", r"\cdots", "a_m,"]], left_bracket="(", right_bracket=")", element_to_mobject=mt, h_buff=0.9,
                    bracket_h_buff=0.1)
        Bm = Matrix([["b_{11}", r"\cdots", "b_{1n}"], [r"\vdots", r"\ddots", r"\vdots"], ["b_{m1}", r"\cdots", "b_{mn}"]],
                    element_to_mobject=mt, h_buff=1.05, v_buff=0.7)
        Am = Matrix([["a_{11}", r"\cdots", "a_{1n}"], [r"\vdots", r"\ddots", r"\vdots"], ["a_{m1}", r"\cdots", "a_{mn}"]],
                    element_to_mobject=mt, h_buff=1.05, v_buff=0.7)
        bv = Matrix([["b_1"], [r"\vdots"], ["b_n"]], left_bracket="(", right_bracket=")", element_to_mobject=mt, v_buff=0.7)
        for e in av.get_entries():
            e.set_color(COLOR_VEC)
        for e in bv.get_entries():
            e.set_color(COLOR_VEC)
        for e in list(Bm.get_entries()) + list(Am.get_entries()):
            e.set_color(COLOR_MAT)
        izq_e = VGroup(av, Bm).arrange(RIGHT, buff=0.12).scale(0.86).move_to([-3.55, -1.5, 0])   # antes 0,72 (auditoría 1, H8)
        der_e = VGroup(Am, bv).arrange(RIGHT, buff=0.12).scale(0.86).move_to([3.5, -1.5, 0])
        lab_i = tx(r"\VM{a}{B}", font_size=44).next_to(izq_e, UP, buff=0.3); lab_i[0][0].set_color(COLOR_VEC); lab_i[0][1].set_color(COLOR_MAT)
        lab_d = tx(r"\MV{A}{b}", font_size=44).next_to(der_e, UP, buff=0.3); lab_d[0][0].set_color(COLOR_MAT); lab_d[0][1].set_color(COLOR_VEC)
        
        with self.voiceover(text=tr("""El producto de un vector por una matriz <bookmark mark='c'/> es la combinación lineal de las filas de la matriz <bookmark mark='k'/> cuyos coeficientes son las componentes del vector.""",
                                    """The product of a vector by a matrix <bookmark mark='c'/> is the linear combination of the rows of the matrix <bookmark mark='k'/> whose coefficients are the components of the vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(izq), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(der), run_time=0.8)
            antes = senala(self, filas_d, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, filas_d, antes)
            antes = senala(self, coefs_d, factor=1.25)
        self.wait(0.6)
        suelta(self, coefs_d, antes)
        
        with self.voiceover(text=tr("""Cada coeficiente va a la izquierda de su fila, <bookmark mark='i'/> igual que el vector está a la izquierda de la matriz.""",
                                    """Each coefficient goes to the left of its row, <bookmark mark='i'/> just as the vector is to the left of the matrix.""")) as tracker:
            pares = [VGroup(D.trozo(3), D.trozo(4)), VGroup(D.trozo(8), D.trozo(9))]
            cajas = [marco(p) for p in pares]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.6)
            self.wait_until_bookmark("i")
            antes = senala(self, [D.trozo(0)], factor=1.3)
        self.wait(0.6)
        suelta(self, [D.trozo(0)], antes)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        
        with self.voiceover(text=tr("""Para recordar que combinamos las filas, <bookmark mark='h'/> escribimos el vector en horizontal.""",
                                    """To remember that we combine the rows, <bookmark mark='h'/> we write the vector horizontally.""")) as tracker:
            self.play(FadeIn(lab_i), FadeIn(izq_e), run_time=0.6)
            recorre(self, [franja_fila(Bm, k) for k in (0, 2)])
            self.wait_until_bookmark("h")
            antes = senala(self, [av], factor=1.12)
        self.wait(0.5)
        suelta(self, [av], antes)
        
        with self.voiceover(text=tr("""En cambio, en el producto de una matriz por un vector, <bookmark mark='v'/> escribimos el vector en vertical, <bookmark mark='c'/> para recordar que combinamos las columnas.<bookmark mark='v2'/>""",
                                    """On the other hand, in the product of a matrix by a vector, <bookmark mark='v'/> we write the vector vertically, <bookmark mark='c'/> to remember that we combine the columns.""")) as tracker:
            self.play(FadeIn(lab_d), FadeIn(der_e), run_time=0.6)
            self.wait_until_bookmark("v")
            antes = senala(self, [bv], factor=1.12)
            self.wait_until_bookmark("c")
            suelta(self, [bv], antes)
            recorre(self, [franja_columna(Am, k) for k in (0, 2)])
        self.wait(1.2)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B])
        a = hvec([TERCIO]*3, [COLOR_ESCALAR]*3, grande=True)
        res = hvec([MEDIA_P, MEDIA_F], [COLOR_A, COLOR_B])
        ig = tx("=", font_size=44)
        fila([a, N, ig, res], buff=0.25).move_to([0, 1.6, 0])
        ORD = [tx(r"\Vect{a}\in\R[m]", font_size=50), tx(r"\Mat{B}\in\R[m\times n]", font_size=50), tx(r"\VM{a}{B}\in\R[n]", font_size=50)]
        ORD[0][0][0].set_color(COLOR_VEC); ORD[1][0][0].set_color(COLOR_MAT); ORD[2][0][0].set_color(COLOR_VEC); ORD[2][0][1].set_color(COLOR_MAT)
        VGroup(*ORD).arrange(RIGHT, buff=1.4).move_to([0, -0.3, 0])
        CM = matriz([PARCIAL, FINAL])
        cv = hvec([MEDIO]*2, [COLOR_ESCALAR]*2, grande=True)   # dos coeficientes para tres filas
        CX = fila([cv, CM], buff=0.25).move_to([-1.2, -2.3, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=44).set_color(RED).next_to(CX, RIGHT, buff=0.7)
        
        with self.voiceover(text=tr("""Para que el producto esté definido, <bookmark mark='k'/> el vector debe tener tantas componentes <bookmark mark='q'/> como filas tiene la matriz: <bookmark mark='u'/> un coeficiente por cada fila.<bookmark mark='v3'/>""",
                                    """For the product to be defined, <bookmark mark='k'/> the vector must have as many components <bookmark mark='q'/> as the matrix has rows: <bookmark mark='u'/> one coefficient for each row.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(a, N, ig, res)), run_time=1)
            self.wait_until_bookmark("k")
            co_ = comps(a); a1 = destaca(self, co_, factor=1.25)   # ya son amarillos: solo crecen
            self.play(FadeIn(ORD[0]), run_time=0.4)
            resalta(self, [ORD[0][0][3]])
            self.wait_until_bookmark("q")
            suelta(self, co_, a1)
            fr = franja_fila(N, 0)
            self.play(FadeIn(fr), FadeIn(ORD[1]), run_time=0.3)
            self.play(Transform(fr, franja_fila(N, 1)), ORD[1][0][3].animate.set_color(COLOR_ESCALAR).scale(1.4), run_time=0.3)
            self.play(Transform(fr, franja_fila(N, 2)), run_time=0.3)
            self.wait(0.15)
            self.play(FadeOut(fr), run_time=0.25)
            self.wait_until_bookmark("u")
            cajas = []
            for i in range(3):   # cada coeficiente con su fila, una pareja tras otra
                nuevas = [marco(comps(a)[i]), marco(N.get_rows()[i])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.wait(0.3)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Con tres filas <bookmark mark='t'/> y dos coeficientes, en cambio, <bookmark mark='u'/> una fila se queda sin coeficiente, <bookmark mark='x'/> así que el producto no está definido.""",
                                    """With three rows <bookmark mark='t'/> and two coefficients, on the other hand, <bookmark mark='u'/> one row is left without a coefficient, <bookmark mark='x'/> so the product is not defined.<bookmark mark='v2'/>""")) as tracker:
            self.play(FadeIn(CM), run_time=0.4)
            recorre(self, [franja_fila(CM, i) for i in range(3)], pausa=0.05)
            self.wait_until_bookmark("t")
            self.play(FadeIn(cv), run_time=0.5)
            self.wait_until_bookmark("u")
            sobra = franja_fila(CM, 2)   # la tercera fila, sin coeficiente
            self.play(FadeIn(sobra), run_time=0.25)
            self.wait_until_bookmark("x")
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(FadeOut(sobra), Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(2.0)
        
        # el contraejemplo se suelta antes de hablar del resultado (como en L02-V05)
        self.play(*[x.animate.set_opacity(0.3) for x in (CM, cv, aspa, no_def)], run_time=0.4)
        
        with self.voiceover(text=tr("""El resultado es un vector <bookmark mark='f'/> con tantas componentes como columnas tiene la matriz.""",
                                    """The result is a vector <bookmark mark='f'/> with as many components as the matrix has columns.<bookmark mark='v2'/>""")) as tracker:
            r_ = [res]; a1 = destaca(self, r_, factor=1.2)   # con sus colores
            self.wait_until_bookmark("f")
            suelta(self, r_, a1)
            cajas = []
            for j in range(2):   # cada columna con su componente del resultado
                nuevas = [marco(N.get_columns()[j]), marco(comps(res)[j])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.35)
                cajas = nuevas
                self.wait(0.3)
            self.play(*[FadeOut(c_) for c_ in cajas], FadeIn(ORD[2]), run_time=0.4)
            resalta(self, [ORD[1][0][5], ORD[2][0][4]])
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Con la transpuesta", "With the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=0.7)
        NT = matriz([[PARCIAL[i], FINAL[i]] for i in range(3)], v_buff=0.7)   # sus columnas son las filas de N
        NT.get_rows()[0].set_color(COLOR_A); NT.get_rows()[1].set_color(COLOR_B)
        VGroup(N, NT).arrange(RIGHT, buff=2.4).move_to([0, 0.85, 0])
        flecha = Arrow(N.get_right(), NT.get_left(), buff=0.35, color=GRAY_B)
        rot_T = Tex(tr("transpuesta", "transpose"), font_size=32).set_color(GRAY_B).next_to(NT, UP, buff=0.3)
        E = con_t(54)
        E.tex.move_to([0, -1.7, 0])
        
        with self.voiceover(text=tr("""Las filas de una matriz <bookmark mark='f'/> son las columnas de su transpuesta.<bookmark mark='w'/><bookmark mark='v3'/>""",
                                    """The rows of a matrix <bookmark mark='f'/> are the columns of its transpose.""")) as tracker:
            self.play(Write(cabecera), FadeIn(N), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(flecha), FadeIn(rot_T), FadeIn(NT.get_brackets()),
                      LaggedStart(*[TransformFromCopy(N.get_rows()[i], NT.get_columns()[i]) for i in range(3)], lag_ratio=0.35), run_time=1.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, combinar las filas de la matriz <bookmark mark='c'/> es lo mismo que combinar las columnas de su transpuesta.""",
                                    """So combining the rows of the matrix <bookmark mark='c'/> is the same as combining the columns of its transpose.""")) as tracker:
            recorre(self, [franja_fila(N, i) for i in range(3)])
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(NT, i) for i in range(3)])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, el producto de un vector por una matriz <bookmark mark='p'/> es el producto de la transpuesta por el vector.<bookmark mark='v3'/>""",
                                    """Therefore, the product of a vector by a matrix <bookmark mark='p'/> is the product of the transpose by the vector.""")) as tracker:
            self.play(FadeIn(E.trozo(0)), FadeIn(E.trozo(1)), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(E.trozo(2)), FadeIn(E.trozo(3)), FadeIn(E.trozo(4)), run_time=0.8)
            entera(self, E)
            caja_e = marco(E.tex)
            self.play(Create(caja_e), run_time=0.6)
        self.wait(1.0)
        
        # la demostración: la cadena del libro, con un rótulo a la derecha de cada paso
        E2 = con_t(48)
        E2.tex.move_to([0, 2.2, 0])
        # el enunciado sube a su sitio, sin el recuadro (auditoría 1, O5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello and m is not E.tex],
                  ReplacementTransform(E.tex, E2.tex), run_time=0.8)
        K0 = Linea([MBT, VA], 44)
        K1 = Linea(["=", TC(1), AJ(1), "+", CD, "+", TC("m"), AJ("m")], 44)
        K2 = Linea(["=", FR(1), AJ(1), "+", CD, "+", FR("m"), AJ("m")], 44)
        K3 = Linea(["=", AJ(1), FR(1), "+", CD, "+", AJ("m"), FR("m")], 44)
        K4 = Linea(["=", VA, MB], 44)
        cadena = [K0, K1, K2, K3, K4]
        coloca_cadena(cadena, y_sup=1.15, salto=0.85, ancho_max=6.6, x_izq=-6.2)
        rk = rotulos([tr("definición de matriz por vector", "definition of matrix times vector"),
                      tr("columnas de la transpuesta", "columns of the transpose"),
                      tr("el escalar, a cualquier lado", "the scalar on either side"),
                      tr("definición de vector por matriz", "definition of vector times matrix")], cadena)
        # K0 -> K1: la matriz y el vector viajan a los dos sumandos
        m01 = [(K0(0, 0), K1(t, 2)) for t in (1, 6)] + [(K0(0, 1), K1(t, 3)) for t in (1, 6)] + [(K0(1, 0), K1(t, 0)) for t in (2, 7)]
        a01 = [K1(t, k) for t in (1, 6) for k in (0, 1, 4, 5, 6, 7)] + [K1(t, 1) for t in (2, 7)] + K1(3) + K1(4) + K1(5)
        # K1 -> K2: la columna de la transpuesta pasa a ser la fila de la matriz (la transposición y sus paréntesis se van; el índice
        # cambia de lado); los paréntesis de fuera se quedan
        f12 = sum([igual_trozo(K1, t, K2, t) for t in (2, 3, 4, 5, 7)], []) + [(K1(t, o), K2(t, d)) for t in (1, 6) for o, d in ((0, 0), (7, 4))]
        m12 = [(K1(t, o), K2(t, d)) for t in (1, 6) for o, d in ((2, 3), (5, 2), (6, 1))]
        a12 = []
        # K2 -> K3: cada coeficiente pasa a la izquierda de su fila
        f23 = sum([igual_trozo(K2, t, K3, t) for t in (3, 4, 5)], [])
        m23 = igual_trozo(K2, 1, K3, 2) + igual_trozo(K2, 2, K3, 1) + igual_trozo(K2, 6, K3, 7) + igual_trozo(K2, 7, K3, 6)
        # K3 -> K4: el vector y la matriz
        m34 = [(K3(1, 0), K4(1, 0)), (K3(6, 0), K4(1, 0)), (K3(2, 3), K4(2, 0)), (K3(7, 3), K4(2, 0))]
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='a'/> Partimos del producto de la transpuesta por el vector.""",
                                    """Let us prove it. <bookmark mark='a'/> We start from the product of the transpose by the vector.""")) as tracker:
            self.wait_until_bookmark("a")
            # la cadena parte del lado derecho del enunciado (auditoría 1, H5)
            self.play(*[TransformFromCopy(E2.g[E2(t + 3, k)], K0.g[K0(t, k)], path_arc=1.2) for t in (0, 1) for k in range(len(K0(t)))],
                      run_time=0.9)   # en arco por debajo: en línea recta pasaba por encima de aB
            entera(self, K0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> es una combinación lineal de las columnas de la transpuesta.""",
                                    """By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> it is a linear combination of the columns of the transpose.""")) as tracker:
            nace_l(self, K0, K1, [], m01, a01, marca="l1", tenue=True, extra=[FadeIn(rk[0])], t_moviles=1.2)
            entera(self, K1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna de la transpuesta <bookmark mark='l2'/> es la fila correspondiente de la matriz.<bookmark mark='v2'/>""",
                                    """Each column of the transpose <bookmark mark='l2'/> is the corresponding row of the matrix.<bookmark mark='v3'/>""")) as tracker:
            nace_l(self, K1, K2, f12, m12, a12, marca="l2", tenue=True, extra=[FadeIn(rk[1])], t_moviles=1.1)
            entera(self, K2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el escalar puede escribirse a cualquier lado del vector, <bookmark mark='l3'/> pasamos cada coeficiente a la izquierda.""",
                                    """Since the scalar may be written on either side of the vector, <bookmark mark='l3'/> we move each coefficient to the left.""")) as tracker:
            nace_l(self, K2, K3, f23, m23, [], marca="l3", tenue=True, extra=[FadeIn(rk[2])], t_moviles=1.1)
            entera(self, K3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto de un vector por una matriz, <bookmark mark='l4'/> es el vector por la matriz.""",
                                    """And by the definition of the product of a vector by a matrix, this linear combination of the rows <bookmark mark='l4'/> is the vector times the matrix.<bookmark mark='v3'/>""")) as tracker:
            nace_l(self, K3, K4, [], m34, [], marca="l4", tenue=True, extra=[FadeIn(rk[3])], t_moviles=1.1)
            entera(self, K4)
        self.wait(0.6)
        
        cierra_cadena(self, K0, K4, E2, tr("""Así pues, <bookmark mark='e'/> los dos productos son iguales.<bookmark mark='v3'/>""",
                                            """So <bookmark mark='e'/> the two products are equal."""))
        self.wait(1.3)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Cada componente, un producto punto", "Each component, a dot product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=0.7)
        a = hvec([TERCIO]*3, [COLOR_ESCALAR]*3, grande=True)
        res = hvec([MEDIA_P, MEDIA_F], [COLOR_A, COLOR_B])
        ig = tx("=", font_size=44)
        fila([a, N, ig, res], buff=0.25).move_to([0, 0.85, 0])
        rot = rotulos_examen(N, font_size=32)
        D1 = punto_frac(PARCIAL, COLOR_A, MEDIA_P).move_to([0, -1.05, 0])
        D2 = punto_frac(FINAL, COLOR_B, MEDIA_F).move_to([0, -2.4, 0])
        
        def nace_punto(Dk, col, marca=None):
            self.play(*[TransformFromCopy(comps(a)[k], Dk[4*k]) for k in range(3)],
                      *[TransformFromCopy(N.get_columns()[col][k], Dk[4*k + 2]) for k in range(3)],
                      *[FadeIn(Dk[4*k + 1]) for k in range(3)], run_time=1.2)
            if marca:
                self.wait_until_bookmark(marca)
            self.play(FadeIn(Dk[3]), FadeIn(Dk[7]), FadeIn(Dk[-2]), TransformFromCopy(comps(res)[col], Dk[-1]), run_time=0.9)
        
        with self.voiceover(text=tr("""Volvamos a las notas medias.<bookmark mark='v2'/>""",
                                    """Let us go back to the average marks.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(a, N, ig, res)), FadeIn(rot), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para la media del parcial, <bookmark mark='c'/> multiplicamos cada nota del parcial por un tercio <bookmark mark='s'/> y sumamos.<bookmark mark='v2'/>""",
                                    """For the average of the midterm, <bookmark mark='c'/> we multiply each midterm mark by one third <bookmark mark='s'/> and add the results.<bookmark mark='v3'/>""")) as tracker:
            antes = destaca(self, [comps(res)[0]], factor=1.35)   # con su color: el vector de coeficientes ya es amarillo
            self.wait_until_bookmark("c")
            suelta(self, [comps(res)[0]], antes)
            nace_punto(D1, 0, marca="s")
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es el producto punto del vector de coeficientes <bookmark mark='v'/> por la columna del parcial.""",
                                    """It is the dot product of the vector of coefficients <bookmark mark='v'/> and the column of the midterm.""")) as tracker:
            antes = senala(self, [a], factor=1.25)
            self.wait_until_bookmark("v")
            suelta(self, [a], antes)
            fc = franja_columna(N, 0)
            self.play(FadeIn(fc), run_time=0.25)
        self.wait(0.6)
        self.play(FadeOut(fc), run_time=0.25)
        
        with self.voiceover(text=tr("""Del mismo modo, <bookmark mark='f'/> la media del final es el producto punto del vector de coeficientes <bookmark mark='c'/> por la columna del final.""",
                                    """In the same way, <bookmark mark='f'/> the average of the final is the dot product of the vector of coefficients <bookmark mark='c'/> and the column of the final.""")) as tracker:
            self.wait_until_bookmark("f")
            nace_punto(D2, 1)
            self.wait_until_bookmark("c")
            fc = franja_columna(N, 1)   # auditoría 1, H7
            self.play(FadeIn(fc), run_time=0.25)
        self.wait(0.6)
        self.play(FadeOut(fc), run_time=0.25)
        self.wait(0.4)
        self.play(*[FadeOut(m) for m in (a, N, ig, res, rot, D1, D2)], run_time=0.6)
        
        # lo simbólico: el enunciado y la cadena del libro
        E = componente(48)
        E.tex.move_to([0, 2.25, 0])
        M0 = Linea([RS], 44)
        M1 = Linea(["=", RT], 44)
        M2 = Linea(["=", LT], 44)
        M3 = Linea(["=", FT, PUNTO, VA], 44)
        M4 = Linea(["=", CJ, PUNTO, VA], 44)
        M5 = Linea(["=", VA, PUNTO, CJ], 44)
        cadena = [M0, M1, M2, M3, M4, M5]
        coloca_cadena(cadena, y_sup=1.3, salto=0.72, ancho_max=5.0, x_izq=-5.6)
        rk = rotulos([tr("igualdad anterior", "previous equality"),
                      tr("selector a cualquier lado", "selector on either side"),
                      tr("componentes de matriz por vector", "components of matrix times vector"),
                      tr("fila de la transpuesta", "row of the transpose"),
                      tr("el producto punto es simétrico", "the dot product is symmetric")], cadena)
        # M0 -> M1: (aB)|j -> (B^T a)|j: los paréntesis y el selector se quedan; el vector y la matriz cambian de lugar
        f01 = [(M0(0, 0), M1(1, 0)), (M0(0, 3), M1(1, 4)), (M0(0, 4), M1(1, 5)), (M0(0, 5), M1(1, 6))]
        m01 = [(M0(0, 1), M1(1, 3)), (M0(0, 2), M1(1, 1))]
        a01 = [M1(1, 2)]
        # M1 -> M2: el selector pasa a la izquierda
        f12 = [(M1(1, k), M2(1, k + 2)) for k in range(5)]
        m12 = [(M1(1, 6), M2(1, 0)), (M1(1, 5), M2(1, 1))]
        # M2 -> M3: mientras la voz recuerda la regla, j|(Bᵀ) atenuado; en la marca, los paréntesis grandes se desplazan para
        # acoger al selector y dejar fuera el vector, y aparece el punto (Marcos, 2026-12-18)
        f23 = [(M2(1, k), M3(1, k + 1)) for k in range(5)] + [(M2(1, 6), M3(1, 6))]
        m23 = [(M2(1, 2), M3(1, 0)), (M2(1, 6), M3(1, 7)), (M2(1, 5), M3(3, 0))]
        a23 = [M3(2, 0)]
        # M3 -> M4: la fila de la transpuesta es la columna de la matriz (la transposición se va; el índice cambia de lado)
        f34 = [(M3(1, 0), M4(1, 0)), (M3(1, 7), M4(1, 4))] + igual_trozo(M3, 2, M4, 2) + igual_trozo(M3, 3, M4, 3)
        m34 = [(M3(1, 4), M4(1, 1)), (M3(1, 2), M4(1, 2)), (M3(1, 1), M4(1, 3))]
        # M4 -> M5: los dos vectores intercambian sus posiciones
        f45 = igual_trozo(M4, 2, M5, 2)
        m45 = igual_trozo(M4, 3, M5, 1) + igual_trozo(M4, 1, M5, 3)
        
        with self.voiceover(text=tr("""Cada componente del producto de un vector por una matriz <bookmark mark='d'/> es el producto punto <bookmark mark='a'/> del vector <bookmark mark='c'/> por la columna correspondiente de la matriz.<bookmark mark='v3'/>""",
                                    """Each component of the product of a vector by a matrix <bookmark mark='d'/> is the dot product <bookmark mark='a'/> of the vector <bookmark mark='c'/> and the corresponding column of the matrix.""")) as tracker:
            self.play(FadeIn(E.trozo(0)), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(*[FadeIn(E.trozo(t)) for t in (1, 2, 3, 4)], run_time=0.8)
            # cada pieza, en su palabra (auditoría 1, H7)
            self.wait_until_bookmark("a")
            antes = senala(self, [E.trozo(2)], factor=1.3)
            self.wait_until_bookmark("c")
            suelta(self, [E.trozo(2)], antes)
            antes = senala(self, [E.trozo(4)], factor=1.2)
        self.wait(0.6)
        suelta(self, [E.trozo(4)], antes)
        entera(self, E)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Veamos por qué. <bookmark mark='a'/> Empezamos por la componente del lado izquierdo.<bookmark mark='v2'/>""",
                                    """Let us see why. <bookmark mark='a'/> We start with the component on the left-hand side.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0.tex), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la igualdad que hemos demostrado antes, <bookmark mark='l1'/> es una componente del producto de la transpuesta por el vector.<bookmark mark='v3'/>""",
                                    """By the equality we proved earlier in this video, <bookmark mark='l1'/> it is a component of the product of the transpose by the vector.""")) as tracker:
            nace_l(self, M0, M1, f01, m01, a01, marca="l1", tenue=True, extra=[FadeIn(rk[0])])
            entera(self, M1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las componentes de un vector pueden seleccionarse por los dos lados, <bookmark mark='l2'/> así que escribimos el selector a la izquierda.""",
                                    """The selector can act on either side of a vector, <bookmark mark='l2'/> so we write it on the left.""")) as tracker:
            nace_l(self, M1, M2, f12, m12, [], marca="l2", tenue=True, extra=[FadeIn(rk[1])])
            entera(self, M2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que cada componente del producto de una matriz por un vector es el producto punto de la fila correspondiente por el vector: <bookmark mark='l3'/> aquí, una fila de la transpuesta.<bookmark mark='v3'/>""",
                                    """We have already seen that each component of the product of a matrix by a vector is the dot product of the corresponding row and the vector: <bookmark mark='l3'/> here, a row of the transpose.""")) as tracker:
            nace_l(self, M2, M3, f23, m23, a23, marca="l3", tenue=True, extra=[FadeIn(rk[2])], t_moviles=1.1)
            entera(self, M3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La fila de la transpuesta <bookmark mark='l4'/> es la columna correspondiente de la matriz.<bookmark mark='v3'/>""",
                                    """That row of the transpose <bookmark mark='l4'/> is the corresponding column of the matrix.""")) as tracker:
            nace_l(self, M3, M4, f34, m34, [], marca="l4", tenue=True, extra=[FadeIn(rk[3])], t_moviles=1.1)
            entera(self, M4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como el producto punto es simétrico, <bookmark mark='l5'/> los dos vectores pueden intercambiar sus posiciones.""",
                                    """And since the dot product is symmetric, <bookmark mark='l5'/> the two vectors can interchange their positions.""")) as tracker:
            nace_l(self, M4, M5, f45, m45, [], marca="l5", tenue=True, extra=[FadeIn(rk[4])], t_moviles=1.1)
            entera(self, M5)
        self.wait(0.6)
        
        cierra_cadena(self, M0, M5, E, tr("""Así pues, <bookmark mark='e'/> cada componente es el producto punto del vector por la columna correspondiente.<bookmark mark='w'/>""",
                                           """So <bookmark mark='e'/> each component is the dot product of the vector and the corresponding column."""))
        self.wait(2.0)   # respiro antes del resumen (auditoría 1, O4)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R1, R2, R3 = def_vm(48), con_t(48), componente(48)
        t1 = Tex(tr("combinación lineal de las filas", "linear combination of the rows"), font_size=34).set_color(GRAY_A)
        todo = VGroup(R1.tex, t1, R2.tex, R3.tex).arrange(DOWN, buff=0.55).move_to([0, -0.2, 0])
        t1.shift(0.25*UP)
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='r'/> El producto de un vector por una matriz <bookmark mark='c'/> es una combinación lineal de las filas de la matriz, con las componentes del vector como coeficientes.""",
                                    """Let us sum up. <bookmark mark='r'/> The product of a vector by a matrix <bookmark mark='c'/> is a linear combination of the rows of the matrix, with the components of the vector as coefficients.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("r")   # auditoría 1, O2
            self.play(FadeIn(R1.trozo(0)), FadeIn(R1.trozo(1)), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(R1.trozo(t)) for t in range(2, 10)], FadeIn(t1), run_time=0.8)
            entera(self, R1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es igual al producto de la transpuesta por el vector, <bookmark mark='p'/> y cada una de sus componentes es el producto punto del vector por una columna de la matriz.""",
                                    """It is equal to the product of the transpose by the vector, <bookmark mark='p'/> and each component of the result is the dot product of the vector and a column of the matrix.<bookmark mark='v2'/>""")) as tracker:
            self.play(FadeIn(R2.tex), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(R3.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el próximo vídeo, <bookmark mark='i'/> esta igualdad con la transpuesta nos dará las propiedades del producto de un vector por una matriz.""",
                                    """In the next video, <bookmark mark='i'/> this equality with the transpose will give us the properties of the product of a vector by a matrix.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(Create(marco(R2.tex)), run_time=0.6)
        self.wait(1.5)

        self.play(*[FadeOut(mob) for mob in self.mobjects])  # borrado de todo

        self.creditos_finales()


class L02_V09_E00_Portada(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=60).set_color(COLOR_TITULO)
        portada.scale_to_fit_width(min(portada.width, config.frame_width*0.9))
        self.play(FadeIn(portada, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)

class L02_V09_E01_Notas(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        titulo = Title(TITULO, tex_template=myTemplate, font_size=46).set_color(COLOR_TITULO)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=0.8)
        a = hvec([TERCIO]*3, [COLOR_ESCALAR]*3, grande=True)
        # segunda línea: = 1/3 (3, 8,) + 1/3 (4, 9,) + 1/3 (5, 10,) = (4, 9,)
        cs = [tx(TERCIO, COLOR_ESCALAR, font_size=44) for _ in range(3)]
        vs = [hvec([str(PARCIAL[i]), str(FINAL[i])], [COLOR_A, COLOR_B]) for i in range(3)]
        pl = [tx("+", font_size=44) for _ in range(2)]
        eq0, eq1 = tx("=", font_size=44), tx("=", font_size=44)
        res = hvec([MEDIA_P, MEDIA_F])
        LC = [eq0, cs[0], vs[0], pl[0], cs[1], vs[1], pl[1], cs[2], vs[2], eq1, res]
        fila(LC, pegados=(1, 4, 7)).move_to([0.3, -1.6, 0])
        # primera línea, sangrada como una cadena: el vector (que aparece después) y la matriz
        fila([a, N], buff=0.25)
        VGroup(a, N).shift((LC[0].get_left()[0] - 0.6 - a.get_left()[0])*RIGHT + (0.85 - N.get_y())*UP)
        ley = alumnos_der(N.get_columns()[0], N.get_right()[0] + 0.35, alto=0.55)
        rot = rotulos_examen(N)
        lab = Tex(tr("notas medias", "average marks"), font_size=32).next_to(res, DOWN, buff=0.35)
        if lab.get_right()[0] > 6.8:
            lab.shift((6.8 - lab.get_right()[0])*RIGHT)
        
        with self.voiceover(text=tr("""En este vídeo veremos el producto de un vector que multiplica a una matriz por su izquierda.<bookmark mark='v3'/>""",
                                    """In this video we will see the product of a vector by a matrix, with the vector on the left.""")) as tracker:
            self.play(Write(titulo), run_time=1.2)
        self.wait(0.8)   # respiro tras el arranque
        
        with self.voiceover(text=tr("""Omega y sus compañeros han realizado dos exámenes, un parcial y un final. <bookmark mark='m'/> Cada fila de esta matriz contiene las notas de un alumno.<bookmark mark='v3'/>""",
                                    """Omega and two classmates have taken two exams, a midterm and a final. <bookmark mark='m'/> Each row of this matrix holds the marks of one student.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(c, shift=0.3*UP) for c in ley], lag_ratio=0.3), run_time=1.0)
            parpadea(self, ley[0])
            self.wait_until_bookmark("m")
            self.play(FadeIn(N), FadeIn(rot), run_time=0.8)
            caja = marco(VGroup(N.get_rows()[0], ley[0]))
            self.play(Create(caja), run_time=0.5)
        self.wait(0.6)
        self.play(FadeOut(caja), run_time=0.3)
        
        with self.voiceover(text=tr("""Queremos calcular la nota media de la clase <bookmark mark='e'/> en cada examen.""",
                                    """We want to calculate the class average <bookmark mark='e'/> in each exam.""")) as tracker:
            self.wait_until_bookmark("e")
            recorre(self, [franja_columna(N, k) for k in range(2)], pausa=0.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para obtenerla, <bookmark mark='t'/> multiplicamos las notas de cada alumno por un tercio <bookmark mark='s'/> y sumamos los resultados.<bookmark mark='w'/>""",
                                    """To get it, <bookmark mark='t'/> we multiply the marks of each student by one third <bookmark mark='s'/> and add the results.<bookmark mark='v3'/>""")) as tracker:
            self.wait_until_bookmark("t")
            self.play(LaggedStart(*[AnimationGroup(TransformFromCopy(N.get_rows()[i][0], comps(vs[i])[0]),
                                                   TransformFromCopy(N.get_rows()[i][1], comps(vs[i])[1]),
                                                   FadeIn(adorno(vs[i])), FadeIn(cs[i])) for i in range(3)], lag_ratio=0.35), run_time=2.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(pl[0]), FadeIn(pl[1]), FadeIn(eq1), FadeIn(adorno(res)),
                      *[TransformFromCopy(VGroup(*[comps(vs[i])[k] for i in range(3)]), comps(res)[k]) for k in range(2)], run_time=1.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El resultado es un vector con <bookmark mark='m'/> la nota media de cada examen.""",
                                    """The result is a vector with <bookmark mark='m'/> the average mark in each exam.""")) as tracker:
            self.wait_until_bookmark("m")
            self.play(FadeIn(lab, shift=0.2*UP), run_time=0.6)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Es una combinación lineal de las filas de la matriz, <bookmark mark='c'/> con un tercio como coeficiente de cada una.""",
                                    """It is a linear combination of the rows of the matrix, <bookmark mark='c'/> with one third as the coefficient of each row.""")) as tracker:
            # las filas con su color y los coeficientes apagados, y al revés: nunca todo amarillo (Marcos, 2026-12-19)
            antes = destaca(self, vs, atenua=cs, factor=1.15)
            self.wait_until_bookmark("c")
            suelta(self, [*vs, *cs], antes)
            antes = destaca(self, cs, atenua=vs, factor=1.3)
        self.wait(0.6)
        suelta(self, [*cs, *vs], antes)
        
        with self.voiceover(text=tr("""Guardamos los coeficientes en un vector, <bookmark mark='v'/> y lo escribimos a la izquierda de la matriz.""",
                                    """We store the coefficients in a vector, <bookmark mark='v'/> and we write it to the left of the matrix.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(*[TransformFromCopy(cs[i], comps(a)[i]) for i in range(3)], FadeIn(adorno(a)), run_time=1.2)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""El producto de este vector por la matriz <bookmark mark='c'/> es esa combinación lineal de las filas.<bookmark mark='v3'/>""",
                                    """The product of this vector by the matrix <bookmark mark='c'/> is that linear combination of the rows.""")) as tracker:
            caja = marco(VGroup(a, N))
            self.play(Create(caja), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(FadeIn(eq0), run_time=0.3)   # el igual, cuando la voz dice «es» (auditoría 1, H4)
            antes = destaca(self, [*vs, *cs], factor=1.15)   # cada cosa con su color
        self.wait(0.8)
        suelta(self, [*vs, *cs], antes)
        self.play(FadeOut(caja), run_time=0.3)
        self.wait(0.6)   # respiro antes de la definición (Marcos, 2026-12-18)

class L02_V09_E02_Definicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Definición", "Definition"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        D = def_vm(54)
        D.tex.move_to([0, 1.95, 0])
        izq = VGroup(*[D.g[k] for t in (0, 1) for k in D(t)])
        der = VGroup(*[D.g[k] for t in range(2, 10) for k in D(t)])
        filas_d = [D.trozo(4), D.trozo(9)]
        coefs_d = [D.trozo(3), D.trozo(8)]
        # las dos escrituras, con letras
        mt = lambda t: MathTex(t, tex_template=myTemplate)
        av = Matrix([["a_1,", r"\cdots", "a_m,"]], left_bracket="(", right_bracket=")", element_to_mobject=mt, h_buff=0.9,
                    bracket_h_buff=0.1)
        Bm = Matrix([["b_{11}", r"\cdots", "b_{1n}"], [r"\vdots", r"\ddots", r"\vdots"], ["b_{m1}", r"\cdots", "b_{mn}"]],
                    element_to_mobject=mt, h_buff=1.05, v_buff=0.7)
        Am = Matrix([["a_{11}", r"\cdots", "a_{1n}"], [r"\vdots", r"\ddots", r"\vdots"], ["a_{m1}", r"\cdots", "a_{mn}"]],
                    element_to_mobject=mt, h_buff=1.05, v_buff=0.7)
        bv = Matrix([["b_1"], [r"\vdots"], ["b_n"]], left_bracket="(", right_bracket=")", element_to_mobject=mt, v_buff=0.7)
        for e in av.get_entries():
            e.set_color(COLOR_VEC)
        for e in bv.get_entries():
            e.set_color(COLOR_VEC)
        for e in list(Bm.get_entries()) + list(Am.get_entries()):
            e.set_color(COLOR_MAT)
        izq_e = VGroup(av, Bm).arrange(RIGHT, buff=0.12).scale(0.86).move_to([-3.55, -1.5, 0])   # antes 0,72 (auditoría 1, H8)
        der_e = VGroup(Am, bv).arrange(RIGHT, buff=0.12).scale(0.86).move_to([3.5, -1.5, 0])
        lab_i = tx(r"\VM{a}{B}", font_size=44).next_to(izq_e, UP, buff=0.3); lab_i[0][0].set_color(COLOR_VEC); lab_i[0][1].set_color(COLOR_MAT)
        lab_d = tx(r"\MV{A}{b}", font_size=44).next_to(der_e, UP, buff=0.3); lab_d[0][0].set_color(COLOR_MAT); lab_d[0][1].set_color(COLOR_VEC)
        
        with self.voiceover(text=tr("""El producto de un vector por una matriz <bookmark mark='c'/> es la combinación lineal de las filas de la matriz <bookmark mark='k'/> cuyos coeficientes son las componentes del vector.""",
                                    """The product of a vector by a matrix <bookmark mark='c'/> is the linear combination of the rows of the matrix <bookmark mark='k'/> whose coefficients are the components of the vector.""")) as tracker:
            self.play(Write(cabecera), FadeIn(izq), run_time=1.0)
            self.wait_until_bookmark("c")
            self.play(FadeIn(der), run_time=0.8)
            antes = senala(self, filas_d, factor=1.15)
            self.wait_until_bookmark("k")
            suelta(self, filas_d, antes)
            antes = senala(self, coefs_d, factor=1.25)
        self.wait(0.6)
        suelta(self, coefs_d, antes)
        
        with self.voiceover(text=tr("""Cada coeficiente va a la izquierda de su fila, <bookmark mark='i'/> igual que el vector está a la izquierda de la matriz.""",
                                    """Each coefficient goes to the left of its row, <bookmark mark='i'/> just as the vector is to the left of the matrix.""")) as tracker:
            pares = [VGroup(D.trozo(3), D.trozo(4)), VGroup(D.trozo(8), D.trozo(9))]
            cajas = [marco(p) for p in pares]
            self.play(*[Create(c_) for c_ in cajas], run_time=0.6)
            self.wait_until_bookmark("i")
            antes = senala(self, [D.trozo(0)], factor=1.3)
        self.wait(0.6)
        suelta(self, [D.trozo(0)], antes)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        
        with self.voiceover(text=tr("""Para recordar que combinamos las filas, <bookmark mark='h'/> escribimos el vector en horizontal.""",
                                    """To remember that we combine the rows, <bookmark mark='h'/> we write the vector horizontally.""")) as tracker:
            self.play(FadeIn(lab_i), FadeIn(izq_e), run_time=0.6)
            recorre(self, [franja_fila(Bm, k) for k in (0, 2)])
            self.wait_until_bookmark("h")
            antes = senala(self, [av], factor=1.12)
        self.wait(0.5)
        suelta(self, [av], antes)
        
        with self.voiceover(text=tr("""En cambio, en el producto de una matriz por un vector, <bookmark mark='v'/> escribimos el vector en vertical, <bookmark mark='c'/> para recordar que combinamos las columnas.<bookmark mark='v2'/>""",
                                    """On the other hand, in the product of a matrix by a vector, <bookmark mark='v'/> we write the vector vertically, <bookmark mark='c'/> to remember that we combine the columns.""")) as tracker:
            self.play(FadeIn(lab_d), FadeIn(der_e), run_time=0.6)
            self.wait_until_bookmark("v")
            antes = senala(self, [bv], factor=1.12)
            self.wait_until_bookmark("c")
            suelta(self, [bv], antes)
            recorre(self, [franja_columna(Am, k) for k in (0, 2)])
        self.wait(1.2)

class L02_V09_E03_Condicion(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cuándo está definido el producto", "When the product is defined"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B])
        a = hvec([TERCIO]*3, [COLOR_ESCALAR]*3, grande=True)
        res = hvec([MEDIA_P, MEDIA_F], [COLOR_A, COLOR_B])
        ig = tx("=", font_size=44)
        fila([a, N, ig, res], buff=0.25).move_to([0, 1.6, 0])
        ORD = [tx(r"\Vect{a}\in\R[m]", font_size=50), tx(r"\Mat{B}\in\R[m\times n]", font_size=50), tx(r"\VM{a}{B}\in\R[n]", font_size=50)]
        ORD[0][0][0].set_color(COLOR_VEC); ORD[1][0][0].set_color(COLOR_MAT); ORD[2][0][0].set_color(COLOR_VEC); ORD[2][0][1].set_color(COLOR_MAT)
        VGroup(*ORD).arrange(RIGHT, buff=1.4).move_to([0, -0.3, 0])
        CM = matriz([PARCIAL, FINAL])
        cv = hvec([MEDIO]*2, [COLOR_ESCALAR]*2, grande=True)   # dos coeficientes para tres filas
        CX = fila([cv, CM], buff=0.25).move_to([-1.2, -2.3, 0])
        no_def = Tex(tr("no está definido", "not defined"), font_size=44).set_color(RED).next_to(CX, RIGHT, buff=0.7)
        
        with self.voiceover(text=tr("""Para que el producto esté definido, <bookmark mark='k'/> el vector debe tener tantas componentes <bookmark mark='q'/> como filas tiene la matriz: <bookmark mark='u'/> un coeficiente por cada fila.<bookmark mark='v3'/>""",
                                    """For the product to be defined, <bookmark mark='k'/> the vector must have as many components <bookmark mark='q'/> as the matrix has rows: <bookmark mark='u'/> one coefficient for each row.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(a, N, ig, res)), run_time=1)
            self.wait_until_bookmark("k")
            co_ = comps(a); a1 = destaca(self, co_, factor=1.25)   # ya son amarillos: solo crecen
            self.play(FadeIn(ORD[0]), run_time=0.4)
            resalta(self, [ORD[0][0][3]])
            self.wait_until_bookmark("q")
            suelta(self, co_, a1)
            fr = franja_fila(N, 0)
            self.play(FadeIn(fr), FadeIn(ORD[1]), run_time=0.3)
            self.play(Transform(fr, franja_fila(N, 1)), ORD[1][0][3].animate.set_color(COLOR_ESCALAR).scale(1.4), run_time=0.3)
            self.play(Transform(fr, franja_fila(N, 2)), run_time=0.3)
            self.wait(0.15)
            self.play(FadeOut(fr), run_time=0.25)
            self.wait_until_bookmark("u")
            cajas = []
            for i in range(3):   # cada coeficiente con su fila, una pareja tras otra
                nuevas = [marco(comps(a)[i]), marco(N.get_rows()[i])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.4)
                cajas = nuevas
                self.wait(0.3)
        self.play(*[FadeOut(c_) for c_ in cajas], run_time=0.3)
        self.wait(0.7)
        
        with self.voiceover(text=tr("""Con tres filas <bookmark mark='t'/> y dos coeficientes, en cambio, <bookmark mark='u'/> una fila se queda sin coeficiente, <bookmark mark='x'/> así que el producto no está definido.""",
                                    """With three rows <bookmark mark='t'/> and two coefficients, on the other hand, <bookmark mark='u'/> one row is left without a coefficient, <bookmark mark='x'/> so the product is not defined.<bookmark mark='v2'/>""")) as tracker:
            self.play(FadeIn(CM), run_time=0.4)
            recorre(self, [franja_fila(CM, i) for i in range(3)], pausa=0.05)
            self.wait_until_bookmark("t")
            self.play(FadeIn(cv), run_time=0.5)
            self.wait_until_bookmark("u")
            sobra = franja_fila(CM, 2)   # la tercera fila, sin coeficiente
            self.play(FadeIn(sobra), run_time=0.25)
            self.wait_until_bookmark("x")
            aspa = Cross(CX, stroke_color=RED, stroke_width=6)
            self.play(FadeOut(sobra), Create(aspa), FadeIn(no_def), run_time=0.6)
        self.wait(2.0)
        
        # el contraejemplo se suelta antes de hablar del resultado (como en L02-V05)
        self.play(*[x.animate.set_opacity(0.3) for x in (CM, cv, aspa, no_def)], run_time=0.4)
        
        with self.voiceover(text=tr("""El resultado es un vector <bookmark mark='f'/> con tantas componentes como columnas tiene la matriz.""",
                                    """The result is a vector <bookmark mark='f'/> with as many components as the matrix has columns.<bookmark mark='v2'/>""")) as tracker:
            r_ = [res]; a1 = destaca(self, r_, factor=1.2)   # con sus colores
            self.wait_until_bookmark("f")
            suelta(self, r_, a1)
            cajas = []
            for j in range(2):   # cada columna con su componente del resultado
                nuevas = [marco(N.get_columns()[j]), marco(comps(res)[j])]
                self.play(*[FadeOut(c_) for c_ in cajas], *[Create(c_) for c_ in nuevas], run_time=0.35)
                cajas = nuevas
                self.wait(0.3)
            self.play(*[FadeOut(c_) for c_ in cajas], FadeIn(ORD[2]), run_time=0.4)
            resalta(self, [ORD[1][0][5], ORD[2][0][4]])
        self.wait(1.3)

class L02_V09_E04_Transpuesta(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        sello = list(self.mobjects)   # el sello de autoría de creditos(): se queda
        cabecera = Tex(tr("Con la transpuesta", "With the transpose"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=0.7)
        NT = matriz([[PARCIAL[i], FINAL[i]] for i in range(3)], v_buff=0.7)   # sus columnas son las filas de N
        NT.get_rows()[0].set_color(COLOR_A); NT.get_rows()[1].set_color(COLOR_B)
        VGroup(N, NT).arrange(RIGHT, buff=2.4).move_to([0, 0.85, 0])
        flecha = Arrow(N.get_right(), NT.get_left(), buff=0.35, color=GRAY_B)
        rot_T = Tex(tr("transpuesta", "transpose"), font_size=32).set_color(GRAY_B).next_to(NT, UP, buff=0.3)
        E = con_t(54)
        E.tex.move_to([0, -1.7, 0])
        
        with self.voiceover(text=tr("""Las filas de una matriz <bookmark mark='f'/> son las columnas de su transpuesta.<bookmark mark='w'/><bookmark mark='v3'/>""",
                                    """The rows of a matrix <bookmark mark='f'/> are the columns of its transpose.""")) as tracker:
            self.play(Write(cabecera), FadeIn(N), run_time=1.0)
            self.wait_until_bookmark("f")
            self.play(FadeIn(flecha), FadeIn(rot_T), FadeIn(NT.get_brackets()),
                      LaggedStart(*[TransformFromCopy(N.get_rows()[i], NT.get_columns()[i]) for i in range(3)], lag_ratio=0.35), run_time=1.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Por eso, combinar las filas de la matriz <bookmark mark='c'/> es lo mismo que combinar las columnas de su transpuesta.""",
                                    """So combining the rows of the matrix <bookmark mark='c'/> is the same as combining the columns of its transpose.""")) as tracker:
            recorre(self, [franja_fila(N, i) for i in range(3)])
            self.wait_until_bookmark("c")
            recorre(self, [franja_columna(NT, i) for i in range(3)])
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Así, el producto de un vector por una matriz <bookmark mark='p'/> es el producto de la transpuesta por el vector.<bookmark mark='v3'/>""",
                                    """Therefore, the product of a vector by a matrix <bookmark mark='p'/> is the product of the transpose by the vector.""")) as tracker:
            self.play(FadeIn(E.trozo(0)), FadeIn(E.trozo(1)), run_time=0.6)
            self.wait_until_bookmark("p")
            self.play(FadeIn(E.trozo(2)), FadeIn(E.trozo(3)), FadeIn(E.trozo(4)), run_time=0.8)
            entera(self, E)
            caja_e = marco(E.tex)
            self.play(Create(caja_e), run_time=0.6)
        self.wait(1.0)
        
        # la demostración: la cadena del libro, con un rótulo a la derecha de cada paso
        E2 = con_t(48)
        E2.tex.move_to([0, 2.2, 0])
        # el enunciado sube a su sitio, sin el recuadro (auditoría 1, O5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not cabecera and m not in sello and m is not E.tex],
                  ReplacementTransform(E.tex, E2.tex), run_time=0.8)
        K0 = Linea([MBT, VA], 44)
        K1 = Linea(["=", TC(1), AJ(1), "+", CD, "+", TC("m"), AJ("m")], 44)
        K2 = Linea(["=", FR(1), AJ(1), "+", CD, "+", FR("m"), AJ("m")], 44)
        K3 = Linea(["=", AJ(1), FR(1), "+", CD, "+", AJ("m"), FR("m")], 44)
        K4 = Linea(["=", VA, MB], 44)
        cadena = [K0, K1, K2, K3, K4]
        coloca_cadena(cadena, y_sup=1.15, salto=0.85, ancho_max=6.6, x_izq=-6.2)
        rk = rotulos([tr("definición de matriz por vector", "definition of matrix times vector"),
                      tr("columnas de la transpuesta", "columns of the transpose"),
                      tr("el escalar, a cualquier lado", "the scalar on either side"),
                      tr("definición de vector por matriz", "definition of vector times matrix")], cadena)
        # K0 -> K1: la matriz y el vector viajan a los dos sumandos
        m01 = [(K0(0, 0), K1(t, 2)) for t in (1, 6)] + [(K0(0, 1), K1(t, 3)) for t in (1, 6)] + [(K0(1, 0), K1(t, 0)) for t in (2, 7)]
        a01 = [K1(t, k) for t in (1, 6) for k in (0, 1, 4, 5, 6, 7)] + [K1(t, 1) for t in (2, 7)] + K1(3) + K1(4) + K1(5)
        # K1 -> K2: la columna de la transpuesta pasa a ser la fila de la matriz (la transposición y sus paréntesis se van; el índice
        # cambia de lado); los paréntesis de fuera se quedan
        f12 = sum([igual_trozo(K1, t, K2, t) for t in (2, 3, 4, 5, 7)], []) + [(K1(t, o), K2(t, d)) for t in (1, 6) for o, d in ((0, 0), (7, 4))]
        m12 = [(K1(t, o), K2(t, d)) for t in (1, 6) for o, d in ((2, 3), (5, 2), (6, 1))]
        a12 = []
        # K2 -> K3: cada coeficiente pasa a la izquierda de su fila
        f23 = sum([igual_trozo(K2, t, K3, t) for t in (3, 4, 5)], [])
        m23 = igual_trozo(K2, 1, K3, 2) + igual_trozo(K2, 2, K3, 1) + igual_trozo(K2, 6, K3, 7) + igual_trozo(K2, 7, K3, 6)
        # K3 -> K4: el vector y la matriz
        m34 = [(K3(1, 0), K4(1, 0)), (K3(6, 0), K4(1, 0)), (K3(2, 3), K4(2, 0)), (K3(7, 3), K4(2, 0))]
        
        with self.voiceover(text=tr("""Vamos a demostrarlo. <bookmark mark='a'/> Partimos del producto de la transpuesta por el vector.""",
                                    """Let us prove it. <bookmark mark='a'/> We start from the product of the transpose by the vector.""")) as tracker:
            self.wait_until_bookmark("a")
            # la cadena parte del lado derecho del enunciado (auditoría 1, H5)
            self.play(*[TransformFromCopy(E2.g[E2(t + 3, k)], K0.g[K0(t, k)], path_arc=1.2) for t in (0, 1) for k in range(len(K0(t)))],
                      run_time=0.9)   # en arco por debajo: en línea recta pasaba por encima de aB
            entera(self, K0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='l1'/> es una combinación lineal de las columnas de la transpuesta.""",
                                    """By the definition of the product of a matrix by a vector, <bookmark mark='l1'/> it is a linear combination of the columns of the transpose.""")) as tracker:
            nace_l(self, K0, K1, [], m01, a01, marca="l1", tenue=True, extra=[FadeIn(rk[0])], t_moviles=1.2)
            entera(self, K1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Cada columna de la transpuesta <bookmark mark='l2'/> es la fila correspondiente de la matriz.<bookmark mark='v2'/>""",
                                    """Each column of the transpose <bookmark mark='l2'/> is the corresponding row of the matrix.<bookmark mark='v3'/>""")) as tracker:
            nace_l(self, K1, K2, f12, m12, a12, marca="l2", tenue=True, extra=[FadeIn(rk[1])], t_moviles=1.1)
            entera(self, K2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Como el escalar puede escribirse a cualquier lado del vector, <bookmark mark='l3'/> pasamos cada coeficiente a la izquierda.""",
                                    """Since the scalar may be written on either side of the vector, <bookmark mark='l3'/> we move each coefficient to the left.""")) as tracker:
            nace_l(self, K2, K3, f23, m23, [], marca="l3", tenue=True, extra=[FadeIn(rk[2])], t_moviles=1.1)
            entera(self, K3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y por la definición del producto de un vector por una matriz, <bookmark mark='l4'/> es el vector por la matriz.""",
                                    """And by the definition of the product of a vector by a matrix, this linear combination of the rows <bookmark mark='l4'/> is the vector times the matrix.<bookmark mark='v3'/>""")) as tracker:
            nace_l(self, K3, K4, [], m34, [], marca="l4", tenue=True, extra=[FadeIn(rk[3])], t_moviles=1.1)
            entera(self, K4)
        self.wait(0.6)
        
        cierra_cadena(self, K0, K4, E2, tr("""Así pues, <bookmark mark='e'/> los dos productos son iguales.<bookmark mark='v3'/>""",
                                            """So <bookmark mark='e'/> the two products are equal."""))
        self.wait(1.3)

class L02_V09_E05_Componentes(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Cada componente, un producto punto", "Each component, a dot product"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        N = matriz([PARCIAL, FINAL], [COLOR_A, COLOR_B], v_buff=0.7)
        a = hvec([TERCIO]*3, [COLOR_ESCALAR]*3, grande=True)
        res = hvec([MEDIA_P, MEDIA_F], [COLOR_A, COLOR_B])
        ig = tx("=", font_size=44)
        fila([a, N, ig, res], buff=0.25).move_to([0, 0.85, 0])
        rot = rotulos_examen(N, font_size=32)
        D1 = punto_frac(PARCIAL, COLOR_A, MEDIA_P).move_to([0, -1.05, 0])
        D2 = punto_frac(FINAL, COLOR_B, MEDIA_F).move_to([0, -2.4, 0])
        
        def nace_punto(Dk, col, marca=None):
            self.play(*[TransformFromCopy(comps(a)[k], Dk[4*k]) for k in range(3)],
                      *[TransformFromCopy(N.get_columns()[col][k], Dk[4*k + 2]) for k in range(3)],
                      *[FadeIn(Dk[4*k + 1]) for k in range(3)], run_time=1.2)
            if marca:
                self.wait_until_bookmark(marca)
            self.play(FadeIn(Dk[3]), FadeIn(Dk[7]), FadeIn(Dk[-2]), TransformFromCopy(comps(res)[col], Dk[-1]), run_time=0.9)
        
        with self.voiceover(text=tr("""Volvamos a las notas medias.<bookmark mark='v2'/>""",
                                    """Let us go back to the average marks.""")) as tracker:
            self.play(Write(cabecera), FadeIn(VGroup(a, N, ig, res)), FadeIn(rot), run_time=1.0)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Para la media del parcial, <bookmark mark='c'/> multiplicamos cada nota del parcial por un tercio <bookmark mark='s'/> y sumamos.<bookmark mark='v2'/>""",
                                    """For the average of the midterm, <bookmark mark='c'/> we multiply each midterm mark by one third <bookmark mark='s'/> and add the results.<bookmark mark='v3'/>""")) as tracker:
            antes = destaca(self, [comps(res)[0]], factor=1.35)   # con su color: el vector de coeficientes ya es amarillo
            self.wait_until_bookmark("c")
            suelta(self, [comps(res)[0]], antes)
            nace_punto(D1, 0, marca="s")
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es el producto punto del vector de coeficientes <bookmark mark='v'/> por la columna del parcial.""",
                                    """It is the dot product of the vector of coefficients <bookmark mark='v'/> and the column of the midterm.""")) as tracker:
            antes = senala(self, [a], factor=1.25)
            self.wait_until_bookmark("v")
            suelta(self, [a], antes)
            fc = franja_columna(N, 0)
            self.play(FadeIn(fc), run_time=0.25)
        self.wait(0.6)
        self.play(FadeOut(fc), run_time=0.25)
        
        with self.voiceover(text=tr("""Del mismo modo, <bookmark mark='f'/> la media del final es el producto punto del vector de coeficientes <bookmark mark='c'/> por la columna del final.""",
                                    """In the same way, <bookmark mark='f'/> the average of the final is the dot product of the vector of coefficients <bookmark mark='c'/> and the column of the final.""")) as tracker:
            self.wait_until_bookmark("f")
            nace_punto(D2, 1)
            self.wait_until_bookmark("c")
            fc = franja_columna(N, 1)   # auditoría 1, H7
            self.play(FadeIn(fc), run_time=0.25)
        self.wait(0.6)
        self.play(FadeOut(fc), run_time=0.25)
        self.wait(0.4)
        self.play(*[FadeOut(m) for m in (a, N, ig, res, rot, D1, D2)], run_time=0.6)
        
        # lo simbólico: el enunciado y la cadena del libro
        E = componente(48)
        E.tex.move_to([0, 2.25, 0])
        M0 = Linea([RS], 44)
        M1 = Linea(["=", RT], 44)
        M2 = Linea(["=", LT], 44)
        M3 = Linea(["=", FT, PUNTO, VA], 44)
        M4 = Linea(["=", CJ, PUNTO, VA], 44)
        M5 = Linea(["=", VA, PUNTO, CJ], 44)
        cadena = [M0, M1, M2, M3, M4, M5]
        coloca_cadena(cadena, y_sup=1.3, salto=0.72, ancho_max=5.0, x_izq=-5.6)
        rk = rotulos([tr("igualdad anterior", "previous equality"),
                      tr("selector a cualquier lado", "selector on either side"),
                      tr("componentes de matriz por vector", "components of matrix times vector"),
                      tr("fila de la transpuesta", "row of the transpose"),
                      tr("el producto punto es simétrico", "the dot product is symmetric")], cadena)
        # M0 -> M1: (aB)|j -> (B^T a)|j: los paréntesis y el selector se quedan; el vector y la matriz cambian de lugar
        f01 = [(M0(0, 0), M1(1, 0)), (M0(0, 3), M1(1, 4)), (M0(0, 4), M1(1, 5)), (M0(0, 5), M1(1, 6))]
        m01 = [(M0(0, 1), M1(1, 3)), (M0(0, 2), M1(1, 1))]
        a01 = [M1(1, 2)]
        # M1 -> M2: el selector pasa a la izquierda
        f12 = [(M1(1, k), M2(1, k + 2)) for k in range(5)]
        m12 = [(M1(1, 6), M2(1, 0)), (M1(1, 5), M2(1, 1))]
        # M2 -> M3: mientras la voz recuerda la regla, j|(Bᵀ) atenuado; en la marca, los paréntesis grandes se desplazan para
        # acoger al selector y dejar fuera el vector, y aparece el punto (Marcos, 2026-12-18)
        f23 = [(M2(1, k), M3(1, k + 1)) for k in range(5)] + [(M2(1, 6), M3(1, 6))]
        m23 = [(M2(1, 2), M3(1, 0)), (M2(1, 6), M3(1, 7)), (M2(1, 5), M3(3, 0))]
        a23 = [M3(2, 0)]
        # M3 -> M4: la fila de la transpuesta es la columna de la matriz (la transposición se va; el índice cambia de lado)
        f34 = [(M3(1, 0), M4(1, 0)), (M3(1, 7), M4(1, 4))] + igual_trozo(M3, 2, M4, 2) + igual_trozo(M3, 3, M4, 3)
        m34 = [(M3(1, 4), M4(1, 1)), (M3(1, 2), M4(1, 2)), (M3(1, 1), M4(1, 3))]
        # M4 -> M5: los dos vectores intercambian sus posiciones
        f45 = igual_trozo(M4, 2, M5, 2)
        m45 = igual_trozo(M4, 3, M5, 1) + igual_trozo(M4, 1, M5, 3)
        
        with self.voiceover(text=tr("""Cada componente del producto de un vector por una matriz <bookmark mark='d'/> es el producto punto <bookmark mark='a'/> del vector <bookmark mark='c'/> por la columna correspondiente de la matriz.<bookmark mark='v3'/>""",
                                    """Each component of the product of a vector by a matrix <bookmark mark='d'/> is the dot product <bookmark mark='a'/> of the vector <bookmark mark='c'/> and the corresponding column of the matrix.""")) as tracker:
            self.play(FadeIn(E.trozo(0)), run_time=0.6)
            self.wait_until_bookmark("d")
            self.play(*[FadeIn(E.trozo(t)) for t in (1, 2, 3, 4)], run_time=0.8)
            # cada pieza, en su palabra (auditoría 1, H7)
            self.wait_until_bookmark("a")
            antes = senala(self, [E.trozo(2)], factor=1.3)
            self.wait_until_bookmark("c")
            suelta(self, [E.trozo(2)], antes)
            antes = senala(self, [E.trozo(4)], factor=1.2)
        self.wait(0.6)
        suelta(self, [E.trozo(4)], antes)
        entera(self, E)
        self.wait(0.4)
        
        with self.voiceover(text=tr("""Veamos por qué. <bookmark mark='a'/> Empezamos por la componente del lado izquierdo.<bookmark mark='v2'/>""",
                                    """Let us see why. <bookmark mark='a'/> We start with the component on the left-hand side.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(FadeIn(M0.tex), run_time=0.6)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Por la igualdad que hemos demostrado antes, <bookmark mark='l1'/> es una componente del producto de la transpuesta por el vector.<bookmark mark='v3'/>""",
                                    """By the equality we proved earlier in this video, <bookmark mark='l1'/> it is a component of the product of the transpose by the vector.""")) as tracker:
            nace_l(self, M0, M1, f01, m01, a01, marca="l1", tenue=True, extra=[FadeIn(rk[0])])
            entera(self, M1)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Las componentes de un vector pueden seleccionarse por los dos lados, <bookmark mark='l2'/> así que escribimos el selector a la izquierda.""",
                                    """The selector can act on either side of a vector, <bookmark mark='l2'/> so we write it on the left.""")) as tracker:
            nace_l(self, M1, M2, f12, m12, [], marca="l2", tenue=True, extra=[FadeIn(rk[1])])
            entera(self, M2)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Ya vimos que cada componente del producto de una matriz por un vector es el producto punto de la fila correspondiente por el vector: <bookmark mark='l3'/> aquí, una fila de la transpuesta.<bookmark mark='v3'/>""",
                                    """We have already seen that each component of the product of a matrix by a vector is the dot product of the corresponding row and the vector: <bookmark mark='l3'/> here, a row of the transpose.""")) as tracker:
            nace_l(self, M2, M3, f23, m23, a23, marca="l3", tenue=True, extra=[FadeIn(rk[2])], t_moviles=1.1)
            entera(self, M3)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""La fila de la transpuesta <bookmark mark='l4'/> es la columna correspondiente de la matriz.<bookmark mark='v3'/>""",
                                    """That row of the transpose <bookmark mark='l4'/> is the corresponding column of the matrix.""")) as tracker:
            nace_l(self, M3, M4, f34, m34, [], marca="l4", tenue=True, extra=[FadeIn(rk[3])], t_moviles=1.1)
            entera(self, M4)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""Y como el producto punto es simétrico, <bookmark mark='l5'/> los dos vectores pueden intercambiar sus posiciones.""",
                                    """And since the dot product is symmetric, <bookmark mark='l5'/> the two vectors can interchange their positions.""")) as tracker:
            nace_l(self, M4, M5, f45, m45, [], marca="l5", tenue=True, extra=[FadeIn(rk[4])], t_moviles=1.1)
            entera(self, M5)
        self.wait(0.6)
        
        cierra_cadena(self, M0, M5, E, tr("""Así pues, <bookmark mark='e'/> cada componente es el producto punto del vector por la columna correspondiente.<bookmark mark='w'/>""",
                                           """So <bookmark mark='e'/> each component is the dot product of the vector and the corresponding column."""))
        self.wait(2.0)   # respiro antes del resumen (auditoría 1, O4)

class L02_V09_E06_Resumen(MiEscenaConVoz):
    def construct(self):
        self.creditos()
        cabecera = Tex(tr("Resumen", "Key Takeaways"), font_size=44).set_color(COLOR_TITULO).to_edge(UP)
        R1, R2, R3 = def_vm(48), con_t(48), componente(48)
        t1 = Tex(tr("combinación lineal de las filas", "linear combination of the rows"), font_size=34).set_color(GRAY_A)
        todo = VGroup(R1.tex, t1, R2.tex, R3.tex).arrange(DOWN, buff=0.55).move_to([0, -0.2, 0])
        t1.shift(0.25*UP)
        
        with self.voiceover(text=tr("""Resumamos. <bookmark mark='r'/> El producto de un vector por una matriz <bookmark mark='c'/> es una combinación lineal de las filas de la matriz, con las componentes del vector como coeficientes.""",
                                    """Let us sum up. <bookmark mark='r'/> The product of a vector by a matrix <bookmark mark='c'/> is a linear combination of the rows of the matrix, with the components of the vector as coefficients.""")) as tracker:
            self.play(Write(cabecera), run_time=1)
            self.wait_until_bookmark("r")   # auditoría 1, O2
            self.play(FadeIn(R1.trozo(0)), FadeIn(R1.trozo(1)), run_time=0.6)
            self.wait_until_bookmark("c")
            self.play(*[FadeIn(R1.trozo(t)) for t in range(2, 10)], FadeIn(t1), run_time=0.8)
            entera(self, R1)
        self.wait(0.6)
        
        with self.voiceover(text=tr("""Es igual al producto de la transpuesta por el vector, <bookmark mark='p'/> y cada una de sus componentes es el producto punto del vector por una columna de la matriz.""",
                                    """It is equal to the product of the transpose by the vector, <bookmark mark='p'/> and each component of the result is the dot product of the vector and a column of the matrix.<bookmark mark='v2'/>""")) as tracker:
            self.play(FadeIn(R2.tex), run_time=0.8)
            self.wait_until_bookmark("p")
            self.play(FadeIn(R3.tex), run_time=0.8)
        self.wait(0.8)
        
        with self.voiceover(text=tr("""En el próximo vídeo, <bookmark mark='i'/> esta igualdad con la transpuesta nos dará las propiedades del producto de un vector por una matriz.""",
                                    """In the next video, <bookmark mark='i'/> this equality with the transpose will give us the properties of the product of a vector by a matrix.""")) as tracker:
            self.wait_until_bookmark("i")
            self.play(Create(marco(R2.tex)), run_time=0.6)
        self.wait(1.5)


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
