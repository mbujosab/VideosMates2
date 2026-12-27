from vm2comun import *   # módulo común generado desde Comunes.org (LANG = "es")

TITULO = tr("Una notación asociativa para el álgebra lineal", "An associative notation for linear algebra")
A_EJ = r"\begin{bmatrix}1&3\\2&4\end{bmatrix}"          # la matriz de los ejemplos de la introducción
COLOR_FILA, COLOR_COLUMNA = YELLOW, GREEN

# La asociatividad con sumatorios (introducción del libro) y con el selector
SUMAS = (r"\big[A(BC)\big]_{ij}=\sum_{k}a_{ik}\Big(\sum_{l}b_{kl}c_{lj}\Big)=\sum_{k}\sum_{l}a_{ik}b_{kl}c_{lj}"
         r"=\sum_{l}\Big(\sum_{k}a_{ik}b_{kl}\Big)c_{lj}=\big[(AB)C\big]_{ij}")
CADENA = [r"\elemR{\Big(\Mat{A}\big(\Mat{BC}\big)\Big)}{j}", r"=\Mat{A}\Big(\elemR{\big(\Mat{BC}\big)}{j}\Big)",
          r"=\Mat{A}\Big(\Mat{B}\big(\VectC{C}{j}\big)\Big)",
          r"=\begin{bmatrix}\Mat{A}\VectCpE{B}{1};&\dots&\Mat{A}\VectCpE{B}{q};\vphantom{\Big(\Big)}\end{bmatrix}\big(\VectC{C}{j}\big)",
          r"=\big(\MN{A}{B}\big)\big(\VectC{C}{j}\big)",
          r"=\elemR{\Big(\big(\MN{A}{B}\big)\Mat{C}\Big)}{j}"]
REGLAS = [tr("definición del producto de matrices", "definition of the matrix product"), tr("definición del producto de matrices", "definition of the matrix product"),
          tr("matriz por una combinación lineal", "a matrix times a linear combination"),
          tr("definición del producto de matrices", "definition of the matrix product"), tr("definición del producto de matrices", "definition of the matrix product")]
# El tercer paso es el corolario 2.2.3 del libro, «Matriz por una combinación lineal» (nombre fijado por el libro el
# 2026-12-23); con la definición del producto da (AB)(C|j). Antes era un solo paso, «propiedad del producto matriz por vector».


class EscenaP00(MiEscenaConVoz):
    """Ritmo sosegado (Marcos, 2026-11-15): tras cada locución, una pausa para asimilar lo visto y lo oído.
    pausa=1.2 por defecto; las ideas principales llevan pausa=2.5 en su voiceover."""
    @contextmanager
    def voiceover(self, text=None, pausa=1.2, **kwargs):
        with super().voiceover(text=text, **kwargs) as tracker:
            yield tracker
        self.wait(pausa)


def mat(filas, fs=32):
    """Matriz numérica entre corchetes, con acceso a filas, columnas y componentes para resaltarlas."""
    m = Matrix(filas, v_buff=0.55, h_buff=0.9, bracket_h_buff=0.12, bracket_v_buff=0.12, element_to_mobject=lambda x: MathTex(str(x)))
    return m.scale(fs/48)


def pinta(escena, color, *mobs, run_time=0.5):
    """Resaltado sostenido: lo que la voz nombra cambia de color."""
    escena.play(*[m.animate.set_color(color) for m in mobs], run_time=run_time)


def orden(mob, texto, fs=26, color=GRAY_B, buff=0.25):
    """El orden de una matriz, escrito debajo de ella."""
    return MathTex(texto, font_size=fs).set_color(color).next_to(mob, DOWN, buff=buff)


def M(formula, fs=36, color=None):
    m = MathTex(formula, tex_template=myTemplate, font_size=fs)
    return m.set_color(color) if color else m


def T(es, en=None, fs=30, color=WHITE):
    return Tex(tr(es, en if en is not None else es), tex_template=myTemplate, font_size=fs).set_color(color)


def cabecera(es, en):
    return T(es, en, 40, COLOR_TITULO).to_edge(UP, buff=0.3)


def cita(lineas, fuente, fs=30):
    """Una cita (lista de líneas) en cursiva, con su fuente debajo, a la derecha."""
    texto = VGroup(*[Tex(r"\emph{" + l + "}", tex_template=myTemplate, font_size=fs) for l in lineas]).arrange(DOWN, buff=0.15)
    autor = Tex(fuente, tex_template=myTemplate, font_size=fs - 6).set_color(GRAY_B)
    return VGroup(texto, autor).arrange(DOWN, buff=0.25, aligned_edge=RIGHT)


def coste(es, en):
    """El coste de la decisión, al pie de la escena."""
    r = T(r"\textbf{Coste:} " + es, r"\textbf{Cost:} " + en, 30, COLOR_ESCALAR)
    marco = RoundedRectangle(corner_radius=0.15, width=r.width + 0.5, height=r.height + 0.35, stroke_color=COLOR_ESCALAR, stroke_width=2)
    return VGroup(marco, r).to_edge(DOWN, buff=0.35)


def en_marca(escena, marca, *mobs, run_time=0.8, anim=FadeIn):
    """Al llegar la voz a la marca, aparecen los objetos."""
    escena.wait_until_bookmark(marca)
    escena.play(*[anim(m) for m in mobs], run_time=run_time)


def limpia(escena, *mobs, run_time=0.6):
    escena.play(*[FadeOut(m) for m in mobs], run_time=run_time)


def senala(escena, *mobs, marca=None, t=0.8, color=COLOR_ESCALAR, escala=1.2):
    """Lo que la voz nombra crece y cambia de color en su palabra, dura t segundos y vuelve a como estaba (color=None: conserva el suyo)."""
    if marca:
        escena.wait_until_bookmark(marca)
    antes = [m.copy() for m in mobs]
    escena.play(*[m.animate.set_color(color).scale(escala) if color else m.animate.scale(escala) for m in mobs], run_time=0.25)
    escena.wait(t)
    escena.play(*[Transform(m, c) for m, c in zip(mobs, antes)], run_time=0.25)


def pasa(escena, origen, destino, mapa, run_time=0.9, extra=()):
    """Una expresión pasa a otra: los glifos comunes viajan (mapa origen -> destino), los que sobran se desvanecen y los
    nuevos aparecen. origen y destino son listas de glifos; origen no se vuelve a usar."""
    idos = set(range(len(origen))) - {i for i, _ in mapa}
    nuevos = set(range(len(destino))) - {j for _, j in mapa}
    escena.play(*[ReplacementTransform(origen[i], destino[j]) for i, j in mapa], *[FadeOut(origen[i]) for i in idos],
                *[FadeIn(destino[j]) for j in nuevos], *extra, run_time=run_time)


def banda(mobs, color, ancho=None, alto=None):
    """Franja translúcida sobre unos glifos (una fila o una columna)."""
    g = VGroup(*mobs)
    return Rectangle(width=ancho or g.width + 0.25, height=alto or g.height + 0.2, stroke_width=0, fill_color=color,
                     fill_opacity=0.3).move_to(g)


def rejilla(lado=1.45, n=3):
    """Una matriz esquemática: un cuadrado con sus filas y columnas, sin números."""
    c = Square(lado, stroke_color=WHITE, stroke_width=2)
    l = VGroup(*[Line(c.get_left(), c.get_right()).shift((k/n - 0.5)*lado*UP) for k in range(1, n)],
               *[Line(c.get_bottom(), c.get_top()).shift((k/n - 0.5)*lado*RIGHT) for k in range(1, n)])
    return VGroup(l.set_stroke(GRAY, 1), c)


def tira(r, k, color, fila=True, n=3, opacidad=0.45):
    """La fila o la columna k (desde 0) de una rejilla."""
    lado = r[1].width; d = ((n - 1)/2 - k)*lado/n
    t = Rectangle(width=lado if fila else lado/n, height=lado/n if fila else lado, stroke_width=0, fill_color=color, fill_opacity=opacidad)
    return t.move_to(r[1].get_center() + (d*UP if fila else d*LEFT))


def columna(mobs, x, y_sup, salto, alineado=LEFT):
    for k, m in enumerate(mobs):
        m.move_to([0, y_sup - k*salto, 0]).align_to([x, 0, 0], alineado)
    return VGroup(*mobs)


def cadena_asociativa(fs=34, x=-4.6, y_sup=1.2, salto=0.85, x_regla=0.4):
    lineas = [tinta(M(f, fs)) for f in CADENA]
    for k, l in enumerate(lineas):
        l.move_to([0, y_sup - k*salto, 0]).align_to([x + (0.6 if k else 0), 0, 0], LEFT)
    reglas = [T(r, r, 24, COLOR_REGLA).move_to([0, l.get_y(), 0]).align_to([x_regla, 0, 0], LEFT) for r, l in zip(REGLAS, lineas[1:])]
    return lineas, reglas


def nace(escena, origen, destino, fijos, moviles=(), aparecen=(), extra=(), marca=None, t_fijos=0.7, t_moviles=0.9):
    """Una expresión nace de la anterior (como en V13 y V14): primero se copia lo que no cambia y aparece el
    igual; después, en la marca, viaja lo que el paso mueve. origen y destino son listas de glifos."""
    cubiertos = sorted({j for _, j in fijos} | {j for _, j in moviles} | set(aparecen) | {0})
    assert cubiertos == list(range(len(destino))), (cubiertos, len(destino))
    escena.play(*extra, FadeIn(destino[0]), *[TransformFromCopy(origen[i], destino[j]) for i, j in fijos], run_time=t_fijos)
    if marca is not None:
        escena.wait_until_bookmark(marca)
    escena.play(*[TransformFromCopy(origen[i], destino[j]) for i, j in moviles], *[FadeIn(destino[j]) for j in aparecen], run_time=t_moviles)


def baja_y_desplaza(escena, origen, destino, fijos, moviles, ancla=(0, 0), t_baja=0.45, t_mueve=0.95, extra=(), idos=(), nuevos=()):
    """La definición del producto como desplazamiento de paréntesis: la expresión anterior baja tal cual, con los
    paréntesis que se van a mover en amarillo; se desplazan a su sitio y vuelven a su color. idos: glifos de origen que
    desaparecen al mover (una transposición); nuevos: glifos de destino que aparecen."""
    copia = VGroup(*[g.copy() for g in origen])
    copia.shift(destino[ancla[1]].get_center() - origen[ancla[0]].get_center())
    par = [i for i, _ in moviles] + list(idos)
    for i in par:
        copia[i].set_color(COLOR_ESCALAR)
    usados = {i for i, _ in (*fijos, *moviles)} | set(idos)
    assert usados == set(range(len(origen))), (sorted(usados), len(origen))
    escena.play(*[TransformFromCopy(origen[i], copia[i]) for i in range(len(origen))], *extra, run_time=t_baja)
    escena.wait(0.15)
    colores = {j: destino[j].get_color() for j in (*[j for _, j in moviles], *nuevos)}
    for j in colores:
        destino[j].set_color(COLOR_ESCALAR)
    escena.play(*[ReplacementTransform(copia[i], destino[j]) for i, j in fijos],
                *[ReplacementTransform(copia[i], destino[j], path_arc=-1.0) for i, j in moviles],
                *[FadeOut(copia[i]) for i in idos], *[FadeIn(destino[j]) for j in nuevos],
                *([] if ancla == (0, 0) else [FadeIn(destino[0])]), run_time=t_mueve)   # el igual, cuando el paréntesis le deja sitio
    escena.play(*[destino[j].animate.set_color(c) for j, c in colores.items()], run_time=0.2)


# Colores de los términos: cada matriz conserva el suyo en todo el vídeo (Marcos, 2026-12-24)
#   A azul, B naranja, C verde; y por tipo de objeto: número amarillo, vector verde, matriz azul
COLOR_NUM, COLOR_VEC, COLOR_MAT = COLOR_ESCALAR, COLOR_C, COLOR_A
COLOR_ELEM = COLOR_B     # la matriz elemental y la abreviatura de su transformación
_TINTA = {}


def _huella(g):
    p = g.points[:, :2]
    return (p - (p.max(0) + p.min(0))/2)/(p[:, 1].max() - p[:, 1].min() + 1e-9)


def tinta(mob, **otros):
    """Colorea cada letra de una fórmula por su forma: A, B, C (y a, b, c). otros: letra=color, p. ej. E=COLOR_ELEM."""
    if not _TINTA:
        for l in "ABCEab":
            fs = ([rf"\Mat{{{l}}}", l] if l.isupper() else [l, rf"\boldsymbol{{{l}}}"])
            _TINTA[l] = [_huella(M(f)[0][0]) for f in fs]
        _TINTA["c"] = [_huella(M("c")[0][0])]
    col = dict(A=COLOR_A, B=COLOR_B, C=COLOR_C, a=COLOR_A, b=COLOR_B, c=COLOR_C) | otros
    for g in mob.family_members_with_points():
        h = _huella(g)
        for l, c in col.items():
            if any(len(r) == len(h) and np.abs(r - h).max() < 0.06 for r in _TINTA[l]):
                g.set_color(c)
    return mob



def caja(mob, color=COLOR_ESCALAR, buff=0.1):
    return SurroundingRectangle(mob, color=color, buff=buff, stroke_width=2.5)


def dos_resultados():
    """Los dos resultados que pasan de «La comodidad...» a «El precio...»: la columna y la matriz de orden 1."""
    r1, r2 = mat([[3], [4]], 36).move_to([-3.4, 1.9, 0]), mat([[3]], 36).move_to([3.4, 1.9, 0])
    return VGroup(r1, r2).set_color(COLOR_C)


def rejilla_num(filas, s=0.62, h=0.78, v=0.62):
    """Matriz numérica con las filas y las columnas juntas, para las matrices grandes."""
    return Matrix(filas, v_buff=v, h_buff=h, bracket_h_buff=0.12, bracket_v_buff=0.12, element_to_mobject=lambda x: MathTex(str(x))).scale(s)


def crece(escena_m, grande, m, n):
    """Animaciones para que una matriz pase a otra mayor que la contiene arriba a la izquierda (m x n la pequeña)."""
    e, E = escena_m.get_entries(), grande.get_entries(); N = len(grande.get_rows()[0])
    dentro = [i*N + j for i in range(m) for j in range(n)]
    return ([ReplacementTransform(e[k], E[q]) for k, q in enumerate(dentro)]
            + [ReplacementTransform(a, b) for a, b in zip(escena_m.get_brackets(), grande.get_brackets())]
            + [FadeIn(E[q]) for q in range(len(E)) if q not in dentro])

class P00_E00_Portada(EscenaP00):
    def construct(self):
        self.creditos()
        portada = Tex(TITULO, tex_template=myTemplate, font_size=56).set_color(COLOR_TITULO)
        sub = T("Las razones y el coste", "The reasons and the cost", 40)
        para = T("Para quien ya enseña álgebra lineal", "For those who already teach linear algebra", 28, GRAY_B)
        g = VGroup(portada, sub, para).arrange(DOWN, buff=0.5)
        self.play(FadeIn(g, shift=0.3*UP), run_time=1.5)
        self.wait(4.5)


class P00_E01_Resultado(EscenaP00):
    def construct(self):
        self.creditos()
        titulo = Tex(TITULO, tex_template=myTemplate, font_size=40).set_color(COLOR_TITULO).to_edge(UP, buff=0.3)
        sumas = tinta(M(SUMAS, 26)); sumas.scale_to_fit_width(12.6).move_to([0, 2.35, 0])
        citas = columna([T(r"\mbox{Strang, \emph{Introduction to Linear Algebra}, p. 73: ``The direct proof is sort of awkward''}", None, 28),
                         T(r"Poole, \emph{Álgebra lineal}, p. 214: composición de transformaciones lineales", r"Poole, \emph{Linear Algebra: A Modern Introduction}: composition of linear transformations", 28),
                         T(r"Larson, \emph{Álgebra lineal}, p. 62: ejercicio", r"Larson, \emph{Elementary Linear Algebra}: left as an exercise", 28)], -4.6, 0.6, 0.7)
        lineas, reglas = cadena_asociativa(fs=32, y_sup=1.25, salto=0.78, x_regla=1.3)
        cuenta = VGroup(T(r"dos sumatorios", r"two summations", 28, COLOR_ESCALAR), T(r"cuatro índices: $i,\ j,\ k,\ l$", r"four indices: $i,\ j,\ k,\ l$", 28, COLOR_ESCALAR),
                        T(r"intercambiar $\sum_k\sum_l$ por $\sum_l\sum_k$", r"exchange $\sum_k\sum_l$ for $\sum_l\sum_k$", 28, COLOR_ESCALAR)).arrange(RIGHT, buff=0.9).next_to(sumas, DOWN, buff=0.35)
        # la definición, en un recuadro y sin colores: el paso repetido es un desplazamiento de los paréntesis, que se mueven en
        # amarillo y vuelven a su color; no se atenúa en ningún momento (Marcos, 2026-12-25)
        dfB = M(r"\elemRp{\MN{A}{B}}{j}=\Mat{A}\big(\VectC{B}{j}\big)", 34).move_to([4.6, 1.25, 0])
        dfA = M(r"\elemRp{\MN{A}{B}}{j}=\elemRp{\MN{A}{B}}{j}", 34); dfA.shift(dfB[0][6].get_center() - dfA[0][6].get_center())
        df_r = T("definición del producto:", "definition of the product:", 24).next_to(dfB, LEFT, buff=0.3)
        VGroup(dfA[0][7], dfA[0][10]).set_color(COLOR_ESCALAR)
        df_m = RoundedRectangle(corner_radius=0.1, width=dfB.width + df_r.width + 0.65, height=dfB.height + 0.22, stroke_color=GRAY_B, stroke_width=1.5).move_to(VGroup(dfB, df_r))
        pregunta = T("Las decisiones, lo que resuelven y lo que cuestan", "The decisions, what they solve and what they cost", 32, COLOR_ESCALAR).to_edge(DOWN, buff=0.4)
        
        quien = VGroup(T("Para quien ya conoce el álgebra lineal", "For those who already know linear algebra", 34), T("y para quien la enseña", "and for those who teach it", 34)).arrange(DOWN, buff=0.2).move_to([0, 2.0, 0])
        # La notación, en un recuadro, y de ella salen las razones y el coste: así se ve a qué se refiere la voz (Marcos, 2026-12-24)
        muestra = VGroup(tinta(M(r"\elemLR{\Mat{A}}{i}{j}", 48)), tinta(M(r"\elemRp{\MN{A}{B}}{j}=\Mat{A}\big(\VectC{B}{j}\big)", 48)), tinta(M(r"\TrFC{\Mat{A}}", 48))).arrange(RIGHT, buff=1.1).move_to([0, 0.1, 0])
        for k in range(len(muestra[2][0])):    # una secuencia de transformaciones por cada lado, como los selectores del primer ejemplo (Marcos, 2026-12-25)
            if k != 7: muestra[2][0][k].set_color(COLOR_ELEM)
        marco = RoundedRectangle(corner_radius=0.15, width=muestra.width + 0.9, height=muestra.height + 0.6, stroke_color=COLOR_TITULO, stroke_width=2).move_to(muestra)
        rot_n = T("una notación asociativa", "an associative notation", 30, COLOR_TITULO).next_to(marco, UP, buff=0.15)
        razones = T("las razones para adoptarla", "the reasons to adopt it", 32, COLOR_C).move_to([-3.0, -1.9, 0])
        elcoste = T("su coste", "its cost", 32, COLOR_ESCALAR).move_to([3.0, -1.9, 0])
        fl_r = Arrow(marco.get_bottom() + 1.5*LEFT, razones.get_top(), buff=0.12, stroke_width=3, color=COLOR_C, max_tip_length_to_length_ratio=0.15)
        fl_c = Arrow(marco.get_bottom() + 1.5*RIGHT, elcoste.get_top(), buff=0.12, stroke_width=3, color=COLOR_ESCALAR, max_tip_length_to_length_ratio=0.15)
        libro = T(r"\emph{Curso de Álgebra Lineal}", None, 32).to_edge(DOWN, buff=0.6)
        intro = (quien, muestra, marco, rot_n, razones, elcoste, fl_r, fl_c, libro)
        
        with self.voiceover(text=tr("""Este vídeo está dirigido a quien ya conoce el álgebra lineal, <bookmark mark='e'/> y en particular a quien la enseña. <bookmark mark='n'/> Presenta una notación asociativa, <bookmark mark='r'/> explica las razones para adoptarla <bookmark mark='c'/> y también su coste. <bookmark mark='l'/> Es la notación del libro Curso de Álgebra Lineal.""",
                                    """This video is for those who already know linear algebra, <bookmark mark='e'/> and in particular for those who teach it. <bookmark mark='n'/> It presents an associative notation, <bookmark mark='r'/> explains the reasons to adopt it, <bookmark mark='c'/> and also its cost. <bookmark mark='l'/> It is the notation of the book Curso de Álgebra Lineal.""")) as tracker:
            self.play(Write(titulo), FadeIn(quien[0]), run_time=1.2)
            en_marca(self, "e", quien[1], run_time=0.5)
            en_marca(self, "n", marco, rot_n, muestra)
            en_marca(self, "r", razones, fl_r, run_time=0.5)
            en_marca(self, "c", elcoste, fl_c, run_time=0.5)
            en_marca(self, "l", libro, run_time=0.5)
        
        with self.voiceover(text=tr("""Empecemos por una propiedad que todos enseñamos: <bookmark mark='p'/> el producto de matrices es asociativo. <bookmark mark='d'/> Esta es la demostración por componentes. Necesita <bookmark mark='s'/> dos sumatorios <bookmark mark='i'/> y cuatro índices, y hay que <bookmark mark='o'/> intercambiar el orden de las sumas.""",
                                    """Let us start with a property we all teach: <bookmark mark='p'/> matrix multiplication is associative. <bookmark mark='d'/> This is the proof by components. It needs <bookmark mark='s'/> two summations <bookmark mark='i'/> and four indices, and <bookmark mark='o'/> the order of the sums has to be exchanged.""")) as tracker:
            limpia(self, *intro)
            prop = tinta(M(r"\Mat{A}(\Mat{B}\Mat{C})=(\Mat{A}\Mat{B})\Mat{C}", 72)).move_to([0, 0.6, 0])
            en_marca(self, "p", prop, run_time=0.6)
            # los paréntesis del lado izquierdo van a la otra colocación y vuelven (Marcos, 2026-12-26)
            P = prop[0]; assert len(P) == 11
            otra = VGroup(*[P[k].copy() for k in range(6, 11)]); otra.shift((P[0].get_left()[0] - otra.get_left()[0])*RIGHT)
            VGroup(otra[0], otra[3]).set_color(COLOR_ESCALAR)
            self.play(VGroup(P[1], P[4]).animate.set_color(COLOR_ESCALAR), run_time=0.2)
            self.play(*[Transform(P[i], otra[j], rate_func=there_and_back_with_pause) for i, j in ((0, 1), (2, 2), (3, 4))],
                      *[Transform(P[i], otra[j], path_arc=1.2, rate_func=there_and_back_with_pause) for i, j in ((1, 0), (4, 3))], run_time=1.7)
            self.play(VGroup(P[1], P[4]).animate.set_color(WHITE), run_time=0.2)
            self.wait_until_bookmark("d")
            self.play(FadeOut(prop), FadeIn(sumas), run_time=1.0)
            g = sumas[0]     # cada cosa contada se señala en la fórmula
            for m, r, ks in zip("sio", cuenta, ((10, 11, 16, 17), (7, 8, 11, 17), (26, 27, 28, 29, 40, 41, 43, 44))):
                en_marca(self, m, r, run_time=0.3)
                senala(self, *[g[k] for k in ks], t=0.7, escala=1.35)
        
        with self.voiceover(text=tr("""Varios manuales excelentes la evitan. <bookmark mark='s'/> Strang dice que la demostración directa es algo incómoda. <bookmark mark='p'/> Poole la sustituye por la composición de transformaciones lineales. <bookmark mark='l'/> Y el manual de Larson la deja como ejercicio.""",
                                    """Several excellent textbooks avoid it. <bookmark mark='s'/> Strang says the direct proof is sort of awkward. <bookmark mark='p'/> Poole replaces it with the composition of linear transformations. <bookmark mark='l'/> And Larson's textbook leaves it as an exercise.""")) as tracker:
            for m, c in zip("spl", citas):
                en_marca(self, m, c, run_time=0.6)
        
        # la voz nombra la definición al mostrarla y anuncia la demostración con su primera línea: si no, la definición parecía la
        # demostración (Marcos, 2026-12-25)
        with self.voiceover(pausa=0.8, text=tr("""Esta es la definición del producto de matrices con la notación del libro. <bookmark mark='a'/> La columna jota-ésima de 'A' por 'B' <bookmark mark='b'/> es la matriz 'A' <bookmark mark='c'/> por la columna jota-ésima de B. Esta definición <bookmark mark='p'/> permite desplazar los paréntesis.<bookmark mark='v2'/>""",
                                    """This is the definition of the matrix product in the notation of the book. <bookmark mark='a'/> The j-th column of 'A' times B <bookmark mark='b'/> is the matrix 'A' <bookmark mark='c'/> times the j-th column of B. This definition <bookmark mark='p'/> lets us move the parentheses."""),
                            subcaption=tr("Esta es la definición del producto de matrices con la notación del libro. La columna j-ésima de A por B es la matriz A por la columna j-ésima de B. Esta definición permite desplazar los paréntesis.",
                                          "This is the definition of the matrix product in the notation of the book. The j-th column of A times B is the matrix A times the j-th column of B. This definition lets us move the parentheses.")) as tracker:
            # se atenúa la demostración por componentes y, antes de empezar la del libro, aparece la definición
            dA, dB = dfA[0], dfB[0]
            self.play(FadeOut(citas), FadeOut(cuenta), sumas.animate.set_opacity(0.3), run_time=0.5)
            # la definición sale entera; al decir «permite desplazar», sus paréntesis van a (AB)|j y vuelven
            self.play(FadeIn(df_m), FadeIn(df_r), FadeIn(dfB), run_time=0.4)
            for m, ks, t in (("a", range(0, 6), 1.9), ("b", (7,), 0.5), ("c", range(8, 13), 1.3)):   # cada parte, en su palabra
                senala(self, VGroup(*[dB[k] for k in ks]), marca=m, t=t, escala=1.12)
            self.wait_until_bookmark("p")
            self.play(VGroup(dB[8], dB[12]).animate.set_color(COLOR_ESCALAR), run_time=0.25)
            ida = dict(rate_func=there_and_back_with_pause, run_time=2.2)
            self.play(*[Transform(dB[j], dA[i].copy(), **ida) for i, j in ((8, 7), (9, 9), (11, 10), (12, 11))],
                      *[Transform(dB[j], dA[i].copy(), path_arc=1.2, **ida) for i, j in ((7, 8), (10, 12))])
            self.play(VGroup(dB[8], dB[12]).animate.set_color(WHITE), run_time=0.3)
        
        # al principio, el resultado: las cinco igualdades salen hechas; se explican, con los movimientos de los paréntesis, en «Las
        # demostraciones» (Marcos, 2026-12-26, tras la segunda auditoría: el vídeo contaba la demostración dos veces)
        with self.voiceover(pausa=0.9, text=tr("""Con esa definición, <bookmark mark='q'/> la propiedad asociativa se demuestra en <bookmark mark='n'/> cinco igualdades.""",
                                    """With that definition, <bookmark mark='q'/> the associative property is proved in <bookmark mark='n'/> five equalities.""")) as tracker:
            self.wait_until_bookmark("q")
            self.play(FadeIn(lineas[0]), run_time=0.5)
            self.wait_until_bookmark("n")
            for l in lineas[1:]:
                self.play(FadeIn(l), run_time=0.5)
        
        with self.voiceover(pausa=1.5, text=tr("""Ninguna necesita <bookmark mark='s'/> sumatorios. Más adelante las recorreremos paso a paso.<bookmark mark='v4'/>""",
                                    """None of them needs <bookmark mark='s'/> summations. Later on we will go through them step by step.""")) as tracker:
            self.wait_until_bookmark("s")      # los sumatorios de la otra demostración, encendidos: con ellos se compara
            sg = VGroup(*[g[k] for k in (10, 11, 16, 17, 26, 27, 28, 29, 40, 41, 43, 44)]); sg_0 = sg.copy()
            self.play(sg.animate.set_opacity(1).set_color(COLOR_ESCALAR), run_time=0.25)
            self.wait(0.9)
            self.play(Transform(sg, sg_0), run_time=0.25)
        
        with self.voiceover(pausa=1.5, text=tr("""Esta demostración usa una notación distinta de la habitual, y aprenderla tiene un coste. <bookmark mark='q'/> En este vídeo veremos las decisiones que hay detrás de esa notación: lo que resuelve cada una y lo que cuesta.""",
                                    """This proof uses a notation different from the usual one, and learning it has a cost. <bookmark mark='q'/> In this video we will see the decisions behind that notation, what each one solves and what it costs.""")) as tracker:
            en_marca(self, "q", pregunta)
        # Sin pausa_media: con la pausa de 1,5 s de la locución basta (Marcos, 2026-12-23: la transición a la escena 2 era larga)


class P00_E02_Comodidad(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("La comodidad de la notación habitual", "Why the usual notation is convenient")
        ig = lambda: M("=", 36)
        A = lambda fs=32: mat([[1, 3], [2, 4]], fs).set_color(COLOR_A)    # la matriz común a los ejemplos, siempre azul (Marcos, 2026-12-24)
        A1, e2, r1 = A(), mat([[0], [1]]), mat([[3], [4]])
        f1, A2, e2b, r2 = mat([[1, 0]]), A(), mat([[0], [1]]), mat([[3]])
        E, A3, R = mat([[1, 0], [-2, 1]]).set_color(COLOR_ELEM), A(), mat([[1, 3], [0, -2]])
        u, v, r3 = mat([[1, 1]]), mat([[2], [1]]), mat([[3]])
        for r in (r1, r2, R, r3):
            r.set_color(COLOR_C)
        ejs = columna([VGroup(A1, e2, ig(), r1).arrange(RIGHT, buff=0.15), VGroup(f1, A2, e2b, ig(), r2).arrange(RIGHT, buff=0.15),
                       VGroup(E, A3, ig(), R).arrange(RIGHT, buff=0.15), VGroup(u, v, ig(), r3).arrange(RIGHT, buff=0.15)], -6.2, 2.0, 1.2)
        notas = [T(e, i, 28, COLOR_C).move_to([0, ej.get_y(), 0]).align_to([-0.6, 0, 0], LEFT) for (e, i), ej in zip(
            [("selecciona la columna 2", "selects column 2"), ("selecciona la componente de la fila 1 y la columna 2", "selects the component in row 1, column 2"),
             ("resta a la fila 2 el doble de la fila 1", "subtracts twice row 1 from row 2"), (r"producto punto: $1\cdot 2+1\cdot 1$", r"dot product: $1\cdot 2+1\cdot 1$")], ejs)]
        # la asociatividad, y con una columna de la identidad en el lugar de C; debajo, el mismo cálculo con números
        asoc = tinta(M(r"(\Mat{A}\Mat{B})\Mat{C}=\Mat{A}(\Mat{B}\Mat{C})", 56)).move_to([-0.9, 0.9, 0])
        sinp = tinta(M(r"=\Mat{A}\Mat{B}\Mat{C}", 56)).next_to(asoc, RIGHT, buff=0.2); sinp.align_to(asoc[0][1], DOWN)
        simb = tinta(M(r"(\Mat{A}\Mat{B})\mathbf{e}_j=\Mat{A}(\Mat{B}\mathbf{e}_j)", 56)).move_to([-2.6, 0.9, 0])
        VGroup(*[simb[0][k] for k in (4, 5, 10, 11)]).set_color(COLOR_ESCALAR)
        def_e = T(r"$\mathbf{e}_j$: columna $j$ de la identidad $\Mat{I}$", r"$\mathbf{e}_j$: column $j$ of the identity $\Mat{I}$", 34, COLOR_ESCALAR).next_to(simb, RIGHT, buff=0.9)
        AB, e2c, s1 = mat([[1, 7], [2, 10]], 34), mat([[0], [1]], 34).set_color(COLOR_ESCALAR), mat([[7], [10]], 34).set_color(COLOR_C)
        n_izq = VGroup(AB, e2c, ig(), s1).arrange(RIGHT, buff=0.15).move_to([-4.3, -1.0, 0])
        A4, B4, e2d, A5, Be, s2 = A(34), mat([[1, 1], [0, 2]], 34).set_color(COLOR_B), mat([[0], [1]], 34).set_color(COLOR_ESCALAR), A(34), mat([[1], [2]], 34).set_color(COLOR_B), mat([[7], [10]], 34).set_color(COLOR_C)
        pi, pd = M(r"\Big(", 44), M(r"\Big)", 44)
        n_der = VGroup(A4, pi, B4, e2d, pd, ig(), A5, Be, M("=", 36), s2).arrange(RIGHT, buff=0.13).move_to([2.5, -1.0, 0])
        nom = VGroup(*[tinta(M(t, 30)).next_to(m, DOWN, buff=0.15) for t, m in ((r"\Mat{A}\Mat{B}", AB), (r"\mathbf{e}_2", e2c), (r"\Mat{A}", A4), (r"\Mat{B}", B4), (r"\mathbf{e}_2", e2d))])
        r_izq = tinta(T(r"columna 2 de $\Mat{A}\Mat{B}$", r"column 2 of $\Mat{A}\Mat{B}$", 32)).move_to([-4.3, -2.6, 0])
        r_der = tinta(T(r"$\Mat{A}$ por la columna 2 de $\Mat{B}$", r"$\Mat{A}$ times column 2 of $\Mat{B}$", 32)).move_to([2.5, -2.6, 0])
        matlab = VGroup(T(r"Matlab = \emph{Matrix Laboratory}", None, 36, COLOR_ESCALAR), T("todo es una matriz", "everything is a matrix", 36, COLOR_ESCALAR)).arrange(DOWN, buff=0.25).move_to([3.3, 1.4, 0])
        una_op = T("una operación: el producto de matrices", "one operation: matrix multiplication", 32).next_to(matlab, DOWN, buff=0.45)
        
        with self.voiceover(text=tr("""La notación habitual tiene una gran virtud: casi todo se puede escribir como <bookmark mark='p'/> un producto de matrices. Veamos tres ejemplos.""",
                                    """The usual notation has a great virtue: almost everything can be written as <bookmark mark='p'/> a product of matrices. Let us see three examples.""")) as tracker:
            self.play(Write(cab), run_time=1)
            prod = tinta(M(r"\Mat{A}\Mat{B}", 110)).move_to([0, 0.6, 0])
            en_marca(self, "p", prod, run_time=0.5)
        
        def franja(ej, mobs):    # la franja viaja con su ejemplo cuando este se reduce
            b = banda(mobs, COLOR_C); ej.add(b); return b
        
        with self.voiceover(text=tr("""Para seleccionar <bookmark mark='a'/> una columna de una matriz, la multiplicamos por <bookmark mark='i'/> una columna de la matriz identidad. <bookmark mark='s'/> Si además multiplicamos por la izquierda <bookmark mark='b'/> por una fila de la identidad, <bookmark mark='k'/> obtenemos una componente.""",
                                    """To select <bookmark mark='a'/> a column of a matrix, we multiply it by <bookmark mark='i'/> a column of the identity matrix. <bookmark mark='s'/> If we also multiply on the left <bookmark mark='b'/> by a row of the identity, <bookmark mark='k'/> we get a component.""")) as tracker:
            self.play(FadeOut(prod), run_time=0.4)
            # cada factor aparece y se señala en su palabra (Marcos, 2026-12-25)
            for x in (e2, e2b, f1): x.get_entries().set_color(COLOR_ESCALAR)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A1), run_time=0.3)
            self.play(FadeIn(franja(ejs[0], A1.get_columns()[1])), run_time=0.4)
            en_marca(self, "i", e2, run_time=0.25)
            senala(self, e2, t=0.7, color=None, escala=1.18)
            self.play(FadeIn(ejs[0][2]), FadeIn(r1), FadeIn(notas[0]), run_time=0.4)
            self.wait_until_bookmark("s")
            self.play(FadeIn(A2), FadeIn(e2b), run_time=0.4)
            en_marca(self, "b", f1, run_time=0.25)
            senala(self, f1, t=0.7, color=None, escala=1.12)
            self.wait_until_bookmark("k")
            self.play(FadeIn(franja(ejs[1], [A2.get_rows()[0][1]])), FadeIn(ejs[1][3]), FadeIn(r2), run_time=0.3)
            senala(self, r2, t=0.5, color=None, escala=1.3)
            self.play(FadeIn(notas[1]), run_time=0.4)
        
        with self.voiceover(text=tr("""Para restar <bookmark mark='x'/> a la segunda fila <bookmark mark='y'/> el doble de la primera, <bookmark mark='c'/> multiplicamos por una matriz elemental.""",
                                    """To subtract <bookmark mark='y'/> twice the first row <bookmark mark='x'/> from the second, <bookmark mark='c'/> we multiply by an elementary matrix.""")) as tracker:
            self.play(FadeIn(A3), run_time=0.3)
            b2, b1 = banda(A3.get_rows()[1], COLOR_FILA), banda(A3.get_rows()[0], COLOR_FILA)
            for k, (mk, b) in enumerate(tr([("x", b2), ("y", b1)], [("y", b1), ("x", b2)])):
                self.wait_until_bookmark(mk)
                self.play(FadeIn(b), *([FadeOut(b_ant)] if k else []), run_time=0.25); b_ant = b
            self.wait_until_bookmark("c")
            self.play(FadeOut(b_ant), FadeIn(E), run_time=0.25)
            senala(self, E, t=0.8, color=None, escala=1.1)
            self.play(FadeIn(ejs[2][2]), FadeIn(R), FadeIn(franja(ejs[2], R.get_rows()[1])), run_time=0.4)
            self.play(FadeIn(notas[2]), run_time=0.5)
        
        with self.voiceover(text=tr("""Y el producto punto de dos vectores <bookmark mark='d'/> se escribe como <bookmark mark='f'/> una fila <bookmark mark='g'/> por una columna.""",
                                    """And the dot product of two vectors <bookmark mark='d'/> is written as <bookmark mark='f'/> a row <bookmark mark='g'/> times a column.""")) as tracker:
            for mk, x in (("f", u), ("g", v)):
                en_marca(self, mk, x, run_time=0.2)
                senala(self, x, t=0.35, color=None, escala=1.18)
            self.play(FadeIn(ejs[3][2]), FadeIn(r3), FadeIn(notas[3]), run_time=0.5)
        
        # Los ejemplos se reducen y suben para dejar sitio (Marcos, 2026-12-24)
        g_ejs = VGroup(*ejs); g_ejs.save_state(); g_ejs.generate_target()
        for e in g_ejs.target:
            e.scale(0.62)
        g_ejs.target.arrange(RIGHT, buff=0.75).move_to([0, 2.35, 0])
        with self.voiceover(pausa=2.5, text=tr("""El producto de matrices es asociativo, <bookmark mark='z'/> así que en estas expresiones sobran los paréntesis. <bookmark mark='e'/> Con una columna de la identidad a la derecha, esta igualdad dice que <bookmark mark='l'/> cada columna de un producto <bookmark mark='a'/> es la primera matriz por <bookmark mark='c'/> la columna correspondiente de la segunda. No hace falta demostrarlo aparte: <bookmark mark='f'/> basta la asociatividad.""",
                                    """Matrix multiplication is associative, <bookmark mark='z'/> so in these expressions the parentheses are unnecessary. <bookmark mark='e'/> With a column of the identity on the right, this equality says that <bookmark mark='l'/> each column of a product <bookmark mark='a'/> is the first matrix times <bookmark mark='c'/> the corresponding column of the second. It needs no separate proof: <bookmark mark='f'/> associativity is enough.""")) as tracker:
            self.play(MoveToTarget(g_ejs), *[FadeOut(n) for n in notas], run_time=0.8)
            self.play(FadeIn(asoc), run_time=0.5)
            en_marca(self, "z", sinp, run_time=0.5)
            self.wait_until_bookmark("e")
            a, s = asoc[0], simb[0]
            self.play(FadeOut(sinp), *[ReplacementTransform(a[i], s[j]) for i, j in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 12))],
                      FadeIn(s[5]), FadeIn(s[11]), run_time=0.9)
            self.play(FadeIn(def_e), run_time=0.5)
            self.wait_until_bookmark("l")
            self.play(FadeIn(n_izq), FadeIn(nom[0:2]), FadeIn(r_izq), run_time=0.5)
            senala(self, VGroup(*s[0:6]), color=None, escala=1.15, t=0.5)
            self.wait_until_bookmark("a")
            self.play(FadeIn(A4), FadeIn(nom[2]), s[7].animate.scale(1.4), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(FadeIn(VGroup(pi, B4, e2d, pd)), FadeIn(nom[3:5]), s[7].animate.scale(1/1.4), run_time=0.4)
            senala(self, VGroup(*s[8:13]), color=None, escala=1.15, t=0.4)
            self.play(FadeIn(VGroup(*n_der[5:])), FadeIn(r_der), run_time=0.6)
            self.wait_until_bookmark("f")
            # los paréntesis de A(Be_j) van a (AB)e_j y vuelven (Marcos, 2026-12-24)
            der = VGroup(*s[7:13]); ida = VGroup(*s[0:6]).copy(); ida.shift(RIGHT*(der.get_x() - ida.get_x()))
            vuelta = [g.copy() for g in der]; par = (1, 5)    # der: A ( B e j );  ida: ( A B ) e j
            for g in par: der[g].set_color(COLOR_ESCALAR)
            mapa = ((0, 1), (1, 0), (2, 2), (3, 4), (4, 5), (5, 3))
            self.play(*[Transform(der[i], ida[j].copy().set_color(COLOR_ESCALAR) if i in par else ida[j], path_arc=(-1.2 if i in par else 0)) for i, j in mapa], run_time=1.1)
            self.wait(0.8)
            self.play(*[Transform(der[i], vuelta[i], path_arc=(1.2 if i in par else 0)) for i, _ in mapa], run_time=1.1)
        
        # los resultados de los ejemplos, recuadrados: son matrices (Marcos, 2026-12-24)
        abajo = simb.copy().move_to([3.3, -1.2, 0])
        with self.voiceover(pausa=1.0, text=tr("""Escribirlo todo como un producto de matrices es el planteamiento <bookmark mark='m'/> de Matlab. <bookmark mark='t'/> Si todos los objetos son matrices, <bookmark mark='u'/> basta una operación, <bookmark mark='o'/> el producto de matrices, y las expresiones se escriben <bookmark mark='s'/> sin paréntesis.<bookmark mark='v4'/>""",
                                    """Writing everything as a product of matrices is the approach <bookmark mark='m'/> of Matlab. <bookmark mark='t'/> If every object is a matrix, <bookmark mark='u'/> one operation is enough, <bookmark mark='o'/> matrix multiplication, and expressions are written <bookmark mark='s'/> without parentheses.""")) as tracker:
            self.play(*[FadeOut(x) for x in (n_izq, n_der, nom, r_izq, r_der, def_e)], Restore(g_ejs), ReplacementTransform(simb, abajo), run_time=0.8)
            en_marca(self, "m", matlab, run_time=0.5)
            self.wait_until_bookmark("t")
            cajas = VGroup(*[caja(r) for r in (r1, r2, R, r3)])
            rots = VGroup(*[T("matriz", "matrix", 26, COLOR_ESCALAR).next_to(c, RIGHT, buff=0.15) for c in cajas])
            self.play(LaggedStart(*[AnimationGroup(Create(c), FadeIn(r)) for c, r in zip(cajas, rots)], lag_ratio=0.35), run_time=1.6)
            en_marca(self, "o", una_op, run_time=0.4)
            self.wait_until_bookmark("s")
            g = abajo[0]; abe = VGroup(*[g[k].copy() for k in (1, 2, 4, 5)]).arrange(RIGHT, buff=0.06).move_to(abajo)
            for x, k in zip(abe, (1, 2, 4, 5)):
                x.set_y(g[k].get_y())
            self.play(*[ReplacementTransform(g[k], x) for k, x in zip((1, 2, 4, 5), abe)], *[FadeOut(g[k]) for k in (0, 3, 6, 7, 8, 9, 10, 11, 12)], run_time=1)
        # Todo se va menos dos resultados, que pasan a su sitio de la escena siguiente
        sitio = dos_resultados()
        otros = [x for e in ejs for x in e if x is not r1 and x is not r2]
        self.play(*[FadeOut(x) for x in (*otros, cajas, rots, matlab, una_op, abe, cab)], ReplacementTransform(r1, sitio[0]), ReplacementTransform(r2, sitio[1]), run_time=1.2)


class P00_E03_Precio(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("El precio: todo acaba siendo una matriz", "The price: everything ends up being a matrix")
        # dos resultados de la escena anterior, que llegan ya en su sitio (Marcos, 2026-12-24), con su orden debajo
        res = dos_resultados(); r1, r2 = res
        ords = VGroup(orden(r1, r"2\times 1", 32), orden(r2, r"1\times 1", 32))
        for o in ords:
            o.set_y(ords[0].get_y())
        Y_N = ords[0].get_y() - 0.55
        no1, no2 = [T(e, i, 34, COLOR_ESCALAR).move_to([x, Y_N, 0]) for e, i, x in (("no es un vector", "not a vector", -3.4), ("no es un número", "not a number", 3.4))]
        si1, si2 = [T(e, i, 34, c).move_to([x, Y_N, 0]) for e, i, c, x in (("se trata como un vector", "treated as a vector", COLOR_VEC, -3.4), ("se trata como un número", "treated as a number", COLOR_NUM, 3.4))]
        # el tipo de cada factor y del resultado, con el color de su tipo
        N_, V_, X_ = (tr("número", "number"), COLOR_NUM), (tr("vector", "vector"), COLOR_VEC), (tr("matriz", "matrix"), COLOR_MAT)
        def tipos_op(a, op, b, r, y, fs=36):
            p = VGroup(*[Tex(t, tex_template=myTemplate, font_size=fs).set_color(k) for t, k in (a, (op, WHITE), b, ("$=$", WHITE), r)]).arrange(RIGHT, buff=0.25)
            for q in p:
                q.align_to(p[0], DOWN)
            p[1].set_y(p[0].get_y()); p[3].set_y(p[0].get_y())
            return p.shift([-p[3].get_x() + 0.9, y - p[0].get_y(), 0])
        mxm = tipos_op(X_, r"$\times$", X_, X_, -1.0, 42)
        tipos = VGroup(*[T(e, i, 42, c) for e, i, c in (("números", "numbers", COLOR_NUM), ("vectores", "vectors", COLOR_VEC), ("matrices", "matrices", COLOR_MAT))]).arrange(RIGHT, buff=1.4).move_to([0, -0.75, 0])
        ops = [tipos_op(N_, r"$\times$", N_, N_, -1.65), tipos_op(V_, r"$\cdot$", V_, N_, -2.35), tipos_op(X_, r"$\times$", V_, V_, -3.05)]
        ident = [T(r"matriz con una sola fila o una sola columna $\;\longrightarrow\;$ vector", r"matrix with a single row or column $\;\longrightarrow\;$ vector", 36).move_to([0, -1.3, 0]),
                 T(r"matriz de orden 1 $\;\longrightarrow\;$ número", r"matrix of order 1 $\;\longrightarrow\;$ number", 36).move_to([0, -2.2, 0])]
        strang = cita([r"``The row vector $[\,1\ \,1\ -1\,]$ is absolutely different,", r"even though it has the same three components.''"], r"Strang, \emph{Introduction to Linear Algebra}, p. 4", 32).move_to([-1.6, 1.95, 0])
        # la identificación, dicha por Strang: la cita de la p. 4 habla solo de una diferencia (auditoría 3)
        strang2 = cita([r"``We could even regard a column vector as a matrix with only one column.''"], r"p. 70", 32).move_to([0, 0.35, 0])
        filacol = VGroup(mat([[1, 1, -1]], 30).set_color(COLOR_FILA), M(r"\ne", 40), mat([[1], [1], [-1]], 30).set_color(COLOR_COLUMNA)).arrange(RIGHT, buff=0.3).next_to(strang, RIGHT, buff=0.7)
        poole = cita(tr([r"``Técnicamente, existe una distinción entre matrices renglón/columna", r"y vectores, pero no abundaremos en esta distinción.''"],
                        [r"A footnote: row and column matrices are, technically,", r"distinct from vectors; the distinction is not pursued."]),
                     tr(r"Poole, \emph{Álgebra lineal}, p. 134, nota al pie", r"Poole, \emph{Linear Algebra: A Modern Introduction}, footnote (paraphrased)"), 32).move_to([0, -1.6, 0])
        # La proyección de Strang (p. 209), con el orden de cada factor debajo
        aT, b, a = r"\boldsymbol{a}^{T}", r"\boldsymbol{b}", r"\boldsymbol{a}"
        f1 = MathTex(r"\boldsymbol{p}=", r"\frac{" + aT + b + "}{" + aT + a + "}", r"\," + a, font_size=38).move_to([-3.7, 2.1, 0])
        f2 = MathTex(r"\boldsymbol{p}=" + a + r"\,", r"\frac{" + aT + b + "}{" + aT + a + "}", r"=P" + b + r",\quad P=\frac{" + a + aT + "}{" + aT + a + "}", font_size=38).move_to([3.0, 2.1, 0])
        fuente = T(r"Strang, \emph{Introduction to Linear Algebra}, p. 209", None, 24, GRAY_B).to_edge(UP, buff=0.95)
        # cada orden centrado bajo su factor (Marcos, 2026-11-23: antes se desplazaban hacia los paréntesis); para que no se
        # solapen, un poco de espacio entre los factores
        s1 = MathTex(r"\big(", aT, r"\;\;" + b, r"\big)", r"\;" + a, font_size=60).move_to([-3.7, 0.2, 0])
        o_aT, o_b = orden(s1[1], r"1\times n", 28), orden(s1[2], r"n\times 1", 28)
        o_aT.set_y(min(o_aT.get_y(), o_b.get_y())); o_b.set_y(o_aT.get_y())
        llave1 = Brace(VGroup(s1[0], s1[3]), DOWN, buff=0.75)
        o_p = MathTex(r"1\times 1", font_size=30).next_to(llave1, DOWN, buff=0.1)
        o_a = MathTex(r"n\times 1", font_size=30).move_to([s1[4].get_x(), o_p.get_y(), 0])
        mal = T(r"$(1\times 1)(n\times 1)$: los órdenes no encajan", r"$(1\times 1)(n\times 1)$: the orders do not match", 28, RED).move_to([-3.7, -2.0, 0])
        num = T(r"aquí $" + aT + b + r"$ tiene que ser un \textbf{número}", r"here $" + aT + b + r"$ has to be a \textbf{number}", 30, COLOR_ESCALAR).next_to(mal, DOWN, buff=0.3)
        s2 = MathTex(a, r"\;\big(", aT, b, r"\big)", "=", r"\big(", a, aT, r"\big)", r"\;" + b, font_size=60).move_to([3.1, 0.2, 0])
        llave2 = Brace(VGroup(s2[1], s2[4]), DOWN, buff=0.3)
        p_a = orden(s2[0], r"n\times 1", 28); p_p = MathTex(r"1\times 1", font_size=28).next_to(llave2, DOWN, buff=0.1)
        p_a.set_y(p_p.get_y())
        llave3 = Brace(VGroup(s2[6], s2[9]), DOWN, buff=0.3)
        p_n = MathTex(r"n\times n", font_size=28).next_to(llave3, DOWN, buff=0.1)
        p_b = MathTex(r"n\times 1", font_size=28).move_to([s2[10].get_x(), p_n.get_y(), 0])
        bien = T(r"los órdenes encajan; se reagrupa por la asociatividad", r"the orders match; regrouped by associativity", 28, GREEN).move_to([3.1, -2.0, 0])
        matz = T(r"aquí $" + aT + b + r"$ tiene que ser una \textbf{matriz}", r"here $" + aT + b + r"$ has to be a \textbf{matrix}", 30, COLOR_ESCALAR).next_to(bien, DOWN, buff=0.3)
        for m in (f1, f2, s1, s2):    # a azul y b naranja en todas las fórmulas
            tinta(m)
        caja1, caja2 = caja(VGroup(*s1[0:4]), buff=0.06), caja(VGroup(*s2[1:5]), buff=0.06)
        polya = cita([r"``It is inadmissible that the same symbol denote", r"two different objects in the same inquiry.''"], r"Polya, \emph{How to Solve It}, p. 136", 34).move_to([0, 0.3, 0])
        ctx = columna([T("El estudiante aún no tiene el contexto", "The student does not have the context yet", 32), T("Un programa no decide por el contexto", "A program cannot decide from the context", 32)], -3.4, -1.9, 0.75)
        
        # la primera locución es un trozo de la toma anterior
        self.add(res)
        with self.voiceover(pausa=0.4, text=tr("""Esa comodidad tiene un precio. <bookmark mark='p'/> El producto de dos matrices siempre es una matriz.""",
                                    """That convenience has a price. <bookmark mark='p'/> The product of two matrices is always a matrix.""")) as tracker:
            self.play(Write(cab), run_time=1)
            self.wait_until_bookmark("p")
            self.play(FadeIn(mxm[0:3]), run_time=0.5)
            self.play(FadeIn(mxm[3:]), run_time=0.5)
        
        with self.voiceover(pausa=2.0, text=tr("""Por tanto, estos resultados son matrices: <bookmark mark='a'/> una matriz con una sola columna <bookmark mark='b'/> y una matriz de orden uno. <bookmark mark='n'/> La primera no es un vector, <bookmark mark='q'/> y la segunda no es un número.""",
                                    """So these results are matrices: <bookmark mark='a'/> a matrix with a single column <bookmark mark='b'/> and a matrix of order one. <bookmark mark='n'/> The first is not a vector, <bookmark mark='q'/> and the second is not a number.""")) as tracker:
            for m, r, o in (("a", r1, ords[0]), ("b", r2, ords[1])):
                self.wait_until_bookmark(m)
                self.play(FadeIn(o), run_time=0.2)
                senala(self, r, t=0.8, color=None, escala=1.3)
            for m, r, x in (("n", r1, no1), ("q", r2, no2)):
                self.wait_until_bookmark(m)
                self.play(FadeIn(x), run_time=0.2)
                senala(self, r, t=0.6, escala=1.3)
        
        with self.voiceover(text=tr("""Sin embargo, enseñamos que hay tres tipos de objetos: <bookmark mark='n'/> números, <bookmark mark='v'/> vectores <bookmark mark='m'/> y matrices. <bookmark mark='p'/> El producto de dos números es un número, <bookmark mark='q'/> el producto punto de dos vectores es otro número, <bookmark mark='r'/> y el producto de una matriz por un vector es un vector.<bookmark mark='v2'/>""",
                                    """Yet we teach that there are three kinds of objects: <bookmark mark='n'/> numbers, <bookmark mark='v'/> vectors <bookmark mark='m'/> and matrices. <bookmark mark='p'/> The product of two numbers is a number, <bookmark mark='q'/> the dot product of two vectors is another number, <bookmark mark='r'/> and the product of a matrix by a vector is a vector.""")) as tracker:
            limpia(self, mxm, run_time=0.4)
            for m, t in zip("nvm", tipos):
                en_marca(self, m, t, run_time=0.35)
            for m, x in zip("pqr", ops):
                self.wait_until_bookmark(m)
                self.play(FadeIn(x[0:3]), run_time=0.4)
                self.wait(0.7)
                self.play(FadeIn(x[3:]), run_time=0.4)
        
        with self.voiceover(pausa=2.5, text=tr("""La notación habitual salva la diferencia con dos identificaciones. <bookmark mark='a'/> Una matriz con una sola fila o una sola columna <bookmark mark='x'/> se trata como un vector. <bookmark mark='b'/> Y una matriz de orden uno <bookmark mark='y'/> se trata como un número.""",
                                    """The usual notation bridges the gap with two identifications. <bookmark mark='a'/> A matrix with a single row or a single column <bookmark mark='x'/> is treated as a vector. <bookmark mark='b'/> And a matrix of order one <bookmark mark='y'/> is treated as a number.""")) as tracker:
            self.play(*[FadeOut(x) for x in (tipos, *ops)], run_time=0.6)
            for m, m2, i, r, no, si in (("a", "x", ident[0], r1, no1, si1), ("b", "y", ident[1], r2, no2, si2)):
                en_marca(self, m, i, run_time=0.4)
                senala(self, r, t=0.5, color=None, escala=1.3)
                self.wait_until_bookmark(m2)
                self.play(FadeOut(no, shift=0.2*UP), FadeIn(si, shift=0.2*UP), run_time=0.5)
        
        with self.voiceover(text=tr("""Estas dos identificaciones aparecen incluso en los mejores manuales. No son un defecto de esos libros, sino un convenio que comparten casi todos los textos.<bookmark mark='v3'/>""",
                                    """These two identifications appear even in the best textbooks. They are not a flaw in those books, but a convention shared by almost every text.""")) as tracker:
            senala(self, *ident, t=1.0, color=None, escala=1.1)    # solo mientras se nombran (Marcos, 2026-12-26: «las encontramos» no decía qué)
        limpia(self, res, ords, si1, si2, *ident)
        
        with self.voiceover(pausa=2.0, text=tr("""<bookmark mark='s'/> Strang escribe que <bookmark mark='f'/> el vector fila es absolutamente diferente <bookmark mark='c'/> del vector columna, aunque tiene las mismas <bookmark mark='t'/> tres componentes. <bookmark mark='w'/> Y más adelante dice que un vector columna se puede considerar <bookmark mark='x'/> una matriz con una sola columna. <bookmark mark='p'/> Poole advierte en una nota al pie que, técnicamente, una matriz columna y un vector son cosas distintas, y añade que no entrará en esa distinción.<bookmark mark='v3'/>""",
                                    """<bookmark mark='s'/> Strang writes that <bookmark mark='f'/> the row vector is absolutely different <bookmark mark='c'/> from the column vector, even though it has the same <bookmark mark='t'/> three components. <bookmark mark='w'/> And later on he says that a column vector can be regarded as <bookmark mark='x'/> a matrix with only one column. <bookmark mark='p'/> Poole warns in a footnote that, technically, a column matrix and a vector are different things, and adds that he will not dwell on that distinction.""")) as tracker:
            self.play(FadeIn(strang), FadeIn(filacol), run_time=0.8)
            senala(self, filacol[0], marca="f", t=0.7, color=None, escala=1.2)
            senala(self, filacol[2], marca="c", t=0.7, color=None, escala=1.2)
            senala(self, filacol[0].get_entries(), filacol[2].get_entries(), marca="t", t=0.6, color=WHITE, escala=1.2)
            en_marca(self, "w", strang2)
            en_marca(self, "p", poole)
        
        # sin las preguntas del estudiante: el argumento de peso es la proyección (Marcos, 2026-12-27)
        with self.voiceover(text=tr("""Pero esa distinción importa. <bookmark mark='a'/> Se ve en una fórmula conocida: la proyección de un vector sobre una recta, tal como la escribe Strang.<bookmark mark='v2'/>""",
                                    """But that distinction matters. <bookmark mark='a'/> It shows in a well-known formula: the projection of a vector onto a line, as Strang writes it.""")) as tracker:
            self.wait_until_bookmark("a")
            limpia(self, strang, strang2, filacol, poole, run_time=0.4)
            self.play(FadeIn(f1), FadeIn(fuente), run_time=0.7)
        
        with self.voiceover(pausa=0.15, text=tr("""Veamos los órdenes de los factores <bookmark mark='z'/> del numerador. <bookmark mark='t'/> El primero es una matriz con una sola fila, <bookmark mark='b'/> y el segundo, una matriz con una sola columna, <bookmark mark='p'/> así que su producto es una matriz de orden uno.""",
                                    """Let us look at the orders of the factors <bookmark mark='z'/> in the numerator. <bookmark mark='t'/> The first is a matrix with a single row, <bookmark mark='b'/> and the second, a matrix with a single column, <bookmark mark='p'/> so their product is a matrix of order one.""")) as tracker:
            self.play(TransformFromCopy(f1[1][0:3], VGroup(s1[1], s1[2])), TransformFromCopy(f1[2], s1[4]), FadeIn(s1[0]), FadeIn(s1[3]), run_time=1.0)
            senala(self, f1[1][0:3], marca="z", t=0.6, color=None, escala=1.4)
            self.wait_until_bookmark("t")
            self.play(FadeIn(o_aT), run_time=0.3)
            senala(self, s1[1], f1[1][0:2], t=0.9, color=None, escala=1.35)
            self.wait_until_bookmark("b")
            self.play(FadeIn(o_b), run_time=0.3)
            senala(self, s1[2], f1[1][2], t=0.9, color=None, escala=1.35)
            en_marca(self, "p", llave1, o_p, run_time=0.4)
            senala(self, VGroup(*s1[0:4]), t=0.8, color=None, escala=1.12)
        
        # Frase partida en su propia locución (Marcos, 2026-11-24: «orden uno no» sonaba pegado); las otras dos
        # conservan su trozo de la toma anterior (tmp/parte_toma.py).
        with self.voiceover(pausa=0.15, text=tr("""Pero no se puede multiplicar <bookmark mark='u'/> una matriz de orden uno por <bookmark mark='c'/> una matriz columna: <bookmark mark='x'/> los órdenes no encajan.""",
                                    """But <bookmark mark='u'/> a matrix of order one cannot be multiplied by <bookmark mark='c'/> a column matrix: <bookmark mark='x'/> the orders do not match.""")) as tracker:
            senala(self, VGroup(*s1[0:4]), o_p, marca="u", t=0.6, color=None, escala=1.12)
            en_marca(self, "c", o_a, run_time=0.2)
            senala(self, s1[4], t=0.5, color=None, escala=1.35)
            self.wait_until_bookmark("x")
            self.play(FadeIn(mal), o_p.animate.set_color(RED), o_a.animate.set_color(RED), run_time=0.6)
        
        with self.voiceover(pausa=3.0, text=tr("""Para que la fórmula tenga sentido, <bookmark mark='p'/> ese producto tiene que ser un número.<bookmark mark='r3'/>""",
                                    """For the formula to make sense, <bookmark mark='p'/> that product has to be a number.""")) as tracker:
            self.wait_until_bookmark("p")
            self.play(Create(caja1), FadeIn(num), run_time=0.7)
        
        with self.voiceover(pausa=3.0, text=tr("""Después, para que se vea la matriz de proyección, <bookmark mark='f'/> el cociente pasa a la derecha. <bookmark mark='o'/> Ahora los órdenes sí encajan: <bookmark mark='c1'/> una matriz columna <bookmark mark='c2'/> por una matriz de orden uno. <bookmark mark='r'/> Y la asociatividad permite reagrupar los factores, hasta obtener <bookmark mark='q1'/> una matriz cuadrada <bookmark mark='q2'/> por una matriz columna. <bookmark mark='m'/> Pero en este paso, el mismo producto tiene que ser una matriz.<bookmark mark='r1'/>""",
                                    """Then, to make the projection matrix visible, <bookmark mark='f'/> the quotient moves to the right. <bookmark mark='o'/> Now the orders do match: <bookmark mark='c1'/> a column matrix <bookmark mark='c2'/> times a matrix of order one. <bookmark mark='r'/> And associativity lets us regroup the factors, until we get <bookmark mark='q1'/> a square matrix <bookmark mark='q2'/> times a column matrix. <bookmark mark='m'/> But in this step, the same product has to be a matrix.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(TransformFromCopy(f1[0], VGroup(*f2[0][0:2])), TransformFromCopy(f1[2], VGroup(*f2[0][2:])), run_time=0.6)
            self.play(TransformFromCopy(f1[1], f2[1], path_arc=-0.6), run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(VGroup(*f2[0][2:]), s2[0]), TransformFromCopy(f2[1][0:3], VGroup(s2[2], s2[3])), FadeIn(s2[1]), FadeIn(s2[4]), run_time=0.8)
            en_marca(self, "c1", p_a, run_time=0.2)
            senala(self, s2[0], t=0.5, color=None, escala=1.35)
            en_marca(self, "c2", llave2, p_p, run_time=0.3)
            senala(self, VGroup(*s2[1:5]), t=0.7, color=None, escala=1.12)
            self.wait_until_bookmark("r")     # los mismos factores, con los paréntesis en otro sitio
            self.play(FadeIn(s2[5]), *[TransformFromCopy(s2[i], s2[j], path_arc=-0.5) for i, j in ((0, 7), (1, 6), (2, 8), (3, 10), (4, 9))], run_time=1.4)
            en_marca(self, "q1", llave3, p_n, run_time=0.3)
            senala(self, VGroup(*s2[6:10]), t=0.6, color=None, escala=1.12)
            en_marca(self, "q2", p_b, bien, run_time=0.3)
            senala(self, s2[10], t=0.5, color=None, escala=1.35)
            self.play(FadeIn(f2[2]), run_time=0.5)
            self.wait_until_bookmark("m")
            self.play(Create(caja2), FadeIn(matz), run_time=0.8)
        
        with self.voiceover(pausa=3.0, text=tr("""El mismo símbolo es <bookmark mark='a'/> un número en una fórmula <bookmark mark='b'/> y una matriz en la siguiente, y la notación no lo indica.""",
                                    """The same symbol is <bookmark mark='a'/> a number in one formula <bookmark mark='b'/> and a matrix in the next, and the notation does not show it.""")) as tracker:
            senala(self, VGroup(*s1[0:4], caja1), num, marca="a", t=1.0, color=None, escala=1.12)
            senala(self, VGroup(*s2[1:5], caja2), matz, marca="b", t=1.0, color=None, escala=1.12)
        
        with self.voiceover(pausa=1.8, text=tr("""Quien tiene experiencia resuelve todo esto por el contexto. <bookmark mark='e'/> Pero el estudiante todavía no tiene ese contexto. <bookmark mark='p'/> Polya considera inadmisible que un mismo símbolo denote dos objetos distintos en un mismo problema. <bookmark mark='o'/> Y un programa de ordenador no puede decidir por el contexto.""",
                                    """An experienced reader settles all this from the context. <bookmark mark='e'/> But the student does not have that context yet. <bookmark mark='p'/> Polya considers it inadmissible that the same symbol denote two different objects in the same inquiry. <bookmark mark='o'/> And a computer program cannot decide from the context.""")) as tracker:
            self.play(*[FadeOut(m) for m in (f1, f2, fuente, caja1, caja2, s1, o_aT, o_b, llave1, o_p, o_a, mal, num, s2, llave2, p_a, p_p, llave3, p_n, p_b, bien, matz)], run_time=0.8)
            en_marca(self, "e", ctx[0])
            en_marca(self, "p", polya)
            en_marca(self, "o", ctx[1])


class P00_E04_TresObjetos(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("Primera decisión: tres tipos de objetos", "First decision: three kinds of objects")
        def tipo(m, nums=(), vec=(), mtz=()):    # números amarillos; lo que hace vector, verde; lo que hace matriz, azul
            for ks, c in ((nums, COLOR_NUM), (vec, COLOR_VEC), (mtz, COLOR_MAT)):
                for k in ks: m[0][k].set_color(c)
            return m
        vec = tipo(M(r"\Vect{a}=(1,2,3,)=\begin{pmatrix}1\\2\\3\end{pmatrix}", 44), (3, 5, 7, 13, 14, 15), (0, 2, 4, 6, 8, 9, 11, 12, 16, 17)).move_to([-3.6, 1.4, 0])
        mat_l = tipo(M(r"\Mat{A}=\big[\Vect{a};\Vect{b};\Vect{c};\big]", 44), (), (3, 5, 7), (0, 2, 4, 6, 8, 9)).move_to([3.0, 2.1, 0])
        dist = tipo(M(r"\begin{bmatrix}1\\2\\3\end{bmatrix}\ne\begin{pmatrix}1\\2\\3\end{pmatrix}", 44), (2, 3, 4, 11, 12, 13), (9, 10, 14, 15), (0, 1, 5, 6)).move_to([3.0, 0.2, 0])
        sist = tipo(M(r"\left[\begin{pmatrix}1\\2\\3\end{pmatrix};\right]\ne\begin{pmatrix}1\\2\\3\end{pmatrix}", 44), (4, 5, 6, 16, 17, 18), (2, 3, 7, 8, 14, 15, 19, 20), (0, 1, 9, 10, 11)).move_to([3.0, 0.2, 0])
        dist_n = T("una lista con un solo vector", "a list with a single vector", 30, COLOR_MAT).next_to(sist, DOWN, buff=0.3)
        tres = VGroup(*[VGroup(tipo(M(f, 60), n, v, m), T(e, i, 30, c)).arrange(DOWN, buff=0.3) for f, e, i, c, n, v, m in
                        [("3", "número", "number", COLOR_NUM, (0,), (), ()), ("(3,)", "vector", "vector", COLOR_VEC, (1,), (0, 2, 3), ()), ("[3]", "matriz", "matrix", COLOR_MAT, (1,), (), (0, 2))]]).arrange(RIGHT, buff=1.6).move_to([0, 0.9, 0])
        nombres = VGroup(*[T(e, i, 48, c) for e, i, c in [("números", "numbers", COLOR_NUM), ("vectores", "vectors", COLOR_VEC), ("matrices", "matrices", COLOR_MAT)]]).arrange(RIGHT, buff=1.5).move_to([0, 0.9, 0])
        tres_par = tipo(M("(3)=3", 44), (1, 4)).next_to(tres[1], UP, buff=0.5)
        python = Text("Python:  (3,)", font="monospace", font_size=24, color=GRAY_B).next_to(tres, DOWN, buff=0.5)
        # [3] como sistema: el número entra en el vector y el vector, en la matriz (Marcos, 2026-12-24)
        tres_s = tipo(M("[(3,);]", 60), (2,), (1, 3, 4), (0, 5, 6)).move_to(tres[2][0])
        filas = columna([T(r"No hay vectores fila ni vectores columna", r"No row vectors, no column vectors", 32),
                         T(r"Sí hay matrices fila y matrices columna", r"There are row matrices and column matrices", 32),
                         T(r"Solo se transponen matrices: $\MatT{A}$", r"Only matrices are transposed: $\MatT{A}$", 32)], -6.0, 1.9, 0.85)
        # las filas y las columnas de una matriz, y los vectores que son
        ej = mat([[1, 3], [2, 4]], 40).set_color(COLOR_MAT).move_to([2.9, 1.0, 0])
        v_f = VGroup(*[tipo(M(f"({a},{b},)", 40), (1, 3), (0, 2, 4, 5)).move_to([4.9, ej.get_rows()[k].get_y(), 0]) for k, (a, b) in enumerate([(1, 3), (2, 4)])])
        v_c = VGroup(*[tipo(M(f"({a},{b},)", 34), (1, 3), (0, 2, 4, 5)).move_to([2.9 + 1.5*(k - 0.5), -0.2, 0]) for k, (a, b) in enumerate([(1, 2), (3, 4)])])
        fr_f = VGroup(*[banda(r, COLOR_FILA) for r in ej.get_rows()]); fr_c = VGroup(*[banda(c, COLOR_COLUMNA) for c in ej.get_columns()])
        # una matriz fila y una matriz columna (Marcos, 2026-12-24)
        m_f = VGroup(mat([[1, 2]], 40).set_color(COLOR_MAT), T("matriz fila", "row matrix", 28, COLOR_MAT)).arrange(DOWN, buff=0.3).move_to([2.6, 1.0, 0])
        m_c = VGroup(mat([[1], [2]], 40).set_color(COLOR_MAT), T("matriz columna", "column matrix", 28, COLOR_MAT)).arrange(DOWN, buff=0.3).move_to([5.2, 1.0, 0])
        # los vectores en vertical, para que se vean los paréntesis y no las comas (Marcos, 2026-12-24)
        punto = M(r"\begin{pmatrix}1\\1\end{pmatrix}\cdot\begin{pmatrix}2\\1\end{pmatrix}=3", 48).move_to([0, -1.5, 0])
        pp = punto[0]
        VGroup(*pp).set_color(COLOR_VEC); pp[4].set_color(WHITE); pp[9].set_color(WHITE)
        for k in (1, 2, 6, 7, 10): pp[k].set_color(COLOR_NUM)
        p_n = T("número", "number", 28, COLOR_NUM).next_to(pp[10], RIGHT, buff=0.3)
        # la proyección de Strang y, debajo, con la notación del libro (lecciones 11 y 12); los colores son los de los tipos
        pr_s = M(r"\boldsymbol{p}=\frac{\boldsymbol{a}^{T}\boldsymbol{b}}{\boldsymbol{a}^{T}\boldsymbol{a}}\,\boldsymbol{a}", 44, GRAY_B).move_to([-3.6, 1.9, 0])
        pr_n = T("Strang, p. 209", None, 24, GRAY_B).next_to(pr_s, DOWN, buff=0.2)
        pr = MathTex(r"\Vect{p}=", r"\frac{\dotprod{a}{b}}{\dotprod{a}{a}}", r"\,\Vect{a}", tex_template=myTemplate, font_size=56).move_to([2.4, 1.7, 0])
        VGroup(pr[0][0], pr[2]).set_color(COLOR_VEC); pr[1].set_color(COLOR_NUM)
        pr_ll = Brace(pr[1], DOWN, buff=0.12, color=COLOR_NUM); pr_t = T("número", "number", 28, COLOR_NUM).next_to(pr_ll, DOWN, buff=0.1)
        prP = MathTex(r"\Mat{P}=\Mat{A}\InvMTM{A}\MatT{A}", r"\quad\text{" + tr("con", "with") + r"}\quad", r"\Mat{A}=", r"[", r"\Vect{a}", r";", r"]", tex_template=myTemplate, font_size=50).move_to([0, -1.2, 0])
        for k in (0, 2, 3, 5, 6): prP[k].set_color(COLOR_MAT)
        prP[0][1].set_color(WHITE); prP[2][1].set_color(WHITE); prP[4].set_color(COLOR_VEC)
        cst = coste("mirar si hay paréntesis o corchetes", "checking for parentheses or square brackets")
        
        with self.voiceover(text=tr("""La primera decisión del libro es que <bookmark mark='a'/> los números, <bookmark mark='b'/> los vectores <bookmark mark='c'/> y las matrices son objetos distintos, y que la escritura los distingue.""",
                                    """The first decision of the book is that <bookmark mark='a'/> numbers, <bookmark mark='b'/> vectors <bookmark mark='c'/> and matrices are different objects, and that the writing tells them apart.""")) as tracker:
            self.play(Write(cab), run_time=1)
            for m, t in zip("abc", nombres):
                en_marca(self, m, t, run_time=0.4)
        
        # «es la misma lista», no «el mismo vector» (Marcos, 2026-11-23); la primera frase es un trozo de la toma anterior
        with self.voiceover(pausa=0.3, text=tr("""Un vector es <bookmark mark='v'/> una lista ordenada de números, y se escribe <bookmark mark='k'/> entre paréntesis.""",
                                    """A vector is <bookmark mark='v'/> an ordered list of numbers, and it is written <bookmark mark='k'/> between parentheses.""")) as tracker:
            self.wait_until_bookmark("v")
            self.play(FadeOut(nombres), FadeIn(VGroup(*vec[0][:10])), run_time=0.8)
            senala(self, vec[0][2], vec[0][9], marca="k", t=0.6, color=None, escala=1.5)
        with self.voiceover(text=tr("""Da igual escribirla en horizontal <bookmark mark='h'/> o en vertical, <bookmark mark='l'/> ya que es la misma lista.""",
                                    """It does not matter whether it is written horizontally <bookmark mark='h'/> or vertically, <bookmark mark='l'/> since it is the same list.""")) as tracker:
            self.wait_until_bookmark("h")
            self.play(*[TransformFromCopy(vec[0][i], vec[0][j]) for i, j in ((3, 13), (5, 14), (7, 15))], *[FadeIn(vec[0][j]) for j in (10, 11, 12, 16, 17)], run_time=0.8)
            self.wait_until_bookmark("l")
            for i, j in ((3, 13), (5, 14), (7, 15)):
                senala(self, vec[0][i], vec[0][j], t=0.05, color=None, escala=1.6)
        
        # la matriz columna pasa a su escritura como sistema de vectores, como en L02-V06 (Marcos, 2026-12-24)
        with self.voiceover(pausa=0.3, text=tr("""Una matriz es <bookmark mark='m'/> una lista ordenada de vectores, <bookmark mark='c'/> que son sus columnas. Se escribe <bookmark mark='k'/> entre corchetes, con <bookmark mark='u'/> un punto y coma tras cada vector.<bookmark mark='v3'/>""",
                                    """A matrix is <bookmark mark='m'/> an ordered list of vectors, <bookmark mark='c'/> which are its columns. It is written <bookmark mark='k'/> between square brackets, with <bookmark mark='u'/> a semicolon after each vector.""")) as tracker:
            en_marca(self, "m", mat_l, run_time=0.35)
            for k in (3, 5, 7):    # los vectores de la lista, uno a uno, como los números del vector (Marcos, 2026-12-26)
                senala(self, mat_l[0][k], t=0.05, color=None, escala=1.6)
            senala(self, mat_l[0][2], mat_l[0][9], marca="k", t=0.5, color=None, escala=1.5)
            senala(self, *[mat_l[0][k] for k in (4, 6, 8)], marca="u", t=0.9, color=WHITE, escala=2)
        mapa = [(0, 0), (1, 1), (2, 4), (3, 5), (4, 6), (5, 10), (6, 11), *[(k, k + 5) for k in range(7, 16)]]
        dist2 = dist.copy()     # tras verla como sistema, vuelve a su escritura habitual (Marcos, 2026-12-25)
        with self.voiceover(pausa=1.8, text=tr("""Una matriz con una sola columna <bookmark mark='z'/> no es un vector: <bookmark mark='l'/> es una lista que contiene <bookmark mark='u'/> un solo vector.<bookmark mark='v3'/>""",
                                    """A matrix with a single column <bookmark mark='z'/> is not a vector: <bookmark mark='l'/> it is a list that contains <bookmark mark='u'/> a single vector.""")) as tracker:
            self.play(FadeIn(VGroup(*dist[0][0:7])), run_time=0.5)
            en_marca(self, "z", VGroup(*dist[0][7:16]), run_time=0.4)
            self.wait_until_bookmark("l")
            pasa(self, dist[0], sist[0], mapa, run_time=0.9)
            self.wait_until_bookmark("u")
            self.play(FadeIn(dist_n), run_time=0.3)
            senala(self, VGroup(*sist[0][2:9]), t=1.0, color=None, escala=1.12)
            pasa(self, sist[0], dist2[0], [(j, i) for i, j in mapa], run_time=0.9)
        
        # «tupla», no «lista»: en Python la lista es [3] (auditoría 1, 2026-12-24)
        with self.voiceover(pausa=0.8, text=tr("""Así, la notación distingue <bookmark mark='a'/> el número tres, <bookmark mark='b'/> el vector cuya única componente <bookmark mark='x'/> es ese número, <bookmark mark='c'/> y la matriz cuya única columna <bookmark mark='y'/> es ese vector.<bookmark mark='v2'/>""",
                                    """So the notation tells apart <bookmark mark='a'/> the number three, <bookmark mark='b'/> the vector whose only component <bookmark mark='x'/> is that number, <bookmark mark='c'/> and the matrix whose only column <bookmark mark='y'/> is that vector.""")) as tracker:
            limpia(self, vec, mat_l, VGroup(*dist2[0]), dist_n)
            en_marca(self, "a", tres[0], run_time=0.5)
            n1, v1, g3, gs = tres[0][0][0], tres[1][0][0], tres[2][0][0], tres_s[0]
            en_marca(self, "b", tres[1][1], VGroup(v1[0], v1[2], v1[3]), run_time=0.5)
            self.wait_until_bookmark("x")
            self.play(TransformFromCopy(n1[0], v1[1], path_arc=-1.0), run_time=0.8)
            en_marca(self, "c", tres[2][1], VGroup(gs[0], gs[5], gs[6]), run_time=0.5)
            self.wait_until_bookmark("y")
            self.play(*[TransformFromCopy(v1[i], gs[i + 1], path_arc=-1.0) for i in range(4)], run_time=0.8)
        self.play(*[ReplacementTransform(gs[i], g3[j]) for i, j in ((0, 0), (2, 1), (6, 2))], *[FadeOut(gs[j]) for j in (1, 3, 4, 5)], run_time=0.8)
        self.wait(0.6)
        with self.voiceover(pausa=0.6, text=tr("""Cuando el vector se escribe en una sola línea, <bookmark mark='x'/> la coma final lo distingue <bookmark mark='y'/> de un tres escrito entre paréntesis.<bookmark mark='v2'/>""",
                                    """When the vector is written on a single line, <bookmark mark='x'/> the final comma tells it apart <bookmark mark='y'/> from a three written between parentheses.""")) as tracker:
            senala(self, VGroup(*v1), t=0.8, color=None, escala=1.2)
            coma = v1[2]
            self.wait_until_bookmark("x")
            self.play(coma.animate.set_color(WHITE).scale(1.7), run_time=0.25)
            en_marca(self, "y", tres_par, run_time=0.5)
        with self.voiceover(pausa=2.5, text=tr("""Es la escritura de Python para una tupla con un solo elemento, y el libro la justifica con una construcción formal de las listas.""",
                                    """It is how Python writes a tuple with a single element, and the book justifies it with a formal construction of lists.""")) as tracker:
            self.play(FadeIn(python), run_time=0.6)
        
        # el final, más corto y tajante (Marcos, 2026-11-23): «…, jamás sobre un vector» (tirada v3, con pausa antes de «jamás»);
        # lo anterior es un trozo de la toma que había
        with self.voiceover(pausa=0.5, text=tr("""En consecuencia, <bookmark mark='a'/> en el libro no hay vectores fila ni vectores columna. <bookmark mark='f'/> Las filas <bookmark mark='c'/> y las columnas de una matriz <bookmark mark='w'/> son vectores, es decir, listas de números. <bookmark mark='b'/> Sí hay <bookmark mark='r'/> matrices fila <bookmark mark='s'/> y matrices columna.""",
                                    """As a consequence, <bookmark mark='a'/> in the book there are no row vectors and no column vectors. <bookmark mark='f'/> The rows <bookmark mark='c'/> and the columns of a matrix <bookmark mark='w'/> are vectors, that is, lists of numbers. <bookmark mark='b'/> There are <bookmark mark='r'/> row matrices <bookmark mark='s'/> and column matrices.""")) as tracker:
            limpia(self, tres, tres_par, python)
            en_marca(self, "a", filas[0], run_time=0.6)
            self.wait_until_bookmark("f")
            self.play(FadeIn(ej), FadeIn(fr_f), run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(FadeOut(fr_f), FadeIn(fr_c), run_time=0.4)
            en_marca(self, "w", v_f, v_c, run_time=0.6)
            self.wait_until_bookmark("b")
            self.play(FadeIn(filas[1]), *[FadeOut(x) for x in (ej, fr_c, v_f, v_c)], run_time=0.4)
            en_marca(self, "r", m_f, run_time=0.4)
            en_marca(self, "s", m_c, run_time=0.4)
        with self.voiceover(pausa=2.5, text=tr("""Y la transposición es una operación <bookmark mark='m'/> sobre matrices, jamás sobre un vector.<bookmark mark='v3'/>""",
                                    """And transposition is an operation <bookmark mark='m'/> on matrices, never on a vector.""")) as tracker:
            self.play(FadeIn(filas[2]), run_time=0.6)
            senala(self, m_f[0], m_c[0], marca="m", t=0.8, color=None, escala=1.2)
        
        with self.voiceover(text=tr("""El producto punto <bookmark mark='u'/> de dos vectores <bookmark mark='p'/> se escribe con un punto, <bookmark mark='n'/> y su resultado es un número. No interviene ninguna matriz.""",
                                    """The dot product <bookmark mark='u'/> of two vectors <bookmark mark='p'/> is written with a dot, <bookmark mark='n'/> and its result is a number. No matrix is involved.""")) as tracker:
            self.play(VGroup(m_f, m_c).animate.set_opacity(0.3), run_time=0.4)
            en_marca(self, "u", VGroup(*pp[0:9]), run_time=0.4)
            senala(self, pp[4], marca="p", t=0.9, color=WHITE, escala=3)    # blanco: los números de al lado son amarillos
            en_marca(self, "n", pp[9], pp[10], p_n, run_time=0.4)
        
        # la fórmula que motivó la decisión, sin su defecto (Marcos, 2026-12-27)
        with self.voiceover(pausa=3.0, text=tr("""Volvamos a la proyección. <bookmark mark='c'/> Ahora el cociente es siempre un número, porque es <bookmark mark='d'/> un cociente de productos punto. <bookmark mark='m'/> Y la matriz de proyección se escribe <bookmark mark='x'/> con una matriz columna, no con el vector.<bookmark mark='v3'/>""",
                                    """Let us go back to the projection. <bookmark mark='c'/> Now the quotient is always a number, because it is <bookmark mark='d'/> a quotient of dot products. <bookmark mark='m'/> And the projection matrix is written <bookmark mark='x'/> with a column matrix, not with the vector.""")) as tracker:
            self.play(*[FadeOut(x) for x in (*filas, m_f, m_c, *pp, p_n)], run_time=0.4)
            self.play(FadeIn(pr_s), FadeIn(pr_n), run_time=0.5)
            self.wait_until_bookmark("c")
            self.play(FadeIn(pr), run_time=0.4)
            self.play(FadeIn(pr_ll), FadeIn(pr_t), run_time=0.4)
            senala(self, pr[1], marca="d", t=1.0, color=None, escala=1.12)
            en_marca(self, "m", prP, run_time=0.5)
            senala(self, VGroup(*prP[2:7]), marca="x", t=1.2, color=None, escala=1.2)
        
        with self.voiceover(pausa=0.4, text=tr("""El coste de esta decisión <bookmark mark='c'/> es pequeño: hay que acostumbrarse a mirar si hay <bookmark mark='p'/> paréntesis <bookmark mark='q'/> o corchetes.<bookmark mark='v4'/>""",
                                    """The cost of this decision <bookmark mark='c'/> is small: we must get used to checking whether there are <bookmark mark='p'/> parentheses <bookmark mark='q'/> or square brackets.""")) as tracker:
            self.play(*[FadeOut(x) for x in (pr_s, pr_n, pr, pr_ll, pr_t, prP)], run_time=0.3)
            VGroup(m_f, m_c).set_opacity(1)
            self.play(FadeIn(m_f), FadeIn(m_c), *[FadeIn(g) for g in pp[0:9]], run_time=0.4)
            en_marca(self, "c", cst)
            senala(self, *[pp[k] for k in (0, 3, 5, 8)], marca="p", t=0.35, color=None, escala=1.35)
            senala(self, *m_f[0].get_brackets(), *m_c[0].get_brackets(), marca="q", t=0.9, color=None, escala=1.18)
        # un coste que el espectador acaba de ver en la matriz de proyección (auditoría 4)
        cxf = VGroup(mat([[1], [2]], 40).set_color(COLOR_MAT), mat([[1, 2]], 40).set_color(COLOR_MAT), M("=", 40), mat([[1, 2], [2, 4]], 40).set_color(COLOR_MAT)).arrange(RIGHT, buff=0.15).move_to([-3.4, 1.0, 0])
        cxf_n = T("matriz", "matrix", 28, COLOR_MAT).next_to(cxf[3], DOWN, buff=0.3)
        with self.voiceover(pausa=0.8, text=tr("""Además, el producto de <bookmark mark='f'/> una columna <bookmark mark='g'/> por una fila <bookmark mark='m'/> hay que escribirlo con matrices, porque entre dos vectores solo hay <bookmark mark='h'/> producto punto.<bookmark mark='v3'/>""",
                                    """Besides, the product of <bookmark mark='f'/> a column <bookmark mark='g'/> by a row <bookmark mark='m'/> has to be written with matrices, because between two vectors there is only <bookmark mark='h'/> the dot product.""")) as tracker:
            self.wait_until_bookmark("f")
            self.play(TransformFromCopy(m_c[0], cxf[0]), run_time=0.5)
            self.wait_until_bookmark("g")
            self.play(TransformFromCopy(m_f[0], cxf[1]), run_time=0.5)
            en_marca(self, "m", cxf[2:4], cxf_n, run_time=0.5)
            senala(self, pp[4], marca="h", t=0.7, color=WHITE, escala=3)
        # los dos ejemplos de «La comodidad», en una sola cadena, a la vista desde que la voz dice «productos como estos» (auditoría 4; Marcos, 2026-12-27)
        cad = VGroup(mat([[1, 0], [-2, 1]], 56).set_color(COLOR_ELEM), mat([[1, 3], [2, 4]], 56).set_color(COLOR_A), mat([[0], [1]], 56).set_color(COLOR_C)).arrange(RIGHT, buff=0.35).move_to([0, 0.8, 0])
        cad_t = T("transformar", "transform", 32, COLOR_ELEM).next_to(cad[0], DOWN, buff=0.4); cad_s = T("seleccionar", "select", 32, COLOR_C).next_to(cad[2], DOWN, buff=0.4)
        with self.voiceover(text=tr("""Pero falta lo principal. Sin las identificaciones, <bookmark mark='e'/> productos como estos ya no forman una sola cadena de matrices que se pueda escribir sin paréntesis. Las dos decisiones siguientes <bookmark mark='r'/> recuperan esa comodidad con dos operadores: <bookmark mark='s'/> uno selecciona <bookmark mark='t'/> y el otro transforma.<bookmark mark='v4'/>""",
                                    """But the main thing is still missing. Without the identifications, <bookmark mark='e'/> products like these no longer form a single chain of matrices that can be written without parentheses. The next two decisions <bookmark mark='r'/> bring that convenience back with two operators: <bookmark mark='s'/> one selects <bookmark mark='t'/> and the other transforms.""")) as tracker:
            self.wait(0.5)
            limpia(self, m_f, m_c, *pp[0:9], cst, cxf, cxf_n)
            en_marca(self, "e", cad, cad_t, cad_s, run_time=0.6)
            senala(self, cad[2], cad_s, marca="s", t=0.6, color=None, escala=1.12)
            senala(self, cad[0], cad_t, marca="t", t=0.8, color=None, escala=1.12)


class P00_E05_Selector(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("Segunda decisión: el operador selector", "Second decision: the selector operator")
        # la barra y el índice del propio paquete nacal, ampliados: antes la barra era mayor que su índice (Marcos, 2026-12-24)
        _sel = M(r"\elemR{\Mat{A}}{j}", 230)[0]
        barra = VGroup(_sel[1], _sel[2]).move_to([0, 0.6, 0]).set_color(COLOR_COLUMNA)
        selR = M(r"\elemR{" + A_EJ + r"}{2}=\begin{pmatrix}3\\4\end{pmatrix}", 42).move_to([-3.5, 1.7, 0])
        selL = M(r"\elemL{" + A_EJ + r"}{1}=\begin{pmatrix}1,&3,\end{pmatrix}", 42).move_to([2.9, 1.7, 0])
        VGroup(*selR[0][0:6]).set_color(COLOR_A); VGroup(*selR[0][6:8], *selR[0][9:]).set_color(COLOR_COLUMNA)
        VGroup(*selL[0][2:8]).set_color(COLOR_A); VGroup(*selL[0][0:2], *selL[0][9:]).set_color(COLOR_FILA)
        bR, bL = banda([selR[0][2], selR[0][4]], COLOR_COLUMNA), banda([selL[0][3], selL[0][4]], COLOR_FILA)
        rotR = T("columna", "column", 28, COLOR_COLUMNA).next_to(selR, DOWN, buff=0.25)
        rotL = T("fila", "row", 28, COLOR_FILA).next_to(selL, DOWN, buff=0.25)
        selV = M(r"\eleVL{a}{i}\;=\;\eleVR{a}{i}\;=\;a_i", 44).move_to([0, -0.2, 0])
        regla = tinta(M(r"\elemRp{\VectF{A}{i}}{j}=\elemLp{\VectC{A}{j}}{i}", 48)).move_to([0, -1.4, 0])
        aij = tinta(M(r"\elemLR{\Mat{A}}{i}{j}\;=\;a_{ij}", 48)).move_to([0, -2.6, 0]); aij[0][6].set_color(COLOR_A)
        C_SIG = [COLOR_B, COLOR_C, PINK]     # un color por significado del subíndice
        hab = columna([T(r"Notación habitual", r"Usual notation", 28, GRAY_B), M(r"\mathbf{a}_1,\ \mathbf{a}_2", 38), M(r"\mathbf{a}_1,\ \mathbf{a}_2", 38), M(r"a_1,\ a_2", 38)], -1.0, 2.1, 0.9)
        lib = columna([T(r"Con el selector", r"With the selector", 28, GRAY_B), M(r"\Vect[1]{a},\ \Vect[2]{a}", 38), M(r"\VectC{A}{1},\ \VectC{A}{2}", 38), M(r"\eleVR{a}{1},\ \eleVR{a}{2}", 38)], 2.6, 2.1, 0.9)
        otro_lado = M(r"=\ \eleVL{a}{1},\ \eleVL{a}{2}", 34, C_SIG[2]).next_to(lib[3], RIGHT, buff=0.25)   # la barra, a cualquier lado
        con_sub = M(r"=\ a_1,\ a_2", 34, C_SIG[2]).next_to(otro_lado, DOWN, buff=0.35).align_to(otro_lado, LEFT)    # y con subíndice, como es habitual (auditoría 4)
        que = columna([T("vectores de una lista", "vectors of a list", 28), T("columnas de una matriz", "columns of a matrix", 28), T("componentes de un vector", "components of a vector", 28)], -6.2, 1.2, 0.9)
        for k, c in enumerate(C_SIG):
            que[k].set_color(c)
        # Las reglas del selector y, al lado, las del producto de matrices: el selector y el factor C, del mismo color (Marcos, 2026-12-24)
        rot_s = T(r"\textbf{Propiedades del selector}", r"\textbf{Properties of the selector}", 32, COLOR_C).move_to([-3.6, 2.2, 0])
        rot_p = T(r"\textbf{Producto de matrices}", r"\textbf{Product of matrices}", 32, COLOR_C).move_to([3.4, 2.2, 0])
        raya = Line([0, 2.5, 0], [0, -2.2, 0], stroke_color=GRAY, stroke_width=1.5)
        Y_R = (1.1, -0.1, -1.3)
        lin = [tinta(M(f, 46)).move_to([-3.6, y, 0]) for f, y in zip((r"\elemRp{\Mat{A}+\Mat{B}}{j}=\VectC{A}{j}+\VectC{B}{j}", r"\elemRp{\lambda\Mat{A}}{j}=\lambda\big(\VectC{A}{j}\big)", r"\VectTF{A}{i}=\VectC{A}{i}"), Y_R)]
        fac = [tinta(M(f, 46)).move_to([3.4, y, 0]) for f, y in zip((r"(\Mat{A}+\Mat{B})\Mat{C}=\Mat{A}\Mat{C}+\Mat{B}\Mat{C}", r"(\lambda\Mat{A})\Mat{C}=\lambda(\Mat{A}\Mat{C})", r"\MatT{C}\big(\MatT{A}\big)=\big(\Mat{A}\Mat{C}\big)^{\T}"), Y_R)]
        for m, ks in zip(lin, ((5, 6, 9, 10, 13, 14), (4, 5, 10, 11), (0, 1, 8, 9))):
            for k in ks: m[0][k].set_color(COLOR_C)
        for m, ks in ((lin[1], (1, 7)), (fac[1], (1, 6))):
            for k in ks: m[0][k].set_color(COLOR_ESCALAR)
        # La tabla de nombres
        n_que = columna([T(e, i, 30) for e, i in (("la matriz", "the matrix"), ("sus columnas", "its columns"), ("sus filas", "its rows"), ("sus componentes", "its components"))], -6.2, 1.35, 0.85)
        n_hab = columna([T("Notación habitual", "Usual notation", 28, GRAY_B), M("A", 42), M(r"\mathbf{a}_1,\ \mathbf{a}_2,\ \dots", 42), M(r"\mathbf{A}_1,\ \mathbf{A}_2,\ \dots", 42), M(r"a_{11},\ a_{12},\ \dots", 42)], -2.6, 2.2, 0.85)
        n_lib = columna([T("Con el selector", "With the selector", 28, GRAY_B), M(r"\Mat{A}", 42), M(r"\VectC{A}{1},\ \VectC{A}{2},\ \dots", 42), M(r"\VectF{A}{1},\ \VectF{A}{2},\ \dots", 42), M(r"\elemLR{\Mat{A}}{1}{1},\ \elemLR{\Mat{A}}{1}{2},\ \dots", 42)], 2.4, 2.2, 0.85)
        n_1 = T("otra letra en cada caso", "another letter each time", 30, COLOR_ESCALAR).move_to([0, -2.05, 0]).align_to([-2.6, 0, 0], LEFT)
        n_2 = T("siempre la misma letra", "always the same letter", 30, COLOR_A).move_to([0, -2.05, 0]).align_to([2.4, 0, 0], LEFT)
        n_fuente = T(r"Poole, \emph{Álgebra lineal}, p. 134", r"Poole, \emph{Linear Algebra: A Modern Introduction}", 22, GRAY_B).next_to(n_1, DOWN, buff=0.12).align_to([-2.6, 0, 0], LEFT)
        cst = coste("leer la barra a los dos lados de una matriz o de un vector", "reading the bar on either side of a matrix or a vector")
        
        with self.voiceover(text=tr("""La segunda decisión es introducir un operador que selecciona. Se escribe con <bookmark mark='b'/> una barra vertical <bookmark mark='i'/> y un índice.""",
                                    """The second decision is to introduce an operator that selects. It is written with <bookmark mark='b'/> a vertical bar <bookmark mark='i'/> and an index.""")) as tracker:
            self.play(Write(cab), run_time=1)
            en_marca(self, "b", barra[0], run_time=0.4)
            en_marca(self, "i", barra[1], run_time=0.4)
        
        with self.voiceover(text=tr("""<bookmark mark='d'/> A la derecha de una matriz selecciona una columna. <bookmark mark='i'/> A la izquierda selecciona una fila. <bookmark mark='w'/> Los dos resultados son vectores, no matrices.""",
                                    """<bookmark mark='d'/> On the right of a matrix it selects a column. <bookmark mark='i'/> On the left it selects a row. <bookmark mark='w'/> Both results are vectors, not matrices.""")) as tracker:
            g = selR[0]
            self.play(FadeIn(VGroup(*g[0:6])), ReplacementTransform(barra[0], g[6]), ReplacementTransform(barra[1], g[7]), run_time=0.8)
            self.play(FadeIn(bR), FadeIn(rotR), FadeIn(VGroup(*g[8:])), run_time=0.6)
            en_marca(self, "i", selL, rotL, bL)
            senala(self, VGroup(*selR[0][9:]), VGroup(*selL[0][9:]), marca="w", t=0.8, color=None, escala=1.2)
        
        # cada selector en su palabra, y el número a_i cuando la voz dice «un número» (Marcos, 2026-12-26)
        with self.voiceover(text=tr("""<bookmark mark='i'/> A la izquierda <bookmark mark='d'/> o a la derecha de un vector selecciona la misma componente, <bookmark mark='n'/> y el resultado es un número.<bookmark mark='v4'/>""",
                                    """<bookmark mark='i'/> On the left <bookmark mark='d'/> or on the right of a vector it selects the same component, <bookmark mark='n'/> and the result is a number.""")) as tracker:
            sv = selV[0]
            self.play(FadeIn(VGroup(*sv[0:3])), run_time=0.25)
            senala(self, sv[0], sv[1], t=0.25)
            self.wait_until_bookmark("d")
            self.play(FadeIn(VGroup(*sv[3:7])), run_time=0.25)
            senala(self, sv[5], sv[6], t=0.6)
            self.wait_until_bookmark("n")
            self.play(FadeIn(VGroup(*sv[7:10])), run_time=0.25)
            senala(self, VGroup(*sv[8:10]), t=0.9, escala=1.35)
        
        # una sola expresión: los paréntesis pasan de la fila a la columna; después se duplica y queda la igualdad (Marcos, 2026-12-24)
        with self.voiceover(pausa=2.5, text=tr("""Para seleccionar una componente de una matriz, <bookmark mark='r'/> da igual seleccionar primero <bookmark mark='f'/> la fila <bookmark mark='c'/> o la columna. <bookmark mark='g'/> Esta regla hace el papel de la asociatividad: <bookmark mark='p'/> permite escribir la expresión sin paréntesis.""",
                                    """To select a component of a matrix, <bookmark mark='r'/> it does not matter whether we select <bookmark mark='f'/> the row <bookmark mark='c'/> or the column first. <bookmark mark='g'/> This rule plays the role of associativity: <bookmark mark='p'/> it lets us write the expression without parentheses.""")) as tracker:
            g = regla[0]
            VGroup(g[1], g[2], g[8], g[9]).set_color(COLOR_FILA); VGroup(g[5], g[6], g[12], g[13]).set_color(COLOR_COLUMNA)
            cen = VGroup(*g[0:7]).copy().move_to([0, regla.get_y(), 0]); des = VGroup(*g[8:15]).copy().move_to([0, regla.get_y(), 0])
            VIAJE = [2, 0, 1, 3, 6, 4, 5]         # glifo de (i|A)|j -> glifo de i|(A|j)
            en_marca(self, "f", cen, run_time=0.4)
            self.wait_until_bookmark("c")
            self.play(*[Transform(cen[i], des[j]) for i, j in enumerate(VIAJE)], run_time=0.8)
            self.wait_until_bookmark("g")
            dup = cen.copy()
            self.play(*[ReplacementTransform(cen[i], g[i]) for i in range(7)], *[ReplacementTransform(dup[i], g[8 + j]) for i, j in enumerate(VIAJE)], FadeIn(g[7]), run_time=1.1)
            self.wait_until_bookmark("p")
            cop = VGroup(*g[0:7]).copy()
            self.play(cop.animate.move_to([aij[0][2].get_x(), aij.get_y(), 0]), run_time=0.5)
            VGroup(*aij[0][0:2]).set_color(COLOR_FILA); VGroup(*aij[0][3:5]).set_color(COLOR_COLUMNA)
            pasa(self, cop, aij[0], [(1, 0), (2, 1), (3, 2), (5, 3), (6, 4)], run_time=0.9)
        
        # cada fila se resalta cuando la voz la nombra, primero con la escritura habitual y después con la del libro, que
        # aparece fila a fila (Marcos, 2026-11-23: la notación es nueva para el espectador). Marcas l, c, k injertadas en la
        # toma que había; la locución siguiente es nueva («sin selector»: Marcos; tirada 1)
        def fila(k, *otros):
            return [que[k].animate.set_color(COLOR_ESCALAR), *[x.animate.set_color(COLOR_ESCALAR) for x in otros]]
        def apaga_fila(k, *otros):
            return [que[k].animate.set_color(C_SIG[k]), *[x.animate.set_color(C_SIG[k]) for x in otros]]
        
        with self.voiceover(pausa=0.5, text=tr("""El selector resuelve además una ambigüedad del subíndice. <bookmark mark='h'/> En la notación habitual, el subíndice distingue <bookmark mark='l'/> los vectores de una lista, señala <bookmark mark='c'/> las columnas de una matriz o señala <bookmark mark='k'/> las componentes de un vector. <bookmark mark='i'/> Las dos primeras escrituras son idénticas, <bookmark mark='j'/> y en la tercera solo cambia el tipo de letra. <bookmark mark='n'/> Con el selector, cada significado tiene su escritura.<bookmark mark='v3'/>""",
                                    """The selector also resolves an ambiguity of the subscript. <bookmark mark='h'/> In the usual notation, the subscript tells apart <bookmark mark='l'/> the vectors of a list, points at <bookmark mark='c'/> the columns of a matrix, or points at <bookmark mark='k'/> the components of a vector. <bookmark mark='i'/> The first two are written identically, <bookmark mark='j'/> and in the third only the typeface changes. <bookmark mark='n'/> With the selector, each meaning has its own writing.""")) as tracker:
            self.wait_until_bookmark("h")
            limpia(self, selR, selL, rotR, rotL, bR, bL, selV, VGroup(*g), aij, run_time=0.4)
            en_marca(self, "h", hab, que)
            for k, m in enumerate("lck"):
                self.wait_until_bookmark(m)
                self.play(*fila(k, hab[k+1]), *(apaga_fila(k-1, hab[k]) if k else []), run_time=0.25)
            self.wait_until_bookmark("i")
            self.play(*apaga_fila(2, hab[3]), *fila(0, hab[1]), *fila(1, hab[2]), run_time=0.25)
            self.wait_until_bookmark("j")
            self.play(*apaga_fila(0, hab[1]), *apaga_fila(1, hab[2]), *fila(2, hab[3]), run_time=0.25)
            self.wait_until_bookmark("n")
            self.play(*apaga_fila(2, hab[3]), FadeIn(lib[0]), run_time=0.5)
        
        with self.voiceover(pausa=2.5, text=tr("""El subíndice sin selector distingue los vectores de una lista. <bookmark mark='c'/> La barra a la derecha de una matriz selecciona sus columnas, <bookmark mark='k'/> y junto a un vector, sus componentes. Aunque, por comodidad, <bookmark mark='s'/> las componentes también se escriben con subíndice cuando no hay riesgo de confusión.""",
                                    """The subscript without a selector tells apart the vectors of a list. <bookmark mark='c'/> The bar on the right of a matrix selects its columns, <bookmark mark='k'/> and next to a vector, its components. Although, for convenience, <bookmark mark='s'/> components are also written with a subscript when there is no risk of confusion.""")) as tracker:
            for k, m in enumerate([None, "c", "k"]):
                if m:
                    self.wait_until_bookmark(m)
                lib[k+1].set_color(COLOR_ESCALAR)
                self.play(FadeIn(lib[k+1]), *fila(k), *(apaga_fila(k-1, lib[k]) if k else []), run_time=0.4)
            self.play(FadeIn(otro_lado), run_time=0.4)
            en_marca(self, "s", con_sub, run_time=0.4)
            self.wait(1.6)
            self.play(*apaga_fila(2, lib[3]), run_time=0.3)
        
        # cada regla se escenifica como en el curso (el selector se reparte, los paréntesis se desplazan) y, a la vez, la del factor
        def reparte(m, n_izq, copias, arcos=()):
            x = m[0]
            return [FadeIn(x[n_izq]), *[TransformFromCopy(x[i], x[j]) for i, j in copias], *[TransformFromCopy(x[i], x[j], path_arc=-1.0) for i, j in arcos]]
        with self.voiceover(pausa=2.5, text=tr("""El selector cumple <bookmark mark='l'/> las mismas reglas que <bookmark mark='r'/> un factor de un producto. <bookmark mark='a'/> Se distribuye en una suma, <bookmark mark='b'/> deja fuera a los escalares, <bookmark mark='c'/> y la transposición lo cambia de lado. Quien lo trate como un factor no se equivocará.""",
                                    """The selector obeys <bookmark mark='l'/> the same rules as <bookmark mark='r'/> a factor of a product. <bookmark mark='a'/> It distributes over a sum, <bookmark mark='b'/> it leaves scalars outside, <bookmark mark='c'/> and transposition moves it to the other side. Anyone who treats it as a factor will not go wrong.""")) as tracker:
            self.play(*[FadeOut(x) for x in (hab, que, lib, otro_lado, con_sub)], run_time=0.5)
            en_marca(self, "l", rot_s, run_time=0.4)
            en_marca(self, "r", rot_p, raya, run_time=0.4)
            self.play(FadeIn(VGroup(*lin[0][0][0:7])), FadeIn(VGroup(*fac[0][0][0:6])), run_time=0.4)
            self.wait_until_bookmark("a")
            self.play(*reparte(lin[0], 7, ((1, 8), (2, 11), (3, 12)), ((5, 9), (6, 10), (5, 13), (6, 14))), *reparte(fac[0], 6, ((1, 7), (2, 9), (3, 10)), ((5, 8), (5, 11))), run_time=1.0)
            self.wait_until_bookmark("b")
            self.play(FadeIn(VGroup(*lin[1][0][0:6])), FadeIn(VGroup(*fac[1][0][0:5])), run_time=0.3)
            self.play(*reparte(lin[1], 6, ((1, 7), (2, 9), (4, 10), (5, 11), (0, 8), (3, 12))), *reparte(fac[1], 5, ((1, 6), (2, 8), (4, 9), (0, 7), (3, 10))), run_time=0.9)
            self.wait_until_bookmark("c")
            self.play(FadeIn(VGroup(*lin[2][0][0:6])), FadeIn(VGroup(*fac[2][0][0:6])), run_time=0.4)
            self.play(*reparte(lin[2], 6, ((3, 7),), ((1, 8), (0, 9))), *reparte(fac[2], 6, ((3, 8), (2, 7), (5, 10), (4, 11)), ((0, 9),)), run_time=0.9)
        
        # Primero la ventaja, a la vista (la tabla de nombres de la introducción del libro), y después el coste. Cada fila de la tabla
        # en su palabra, también las componentes, y al pie lo que dice la voz (Marcos, 2026-12-24)
        with self.voiceover(pausa=2.0, text=tr("""Con el selector, <bookmark mark='c'/> las columnas, <bookmark mark='f'/> las filas <bookmark mark='k'/> y las componentes de una matriz no necesitan <bookmark mark='o'/> otra letra: se escriben <bookmark mark='m'/> con la letra de la matriz.""",
                                    """With the selector, <bookmark mark='c'/> the columns, <bookmark mark='f'/> the rows <bookmark mark='k'/> and the components of a matrix do not need <bookmark mark='o'/> another letter: they are written <bookmark mark='m'/> with the letter of the matrix.""")) as tracker:
            for f in n_lib[1:]:
                tinta(f)
            n_lib[1][0][0].set_color(COLOR_A)
            self.play(*[FadeOut(x) for x in (*lin, *fac, rot_s, rot_p, raya)], *[FadeIn(x) for x in (n_que[0], n_hab[0], n_hab[1], n_lib[0], n_lib[1])], run_time=0.6)
            for k, m in enumerate("cfk"):
                en_marca(self, m, n_que[k+1], n_hab[k+2], run_time=0.35)
            self.wait_until_bookmark("o")
            letras_h = [n_hab[1][0][0], n_hab[2][0][0], n_hab[2][0][3], n_hab[3][0][0], n_hab[3][0][3], n_hab[4][0][0], n_hab[4][0][4]]
            self.play(*[x.animate.set_color(COLOR_ESCALAR) for x in letras_h], FadeIn(n_1), FadeIn(n_fuente), run_time=0.4)
            self.wait_until_bookmark("m")
            L = n_lib[1][0][0]; filas_l = [n_lib[k][0] for k in (2, 3, 4)]
            letras = [x for f in filas_l for x in f if x.get_color() == ManimColor(COLOR_A)]
            self.play(*[TransformFromCopy(L, x) for x in letras], run_time=0.8)
            self.play(*[FadeIn(x) for f in filas_l for x in f if x not in letras], FadeIn(n_2), run_time=0.5)
        with self.voiceover(text=tr("""El coste <bookmark mark='c'/> es aprender a leer la barra a los dos lados de una matriz o de un vector.<bookmark mark='r2'/><bookmark mark='v4'/>""",
                                    """The cost <bookmark mark='c'/> is learning to read the bar on either side of a matrix or a vector.""")) as tracker:
            en_marca(self, "c", cst)


class P00_E06_Transformaciones(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("Tercera decisión: las transformaciones elementales", "Third decision: elementary transformations")
        R_EJ = r"\begin{bmatrix}1&3\\0&-2\end{bmatrix}"
        anot = M(A_EJ + r"\xrightarrow{\;R_2-2R_1\;}" + R_EJ, 36).move_to([-3.4, 1.7, 0])
        anot_n = T("la anotación no forma parte de ninguna expresión algebraica", "the annotation is not part of any algebraic expression", 24, COLOR_ESCALAR).next_to(anot, DOWN, buff=0.3).to_edge(LEFT, buff=0.45)
        # la anotación R₂−2R₁: los glifos entre las dos matrices que quedan por encima de la flecha (la flecha tiene varios glifos)
        _n_a, _n_r = len(M(A_EJ, 36)[0]), len(M(R_EJ, 36)[0])
        etiqueta = VGroup(*[g for g in anot[0][_n_a:len(anot[0]) - _n_r] if g.get_y() > anot.get_y() + 0.05])
        # A azul, la matriz elemental y la anotación de su transformación en naranja, el resultado en verde (Marcos, 2026-12-24)
        VGroup(*anot[0][:_n_a]).set_color(COLOR_A); VGroup(*anot[0][len(anot[0]) - _n_r:]).set_color(COLOR_C); etiqueta.set_color(COLOR_ELEM)
        A_N, R_N, E_N = [[1, 3], [2, 4]], [[1, 3], [0, -2]], [[1, 0], [-2, 1]]
        E_m, A_m, ig_m, R_m = rejilla_num(E_N, 0.75, 0.9).set_color(COLOR_ELEM), rejilla_num(A_N, 0.75, 0.9).set_color(COLOR_A), M("=", 36), rejilla_num(R_N, 0.75, 0.9).set_color(COLOR_C)
        elem = VGroup(E_m, A_m, ig_m, R_m).arrange(RIGHT, buff=0.15).move_to([3.4, 1.7, 0])
        o_E, o_A = orden(E_m, r"2\times 2", 28, COLOR_ELEM), orden(A_m, r"2\times 2", 28, COLOR_A)
        # las mismas matrices con más filas y columnas, de ceros: la elemental crece con la matriz (Marcos, 2026-12-24)
        F_G, C_G = 5, 7
        def amplia(filas, n, uno=False):
            return [[(filas[i][j] if i < 2 and j < 2 else int(uno and i == j)) for j in range(n)] for i in range(F_G)]
        E_g, A_g, R_g = rejilla_num(amplia(E_N, F_G, True)).set_color(COLOR_ELEM), rejilla_num(amplia(A_N, C_G)).set_color(COLOR_A), rejilla_num(amplia(R_N, C_G)).set_color(COLOR_C)
        ig_g = M("=", 40)
        gran = VGroup(E_g, A_g, ig_g, R_g).arrange(RIGHT, buff=0.18).move_to([0, 0.4, 0])
        for m_g, n_g in ((E_g, F_G), (A_g, C_G), (R_g, C_G)):    # los ceros añadidos, atenuados
            for q, x in enumerate(m_g.get_entries()):
                i_g, j_g = divmod(q, n_g)
                if (i_g > 1 or j_g > 1) and not (m_g is E_g and i_g == j_g): x.set_opacity(0.4)
        chica = VGroup(*[x.copy() for x in (E_m, A_m, ig_m, R_m)])
        for x, y in zip(chica, gran): x.move_to(y)
        og_E, og_A = orden(E_g, r"5\times 5", 32, COLOR_ELEM), orden(A_g, r"5\times 7", 32, COLOR_A)
        og_E0, og_A0 = MathTex(r"2\times 2", font_size=32).set_color(COLOR_ELEM).move_to(og_E), MathTex(r"2\times 2", font_size=32).set_color(COLOR_A).move_to(og_A)
        misma = VGroup(M("R_2-2R_1", 40, COLOR_ELEM), T("la misma transformación", "the same transformation", 30, COLOR_ELEM)).arrange(RIGHT, buff=0.4).move_to([0, -2.4, 0])
        elem_n = T(r"$\Mat{E}_1,\ \Mat{E}_2,\dots$: el nombre no dice lo que hace", r"$\Mat{E}_1,\ \Mat{E}_2,\dots$: the name does not say what it does", 26, COLOR_ELEM).next_to(elem, DOWN, buff=0.75)
        # El operador: el mismo ejemplo a la izquierda (filas) y a la derecha (columnas)
        op = M(r"\TESF{-2}{1}{2}{" + A_EJ + "}=" + R_EJ, 50).move_to([-3.5, 1.6, 0])
        opc = M(r"\TESC{-2}{1}{2}{" + A_EJ + r"}=\begin{bmatrix}1&1\\2&0\end{bmatrix}", 50).move_to([3.4, 1.6, 0])
        for g_o, k_t, k_a, k_r in ((op[0], range(0, 10), range(10, 16), range(17, len(op[0]))), (opc[0], range(6, 16), range(0, 6), range(17, len(opc[0])))):
            for ks, c_o in ((k_t, COLOR_ELEM), (k_a, COLOR_A), (k_r, COLOR_C)):
                for k in ks: g_o[k].set_color(c_o)
        op_l = T(r"a la fila 2 se le suma $-2$ veces la fila 1", r"$-2$ times row 1 is added to row 2", 28, COLOR_ELEM).next_to(op, DOWN, buff=0.35)
        b_f = banda([op[0][k] for k in (20, 21, 22)], COLOR_FILA)
        b_c = banda([opc[0][k] for k in (19, 21)], COLOR_COLUMNA)
        # las tres abreviaturas del libro: se quitan al llegar las matrices elementales y vuelven con el coste (Marcos, 2026-12-27)
        abr = VGroup(*[VGroup(M(f, 46), T(e, i, 26, GRAY_B)).arrange(DOWN, buff=0.2) for f, e, i in
                       [(r"\OEsu{\lambda}{i}{j}", "sumar", "add"), (r"\OEpr{\lambda}{j}", "multiplicar", "multiply"), (r"\OEin{i}{j}", "intercambiar", "swap")]]).arrange(RIGHT, buff=1.8, aligned_edge=UP).move_to([0, -1.75, 0])
        # la secuencia: cada transformación con su color. A es de orden m por n (Marcos, 2026-12-26)
        COL_T = [COLOR_C, COLOR_B, PINK, PURPLE_B]
        TROZOS = [(1, 11), (11, 18), (18, 24), (24, 33)]
        sec = M(r"\TrC[\OpE{\su{-2}{1}{3}}\OpE{\pr{5}{2}}\OpE{\pe{1}{4}}\OpE{\su{1}{3}{2}}]{\Mat{A}}", 66).move_to([0, 2.2, 0])
        for (i, j), c in zip(TROZOS, COL_T):
            VGroup(*sec[0][i:j]).set_color(c)
        sec[0][0].set_color(COLOR_A)
        lecs = VGroup(*[VGroup(T(a, b, 26, c), T(d, e, 26, c)).arrange(DOWN, buff=0.1).move_to([x, 0.85, 0]) for (a, b, d, e), c, x in zip(
            [("columna 3:", "column 3:", r"sumar $-2$ veces la 1", r"add $-2$ times column 1"), ("columna 2:", "column 2:", "multiplicar por 5", "multiply by 5"),
             ("columnas 1 y 4:", "columns 1 and 4:", "intercambiar", "swap"), ("columna 2:", "column 2:", "sumar la 3", "add column 3")], COL_T, (-4.8, -1.4, 1.6, 4.4))])
        # los factores juntos, para que se lea como un producto (Marcos, 2026-12-26)
        sec_e = M(r"\Mat{A}\Mat{E}_1\Mat{E}_2\Mat{E}_3\Mat{E}_4", 70).move_to([0, -1.0, 0])
        for k, c in enumerate(COL_T):
            VGroup(*sec_e[0][2*k+1:2*k+3]).set_color(c)
        sec_e[0][0].set_color(COLOR_A)
        ord_e = VGroup(*[MathTex(r"n\times n", font_size=22).set_color(GRAY_B).next_to(VGroup(*sec_e[0][2*k+1:2*k+3]), DOWN, buff=0.12) for k in range(4)])
        ord_A = MathTex(r"m\times n", font_size=22).set_color(GRAY_B).next_to(sec_e[0][0], DOWN, buff=0.12).match_y(ord_e[0]).shift(0.1*LEFT)
        # se comporta como un factor: ( t A ) t* = t ( A t* ), y sin paréntesis t A t*
        dos = M(r"\TrC[\dOEgE{}{*}]{\TrFPE[\OEg]{\Mat{A}}}=\TrF[\OEg]{\TrCPE[\dOEgE{}{*}]{\Mat{A}}}", 66).move_to([0, 1.2, 0])
        uno = M(r"\TrFC[\OEg][\dOEgE{}{*}]{\Mat{A}}", 66).move_to([0, 1.2, 0])
        for g, f, c in ((dos[0], (1, 7), (4, 5, 10, 11)), (uno[0], (0,), (2, 3))):
            for k in f: g[k].set_color(COLOR_FILA)
            for k in c: g[k].set_color(COLOR_COLUMNA)
        # por columnas, como el libro, y sin hablar de los manuales (Marcos, 2026-12-27): A t = ( A I ) t = A ( I t )
        el = tinta(M(r"\TEC{\Mat{A}} \;=\; \TECp*{\Mat{A}\Mat{I}} \;=\; \Mat{A}\TECpE*{\Mat{I}}", 56)).move_to([0, 1.7, 0])
        tinta(dos); tinta(uno)
        el_n = T("la matriz elemental, cuando hace falta", "the elementary matrix, when it is needed", 28, GRAY_B).next_to(el, DOWN, buff=0.35)
        cst = coste("un símbolo nuevo y tres abreviaturas", "one new symbol and three abbreviations")
        
        with self.voiceover(text=tr("""La tercera decisión se refiere a las transformaciones elementales. Los manuales las describen <bookmark mark='d'/> de dos maneras.""",
                                    """The third decision concerns elementary transformations. Textbooks describe them <bookmark mark='d'/> in two ways.""")) as tracker:
            self.play(Write(cab), run_time=1)
            self.wait_until_bookmark("d")
            anot.set_opacity(0.3); elem.set_opacity(0.3)
            self.play(FadeIn(anot), FadeIn(elem), run_time=0.6)
        
        # «no forma parte de ninguna expresión» parecía hablar de la flecha, que se ve escrita (Marcos, 2026-11-24): el sujeto
        # es la anotación, que se señala al nombrarla, y la expresión es algebraica
        with self.voiceover(text=tr("""La primera es <bookmark mark='a'/> una anotación junto a la flecha o junto a la matriz. Indica la operación realizada, pero <bookmark mark='e'/> esta anotación <bookmark mark='n'/> no forma parte de ninguna expresión algebraica, así que no se puede operar con ella.<bookmark mark='v4'/>""",
                                    """The first is <bookmark mark='a'/> an annotation next to the arrow or next to the matrix. It tells which operation was carried out, but <bookmark mark='e'/> this annotation <bookmark mark='n'/> is not part of any algebraic expression, so we cannot operate with it.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(anot.animate.set_opacity(1), run_time=0.3)
            senala(self, etiqueta, t=1.0, color=None, escala=1.3)
            self.wait_until_bookmark("e")
            self.play(etiqueta.animate.scale(1.3), run_time=0.3)
            en_marca(self, "n", anot_n)
            self.wait(0.6)
            self.play(etiqueta.animate.scale(1/1.3), run_time=0.3)
        
        with self.voiceover(pausa=1.0, text=tr("""La segunda es <bookmark mark='a'/> el producto por <bookmark mark='x'/> una matriz elemental. Con el producto sí se puede operar. <bookmark mark='n'/> Pero el nombre <bookmark mark='y'/> de la matriz no indica la transformación que realiza, <bookmark mark='o'/> y su orden depende <bookmark mark='z'/> de la matriz que se transforma.""",
                                    """The second is <bookmark mark='a'/> the product by <bookmark mark='x'/> an elementary matrix. With a product we can operate. <bookmark mark='n'/> But the name <bookmark mark='y'/> of the matrix does not tell which transformation it carries out, <bookmark mark='o'/> and its order depends <bookmark mark='z'/> on the matrix being transformed.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(elem.animate.set_opacity(1), run_time=0.4)
            senala(self, E_m, etiqueta, marca="x", t=1.1, color=None, escala=1.25)    # la matriz y la anotación hacen lo mismo
            en_marca(self, "n", elem_n, run_time=0.5)
            en_marca(self, "o", o_E, run_time=0.3)
            self.wait_until_bookmark("z")
            self.play(FadeIn(o_A), run_time=0.2)
            senala(self, A_m, t=1.0, color=None, escala=1.25)
        
        # la matriz crece y la elemental crece con ella (Marcos, 2026-12-24)
        self.play(*[FadeOut(x) for x in (anot, anot_n, elem_n)], *[ReplacementTransform(a, b) for a, b in zip((E_m, A_m, ig_m, R_m), chica)],
                  ReplacementTransform(o_E, og_E0), ReplacementTransform(o_A, og_A0), run_time=1.2)
        with self.voiceover(pausa=2.5, text=tr("""Si la matriz tiene más filas, <bookmark mark='c'/> la matriz elemental crece, <bookmark mark='t'/> aunque la transformación sea la misma.""",
                                    """If the matrix has more rows, <bookmark mark='c'/> the elementary matrix grows, <bookmark mark='t'/> even though the transformation is the same.""")) as tracker:
            self.play(*crece(chica[1], A_g, 2, 2), FadeOut(og_A0), FadeIn(og_A), run_time=1.3)
            self.wait_until_bookmark("c")
            self.play(*crece(chica[0], E_g, 2, 2), FadeOut(og_E0), FadeIn(og_E), run_time=1.2)
            self.play(*crece(chica[3], R_g, 2, 2), run_time=0.8)
            en_marca(self, "t", misma, run_time=0.5)
        self.remove(*chica); self.add(gran)
        
        # qué dos cosas reúne: lo que indica la anotación y poder operar, como con la matriz elemental (Marcos, 2026-12-27)
        with self.voiceover(pausa=0.6, text=tr("""El libro usa <bookmark mark='o'/> un operador que reúne las dos ventajas: <bookmark mark='a'/> indica la transformación, como la notación junto a la flecha, <bookmark mark='p'/> y se puede operar con él, como con la matriz elemental.<bookmark mark='v4'/>""",
                                    """The book uses <bookmark mark='o'/> an operator that brings the two advantages together: <bookmark mark='a'/> it tells the transformation, like the notation next to the arrow, <bookmark mark='p'/> and we can operate with it, as with the elementary matrix.""")) as tracker:
            limpia(self, gran, og_E, og_A, misma)
            en_marca(self, "o", op)
            ab = VGroup(*op[0][1:10])
            senala(self, ab, marca="a", color=None, escala=1.25, t=0.9)
            senala(self, VGroup(*op[0][0:10]), marca="p", color=None, escala=1.25, t=0.9)
        with self.voiceover(text=tr("""Bajo el operador se escribe <bookmark mark='b'/> una abreviatura de la transformación. <bookmark mark='n'/> A la izquierda de la matriz transforma sus filas, <bookmark mark='m'/> y a la derecha transforma sus columnas.""",
                                    """Under the operator we write <bookmark mark='b'/> an abbreviation of the transformation. <bookmark mark='n'/> On the left of the matrix it transforms its rows, <bookmark mark='m'/> and on the right it transforms its columns.""")) as tracker:
            self.wait_until_bookmark("b")
            self.play(FadeIn(op_l), run_time=0.3)
            senala(self, ab, color=None, escala=1.25, t=0.7)
            en_marca(self, "n", b_f, run_time=0.25)
            senala(self, VGroup(*op[0][0:10]), t=0.8, color=None, escala=1.25)
            self.wait_until_bookmark("m")
            self.play(FadeIn(opc), FadeIn(b_c), run_time=0.4)
            senala(self, VGroup(*opc[0][6:16]), t=0.8, color=None, escala=1.25)
        
        with self.voiceover(pausa=1.8, text=tr("""Hay tres abreviaturas. <bookmark mark='a'/> La primera indica que a un vector se le suma un múltiplo de otro. <bookmark mark='b'/> La segunda indica que un vector se multiplica por un número distinto de cero. <bookmark mark='c'/> Y la tercera indica que se intercambian dos vectores.""",
                                    """There are three abbreviations. <bookmark mark='a'/> The first tells that a multiple of another vector is added to a vector. <bookmark mark='b'/> The second tells that a vector is multiplied by a nonzero number. <bookmark mark='c'/> And the third tells that two vectors are swapped.""")) as tracker:
            for m, x in zip("abc", abr):
                en_marca(self, m, x, run_time=0.5)
        
        # A de orden m por n: no hace falta que sea cuadrada; los órdenes se escriben en el producto por matrices elementales, que es
        # donde importan (Marcos, 2026-12-26)
        with self.voiceover(pausa=0.3, text=tr("""<bookmark mark='s'/> Tomemos una matriz <bookmark mark='o'/> de orden 'm' por 'n'.<bookmark mark='v4'/>""",
                                    """<bookmark mark='s'/> Take a matrix <bookmark mark='o'/> of order 'm' by 'n'.""")) as tracker:
            self.play(*[FadeOut(m) for m in (op, op_l, opc, b_f, b_c)], FadeIn(sec[0][0]), run_time=0.6)
        with self.voiceover(pausa=2.5, text=tr("""Una secuencia de transformaciones de sus columnas se escribe con las abreviaturas una detrás de otra, <bookmark mark='l'/> y se puede leer. <bookmark mark='e'/> Con matrices elementales, esta misma secuencia es un producto por cuatro matrices <bookmark mark='u'/> de orden 'n', <bookmark mark='x'/> y sus nombres no indican nada.<bookmark mark='r2'/><bookmark mark='v2'/>""",
                                    """A sequence of transformations of its columns is written with the abbreviations one after another, <bookmark mark='l'/> and it can be read. <bookmark mark='e'/> With elementary matrices, this same sequence is a product by four matrices <bookmark mark='u'/> of order 'n', <bookmark mark='x'/> and their names tell nothing.""")) as tracker:
            self.play(LaggedStart(*[FadeIn(VGroup(*sec[0][i:j])) for i, j in TROZOS], lag_ratio=0.8), run_time=2.4)
            self.wait_until_bookmark("l")
            self.play(LaggedStart(*[FadeIn(l) for l in lecs], lag_ratio=0.6), run_time=1.6)
            self.wait_until_bookmark("e")
            self.play(FadeOut(abr), run_time=0.3)
            self.play(TransformFromCopy(sec[0][0], sec_e[0][0]), *[TransformFromCopy(VGroup(*sec[0][i:j]), VGroup(*sec_e[0][2*k+1:2*k+3])) for k, (i, j) in enumerate(TROZOS)], FadeIn(ord_A), run_time=1.0)
            self.wait_until_bookmark("u")
            self.play(FadeIn(ord_e), run_time=0.5)
            self.wait_until_bookmark("x")
            self.play(*[FadeOut(l) for l in lecs], *[VGroup(*sec_e[0][2*k+1:2*k+3]).animate.set_color(GRAY) for k in range(4)], run_time=0.6)
        
        # el mismo gesto que en la notación habitual y en el selector: los paréntesis se van a la vista
        with self.voiceover(pausa=2.0, text=tr("""El operador de las transformaciones también se comporta como un factor, igual que el selector. Transformar <bookmark mark='f'/> primero las filas <bookmark mark='c'/> y después las columnas <bookmark mark='d'/> da lo mismo <bookmark mark='o'/> que hacerlo en el orden contrario, y por eso <bookmark mark='p'/> tampoco hacen falta paréntesis.<bookmark mark='v2'/>""",
                                    """The operator of the transformations also behaves like a factor, just like the selector. Transforming <bookmark mark='f'/> the rows first <bookmark mark='c'/> and the columns afterwards <bookmark mark='d'/> gives the same <bookmark mark='o'/> as doing it the other way round, and so <bookmark mark='p'/> no parentheses are needed here either.""")) as tracker:
            d = dos[0]
            self.play(*[FadeOut(m) for m in (sec, sec_e, ord_e, ord_A)], FadeIn(d[2]), FadeIn(d[1]), run_time=0.6)    # el operador, desde que se nombra
            self.wait_until_bookmark("f")
            self.play(FadeIn(d[0]), FadeIn(d[3]), run_time=0.4)
            senala(self, d[1], t=0.3, color=None, escala=1.4)
            self.wait_until_bookmark("c")
            self.play(FadeIn(d[4]), FadeIn(d[5]), run_time=0.5)
            self.wait_until_bookmark("d")
            self.play(FadeIn(d[6]), FadeIn(d[8]), FadeIn(d[12]), *[TransformFromCopy(d[i], d[j]) for i, j in ((2, 9), (4, 10), (5, 11))], run_time=0.8)
            self.wait_until_bookmark("o")
            self.play(TransformFromCopy(d[1], d[7], path_arc=-0.8), run_time=0.7)
            self.wait_until_bookmark("p")
            u = uno[0]; u2 = u.copy()
            self.play(*[FadeOut(d[k]) for k in (0, 3, 6, 8, 12)], *[ReplacementTransform(d[i], u[j]) for i, j in ((1, 0), (2, 1), (4, 2), (5, 3))],
                      *[ReplacementTransform(d[i], u2[j]) for i, j in ((7, 0), (9, 1), (10, 2), (11, 3))], run_time=1.0)
            self.remove(u2, *u2)
        
        with self.voiceover(pausa=2.5, text=tr("""Las matrices elementales no desaparecen: se obtienen cuando hacen falta. <bookmark mark='e'/> Transformar las columnas de una matriz <bookmark mark='i'/> da lo mismo que multiplicar esa matriz <bookmark mark='j'/> por la identidad transformada.<bookmark mark='v3'/>""",
                                    """Elementary matrices do not disappear: we get them when they are needed. <bookmark mark='e'/> Transforming the columns of a matrix <bookmark mark='i'/> gives the same as multiplying that matrix <bookmark mark='j'/> by the transformed identity.""")) as tracker:
            g = el[0]
            # las matrices elementales de la secuencia, a la vista mientras se habla de ellas (auditoría 2)
            elem = VGroup(*[x.copy() for x in sec_e[0][1:9]]).set_color(GRAY_B).move_to([0, 1.2, 0])
            self.play(*[FadeOut(x) for x in uno[0]], run_time=0.4)
            self.play(FadeIn(elem), run_time=0.4)
            self.wait_until_bookmark("e")
            self.play(FadeOut(elem), run_time=0.3)
            self.play(FadeIn(VGroup(*g[0:2])), run_time=0.5)
            self.wait_until_bookmark("i")
            self.play(TransformFromCopy(g[0], g[4]), TransformFromCopy(g[1], g[7]), *[FadeIn(g[k]) for k in (2, 3, 5, 6)], run_time=0.8)
            self.wait_until_bookmark("j")
            self.play(FadeIn(g[8]), *[TransformFromCopy(g[i], g[j]) for i, j in ((4, 9), (3, 10), (5, 11), (7, 12), (6, 13))], FadeIn(el_n), run_time=0.9)
            senala(self, VGroup(*g[10:14]), t=0.8, color=None, escala=1.2)    # la identidad transformada
        
        with self.voiceover(text=tr("""El coste <bookmark mark='c'/> es un símbolo nuevo <bookmark mark='t'/> y tres abreviaturas.""",
                                    """The cost <bookmark mark='c'/> is one new symbol <bookmark mark='t'/> and three abbreviations.""")) as tracker:
            self.wait_until_bookmark("c")
            self.play(FadeIn(cst), *[g[k].animate.set_color(COLOR_ESCALAR) for k in (1, 7, 12)], run_time=0.4)
            self.wait_until_bookmark("t")     # vuelven las tres abreviaturas
            for x in abr: x[0].set_color(COLOR_ESCALAR)
            self.play(FadeIn(abr), run_time=0.4)


class P00_E07_Producto(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("Cuarta decisión: definir por lo que es", "Fourth decision: defining by what it is")
        larson = M(r"AB=[c_{ij}],\qquad c_{ij}=\sum_{k=1}^n a_{ik}b_{kj}", 38).move_to([0, 1.9, 0])
        larson_n = T(r"Larson, \emph{Álgebra lineal}, p. 49", r"Larson, \emph{Elementary Linear Algebra}", 24, GRAY_B).next_to(larson, DOWN, buff=0.25)
        mv = M(r"\MV{A}{b} = \VectC{A}{1}b_1+\cdots+\VectC{A}{n}b_n", 40).move_to([0, 0.3, 0])  # como la Introducción del libro (2026-12-06)
        mv_n = T(r"Strang, \emph{Introduction to Linear Algebra}, p. 23", None, 24, GRAY_B).next_to(mv, DOWN, buff=0.25)
        defAB = M(r"\VectCp{AB}{j}=\Mat{A}\VectCpE{B}{j}", 44).move_to([-2.4, -1.5, 0])
        vm = M(r"\VM{a}{B}=a_1\VectFpE{B}{1}+\cdots+a_m\VectFpE{B}{m}", 40).move_to([0, -1.2, 0])
        vt = M(r"\VM{a}{B}=\MTV{B}{a}", 48).move_to([0, -2.3, 0])
        asoc = M(r"(\Mat{A}\Mat{B})\mathbf{e}_j=\Mat{A}(\Mat{B}\mathbf{e}_j)", 34, GRAY_B).move_to([3.4, -1.5, 0])
        # la componente del producto y las tres lecturas que salen de ella (glifos: i | A B | j;  i | A ( B | j );  ( i | A ) B | j;
        # ( i | A ) . ( B | j )). Sin el selector del otro lado: i|A(B|j) es una componente, no una columna (Marcos, 2026-12-24)
        e0 = M(r"\eleM{AB}{i}{j}", 72)
        lect = [M(f, 72) for f in (r"\elemL{\Mat{A}\VectCpE{B}{j}}{i}", r"\elemR{\VectFpE{A}{i}\Mat{B}}{j}", r"\dotProd{\VectFpE{A}{i}}{\VectCpE{B}{j}}")]
        for m, fi, co in ((e0, (0, 1), (4, 5)), (lect[0], (0, 1), (5, 6)), (lect[1], (1, 2), (6, 7)), (lect[2], (1, 2), (8, 9))):
            m.move_to([0, 2.15, 0])
            for k in fi: m[0][k].set_color(COLOR_FILA)
            for k in co: m[0][k].set_color(COLOR_COLUMNA)
        VGroup(*lect[0][0][0:2]).set_opacity(0.2); VGroup(*lect[1][0][6:8]).set_opacity(0.2)
        # el esquema A por B = AB, con franjas (i = segunda fila, j = tercera columna)
        rA, rB, rP = rejilla(), rejilla(), rejilla()
        esq = VGroup(rA, M(r"\cdot", 50), rB, M("=", 50), rP).arrange(RIGHT, buff=0.45).move_to([0, 0.35, 0])
        esq[1].set_opacity(0)
        nom = VGroup(*[M(f, 34).next_to(r, DOWN, buff=0.12) for f, r in ((r"\Mat{A}", rA), (r"\Mat{B}", rB), (r"\Mat{AB}", rP))])
        casilla = Square(rP[1].width/3, stroke_color=WHITE, stroke_width=4).move_to([tira(rP, 2, WHITE, False).get_x(), tira(rP, 1, WHITE).get_y(), 0])
        frases = columna([T(r"\mbox{$\VectCp{AB}{j}=\Mat{A}\VectCpE{B}{j}$: \ las columnas de $\Mat{AB}$ son combinaciones lineales de las columnas de $\Mat{A}$}", r"\mbox{$\VectCp{AB}{j}=\Mat{A}\VectCpE{B}{j}$: \ the columns of $\Mat{AB}$ are linear combinations of the columns of $\Mat{A}$}", 28),
                          T(r"\mbox{$\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}$: \ las filas de $\Mat{AB}$ son combinaciones lineales de las filas de $\Mat{B}$}", r"\mbox{$\elemLp{\MN{A}{B}}{i}=\VectFpE{A}{i}\Mat{B}$: \ the rows of $\Mat{AB}$ are linear combinations of the rows of $\Mat{B}$}", 28),
                          T(r"\mbox{$\eleM{AB}{i}{j}=\dotProd{\VectFpE{A}{i}}{\VectCpE{B}{j}}$: \ el producto punto de una fila de $\Mat{A}$ por una columna de $\Mat{B}$}", r"\mbox{$\eleM{AB}{i}{j}=\dotProd{\VectFpE{A}{i}}{\VectCpE{B}{j}}$: \ the dot product of a row of $\Mat{A}$ and a column of $\Mat{B}$}", 28)], -6.2, -1.45, 0.68)
        caja_t = T(r"Una expresión sin paréntesis admite varias lecturas, y todas son correctas", r"An expression without parentheses admits several readings, and all of them are correct", 28, COLOR_ESCALAR)
        caja = VGroup(SurroundingRectangle(caja_t, color=COLOR_ESCALAR, buff=0.2, corner_radius=0.12, stroke_width=2), caja_t).move_to([0, 0.75, 0])
        strang = T(r"Strang, \emph{Introduction to Linear Algebra}, pp. 71--72", None, 26, GRAY_B).next_to(caja, DOWN, buff=0.25)
        polya = cita([r"``A notation expressing more than another", r"may be termed more pregnant.''"], r"Polya, \emph{How to Solve It}, pp. 138--139", 34).move_to([0, 0.3, 0])
        # el coste: la misma regla ocupa sitios distintos en las dos exposiciones
        f_hab, f_lib = T("Definición habitual", "Usual definition", 30, GRAY_B).move_to([-3.6, 2.4, 0]), T("Con esta notación", "With this notation", 30, GRAY_B).move_to([3.2, 2.4, 0])
        p_hab = M(r"c_{ij}=\sum_{k=1}^n a_{ik}b_{kj}", 42).move_to([-3.6, 1.2, 0])
        p_lib = M(r"\VectCp{AB}{j}=\Mat{A}\VectCpE{B}{j}", 42).move_to([3.2, 1.2, 0])
        c_lib = M(r"\eleM{AB}{i}{j}=\dotProd{\VectFpE{A}{i}}{\VectCpE{B}{j}}", 42).move_to([3.2, -1.3, 0])
        flecha = Arrow([3.2, 0.1, 0], [3.2, -0.85, 0], buff=0, color=GRAY_B, stroke_width=4)
        r_hab = T("punto de partida", "starting point", 28, GRAY_B).next_to(p_hab, DOWN, buff=0.25)
        r_lib = T("punto de partida", "starting point", 28, COLOR_ESCALAR).next_to(p_lib, DOWN, buff=0.25)
        r_con = T("consecuencia", "consequence", 28, COLOR_ESCALAR).next_to(c_lib, DOWN, buff=0.25)
        cst = coste("fila por columna deja de ser el punto de partida", "row times column is no longer the starting point")
        
        for x in (larson, p_hab): tinta(x, c=WHITE)
        tinta(mv, b=WHITE); tinta(vm, a=WHITE); tinta(vt, a=WHITE)
        for x in (defAB, e0, *lect, nom, frases, p_lib, c_lib): tinta(x)
        e0_f, e0_c = e0.copy(), e0.copy()     # las tres lecturas parten de la misma expresión, sin paréntesis (Marcos, 2026-12-26)
        with self.voiceover(text=tr("""La cuarta decisión afecta a las definiciones. <bookmark mark='l'/> Esta es la definición habitual del producto de matrices. Indica el cálculo de <bookmark mark='x'/> cada componente, y nada más. No muestra la relación entre las columnas del producto y las columnas del primer factor.""",
                                    """The fourth decision affects the definitions. <bookmark mark='l'/> This is the usual definition of the product of matrices. It tells how to compute <bookmark mark='x'/> each component, and nothing else. It does not show the relation between the columns of the product and the columns of the first factor.""")) as tracker:
            self.play(Write(cab), run_time=1)
            en_marca(self, "l", larson, larson_n)
            senala(self, VGroup(*larson[0][9:24]), marca="x", t=1.0, color=None, escala=1.15)
        
        with self.voiceover(text=tr("""En cambio, el Curso de Álgebra Lineal empieza por <bookmark mark='v'/> el producto de una matriz por un vector, <bookmark mark='m'/> y lo define como una combinación lineal <bookmark mark='w'/> de las columnas de la matriz. Es la definición que usa Strang. No describe un cálculo: dice lo que es el resultado.""",
                                    """The Curso de Álgebra Lineal, instead, starts with <bookmark mark='v'/> the product of a matrix by a vector, <bookmark mark='m'/> and defines it as a linear combination <bookmark mark='w'/> of the columns of the matrix. It is the definition Strang uses. It does not describe a computation: it says what the result is.""")) as tracker:
            self.play(larson.animate.set_opacity(0.35), larson_n.animate.set_opacity(0.35), run_time=0.5)
            en_marca(self, "v", VGroup(*mv[0][0:2]), run_time=0.3)
            senala(self, VGroup(*mv[0][0:2]), t=0.8, color=None, escala=1.25)
            en_marca(self, "m", VGroup(*mv[0][2:]), mv_n, run_time=0.5)
            senala(self, VGroup(*mv[0][3:6]), VGroup(*mv[0][13:16]), marca="w", t=1.0, color=None, escala=1.14)
        
        # un vector por una matriz, antes de definir AB: la segunda lectura y la transpuesta de un producto lo usan (Marcos, 2026-12-27)
        with self.voiceover(pausa=1.8, text=tr("""Un vector por una matriz <bookmark mark='r'/> es una combinación lineal <bookmark mark='f'/> de las filas de la matriz. <bookmark mark='t'/> Y como esas filas son las columnas de la transpuesta, <bookmark mark='d'/> da lo mismo que la transpuesta por el vector: <bookmark mark='l'/> la transposición cambia de lado el vector.<bookmark mark='v5'/>""",
                                    """A vector times a matrix <bookmark mark='r'/> is a linear combination <bookmark mark='f'/> of the rows of the matrix. <bookmark mark='t'/> And since those rows are the columns of the transpose, <bookmark mark='d'/> it gives the same as the transpose times the vector: <bookmark mark='l'/> transposition moves the vector to the other side.""")) as tracker:
            v, w = vm[0], vt[0]
            self.play(FadeIn(VGroup(*v[0:2])), run_time=0.4)
            self.wait_until_bookmark("r")
            self.play(FadeIn(VGroup(*v[2:])), run_time=0.5)
            fil = [VGroup(*v[6:9]), VGroup(*v[18:21])]
            senala(self, *fil, marca="f", t=0.8, color=None, escala=1.14)
            senala(self, *fil, marca="t", t=1.4, color=None, escala=1.14)
            self.wait_until_bookmark("d")
            self.play(*[TransformFromCopy(v[k], w[k]) for k in (0, 1)], FadeIn(w[2]), run_time=0.5)
            self.play(TransformFromCopy(w[1], w[3]), FadeIn(w[4]), TransformFromCopy(w[0], w[5], path_arc=-1.0), run_time=0.9)
            senala(self, w[0], w[4], w[5], marca="l", t=1.4, escala=1.3)
        
        with self.voiceover(pausa=2.5, text=tr("""El producto de dos matrices <bookmark mark='d'/> se define columna a columna: <bookmark mark='h'/> cada columna del producto es <bookmark mark='i'/> la primera matriz por <bookmark mark='j'/> la columna correspondiente de la segunda. <bookmark mark='a'/> Es la igualdad que antes salía de la asociatividad. <bookmark mark='g'/> Ahora es la definición, y la asociatividad se demuestra a partir de ella.""",
                                    """The product of two matrices <bookmark mark='d'/> is defined column by column: <bookmark mark='h'/> each column of the product is <bookmark mark='i'/> the first matrix times <bookmark mark='j'/> the corresponding column of the second. <bookmark mark='a'/> It is the equality that earlier came from associativity. <bookmark mark='g'/> Now it is the definition, and associativity is proved from it.""")) as tracker:
            self.play(FadeOut(vm), FadeOut(vt), run_time=0.4)
            en_marca(self, "d", defAB, run_time=0.5)
            senala(self, VGroup(*defAB[0][0:6]), marca="h", t=0.7, color=None, escala=1.25)
            senala(self, defAB[0][7], marca="i", t=0.4, color=None, escala=1.25)
            senala(self, VGroup(*defAB[0][9:12]), marca="j", t=0.9, color=None, escala=1.14)
            en_marca(self, "a", asoc)
            senala(self, defAB, marca="g", t=1.0, color=None, escala=1.12)
        
        with self.voiceover(text=tr("""Veamos lo que da de sí esta escritura. <bookmark mark='e'/> Esta expresión es <bookmark mark='c'/> una componente del producto, escrita sin paréntesis. De ella salen tres lecturas.<bookmark mark='v3'/>""",
                                    """Let us see how far this writing goes. <bookmark mark='e'/> This expression is <bookmark mark='c'/> a component of the product, written without parentheses. Three readings come out of it.""")) as tracker:
            self.wait_until_bookmark("e")
            limpia(self, larson, larson_n, mv, mv_n, defAB, asoc, run_time=0.4)
            self.play(FadeIn(e0), FadeIn(esq), FadeIn(nom), run_time=0.5)
            self.wait_until_bookmark("c")
            fP, cP = tira(rP, 1, COLOR_FILA), tira(rP, 2, COLOR_COLUMNA, False)
            self.play(FadeIn(fP), FadeIn(cP), run_time=0.4)
            self.play(Create(casilla), run_time=0.4)
        
        # Lectura por columnas: sin el selector de la izquierda. En cada marca se mueve la fórmula o el esquema, no los dos
        with self.voiceover(pausa=2.0, text=tr("""Si prescindimos <bookmark mark='a'/> del selector de la izquierda, queda <bookmark mark='b'/> una columna del producto. Es la primera matriz por <bookmark mark='c'/> una columna de la segunda, y por tanto, <bookmark mark='d'/> una combinación lineal de las columnas de la primera. <bookmark mark='e'/> El selector de la izquierda elige después una de sus componentes.<bookmark mark='v2'/>""",
                                    """If we leave out <bookmark mark='a'/> the selector on the left, we have <bookmark mark='b'/> a column of the product. It is the first matrix times <bookmark mark='c'/> a column of the second, and therefore <bookmark mark='d'/> a linear combination of the columns of the first. <bookmark mark='e'/> The selector on the left then picks one of its components.""")) as tracker:
            self.wait_until_bookmark("a")
            self.play(VGroup(*e0[0][0:2]).animate.set_opacity(0.2), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(FadeOut(fP), FadeOut(casilla), run_time=0.4)
            self.wait_until_bookmark("c")
            pasa(self, e0[0], lect[0][0], [(0, 0), (1, 1), (2, 2), (3, 4), (4, 5), (5, 6)], run_time=0.6)
            cB = tira(rB, 2, COLOR_COLUMNA, False)
            self.play(FadeIn(cB), run_time=0.3)
            self.wait_until_bookmark("d")
            csA = VGroup(*[tira(rA, k, COLOR_COLUMNA, False).scale([0.86, 1, 1]) for k in range(3)])
            self.play(LaggedStart(*[FadeIn(c) for c in csA], lag_ratio=0.4), run_time=0.9)
            self.play(FadeIn(frases[0]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(VGroup(*lect[0][0][0:2]).animate.set_opacity(1), FadeIn(casilla), run_time=0.4)
        
        # Lectura por filas: sin el selector de la derecha
        with self.voiceover(pausa=2.0, text=tr("""Si prescindimos <bookmark mark='a'/> del selector de la derecha, queda <bookmark mark='b'/> una fila del producto. Es <bookmark mark='c'/> una fila de la primera matriz por la segunda, y por tanto, <bookmark mark='d'/> una combinación lineal de las filas de la segunda. <bookmark mark='e'/> El selector de la derecha elige después una de sus componentes.<bookmark mark='v4'/>""",
                                    """If we leave out <bookmark mark='a'/> the selector on the right, we have <bookmark mark='b'/> a row of the product. It is <bookmark mark='c'/> a row of the first matrix times the second, and therefore <bookmark mark='d'/> a linear combination of the rows of the second. <bookmark mark='e'/> The selector on the right then picks one of its components.""")) as tracker:
            pasa(self, lect[0][0], e0_f[0], [(0, 0), (1, 1), (2, 2), (4, 3), (5, 4), (6, 5)], run_time=0.5,
                 extra=(FadeOut(csA), FadeOut(cB), FadeIn(fP), frases[0].animate.set_opacity(0.4)))
            self.wait_until_bookmark("a")
            self.play(VGroup(*e0_f[0][4:6]).animate.set_opacity(0.2), run_time=0.4)
            self.wait_until_bookmark("b")
            self.play(FadeOut(cP), FadeOut(casilla), run_time=0.4)
            self.wait_until_bookmark("c")
            pasa(self, e0_f[0], lect[1][0], [(0, 1), (1, 2), (2, 3), (3, 5), (4, 6), (5, 7)], run_time=0.6)
            fA = tira(rA, 1, COLOR_FILA)
            self.play(FadeIn(fA), run_time=0.3)
            self.wait_until_bookmark("d")
            fsB = VGroup(*[tira(rB, k, COLOR_FILA).scale([1, 0.86, 1]) for k in range(3)])
            self.play(LaggedStart(*[FadeIn(f) for f in fsB], lag_ratio=0.4), run_time=0.9)
            self.play(FadeIn(frases[1]), run_time=0.5)
            self.wait_until_bookmark("e")
            self.play(VGroup(*lect[1][0][6:8]).animate.set_opacity(1), FadeIn(casilla), run_time=0.4)
        
        # La componente: vuelven los dos selectores
        with self.voiceover(pausa=2.0, text=tr("""Con los dos selectores <bookmark mark='a'/> queda una componente. Si agrupamos <bookmark mark='b'/> cada matriz con el suyo, quedan juntos dos vectores, <bookmark mark='c'/> una fila y una columna. El producto de dos vectores es el producto punto, y por eso <bookmark mark='d'/> aparece el punto. <bookmark mark='e'/> Es la regla de cálculo de la definición habitual.<bookmark mark='v3'/>""",
                                    """With both selectors <bookmark mark='a'/> we have a component. If we group <bookmark mark='b'/> each matrix with its own, two vectors end up side by side, <bookmark mark='c'/> a row and a column. The product of two vectors is the dot product, and that is why <bookmark mark='d'/> the dot appears. <bookmark mark='e'/> It is the computing rule of the usual definition.""")) as tracker:
            pasa(self, lect[1][0], e0_c[0], [(1, 0), (2, 1), (3, 2), (5, 3), (6, 4), (7, 5)], run_time=0.5,
                 extra=(FadeOut(fsB), FadeOut(fA), FadeIn(cP), frases[1].animate.set_opacity(0.4)))
            senala(self, casilla, marca="a", t=0.6, color=None, escala=1.25)
            self.wait_until_bookmark("b")
            l3 = lect[2][0]
            self.play(*[ReplacementTransform(e0_c[0][i], l3[j]) for i, j in ((0, 1), (1, 2), (2, 3), (3, 7), (4, 8), (5, 9))], *[FadeIn(l3[j]) for j in (0, 4, 6, 10)], run_time=0.8)
            self.wait_until_bookmark("c")
            fA, cB = tira(rA, 1, COLOR_FILA), tira(rB, 2, COLOR_COLUMNA, False)
            self.play(FadeIn(fA), FadeIn(cB), run_time=0.4)
            self.wait_until_bookmark("d")
            self.play(FadeIn(l3[5], scale=3), run_time=0.4)
            en_marca(self, "e", frases[2], run_time=0.5)
        
        # solo la primera lectura es la definición; las otras dos se demuestran (auditoría 3)
        with self.voiceover(pausa=0.8, text=tr("""<bookmark mark='c'/> La primera lectura es la definición. <bookmark mark='o'/> Las otras dos se demuestran a partir de ella, <bookmark mark='k'/> y por eso la expresión se puede escribir sin paréntesis.<bookmark mark='v3'/>""",
                                    """<bookmark mark='c'/> The first reading is the definition. <bookmark mark='o'/> The other two are proved from it, <bookmark mark='k'/> and that is why the expression can be written without parentheses.""")) as tracker:
            self.play(frases[0].animate.set_opacity(1), frases[1].animate.set_opacity(0.4), frases[2].animate.set_opacity(0.4), run_time=0.4)
            self.wait_until_bookmark("o")
            self.play(frases[0].animate.set_opacity(0.4), frases[1].animate.set_opacity(1), frases[2].animate.set_opacity(1), run_time=0.4)
            self.wait_until_bookmark("k")
            e1 = M(r"\eleM{AB}{i}{j}", 72).move_to([0, 2.15, 0]); VGroup(*e1[0][0:2]).set_color(COLOR_FILA); VGroup(*e1[0][4:6]).set_color(COLOR_COLUMNA); tinta(e1)
            self.play(*[FadeOut(l3[k]) for k in (0, 4, 5, 6, 10)], *[ReplacementTransform(l3[i], e1[0][j]) for i, j in ((1, 0), (2, 1), (3, 2), (7, 3), (8, 4), (9, 5))], frases[0].animate.set_opacity(1), run_time=0.9)
        
        with self.voiceover(pausa=2.5, text=tr("""<bookmark mark='c'/> Una expresión sin paréntesis admite varias lecturas, y todas son correctas. <bookmark mark='s'/> Strang presenta estas tres como maneras distintas de multiplicar matrices. Aquí las tres salen de una sola expresión: basta colocar los paréntesis y poner o quitar un selector.<bookmark mark='v2'/>""",
                                    """<bookmark mark='c'/> An expression without parentheses admits several readings, and all of them are correct. <bookmark mark='s'/> Strang presents these three as different ways to multiply matrices. Here the three come from a single expression: it is enough to place the parentheses and to add or remove a selector.""")) as tracker:
            self.play(*[FadeOut(m) for m in (esq, nom, fP, cP, casilla, fA, cB)], FadeIn(caja), run_time=0.6)
            en_marca(self, "s", strang)
        
        with self.voiceover(text=tr("""Polya llama <bookmark mark='p'/> más expresiva a la notación que expresa más. <bookmark mark='q'/> De esta expresión se deducen <bookmark mark='t'/> tres resultados.<bookmark mark='v4'/>""",
                                    """Polya calls <bookmark mark='p'/> more pregnant the notation that expresses more. <bookmark mark='q'/> From this expression <bookmark mark='t'/> three results follow.""")) as tracker:
            # la cita literal, sola: junto a la de Strang se confundían (Marcos, 2026-12-27)
            self.play(FadeOut(caja), FadeOut(strang), run_time=0.4)
            self.play(FadeIn(polya), run_time=0.5)
            senala(self, e1, marca="q", t=0.7, color=None, escala=1.2)
            self.wait_until_bookmark("t")
            for f in frases:
                senala(self, f, t=0.05, color=None, escala=1.03)
        
        with self.voiceover(text=tr("""El coste <bookmark mark='c'/> es que la regla <bookmark mark='f'/> de fila por columna <bookmark mark='p'/> deja de ser el punto de partida <bookmark mark='q'/> y pasa a ser una consecuencia.""",
                                    """The cost <bookmark mark='c'/> is that <bookmark mark='f'/> the row-times-column rule <bookmark mark='p'/> stops being the starting point <bookmark mark='q'/> and becomes a consequence.""")) as tracker:
            self.play(*[FadeOut(m) for m in (polya, frases, *e1[0])], FadeIn(cst), run_time=0.5)
            self.wait_until_bookmark("f")
            self.play(FadeIn(f_hab), FadeIn(p_hab), FadeIn(r_hab), run_time=0.4)
            self.wait_until_bookmark("p")
            self.play(FadeIn(f_lib), FadeIn(p_lib), FadeIn(r_lib), run_time=0.4)
            self.wait_until_bookmark("q")
            self.play(GrowArrow(flecha), FadeIn(c_lib), FadeIn(r_con), run_time=0.6)
            self.wait(1.2)


class P00_E08_Demostraciones(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("Las demostraciones", "The proofs")
        lineas, reglas = cadena_asociativa(fs=36, x=-5.0, y_sup=1.6, salto=0.86, x_regla=1.5)
        enun = tinta(M(r"\Mat{A}(\Mat{BC})=(\MN{A}{B})\Mat{C}", 44)).move_to([-3.2, 2.7, 0])
        # el recuadro de la definición, como al principio del vídeo: se enciende cuando la voz la nombra (Marcos, 2026-12-26)
        dfB = M(r"\elemRp{\MN{A}{B}}{j}=\Mat{A}\big(\VectC{B}{j}\big)", 34).move_to([4.6, 2.7, 0])
        df_r = T("definición del producto:", "definition of the product:", 24).next_to(dfB, LEFT, buff=0.3)
        df_m = RoundedRectangle(corner_radius=0.1, width=dfB.width + df_r.width + 0.65, height=dfB.height + 0.22, stroke_color=GRAY_B, stroke_width=1.5).move_to(VGroup(dfB, df_r))
        rec = VGroup(df_m, df_r, dfB); rec_0 = rec.copy()
        strang = T(r"El argumento: Strang, \emph{Introduction to Linear Algebra}, p. 82 (problema)", r"The argument: Strang, \emph{Introduction to Linear Algebra}, p. 82 (a problem)", 24, GRAY_B).to_edge(DOWN, buff=0.5)
        # Glifos de la cadena: ( A ( B C ) ) | j (0-8);  = A ( ( B C ) | j ) (0-9);  = A ( B ( C | j ) ) (0-9);
        #                      = [ A ( B | 1 ) ; . . . A ( B | q ) ; ] ( C | j ) (0-24);
        #                      = ( A B ) ( C | j ) (0-9);  = ( ( A B ) C ) | j (0-9)
        tit_t = M(r"\Transp{\Mat{AB}}=\MatT{B}\MatT{A}", 40).move_to([0, 2.65, 0])
        sumas_t = VGroup(M(r"\big((AB)^T\big)_{ij} = (AB)_{ji} = \sum_{k=1}^n a_{jk}b_{ki}", 28),
                         M(r"({B}^T{A}^T)_{ij}=\sum_{k=1}^n{(B^T)}_{ik}{(A^T)}_{kj}=\sum_{k=1}^nb_{ki}a_{jk}", 28)).arrange(RIGHT, buff=1.0).move_to([0, 1.8, 0])
        cad_t = [M(f, 38) for f in (r"\elemR{\Transp{\Mat{AB}}}{j}", r"=\elemLp{\Mat{AB}}{j}", r"=\VectFpE{A}{j}\Mat{B}", r"=\Big(\VectTC{A}{j}\Big)\Mat{B}",
                                     r"=\MatT{B}\Big(\VectTC{A}{j}\Big)", r"=\elemRP{\MatT{B}\MatT{A}}{j}")]
        for k, l in enumerate(cad_t):
            l.move_to([0, 0.8 - 0.7*k, 0]).align_to([-4.6 + (0.5 if k else 0), 0, 0], LEFT)
        reg_t = [T(e, i, 28, COLOR_REGLA).move_to([0, l.get_y(), 0]).align_to([0.2, 0, 0], LEFT) for (e, i), l in zip(
            [("la transposición cambia de lado el selector", "transposition moves the selector to the other side"), ("la fila de un producto", "the row of a product"),
             ("la transposición cambia de lado el selector", "transposition moves the selector to the other side"),
             ("la transposición cambia de lado el vector", "transposition moves the vector to the other side"), ("definición del producto de matrices", "definition of the matrix product")], cad_t[1:])]
        balance = columna([T("No son más cortas", "They are not shorter", 34), T("Algunas tienen algún paso más", "Some have an extra step", 34),
                           T("Sin descender a las componentes de las matrices", "Without going down to the components of the matrices", 34, COLOR_ESCALAR),
                           T("Cada paso aplica una regla con nombre", "Every step applies a rule with a name", 34, COLOR_ESCALAR)], -4.2, 0.9, 0.95)
        
        # el tercer paso y el intercambio de los sumatorios de la demostración por componentes, a la vista (Marcos, 2026-12-26)
        sumas_c = tinta(M(SUMAS, 26)); sumas_c.scale_to_fit_width(12.6).move_to([0, -0.3, 0])
        inter = tinta(M(r"\sum_{k}\sum_{l}a_{ik}b_{kl}c_{lj}=\sum_{l}\sum_{k}a_{ik}b_{kl}c_{lj}", 46)).move_to([0, -2.2, 0])
        
        for x in (tit_t, sumas_t, *cad_t): tinta(x)
        
        # La regla del tercer paso, demostrada antes (idea de Marcos, 2026-12-26: caía en paracaídas): corolario 2.2.3 del libro, con
        # la definición de matriz por vector y la linealidad respecto al vector
        DEF_MV = tr("definición de matriz por vector", "definition of matrix times vector")
        en_r = tinta(M(r"\Mat{A}\big(\MV{B}{c}\big)=\begin{bmatrix}\Mat{A}\VectCpE{B}{1};&\dots&\Mat{A}\VectCpE{B}{q};\vphantom{\Big(\Big)}\end{bmatrix}\Vect{c}", 44)).move_to([0, 2.45, 0])
        cad_r = [tinta(M(f, 38)) for f in (r"\Mat{A}\big(\MV{B}{c}\big)", r"=\Mat{A}\Big(\VectC{B}{1}c_1+\dots+\VectC{B}{q}c_q\Big)",
                                            r"=\Mat{A}\Big(\VectC{B}{1}c_1\Big)+\dots+\Mat{A}\Big(\VectC{B}{q}c_q\Big)",
                                            r"=\Big(\Mat{A}\VectCpE{B}{1}\Big)c_1+\dots+\Big(\Mat{A}\VectCpE{B}{q}\Big)c_q",
                                            r"=\begin{bmatrix}\Mat{A}\VectCpE{B}{1};&\dots&\Mat{A}\VectCpE{B}{q};\vphantom{\Big(\Big)}\end{bmatrix}\Vect{c}")]
        for k, l in enumerate(cad_r):
            l.move_to([0, 1.2 - 0.98*k, 0]).align_to([-6.3 + (0.5 if k else 0), 0, 0], LEFT)
        for g, ks in ((en_r[0], (3, 25)), (cad_r[0][0], (3,)), (cad_r[1][0], (6, 16)), (cad_r[2][0], (6, 19)), (cad_r[3][0], (9, 24)), (cad_r[4][0], (20,))):
            for k in ks: g[k].set_color(COLOR_C)
        reg_r = [T(e, i, 26, COLOR_REGLA).move_to([0, l.get_y(), 0]).align_to([0.9, 0, 0], LEFT) for (e, i), l in zip(
            [(DEF_MV, DEF_MV), ("distributiva respecto a la suma", "distributive over addition"),
             ("asociativa respecto al producto por un escalar", "associative with respect to scalars"), (DEF_MV, DEF_MV)], cad_r[1:])]
        
        # la igualdad, en una línea y arriba desde el principio (Marcos, 2026-12-27)
        rn = T("matriz por una combinación lineal", "a matrix times a linear combination", 30, COLOR_REGLA).next_to(en_r, DOWN, buff=0.3)
        # la definición, a la vista en un recuadro que se enciende cuando la voz la nombra (Marcos, 2026-12-27)
        dfV = M(r"\MV{B}{c}=\VectC{B}{1}c_1+\dots+\VectC{B}{q}c_q", 34)
        dfV_r = T("definición de matriz por vector:", "definition of matrix times vector:", 24)
        dfV_g = VGroup(dfV_r, dfV).arrange(RIGHT, buff=0.3)
        dfV_m = RoundedRectangle(corner_radius=0.1, width=dfV_g.width + 0.35, height=dfV.height + 0.25, stroke_color=GRAY_B, stroke_width=1.5).move_to(dfV_g)
        recV = VGroup(dfV_m, dfV_g).move_to([0, 1.2, 0]).align_to([6.2, 0, 0], RIGHT); recV_0 = recV.copy()
        def nombra_def(t):
            self.play(recV.animate.set_color(COLOR_ESCALAR).scale(1.08, about_point=dfV_m.get_right()), run_time=0.25)
            self.wait(t)
            self.play(Transform(recV, recV_0.copy()), run_time=0.2)
        
        with self.voiceover(pausa=1.8, text=tr("""Antes de volver a la demostración de la asociatividad del producto de matrices, vamos a centrarnos en <bookmark mark='t'/> su tercer paso. Aplica <bookmark mark='r'/> la regla de <bookmark mark='y'/> una matriz por <bookmark mark='z'/> una combinación lineal.<bookmark mark='v2'/>""",
                                    """Before returning to the proof that the product of matrices is associative, let us focus on <bookmark mark='t'/> its third step. It applies <bookmark mark='r'/> the rule of <bookmark mark='y'/> a matrix times <bookmark mark='z'/> a linear combination.""")) as tracker:
            # las cinco igualdades del principio, atenuadas; en «su tercer paso», la tercera se enciende (auditoría 3)
            recu = VGroup(enun.copy(), *[l.copy() for l in lineas]); 
            for m in recu: m.set_opacity(0.5)
            self.play(Write(cab), FadeIn(recu), run_time=1)
            e_r = en_r[0]
            self.wait_until_bookmark("t")
            paso3 = VGroup(reglas[2].copy())
            self.play(recu[3].animate.set_opacity(1), recu[4].animate.set_opacity(1), FadeIn(paso3), run_time=0.35)
            # lo encendido sube y se convierte en la regla, con c en lugar de C|j (Marcos, 2026-12-27)
            self.wait(0.35)
            l2, l3 = recu[3][0], recu[4][0]
            self.play(*[FadeOut(recu[k]) for k in (0, 1, 2, 5, 6)], FadeOut(l2[0]), run_time=0.35)
            self.play(ReplacementTransform(paso3[0], rn), *[FadeOut(g, rate_func=squish_rate_func(smooth, 0, 0.2)) for g in (l2[4], *l2[6:9], l3[20], *l3[22:25])],
                      *[ReplacementTransform(l2[i], e_r[j]) for i, j in ((1, 0), (2, 1), (3, 2), (5, 3), (9, 4))],
                      *[ReplacementTransform(l3[i], e_r[i + 5]) for i in range(20)], ReplacementTransform(l3[21], e_r[25]), run_time=1.1)
            # A es la matriz y Bc, la combinación lineal: cada una, en su palabra (Marcos, 2026-12-27)
            senala(self, e_r[0], marca="y", t=0.35, escala=1.35)
            senala(self, VGroup(*e_r[2:4]), marca="z", t=1.0, escala=1.35)
        
        with self.voiceover(pausa=0.8, text=tr("""Por la definición del producto de una matriz por un vector, <bookmark mark='a'/> el producto de B por 'c' es una combinación lineal de las columnas de B. <bookmark mark='l'/> Este producto es lineal: <bookmark mark='b'/> es distributivo respecto a la suma <bookmark mark='c'/> y asociativo respecto al producto por un escalar. <bookmark mark='d'/> Y de nuevo por la definición del producto de una matriz por un vector, el resultado es <bookmark mark='m'/> una matriz nueva <bookmark mark='k'/> por el mismo vector de coeficientes.<bookmark mark='v2'/>""",
                                    """By the definition of the product of a matrix by a vector, <bookmark mark='a'/> the product of B by 'c' is a linear combination of the columns of B. <bookmark mark='l'/> This product is linear: <bookmark mark='b'/> it distributes over addition <bookmark mark='c'/> and it is associative with respect to scalars. <bookmark mark='d'/> And again by the definition of the product of a matrix by a vector, the result is <bookmark mark='m'/> a new matrix <bookmark mark='k'/> times the same vector of coefficients.""")) as tracker:
            Z = [l[0] for l in cad_r]
            self.play(FadeOut(rn), FadeIn(recV), *[TransformFromCopy(e_r[k], Z[0][k]) for k in range(5)], run_time=0.6)
            nombra_def(1.6)
            self.wait_until_bookmark("a")
            senala(self, VGroup(*Z[0][2:4]), t=0.8, color=None, escala=1.25)
            nace(self, Z[0], Z[1], [(0, 1), (1, 2), (4, 18)], [(2, 3), (2, 13), (3, 6), (3, 16)], (4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 17), extra=[FadeIn(reg_r[0])])
            # «este producto» es el de A por el vector del paréntesis, no el de B por c (auditoría 3)
            senala(self, Z[1][1], Z[1][2], Z[1][18], marca="l", t=0.8, escala=1.25)
            # A se reparte en la suma
            self.wait_until_bookmark("b")
            # todo a la vez: con los sumandos primero se leía una igualdad falsa, sin las A (auditoría 4)
            self.play(FadeIn(reg_r[1]), FadeIn(Z[2][0]), *[TransformFromCopy(Z[1][i], Z[2][j]) for i, j in [*[(k, k) for k in range(3, 8)], (8, 9), (9, 10), (10, 11), (11, 12), (12, 13),
                      *[(k, k + 3) for k in range(13, 18)], (1, 1), (1, 14), (2, 2), (2, 15), (18, 8), (18, 21)]], run_time=1.1)
            # los paréntesis dejan fuera los escalares
            self.wait_until_bookmark("c")
            nace(self, Z[2], Z[3], [(1, 2), (3, 4), (4, 5), (5, 6), (6, 9), (7, 10), (9, 11), (10, 12), (11, 13), (12, 14), (13, 15), (14, 17), (16, 19), (17, 20), (18, 21), (19, 24), (20, 25)],
                 [(2, 1), (8, 8), (15, 16), (21, 23)], (3, 7, 18, 22), extra=[FadeIn(reg_r[2])])
            self.wait_until_bookmark("d")
            self.play(FadeIn(reg_r[3]), run_time=0.3)
            nombra_def(1.6)
            self.wait_until_bookmark("m")
            self.play(*[FadeIn(Z[4][k]) for k in (0, 1, 8, 18, 19)], *[TransformFromCopy(Z[3][i], Z[4][j]) for i, j in
                      (*[(k, k) for k in range(2, 8)], (12, 9), (13, 10), (14, 11), *[(k, k - 5) for k in range(17, 23)])], run_time=0.6)
            senala(self, Z[4][1], Z[4][19], t=0.25, escala=1.15)     # la matriz nueva
            self.wait_until_bookmark("k")
            otro = VGroup(*Z[3][24:26]).copy()
            self.play(TransformFromCopy(VGroup(*Z[3][9:11]), Z[4][20]), Transform(otro, Z[4][20].copy()), run_time=0.9)
            self.remove(otro)
            senala(self, Z[4][20], t=0.5, color=None, escala=1.4)
        
        with self.voiceover(pausa=2.0, text=tr("""La demostración usa solo <bookmark mark='a'/> la definición <bookmark mark='b'/> y la linealidad respecto al vector.<bookmark mark='v2'/>""",
                                    """The proof uses only <bookmark mark='a'/> the definition <bookmark mark='b'/> and linearity in the vector.""")) as tracker:
            senala(self, reg_r[0], reg_r[3], marca="a", t=0.6, escala=1.08)
            senala(self, reg_r[1], reg_r[2], marca="b", t=1.0, escala=1.05)
        with self.voiceover(text=tr("""Volvamos a la demostración del principio, ahora paso a paso. Dos matrices son iguales si lo son columna a columna, <bookmark mark='c'/> así que seleccionamos una columna.""",
                                    """Let us go back to the proof from the beginning, now step by step. Two matrices are equal if they are equal column by column, <bookmark mark='c'/> so we select a column.""")) as tracker:
            self.play(*[FadeOut(x) for x in (*en_r[0], *[y for l in cad_r for y in l[0]], *reg_r, recV)], run_time=0.6)
            self.play(FadeIn(enun), run_time=0.6)
            en_marca(self, "c", lineas[0])
        
        with self.voiceover(pausa=0.2, text=tr("""Por la definición del producto de matrices, <bookmark mark='a'/> el selector pasa al segundo factor. <bookmark mark='m'/> Por la misma definición, <bookmark mark='b'/> pasa a la tercera matriz. Ahora <bookmark mark='l'/> la matriz A multiplica a <bookmark mark='u'/> una combinación lineal de las columnas de B.""",
                                    """By the definition of the matrix product, <bookmark mark='a'/> the selector moves to the second factor. <bookmark mark='m'/> By the same definition, <bookmark mark='b'/> it moves to the third matrix. Now <bookmark mark='l'/> the matrix A multiplies <bookmark mark='u'/> a linear combination of the columns of B.""")) as tracker:
            L = [l[0] for l in lineas]
            enciende = lambda *otras: self.play(rec.animate.set_color(COLOR_ESCALAR).scale(1.12, about_point=df_m.get_right()), *otras, run_time=0.25)
            apaga = lambda: self.play(Transform(rec, rec_0.copy()), run_time=0.2)
            # en los pasos que aplican la definición, la expresión anterior baja tal cual y sus paréntesis, en amarillo, se desplazan
            self.play(FadeIn(rec), run_time=0.3)
            enciende(); self.wait(1.3); apaga()
            self.wait_until_bookmark("a")
            baja_y_desplaza(self, L[0], L[1], [(1, 1), (2, 3), (3, 4), (4, 5), (5, 6), (7, 7), (8, 8)], [(0, 2), (6, 9)], ancla=(1, 1), extra=[FadeIn(reglas[0])])
            self.wait_until_bookmark("m")
            enciende(); self.wait(0.7); apaga()
            self.wait_until_bookmark("b")
            baja_y_desplaza(self, L[1], L[2], [(0, 0), (1, 1), (2, 2), (4, 3), (5, 5), (7, 6), (8, 7), (9, 9)], [(3, 4), (6, 8)], extra=[FadeIn(reglas[1])])
            # la combinación lineal de las columnas de B
            senala(self, L[2][1], marca="l", t=0.5, color=None, escala=1.25)
            senala(self, VGroup(*L[2][3:9]), marca="u", t=1.3, color=None, escala=1.09)
        with self.voiceover(pausa=0.2, text=tr("""Por la regla que acabamos de demostrar, el resultado es otra combinación lineal, <bookmark mark='k'/> con los mismos coeficientes.""",
                                    """By the rule we have just proved, the result is another linear combination, <bookmark mark='k'/> with the same coefficients.""")) as tracker:
            self.play(FadeIn(reglas[2]), run_time=0.3)
            senala(self, reglas[2], t=0.9, escala=1.12)
            self.play(FadeIn(lineas[3]), run_time=0.8)
            # el vector de coeficientes, que no cambia
            senala(self, VGroup(*L[2][4:9]), VGroup(*L[3][20:25]), marca="k", t=0.8, color=None, escala=1.07)
            # la cuarta: todo el corchete es, por definición, el producto AB: [ pasa a ( y ] a ), bajan la primera A y la última B,
            # (C|j) va a su sitio y lo demás desaparece por el camino (Marcos, 2026-12-26)
        with self.voiceover(pausa=2.5, text=tr("""Y por la definición del producto de matrices, <bookmark mark='d'/> esa matriz es el producto de A por B, <bookmark mark='e'/> y el selector vuelve a salir.""",
                                    """And by the definition of the matrix product, <bookmark mark='d'/> that matrix is A times B, <bookmark mark='e'/> and the selector comes back out.""")) as tracker:
            cp = VGroup(*[g.copy() for g in L[3]]); baja = L[4][0].get_center() - L[3][0].get_center()
            VGroup(L[4][1], L[4][4]).set_color(COLOR_ESCALAR)
            enciende(VGroup(cp[1], cp[19]).animate.set_color(COLOR_ESCALAR)); self.wait(1.5); apaga()
            self.wait_until_bookmark("d")
            self.play(*[ReplacementTransform(cp[i], L[4][j]) for i, j in ((0, 0), (1, 1), (2, 2), (14, 3), (19, 4), (20, 5), (21, 6), (22, 7), (23, 8), (24, 9))],
                      *[FadeOut(cp[k], shift=0.6*baja, rate_func=rush_from) for k in range(3, 19) if k != 14], FadeIn(reglas[3]), run_time=1.5)
            self.play(VGroup(L[4][1], L[4][4]).animate.set_color(WHITE), run_time=0.2)
            self.wait_until_bookmark("e")
            baja_y_desplaza(self, L[4], L[5], [(0, 0), (1, 2), (2, 3), (3, 4), (4, 5), (6, 6), (7, 8), (8, 9)], [(5, 1), (9, 7)], extra=[FadeIn(reglas[4])])
        
        with self.voiceover(pausa=1.0, text=tr("""No ha aparecido ningún índice de suma. Las sumas están <bookmark mark='p'/> dentro de los productos de una matriz por un vector.""",
                                    """No summation index has appeared. The sums live <bookmark mark='p'/> inside the products of a matrix by a vector.""")) as tracker:
            senala(self, VGroup(*lineas[2][0][1:]), marca="p", t=1.0, color=None, escala=1.12)
        
        # quedan solo la tercera y la cuarta expresión, y debajo la demostración por componentes del principio: la componente de
        # cada expresión es una de sus sumas, y pasar de una a otra es intercambiar los sumatorios
        resto = VGroup(*[lineas[k] for k in (0, 1, 4, 5)], *[reglas[k] for k in (0, 1, 3, 4)], enun, rec)
        # la tercera y la cuarta expresión, en una sola igualdad y sin un igual suelto delante (Marcos, 2026-12-27)
        terc = tinta(M(r"\Mat{A}\Big(\Mat{B}\big(\VectC{C}{j}\big)\Big)=\begin{bmatrix}\Mat{A}\VectCpE{B}{1};&\dots&\Mat{A}\VectCpE{B}{q};\vphantom{\Big(\Big)}\end{bmatrix}\big(\VectC{C}{j}\big)", 42)).move_to([0, 2.35, 0])
        reg3 = T(REGLAS[2], REGLAS[2], 28, COLOR_REGLA).next_to(terc, DOWN, buff=0.3)
        with self.voiceover(pausa=1.8, text=tr("""Volvamos a la demostración por componentes. <bookmark mark='a'/> Las componentes del lado izquierdo de esta igualdad son estas sumas, <bookmark mark='b'/> y las del lado derecho, estas otras. <bookmark mark='x'/> Así pues, el tercer paso equivale al intercambio de los sumatorios.<bookmark mark='v4'/>""",
                                    """Let us go back to the proof by components. <bookmark mark='a'/> The components of the left-hand side of this equality are these sums, <bookmark mark='b'/> and those of the right-hand side, these others. <bookmark mark='x'/> So the third step amounts to the exchange of the summations.""")) as tracker:
            self.play(*[TransformFromCopy(lineas[2][0][i + 1], terc[0][i]) for i in range(9)], *[TransformFromCopy(lineas[3][0][i], terc[0][i + 9]) for i in range(25)],
                      TransformFromCopy(reglas[2], reg3), FadeOut(resto), FadeOut(lineas[2]), FadeOut(lineas[3]), FadeOut(reglas[2]), run_time=1.0)
            self.play(FadeIn(sumas_c), run_time=0.5)
            sc, it = sumas_c[0], inter[0]
            self.wait_until_bookmark("a")
            c3 = VGroup(caja(VGroup(*terc[0][0:9]), COLOR_ESCALAR, 0.07), caja(VGroup(*sc[10:25]), COLOR_ESCALAR, 0.07))
            self.play(Create(c3[0]), Create(c3[1]), run_time=0.6)
            self.wait_until_bookmark("b")
            c4 = VGroup(caja(VGroup(*terc[0][10:]), PINK, 0.07), caja(VGroup(*sc[40:55]), PINK, 0.07))
            self.play(Create(c4[0]), Create(c4[1]), run_time=0.6)
            self.wait_until_bookmark("x")
            self.play(reg3.animate.set_color(COLOR_ESCALAR), *[TransformFromCopy(sc[26 + k], it[k]) for k in range(13)], run_time=0.9)
            self.play(FadeIn(it[13]), *[TransformFromCopy(it[k], it[14 + k]) for k in range(4, 13)],     # los sumatorios se cruzan
                      *[TransformFromCopy(it[k], it[j], path_arc=arco) for k, j, arco in ((0, 16, -1.0), (1, 17, -1.0), (2, 14, 1.0), (3, 15, 1.0))], run_time=1.6)
            self.play(*[it[k].animate.set_color(COLOR_ESCALAR) for k in (0, 1, 2, 3, 14, 15, 16, 17)], run_time=0.3)
        
        with self.voiceover(pausa=1.5, text=tr("""Ese intercambio <bookmark mark='l'/> se demuestra una sola vez, con la linealidad, y después se usa sin emplear ningún sumatorio.<bookmark mark='v2'/>""",
                                    """That exchange <bookmark mark='l'/> is proved just once, using linearity, and then it is used without a single summation.""")) as tracker:
            senala(self, reg3, marca="l", t=1.6, color=None, escala=1.12)
        
        with self.voiceover(pausa=2.5, text=tr("""El argumento no es nuevo: Strang lo propone en un problema. <bookmark mark='c'/> Lo que cambia es la escritura: estas cinco igualdades son la demostración completa de la propiedad asociativa del producto de matrices.<bookmark mark='v4'/>""",
                                    """The argument is not new: Strang suggests it in a problem. <bookmark mark='c'/> What changes is the writing: these five equalities are the complete proof that the product of matrices is associative.""")) as tracker:
            self.play(*[FadeOut(m) for m in (sumas_c, *it, c3, c4, *terc[0], reg3)], run_time=0.4)
            self.play(FadeIn(resto), FadeIn(lineas[2]), FadeIn(lineas[3]), FadeIn(reglas[2]), FadeIn(strang), run_time=0.8)
        
        with self.voiceover(pausa=0.6, text=tr("""La transpuesta de un producto se demuestra con la misma técnica. <bookmark mark='s'/> Con sumatorios hay que decidir las componentes que intervienen cuando las matrices están transpuestas.""",
                                    """The transpose of a product is proved with the same technique. <bookmark mark='s'/> With summations we have to decide which components are involved when the matrices are transposed.""")) as tracker:
            self.play(*[FadeOut(l) for l in lineas], *[FadeOut(r) for r in reglas], FadeOut(strang), FadeOut(enun), FadeOut(rec), run_time=0.6)
            self.play(FadeIn(tit_t), run_time=0.6)
            en_marca(self, "s", sumas_t)
        
        # cada paso con su movimiento: lo que cambia de lado y los paréntesis, en amarillo (Marcos, 2026-12-26)
        with self.voiceover(pausa=4.5, text=tr("""Con el selector, cada paso aplica una regla de reescritura. <bookmark mark='a'/> Al quitar la transposición, el selector cambia de lado. <bookmark mark='b'/> Después se desplazan los paréntesis. <bookmark mark='c'/> Al transponer la matriz 'A', el selector vuelve a cambiar de lado. <bookmark mark='d'/> Al transponer la matriz B, <bookmark mark='v'/> el vector cambia de lado. <bookmark mark='e'/> Y la definición del producto permite desplazar otra vez los paréntesis.<bookmark mark='v2'/>""",
                                    """With the selector, each step applies a rewriting rule. <bookmark mark='a'/> When the transposition is removed, the selector changes sides. <bookmark mark='b'/> Then the parentheses move. <bookmark mark='c'/> When the matrix 'A' is transposed, the selector changes sides again. <bookmark mark='d'/> When the matrix B is transposed, <bookmark mark='v'/> the vector changes sides. <bookmark mark='e'/> And the definition of the product lets us move the parentheses once more.""")) as tracker:
            G = [l[0] for l in cad_t]
            self.play(sumas_t.animate.set_opacity(0.4), FadeIn(cad_t[0]), run_time=0.4)
            pasos = [("a", [(0, 3), (1, 4), (2, 5), (3, 6)], [(5, 2), (6, 1)], dict(ancla=(1, 4), idos=(4,))),
                     ("b", [(0, 0), (1, 2), (2, 3), (4, 4), (5, 6)], [(3, 1), (6, 5)], {}),
                     ("c", [(0, 0), (1, 1), (4, 3), (5, 8), (6, 9)], [(2, 7), (3, 6)], dict(nuevos=(2, 4, 5))),
                     ("d", [(0, 0), (9, 1)], [(k, k + 2) for k in range(1, 9)], dict(nuevos=(2,))),
                     ("e", [(0, 0), (1, 2), (2, 3), (5, 4), (6, 5), (8, 7), (9, 8)], [(3, 1), (10, 6)], dict(idos=(4, 7)))]
            for k, (m, fijos, moviles, mas) in enumerate(pasos):
                self.wait_until_bookmark(m)
                if m == "d":     # el vector que cambia de lado es la columna de la transpuesta de A: se enciende al nombrarlo
                    self.play(FadeIn(reg_t[k]), run_time=0.3)
                    self.wait_until_bookmark("v")
                    v3 = VGroup(*G[3][1:9]); v3_0 = v3.copy()
                    self.play(v3.animate.set_color(COLOR_ESCALAR), run_time=0.2)
                    baja_y_desplaza(self, G[k], G[k + 1], fijos, moviles, t_mueve=0.9, extra=[], **mas)
                    self.play(Transform(v3, v3_0), run_time=0.15)
                    continue
                baja_y_desplaza(self, G[k], G[k + 1], fijos, moviles, t_mueve=1.1, extra=[FadeIn(reg_t[k])], **mas)
        
        with self.voiceover(pausa=0.4, text=tr("""Estas demostraciones no son más cortas. <bookmark mark='b'/> Y algunas tienen algún paso más que con la notación habitual. <bookmark mark='c'/> La diferencia es otra.<bookmark mark='v2'/>""",
                                    """These proofs are not shorter. <bookmark mark='b'/> And some have an extra step compared with the usual notation. <bookmark mark='c'/> The difference lies elsewhere.""")) as tracker:
            self.play(FadeOut(tit_t), FadeOut(sumas_t), *[FadeOut(l) for l in cad_t], *[FadeOut(r) for r in reg_t], run_time=0.6)
            self.play(FadeIn(balance[0]), run_time=0.6)
            en_marca(self, "b", balance[1])
        with self.voiceover(text=tr("""Aquí solo aparecen las matrices y el selector. <bookmark mark='n'/> Estas demostraciones nunca descienden hasta las componentes de las matrices, porque no se basan en el modo de calcular los productos. <bookmark mark='r'/> Y cada igualdad aplica una regla que el estudiante puede nombrar.<bookmark mark='v3'/>""",
                                    """Here only the matrices and the selector appear. <bookmark mark='n'/> These proofs never go down to the components of the matrices, because they do not rely on the way products are computed. <bookmark mark='r'/> And each equality applies a rule the student can name.""")) as tracker:
            self.wait_until_bookmark("n")
            self.play(FadeIn(balance[2]), run_time=0.6)
            en_marca(self, "r", balance[3], run_time=0.6)
        


class P00_E09_Programa(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("Una notación que se puede programar", "A notation that can be programmed")
        def codigo(t, fs=22, color=WHITE):
            return Text(t, font="monospace", font_size=fs, color=color)
        nacal = T(r"NAcAL, módulo de Python \quad \texttt{mbujosab.github.io/nacallib}", r"NAcAL, a Python module \quad \texttt{mbujosab.github.io/nacallib}", 28, GRAY_B).move_to([0, 2.5, 0])
        # Las dos líneas de la introducción del libro; en amarillo, solo lo que coincide con la fórmula
        # como en el libro, con el recorrido del índice: el cuerpo en amarillo y el recorrido en teal, en la fórmula y en el código
        para = tr("para", "for")
        d1 = M(r"\elemR{(\Vect{a}+\Vect{b})}{i}=\eleVR{a}{i}+\eleVR{b}{i}\quad\text{" + para + r"}\quad i=1:n", 40).move_to([0, 1.7, 0])
        VGroup(*d1[0][8:15]).set_color(COLOR_ESCALAR); VGroup(*d1[0][15:]).set_color(COLOR_REGLA)
        c1 = Text("Vector([ (self|i) + (other|i) for i in range(1, len(self)+1) ])", font="monospace", font_size=22, color=GRAY_B,
                  t2c={"(self|i) + (other|i)": COLOR_ESCALAR, "for i in range(1, len(self)+1)": COLOR_REGLA}).next_to(d1, DOWN, buff=0.3)
        ley1 = T(r"\texttt{self} es $\Vect{a}$, \texttt{other} es $\Vect{b}$ y \texttt{len(self)} es $n$", r"\texttt{self} is $\Vect{a}$, \texttt{other} is $\Vect{b}$ and \texttt{len(self)} is $n$", 26, GRAY_B).next_to(c1, DOWN, buff=0.2)
        d2 = M(r"\elemR{(\Mat{A}\Mat{B})}{j}=\Mat{A}(\VectC{B}{j})\quad\text{" + para + r"}\quad j=1:n", 40).move_to([0, -0.8, 0])
        VGroup(*d2[0][7:13]).set_color(COLOR_ESCALAR); VGroup(*d2[0][13:]).set_color(COLOR_REGLA)
        VGroup(d2[0][1], d2[0][7]).set_color(COLOR_A); VGroup(d2[0][2], d2[0][9]).set_color(COLOR_B)    # A y B, con el color de todo el vídeo
        # B en el código, y A y B con sus colores, para que se compare con la definición de un vistazo (Marcos, 2026-12-26)
        c2 = Text("Matrix([ self*(B|j) for j in range(1, B.n+1) ])", font="monospace", font_size=22, color=GRAY_B,
                  t2c={"self*(B|j)": COLOR_ESCALAR, "for j in range(1, B.n+1)": COLOR_REGLA}).next_to(d2, DOWN, buff=0.3)
        _t2 = c2.text.replace(" ", ""); _i2 = _t2.index("self")
        c2[_i2:_i2 + 4].set_color(COLOR_A); c2[_t2.index("(B|") + 1].set_color(COLOR_B)
        ley2 = T(r"\texttt{self} es $\Mat{A}$ y \texttt{B.n} es el número de columnas de $\Mat{B}$", r"\texttt{self} is $\Mat{A}$ and \texttt{B.n} is the number of columns of $\Mat{B}$", 26, GRAY_B).next_to(c2, DOWN, buff=0.2)
        tipos = columna([T(r"vector $\cdot$ vector $\longrightarrow$ número", r"vector $\cdot$ vector $\longrightarrow$ number", 32),
                         T(r"matriz$\getItem j$ $\longrightarrow$ vector", r"matrix$\getItem j$ $\longrightarrow$ vector", 32),
                         T(r"matriz $\times$ matriz $\longrightarrow$ matriz", r"matrix $\times$ matrix $\longrightarrow$ matrix", 32)], -2.8, 1.5, 0.85)
        numpy = columna([codigo("NumPy", 24, GRAY_B), codigo("A[:, 1]      lista de números" if LANG == "es" else "A[:, 1]      list of numbers", 24),
                         codigo("A[:, [1]]    tabla con una columna" if LANG == "es" else "A[:, [1]]    table with one column", 24),
                         codigo("a @ b        un número" if LANG == "es" else "a @ b        a number", 24)], -6.4, 1.7, 0.6)
        # con los órdenes debajo, como en la proyección de Strang: la misma cuenta
        matlab = VGroup(*[m.move_to([0, y, 0]).align_to([1.7, 0, 0], LEFT) for m, y in [
            (codigo("Matlab", 24, GRAY_B), 1.7), (T(r"\texttt{a}, \texttt{b}, \texttt{c}: matrices columna $n\times 1$", r"\texttt{a}, \texttt{b}, \texttt{c}: column matrices $n\times 1$", 28, GRAY_B), 1.1),
            (codigo("(a'*b)*c     definido" if LANG == "es" else "(a'*b)*c     defined", 24, GREEN), 0.3), (T(r"$(1\times 1)(n\times 1)$: un número por \texttt{c}", r"$(1\times 1)(n\times 1)$: a number times \texttt{c}", 28, GRAY_B), -0.2),
            (codigo("a'*(b*c)     no definido" if LANG == "es" else "a'*(b*c)     not defined", 24, RED), -1.0), (T(r"$(n\times 1)(n\times 1)$: no encajan", r"$(n\times 1)(n\times 1)$: they do not match", 28, GRAY_B), -1.5)]])
        # el escalar a la derecha (Marcos, 2026-11-21): convenio no habitual que salió de programar el curso; no hay que
        # distinguir el lado porque el producto de números reales es conmutativo (pregunta de Andrés al ver V15)
        conv = VGroup(M(r"\lambda\Vect{b}=\Vect{b}\lambda", 48), M(r"\lambda\Mat{A}=\Mat{A}\lambda", 48)).arrange(RIGHT, buff=1.6).move_to([0, 1.8, 0])
        # el ejemplo del libro: cada coeficiente junto a su columna; debajo, con el escalar a la izquierda
        simp = M(r"\MV{A}{b} = \VectC{A}{1}b_1+\cdots+\VectC{A}{n}b_n", 44, COLOR_ESCALAR).move_to([0, 0.1, 0])
        VGroup(simp[0][0], simp[0][3], simp[0][13]).set_color(COLOR_A)
        # la otra escritura, con su igual (debajo del de arriba) y los mismos colores (Marcos, 2026-12-26)
        simp_i = M(r"=b_1\big(\VectC{A}{1}\big)+\cdots+b_n\big(\VectC{A}{n}\big)", 44, COLOR_ESCALAR).move_to([0, -0.7, 0])
        simp_i.shift((simp[0][2].get_x() - simp_i[0][0].get_x())*RIGHT)
        VGroup(simp_i[0][4], simp_i[0][16]).set_color(COLOR_A)
        conv_n = T("el escalar de un producto, también a la derecha", "the scalar of a product, also on the right", 30, GRAY_B).next_to(conv, DOWN, buff=0.45)
        conm = VGroup(M(r"\lambda\mu=\mu\lambda", 44, COLOR_ESCALAR),
                      T("el producto de números reales es conmutativo", "the product of real numbers is commutative", 30, GRAY_B)).arrange(DOWN, buff=0.35).move_to([0, -2.1, 0])
        algos = columna([T("resuelve sistemas", "solves systems", 32), T("invierte matrices", "inverts matrices", 32), T("diagonaliza", "diagonalizes", 32),
                         T("y muestra cada paso con la notación del libro", "and shows each step in the notation of the book", 32, COLOR_ESCALAR)], -3.6, 1.6, 0.7)
        
        with self.voiceover(text=tr("""La notación es lo bastante precisa para que <bookmark mark='p'/> un ordenador trabaje con ella. Está implementada <bookmark mark='n'/> en un módulo de Python, llamado Nacal.<bookmark mark='v4'/>""",
                                    """The notation is precise enough for <bookmark mark='p'/> a computer to work with it. It is implemented <bookmark mark='n'/> in a Python module, called Nacal.""")) as tracker:
            self.play(Write(cab), run_time=1)
            en_marca(self, "n", nacal)
        
        with self.voiceover(pausa=2.5, text=tr("""<bookmark mark='a'/> Esta es la definición de la suma de vectores, <bookmark mark='b'/> y esta es su implementación. <bookmark mark='c'/> Esta es la definición del producto de matrices, <bookmark mark='d'/> y esta es la suya. El código usa <bookmark mark='e'/> la misma barra vertical, y es tan breve como la definición.""",
                                    """<bookmark mark='a'/> This is the definition of vector addition, <bookmark mark='b'/> and this is its implementation. <bookmark mark='c'/> This is the definition of the product of matrices, <bookmark mark='d'/> and this is its own. The code uses <bookmark mark='e'/> the same vertical bar, and it is as short as the definition.""")) as tracker:
            self.play(FadeIn(d1), run_time=0.6)
            for m, x in zip("bcd", (VGroup(c1, ley1), d2, VGroup(c2, ley2))):
                en_marca(self, m, x, run_time=0.6)
            barras = [d1[0][k] for k in (5, 9, 13)] + [d2[0][k] for k in (4, 10)] + [c[k] for c in (c1, c2) for k, l in enumerate(c.text.replace(" ", "")) if l == "|"]
            senala(self, *barras, marca="e", t=1.0, color=RED, escala=1.4)
        
        with self.voiceover(text=tr("""Un programa solo puede evaluar una operación si está definida para los tipos de sus operandos. <bookmark mark='t'/> Por eso, programar la notación obliga a que cada operación tenga un resultado de un tipo determinado. Buena parte de las decisiones que hemos visto salieron de ese trabajo.""",
                                    """A program can only evaluate an operation if it is defined for the types of its operands. <bookmark mark='t'/> So programming the notation forces every operation to have a result of a definite type. A good part of the decisions we have seen came out of that work.""")) as tracker:
            limpia(self, d1, c1, d2, c2, ley1, ley2)
            self.play(FadeIn(tipos), run_time=0.8)
        
        with self.voiceover(text=tr("""También salió de ese trabajo un convenio que no es el habitual: <bookmark mark='f'/> el libro permite escribir a la derecha el escalar de un producto. <bookmark mark='s'/> Así las expresiones se simplifican mucho, y con ellas el código.""",
                                    """That work also produced a convention that is not the usual one: <bookmark mark='f'/> the book allows writing the scalar of a product on the right. <bookmark mark='s'/> This makes the expressions much simpler, and the code with them.""")) as tracker:
            self.wait_until_bookmark("f")
            limpia(self, tipos, run_time=0.4)
            self.play(*[FadeIn(VGroup(*c[0][0:2])) for c in conv], run_time=0.5)
            self.play(*[FadeIn(c[0][2]) for c in conv], *[TransformFromCopy(c[0][1], c[0][3]) for c in conv], *[TransformFromCopy(c[0][0], c[0][4], path_arc=-1.2) for c in conv], FadeIn(conv_n), run_time=1.0)
            self.wait_until_bookmark("s")
            self.play(FadeIn(simp), FadeIn(simp_i), run_time=0.6)
        
        with self.voiceover(pausa=2.5, text=tr("""En general, escribir los escalares <bookmark mark='i'/> a la izquierda <bookmark mark='d'/> o a la derecha da estructuras distintas. <bookmark mark='c'/> Aquí no, porque el producto de números reales es conmutativo.""",
                                               """In general, writing scalars <bookmark mark='i'/> on the left <bookmark mark='d'/> or on the right gives different structures. <bookmark mark='c'/> Not here, because the product of real numbers is commutative.""")) as tracker:
            senala(self, *[x[0][0] for x in conv], marca="i", t=0.4, escala=1.2)
            senala(self, *[x[0][4] for x in conv], marca="d", t=0.7, escala=1.2)
            en_marca(self, "c", conm)
        
        with self.voiceover(text=tr("""La distinción entre un vector y una matriz columna tampoco es exclusiva del libro. <bookmark mark='n'/> La biblioteca NumPy distingue <bookmark mark='u'/> una lista de números <bookmark mark='v'/> de una tabla con una sola columna, <bookmark mark='w'/> y multiplica dos listas sin transponer nada.""",
                                    """The distinction between a vector and a column matrix is not exclusive to the book either. <bookmark mark='n'/> The NumPy library tells <bookmark mark='u'/> a list of numbers apart <bookmark mark='v'/> from a table with a single column, <bookmark mark='w'/> and it multiplies two lists without transposing anything.""")) as tracker:
            self.wait_until_bookmark("n")
            limpia(self, conv, conv_n, conm, simp, simp_i, run_time=0.4)
            en_marca(self, "n", numpy[0], run_time=0.4)
            for m, l in zip("uvw", numpy[1:]):
                en_marca(self, m, l, run_time=0.4)
        
        with self.voiceover(pausa=2.5, text=tr("""<bookmark mark='m'/> En Matlab, en cambio, una matriz de orden uno actúa además como un número. Con esa regla, <bookmark mark='p'/> el primero de estos productos está definido <bookmark mark='q'/> y el segundo no. Esa identificación rompe la asociatividad que se quería aprovechar.<bookmark mark='v3'/>""",
                                    """<bookmark mark='m'/> In Matlab, by contrast, a matrix of order one also acts as a number. With that rule, <bookmark mark='p'/> the first of these products is defined <bookmark mark='q'/> and the second is not. That identification breaks the very associativity it was meant to exploit.""")) as tracker:
            self.play(FadeIn(matlab[0:2]), run_time=0.6)
            en_marca(self, "p", matlab[2:4], run_time=0.5)
            en_marca(self, "q", matlab[4:6], run_time=0.5)
        
        # salida de NAcAL (InvMat): se enseña la salida, no la orden
        salida = M(nc.InvMat(nc.Matrix([[1, 3], [2, 4]])).tex, 30)
        if salida.width > 12.5:
            salida.scale_to_fit_width(12.5)
        salida.move_to([0, -1.9, 0])
        with self.voiceover(text=tr("""Los algoritmos del libro también están en el módulo. <bookmark mark='a'/> Resuelve sistemas, <bookmark mark='i'/> invierte matrices <bookmark mark='d'/> y las diagonaliza, <bookmark mark='p'/> y muestra cada paso con la notación del libro.""",
                                    """The algorithms of the book are in the module too. <bookmark mark='a'/> It solves systems, <bookmark mark='i'/> inverts matrices <bookmark mark='d'/> and diagonalizes them, <bookmark mark='p'/> and it shows each step in the notation of the book.""")) as tracker:
            limpia(self, numpy, matlab)
            for mk, x in zip("aid", algos[:3]):
                en_marca(self, mk, x, run_time=0.3)
            en_marca(self, "p", algos[3], salida)
        


class P00_E10_Coste(EscenaP00):
    def construct(self):
        self.creditos()
        cab = cabecera("El coste", "The cost")
        polya = cita([r"``To learn a new notation is a burden for the memory.", r"The intelligent student refuses to assume the burden", r"if he does not see any compensation for it.''"],
                     r"Polya, \emph{How to Solve It}, p. 141", 30).move_to([0, 1.2, 0])
        costes = columna([T("1. Pasar de una notación a otra", "1. Moving between notations", 30), T(r"2. La coma final, el selector a la izquierda y $\TrEl$", r"2. The final comma, the left selector and $\TrEl$", 30),
                          T("3. Las asignaturas siguientes usan la habitual", "3. Later courses use the usual notation", 30), T("4. Sin manuales de apoyo para el profesor", "4. No supporting textbooks for the teacher", 30)], -6.6, 2.0, 0.75)
        filas_t = [("componente de un vector", "component of a vector", r"\eleVR{a}{i}", r"a_i"), ("columna de una matriz", "column of a matrix", r"\VectC{A}{j}", r"\mathbf{a}_j,\ A_{*j}"),
                   ("fila de una matriz", "row of a matrix", r"\VectF{A}{i}", r"\mathbf{a}_i^T,\ A_{i*}"), ("componente de una matriz", "component of a matrix", r"\eleM{A}{i}{j}", r"a_{ij}"),
                   ("producto punto", "dot product", r"\dotprod{a}{b}", r"\mathbf{a}^T\mathbf{b}"), ("vector por matriz", "vector times matrix", r"\VM{a}{B}", r"\mathbf{a}^TB"),
                   ("transformar columnas", "transforming columns", r"\TEC{\Mat{A}}", r"AE")]
        tabla = VGroup(*[x for e, i, a, b in filas_t for x in (T(e, i, 24, GRAY_B), M(a, 30), M(b, 30))]).arrange_in_grid(cols=3, buff=(0.5, 0.22), cell_alignment=LEFT)
        cabt = VGroup(T("", "", 24), T("libro", "book", 24, COLOR_ESCALAR), T("habitual", "usual", 24, COLOR_ESCALAR))
        for c, ref in zip(cabt[1:], tabla[1:3]):
            c.next_to(ref, UP, buff=0.25).align_to(ref, LEFT)
        cabt[2].align_to(cabt[1], UP)
        tabla = VGroup(tabla, cabt[1:]).scale_to_fit_height(4.4).move_to([3.2, -0.95, 0])
        recursos = columna([T(r"Libro (CC BY-SA 4.0): \texttt{mbujosab.github.io/CursoDeAlgebraLineal}", r"Book (CC BY-SA 4.0, in Spanish): \texttt{mbujosab.github.io/CursoDeAlgebraLineal}", 26),
                            T(r"Macros de \LaTeX{}: \texttt{mbujosab.github.io/nacal-latex-package}", r"\LaTeX{} macros: \texttt{mbujosab.github.io/nacal-latex-package}", 26),
                            T(r"Transparencias y vídeos del curso", r"Class slides and course videos", 26),
                            T(r"Notebooks de Jupyter: \texttt{mbujosab.github.io/nacal-Jupyter-Notebooks}", r"Jupyter notebooks: \texttt{mbujosab.github.io/nacal-Jupyter-Notebooks}", 26)], -6.6, -1.3, 0.6)
        aula = T("Unos diez años de clases con esta notación", "About ten years of teaching with this notation", 32, COLOR_ESCALAR).move_to([0, -3.1, 0])
        balance = columna([T(r"\textbf{Inequívoca}: ningún símbolo denota objetos de dos tipos", r"\textbf{Unambiguous}: no symbol denotes objects of two kinds", 30),
                           Tex(*tr([r"\textbf{Fácil de recordar}: ", "izquierda, filas; ", "derecha, columnas; ", "la transposición cambia de lado"],
                                   [r"\textbf{Easy to remember}: ", "left, rows; ", "right, columns; ", "transposition changes sides"]), tex_template=myTemplate, font_size=30, tex_environment="{tabular}{l}"),
                           T(r"\textbf{Expresiva}: las definiciones dicen lo que son los objetos", r"\textbf{Pregnant}: definitions say what the objects are", 30),
                           T(r"\textbf{Operativa}: las relaciones se escriben con símbolos, y se opera con ellos", r"\textbf{Operational}: relations are written with symbols, and we operate with them", 30),
                           T(r"\textbf{Asociativa}: los operadores actúan como factores, casi sin paréntesis", r"\textbf{Associative}: the operators act like factors, hardly any parentheses", 30)], -6.4, 2.1, 0.8)
        balance[4].shift(0.55*DOWN).set_color(COLOR_ESCALAR)
        pot = VGroup(T("una sola expresión, varias lecturas, varios resultados:", "one expression, several readings, several results:", 30, COLOR_REGLA), M(r"\eleM{AB}{i}{j}", 44)).arrange(RIGHT, buff=0.35).move_to([0, -2.25, 0]).align_to([-5.7, 0, 0], LEFT)
        VGroup(*pot[1][0][0:2]).set_color(COLOR_FILA); pot[1][0][2].set_color(COLOR_A); pot[1][0][3].set_color(COLOR_B); VGroup(*pot[1][0][4:6]).set_color(COLOR_COLUMNA)
        prog = T("prueba de ello: se puede programar", "proof of it: it can be programmed", 30, COLOR_REGLA).move_to([0, -0.85, 0]).align_to([-5.7, 0, 0], LEFT)
        
        with self.voiceover(text=tr("""Queda valorar el coste. <bookmark mark='p'/> Polya advierte que aprender una notación nueva es una carga para la memoria, y que el estudiante inteligente la rechaza si no ve una compensación. Lo mismo vale para un profesor.<bookmark mark='v2'/>""",
                                    """It remains to weigh the cost. <bookmark mark='p'/> Polya warns that learning a new notation is a burden for the memory, and that the intelligent student refuses the burden without seeing some compensation for it. The same holds for a teacher.""")) as tracker:
            self.play(Write(cab), run_time=1)
            en_marca(self, "p", polya)
        
        with self.voiceover(pausa=0.5, text=tr("""Además de lo que cuesta cada decisión, hay cuatro costes de conjunto. <bookmark mark='a'/> Quien consulte otros textos tiene que pasar de una notación a otra, <bookmark mark='t'/> y para eso el libro incluye este cuadro de equivalencias.<bookmark mark='v4'/>""",
                                    """Besides what each decision costs, there are four overall costs. <bookmark mark='a'/> Anyone who consults other texts has to move from one notation to the other, <bookmark mark='t'/> and for that the book includes this table of equivalences.""")) as tracker:
            limpia(self, polya)
            en_marca(self, "a", costes[0], run_time=0.6)
            en_marca(self, "t", tabla)
        # la coma final solo hace falta en los vectores escritos en una línea (Marcos, 2026-12-25)
        with self.voiceover(pausa=0.5, text=tr("""La coma final de los vectores escritos en una sola línea, <bookmark mark='s'/> el selector a la izquierda <bookmark mark='o'/> y el operador de las transformaciones son escrituras nuevas.<bookmark mark='v2'/>""",
                                    """The final comma of vectors written on a single line, <bookmark mark='s'/> the selector on the left <bookmark mark='o'/> and the operator of the transformations are new ways of writing.""")) as tracker:
            self.play(FadeIn(costes[1]), run_time=0.6)
            senala(self, tabla[0][7], marca="s", t=0.6, color=None, escala=1.4)    # la fila de una matriz
            senala(self, tabla[0][19], marca="o", t=1.0, color=None, escala=1.4)    # el operador
        with self.voiceover(pausa=0.8, text=tr("""El estudiante que siga con otras asignaturas tendrá que aprender la notación habitual.""",
                                    """A student who goes on to other courses will have to learn the usual notation.""")) as tracker:
            self.play(FadeIn(costes[2]), run_time=0.6)
        # en econometría los dos lados del selector se corresponden con variables e individuos (Marcos, 2026-12-27)
        datos = VGroup(VGroup(M(r"\Mat{X}", 40), T("matriz de regresores", "matrix of regressors", 28, GRAY_B)).arrange(RIGHT, buff=0.35),
                       VGroup(M(r"\VectC{X}{j}", 44), T("un regresor", "a regressor", 28)).arrange(RIGHT, buff=0.35).set_color(COLOR_COLUMNA),
                       VGroup(M(r"\VectF{X}{i}", 44), T("los datos de un individuo", "the data of one individual", 28)).arrange(RIGHT, buff=0.35).set_color(COLOR_FILA))
        for k, g in enumerate(datos):
            g.move_to([0, -1.0-0.72*k, 0]); g[0].move_to([-5.7, g[0].get_y(), 0]); g[1].align_to([-5.0, 0, 0], LEFT)
        # la ecuación del modelo; al seleccionar, cada letra pasa a su sitio y los selectores llegan a los tres vectores (letras de la Lección 19)
        modelo = M(r"\Vect{y}=\Mat{X}\Vect{\widehat{\beta}}+\Vect{\widehat{e}}", 44).move_to([-3.6, -3.25, 0])
        modelo_i = M(r"\eleVL{y}{i}=\VectF{X}{i}\Vect{\widehat{\beta}}+\eleVL{\widehat{e}}{i}", 44).move_to([-3.6, -3.25, 0])
        modelo_i.shift((modelo[0][1].get_y()-modelo_i[0][3].get_y())*UP)
        sel_i = VGroup(*[modelo_i[0][k] for k in (0, 1, 4, 5, 10, 11)]).set_color(COLOR_FILA)
        with self.voiceover(pausa=1.2, text=tr("""No obstante, en econometría esta notación tiene una interpretación natural. <bookmark mark='x'/> En la matriz de regresores, <bookmark mark='c'/> seleccionar por la derecha da un regresor, <bookmark mark='f'/> y seleccionar por la izquierda da los datos de un individuo. <bookmark mark='m'/> Y si en la ecuación del modelo <bookmark mark='s'/> seleccionamos por la izquierda, obtenemos la ecuación de ese individuo.<bookmark mark='v3'/>""",
                                    """Nevertheless, in econometrics this notation has a natural interpretation. <bookmark mark='x'/> In the matrix of regressors, <bookmark mark='c'/> selecting on the right gives a regressor, <bookmark mark='f'/> and selecting on the left gives the data of one individual. <bookmark mark='m'/> And if in the equation of the model <bookmark mark='s'/> we select on the left, we get the equation of that individual.""")) as tracker:
            en_marca(self, "x", datos[0], run_time=0.5)
            en_marca(self, "c", datos[1], run_time=0.5)
            en_marca(self, "f", datos[2], run_time=0.5)
            en_marca(self, "m", modelo, run_time=0.5)
            self.wait_until_bookmark("s")
            self.play(*[ReplacementTransform(modelo[0][a], modelo_i[0][b]) for a, b in zip(range(8), (2, 3, 6, 7, 8, 9, 12, 13))], FadeIn(sel_i), run_time=0.8)
        with self.voiceover(pausa=2.5, text=tr("""El cuarto coste es que el profesor no puede apoyar sus clases en los manuales de siempre.<bookmark mark='v3'/>""",
                                    """The fourth cost is that the teacher cannot rely on the usual textbooks in class.""")) as tracker:
            self.play(FadeOut(datos), FadeOut(modelo_i), FadeIn(costes[3]), run_time=0.6)
        
        with self.voiceover(text=tr("""Para este último coste hay ayuda. <bookmark mark='r'/> El libro es libre, y lo acompañan <bookmark mark='p'/> un paquete de LaTeX con las macros de la notación, <bookmark mark='t'/> las transparencias de clase y los vídeos del curso. <bookmark mark='j'/> También lo acompaña una colección de notebooks de Jupyter, para jugar con la notación y con los algoritmos del curso.<bookmark mark='v4'/>""",
                                    """For this last cost there is help. <bookmark mark='r'/> The book is free, and it comes with <bookmark mark='p'/> a LaTeX package with the macros of the notation, <bookmark mark='t'/> the class slides and the videos of the course. <bookmark mark='j'/> It also comes with a collection of Jupyter notebooks, to play with the notation and with the algorithms of the course.""")) as tracker:
            self.wait_until_bookmark("r")
            self.play(FadeOut(tabla), FadeIn(recursos[0]), run_time=0.6)
            en_marca(self, "p", recursos[1], run_time=0.5)
            en_marca(self, "t", recursos[2], run_time=0.5)
            en_marca(self, "j", recursos[3], run_time=0.5)
        
        cab2 = cabecera("El balance", "The balance")
        with self.voiceover(pausa=0.4, text=tr("""Frente a esos costes están las ventajas que hemos visto. <bookmark mark='a'/> La notación es inequívoca: ningún símbolo denota objetos de dos tipos. <bookmark mark='b'/> Es fácil de recordar, porque una sola regla de posición sirve para los dos operadores: <bookmark mark='b1'/> a la izquierda de una matriz se actúa sobre sus filas, <bookmark mark='b2'/> a la derecha sobre sus columnas, <bookmark mark='b3'/> y la transposición cambia de lado los operadores. <bookmark mark='c'/> Es expresiva: las definiciones dicen lo que son los objetos, y los cálculos se deducen.""",
                                    """Against those costs stand the advantages we have seen. <bookmark mark='a'/> The notation is unambiguous: no symbol denotes objects of two kinds. <bookmark mark='b'/> It is easy to remember, because a single rule of position works for both operators: <bookmark mark='b1'/> on the left of a matrix we act on its rows, <bookmark mark='b2'/> on the right on its columns, <bookmark mark='b3'/> and transposition moves the operators to the other side. <bookmark mark='c'/> It is pregnant: definitions say what the objects are, and computations follow.""")) as tracker:
            self.play(FadeOut(costes), FadeOut(recursos), FadeOut(cab), FadeIn(cab2), run_time=0.6)
            for m, b in (("a", balance[0]), ("b", balance[1][0]), ("b1", balance[1][1]), ("b2", balance[1][2]), ("b3", balance[1][3]), ("c", balance[2])):
                en_marca(self, m, b, run_time=0.5)
        with self.voiceover(pausa=1.5, text=tr("""Y es operativa: <bookmark mark='r'/> las relaciones entre los objetos se escriben con símbolos, y se opera con ellos. <bookmark mark='e'/> Una prueba de ello es que la notación se puede programar.<bookmark mark='v4'/>""",
                                    """And it is operational: <bookmark mark='r'/> the relations between the objects are written with symbols, and we operate with them. <bookmark mark='e'/> One proof of it is that the notation can be programmed.""")) as tracker:
            self.play(FadeIn(balance[3]), run_time=0.5)
            en_marca(self, "e", prog, run_time=0.5)
        # la virtud del título, la última y destacada: es lo que da potencia a la notación (Marcos y auditoría 4)
        with self.voiceover(pausa=1.8, text=tr("""Pero sobre todo es asociativa: <bookmark mark='f'/> los dos operadores se comportan como factores de un producto, y por eso <bookmark mark='s'/> casi todas las expresiones se escriben sin paréntesis. <bookmark mark='p'/> De ahí viene su potencia: <bookmark mark='x'/> una sola expresión admite varias lecturas, y cada lectura es un resultado.<bookmark mark='v3'/>""",
                                    """But above all it is associative: <bookmark mark='f'/> the two operators behave like factors of a product, and so <bookmark mark='s'/> almost every expression is written without parentheses. <bookmark mark='p'/> That is where its power comes from: <bookmark mark='x'/> a single expression admits several readings, and each reading is a result.""")) as tracker:
            self.play(FadeIn(balance[4]), run_time=0.5)
            en_marca(self, "p", pot[0], run_time=0.5)
            en_marca(self, "x", pot[1], run_time=0.4)
            senala(self, pot[1], t=0.8, color=None, escala=1.25)
        # la experiencia de aula no es un coste: pasa al final del balance y sin la valoración del autor (Marcos, 2026-12-26)
        with self.voiceover(pausa=2.5, text=tr("""Y no es solo una propuesta: <bookmark mark='y'/> el autor del libro lleva unos diez años enseñando con ella.<bookmark mark='v3'/>""",
                                    """And it is not just a proposal: <bookmark mark='y'/> the author of the book has been teaching with it for about ten years.""")) as tracker:
            en_marca(self, "y", aula, run_time=0.5)


class P00_E11_Cierre(EscenaP00):
    def construct(self):
        self.creditos()
        rigor = T("¿El rigor y una notación precisa añaden dificultad?", "Do rigour and a precise notation make things harder?", 36, COLOR_ESCALAR).move_to([0, 3.1, 0])
        godement = cita(tr([r"``Si estas gentes tuviesen razón resultaría que [\dots] los principiantes", r"comprenden tanto mejor un texto cuanto peor escrito esté.''"],
                           [r"``If this view were correct it would imply that [\dots] the worst-written", r"textbooks would be those most easily understood by the beginner.''"]),
                        r"Godement, \emph{Álgebra}, prefacio", 30).move_to([0, 1.9, 0])
        vanloan = VGroup(T(r"``La notación lo es todo''", r"``Notation is everything''", 56, COLOR_ESCALAR), T("Charles F. Van Loan", None, 28, GRAY_B)).arrange(DOWN, buff=0.35).move_to([0, 0.6, 0])
        polya = cita([r"``We should choose our notation carefully,", r"and have some good reason for our choice.''"], r"Polya, \emph{How to Solve It}, p. 140", 30).move_to([0, -1.2, 0])
        enlaces = columna([T(r"Libro: \emph{Curso de Álgebra Lineal con notación asociativa y un módulo de Python}", r"Book (in Spanish): \emph{Curso de Álgebra Lineal con notación asociativa y un módulo de Python}", 26),
                           T(r"\texttt{mbujosab.github.io/CursoDeAlgebraLineal}", None, 26),
                           T(r"NAcAL: \texttt{mbujosab.github.io/nacallib}", None, 26),
                           T(r"Vídeos del curso: \texttt{mbujosab.github.io/VideosMates2}", r"Videos of the course: \texttt{mbujosab.github.io/VideosMates2}", 26), T(r"Licencia CC BY-SA 4.0", r"Licence CC BY-SA 4.0", 26, GRAY_B)], -4.4, -1.5, 0.5)
        
        with self.voiceover(text=tr("""Se suele pensar que el rigor y una notación precisa añaden dificultad a quien empieza. <bookmark mark='g'/> Godement respondía que, si fuera así, los principiantes entenderían mejor un texto cuanto peor escrito estuviera.""",
                                    """It is often thought that rigour and a precise notation make things harder for beginners. <bookmark mark='g'/> Godement replied that, if that were so, the worst-written textbooks would be the ones beginners understand most easily.""")) as tracker:
            self.play(FadeIn(rigor), run_time=0.8)
            en_marca(self, "g", godement)
        
        with self.voiceover(pausa=2.5, text=tr("""Van Loan lo dijo con menos palabras: <bookmark mark='v'/> la notación lo es todo.""",
                                    """Van Loan said it in fewer words: <bookmark mark='v'/> notation is everything.""")) as tracker:
            self.play(FadeOut(godement), FadeOut(rigor), run_time=0.5)
            en_marca(self, "v", vanloan)
        
        with self.voiceover(text=tr("""<bookmark mark='p'/> Polya pide que la notación se elija con cuidado, y que haya alguna buena razón para la elección. Estas son las razones de esta notación. La valoración le corresponde a usted, y la mejor manera de hacerla es leer una lección.""",
                                    """<bookmark mark='p'/> Polya asks that we choose our notation carefully, and have some good reason for our choice. These are the reasons for this notation. The judgement is yours, and the best way to form it is to read one lesson.""")) as tracker:
            self.play(FadeIn(polya), run_time=0.8)
        
        with self.voiceover(text=tr("""En la descripción están los enlaces al libro, al módulo Nacal y a los vídeos del curso.""",
                                    """In the description you will find the links to the book, to the Nacal module and to the videos of the course. Please note that the book is in Spanish.""")) as tracker:
            self.play(FadeOut(polya), FadeIn(enlaces), run_time=0.8)
        
        self.pausa_larga()
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)


class ZCreditosFinales(CreditosFinales):   # manim solo renderiza clases definidas en este fichero
    pass
