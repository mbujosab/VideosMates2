# VideosMates2 — vídeos con Manim para Matemáticas II (GECO, UCM)

Vídeos que siguen el libro *Curso de Álgebra Lineal* (fuentes en
`../CursoDeAlgebraLineal-SRC/partes/`). **Toda la fuente está aquí**: los org bilingües
(desde V05) y, en `en/`, los org en inglés de V01-V04 (anteriores a la fuente bilingüe) y el
prompt de traducción. `../videoMath2` es solo la **carpeta de salida del inglés** (py del tangle,
caché de Azure de Ollie, mp4 y srt); su git está congelado desde el 2026-10-30 (no hacer commits
allí; `LEEME.txt`).

## Encargos de otras sesiones

Los encargos de otras sesiones (libro, NAcAL, material de clase, Notebooks) llegan a
`../coordinacion/para-los-videos/` en ficheros `encargo-*.md` y `respuesta-*.md` (desde el 2026-11-27; antes
llegaban a la raíz de este repositorio, que es público). `../coordinacion/` tiene su propio repositorio git,
que no se publica, y una subcarpeta por destinatario (`para-nacal/`, `para-el-libro/`, `para-las-clases/`,
`para-los-notebooks/`, `para-los-videos/`). Un fichero nuevo o con cambios sin commit en nuestra subcarpeta es
un encargo sin tratar. Reglas completas en `../coordinacion/coordinacion-entre-repositorios.md` y en `../coordinacion/LEEME.md`. Ese fichero de reglas
tiene **una sola copia** (desde el 2026-11-27; ya no hay copia en este repositorio): quien acuerde con Marcos un cambio de las
reglas lo escribe allí, hace commit solo de él (`git -C ../coordinacion add coordinacion-entre-repositorios.md`) y avisa a las
demás sesiones con un encargo que diga qué ha cambiado.

- Un hook (`.claude/settings.json`) lo comprueba cada vez que Marcos escribe y avisa con una línea
  «ENCARGOS SIN TRATAR». Si el aviso no aparece al empezar la sesión, hacer la comprobación a mano:
  `git -C ../coordinacion status --short -- para-los-videos/`. De momento el hook mira también la raíz de
  este repositorio (sitio antiguo), por si otra sesión escribe todavía allí: si llega algo, tratarlo y
  moverlo a la subcarpeta.
- Si hay alguno, leerlo, decir en pantalla cuál es y de qué repositorio viene, resumir lo que pide en
  pocas líneas y preguntar a Marcos qué hacer. No cambiar nada hasta que responda. Si Marcos ha pedido
  otra cosa en ese mensaje, atenderla y dar el aviso al final.
- Cuando el encargo esté tratado, anotar la respuesta al final del fichero y hacer commit **en el repositorio
  de coordinación y solo de nuestra subcarpeta**: `git -C ../coordinacion add para-los-videos/` y después el
  commit; nunca `git add -A` allí, que se llevaría encargos de otras sesiones sin tratar (es la excepción a
  «no hacer commit sin que Marcos lo pida»). Mientras no se haga, el aviso seguirá saliendo.
- Para pedir algo a otra sesión, escribir el fichero en su subcarpeta de `../coordinacion/` y no hacer
  commit: lo hace quien lo recibe. Para el libro vale también `PendientesDesdeLosVideos.org`, en su repositorio.
- Los encargos anteriores (`encargo-desde-nacal.md`, `encargo-desde-los-notebooks.md`,
  `respuesta-desde-el-libro.md`), que esta guía cita por su nombre, están en `../coordinacion/para-los-videos/`.

## Antes de escribir cualquier escena

Leer `NotacionNacal.org`: convenios del libro, macros de `nacal.sty`,
cuenta de glifos de `MathTex`, API del módulo `nacal` y terminología
inglesa ya fijada. Las fórmulas y narraciones deben respetar esa
notación (vectores entre paréntesis, matrices entre corchetes, operador
selector, "componente a componente", etc.).

## Flujo de trabajo

- Un fichero org por vídeo (`L01-V05-Nombre.org`; plan de la lección 1 en
  `NotacionNacal.org`: V05 reales con regla y compás, V06 vectores
  especiales y propiedades de la suma, V07 propiedades del producto por
  escalares, ..., V12), programación literaria
  y **fuente única bilingüe**. Plantilla: `LXX-VYY-NombreVideo.org`.
  Cada escena es un chunk con nombre que reutilizan la clase del vídeo
  completo y las clases `LXX_VYY_Enn_*` (chunk "Clases de las escenas").
- El código común (carga de librerías, `LANG`, `tr`, voces, colores,
  `myTemplate`, `MiEscenaConVoz`, tarjeta de pausa, créditos,
  VectorR2/R3) vive en `Comunes.org`, que tangle `lib/vm2comun.py` en
  `lib/` y en `../videoMath2/lib/` (solo difieren en `LANG`). Cada vídeo hace
  `from vm2comun import *` y declara `class ZCreditosFinales(CreditosFinales): pass`
  (manim solo renderiza clases definidas en el fichero del vídeo). Si se
  cambia algo común: tangle `Comunes.org` y todos los vídeos lo heredan.
- Bilingüe: toda narración y texto en pantalla se escribe
  `tr("español", "English")`; las fórmulas nacal son comunes. El tangle
  genera dos py: `./lib/<Nombre>.py` (LANG="es") y
  `../videoMath2/lib/<EnglishName>.py` (LANG="en"). La voz la fija
  `MiEscenaConVoz.setup()` (llama a `self.voz()`), así que las clases de
  escena solo contienen `<<N escena>>`; `VOZ=gtts` en el entorno usa
  Google en vez de Azure. `myTemplate` (TexTemplate con nacal) se define
  una vez a nivel de módulo.
- Para revisar la narración sin leer código: bloque `guion` del org
  (`#+call: guion(fichero=..., idioma="es"|"en")`), que extrae los
  `tr()` escena por escena (narración en prosa, textos de pantalla entre
  corchetes). Útil también para la descripción o subtítulos del vídeo.
- Los chunks que contienen referencias noweb anidadas deben llevar
  `:noweb no-export` (con `:noweb tangle` la recursión no expande).
- Tangle en batch:
  `emacs --batch -l org --eval '(org-babel-tangle-file "FICHERO.org")'`.
- Renderizar desde `lib/` (o `../videoMath2/lib/`) con el entorno virtual:
  `VOZ=gtts ~/.venvs/manim/bin/manim -ql FICHERO.py NombreDeClase --disable_caching`
  (`-qh` para 1080p60). Salida en `lib/media/videos/<fichero>/<calidad>/`.
- La portada es la escena 0 (clase `LXX_VYY_E00_Portada`, sin voz). El
  vídeo final se monta con el bloque `montaje` del org a partir de los mp4
  de las escenas (nunca con `-c copy`: manim genera el audio unas décimas
  más largo que la imagen y la concatenación sin recodificar deja un parón
  en cada unión). `montaje` iguala cada segmento, concatena recodificando,
  lleva la voz a -16 LUFS con una ganancia fija medida sobre toda la voz más un limitador (desde V08, 2026-10-26: `loudnorm` en una pasada sube la ganancia poco a poco y la primera frase quedaba 5 dB más baja; V05-V07 publicados lo tienen; aplicado también a V09, que se volvió a montar, a V10 y a la plantilla), pone música solo en la portada (fundido al
  empezar la escena 1) y desde la escena `cierre` hasta el fundido a negro,
  y fusiona los `.srt` de las escenas en un único `video.srt` para YouTube.
- Web (`https://mbujosab.github.io/VideosMates2/`; rehecha el 2026-11-28 con el aspecto común de las webs de Álgebra
  Lineal, apartado «Aspecto común de las webs» de `../coordinacion/coordinacion-entre-repositorios.md`): hoja única
  `https://mbujosab.github.io/css/algebra-lineal.css` y barra común de enlaces; **ningún estilo propio** (si la hoja no
  sirve para algo, se pide el cambio en `../coordinacion/para-nacal/`) y no se cambian direcciones de ficheros publicados.
  - La portada sale de `index.org`, que incluye el apartado principal de `README.org`: una **tabla por lección**, con una
    fila por vídeo (número, título de YouTube enlazado al vídeo en español, enlace al inglés, sección del libro, y fuente:
    html del org y python). Cada vídeo publicado añade su fila (o su enlace inglés) en `README.org`; no hay apartados por
    vídeo ni índice. Las lecciones llevan `CUSTOM_ID` (`leccion-1`) para que el ancla no cambie.
  - Todo se exporta en batch desde la raíz, portada incluida (ya no depende del Emacs de Marcos ni se edita `index.html`
    a mano): `emacs --batch -l lib/exporta.el --visit=FICHERO.org -f org-html-export-to-html`, con `index.org` o con el
    org del vídeo. `lib/exporta.el` carga htmlize, no evalúa bloques, pone la hoja común en vez del estilo de Org e
    inserta la barra tras el título (salvo que el documento ya la traiga, como `index.org`).
  - **La barra va también en las páginas de los vídeos** (regla común desde el 2026-11-28: portadas y páginas que se
    enlazan desde la portada; quedan fuera las páginas sueltas a las que se llega desde otro documento). Cuando la
    barra cambie (aviso de otra sesión), cambiarla en tres sitios: `index.org`, `lib/exporta.el` y, con un script de
    sustitución, los html de los vídeos ya publicados (sin reexportarlos, para no mover sus anclas). Los enlaces al
    paquete de LaTeX van a su web (`https://mbujosab.github.io/nacal-latex-package/`); al repositorio, solo si el
    destino es el código y el texto lo dice.
  - **Macros de `nacal` en las fórmulas del texto** (2026-11-28): las páginas cargan
    `https://mbujosab.github.io/nacal-latex-package/nacal-mathjax.js` antes de MathJax (lo pone `lib/exporta.el`), que
    define `\Vect`, `\Mat`, `\eleM`, `\R[n]`... como el paquete; no definir macros por nuestra cuenta. Un comando que no
    esté en su lista sale en rojo: pedir que lo añadan en `../coordinacion/para-nacaltex/`. Fuera de una fórmula
    (`$...$`), una macro sale tal cual: en los encabezados, escribirla entre dólares. Comprobación tras exportar:
    `google-chrome --headless=new --virtual-time-budget=15000 --dump-dom file://.../PAGINA.html | grep -c '<mjx-merror'`
    debe dar 0.
- Comprobar visualmente: extraer fotogramas con ffmpeg (bloque
  `fotogramas`, en especial alrededor de cada unión) y mirarlos.
- **Antes de enseñar un vídeo a Marcos, y tras cada retoque de la narración, repasar
  `Comprobaciones.org`** (seis pasadas: contenido, lenguaje, ritmo, imagen, audio y entrega, y publicación en
  abierto, esta última añadida el 2026-11-02: licencia CC BY-SA 4.0 y música en créditos y descripción, fuentes
  de datos, línea fija sobre la notación, enlaces de navegación, título «Tema | Álgebra lineal 1.9», miniatura,
  pantalla final, prueba de radio y de mudo, un alumno real, ver el vídeo subido, erratas con comentario fijado;
  la de lenguaje empieza con `python3 lib/revisa_guion.py lib/FICHERO.py --anterior lib/ANTERIOR.py`).
  Nació el 2026-10-29 de una frase rota en V09 que llegó hasta el HD aprobado.
- **Auditorías** (protocolo aprobado por Marcos el 2026-12-02): cuando pida «audita el vídeo N»,
  seguir `Auditoria.org` (ocho preguntas desde el lado del espectador, protocolo aparte para el inglés, forma fija del
  informe en `tmp/auditoria_<vídeo>_<n>.md`). La auditoría no cambia nada ni sintetiza; lo que se le escape y
  detecte Marcos se añade allí como pregunta nueva.

## Entorno

- **NAcAL en los vídeos**: la versión definitiva, la **0.5.19**, está en PyPI desde el 2026-12-17
  (`aviso-version-0.5.19-publicada-en-pypi-desde-nacal.md`) y ese día se instaló en `~/.venvs/manim` (antes, la 0.2.2;
  historia de las versiones intermedias en `Historial.md`). Es la que tienen los alumnos: lo posterior a la 0.2.2
  (`desarrollo`, `idioma`, `Polinomio`, `fracciones`, `en_funcion_de`, `Interseccion`, `aplicaPasos`) ya puede
  enseñarse; lo que NAcAL añada después vuelve a estar solo en el equipo de Marcos hasta otra publicación. Dos
  diferencias de salida respecto a la 0.2.2, comprobadas el 2026-12-17: las matrices y vectores con fracciones separan
  más sus filas (`\\[0.6ex]`; `fracciones('normal')` da el aspecto anterior) y los decimales pasan a racionales (la
  componente `0.11` de `Vector([sp.pi, fracc(3,4), 0, 0.11])` de V01 sale como 11/100: si se vuelve a renderizar V01,
  escribirla a mano en `MathTex` o aceptar la fracción). De los vídeos hechos con este entorno, solo `vm2comun.py`
  usa `nacal` (`VectorR2`/`VectorR3`, con enteros). Recordatorios: `desarrollo(..., por_linea=N)` cuenta matrices por
  línea; `SubEspacio(A)` con una matriz es su espacio nulo (el generado por las columnas es `A.span()`); no usar
  `aplicaPasos` como nombre de variable. Los nombres de la librería pueden revisarse: no enseñar
  en pantalla llamadas con nombres en español (`SEL`, `InvMat`...) ni escribir vídeos con mucho código (X03) hasta que Marcos decida.
  **Único código de NAcAL en pantalla** (Marcos, 2026-11-16): las dos líneas de la introducción del libro en la escena 9 del vídeo
  de la notación (`Vector([...])`, `Matrix([...])`); NAcAL garantiza que `Vector`, `Matrix`, `|` y `.n` no cambiarán de nombre. Nada más:
  de lo demás se enseña la salida, no la orden.
- `~/.venvs/manim`: manim 0.21.0, manim-voiceover 0.4.0 (azure, gtts,
  translate), nacal, sympy, ipython, opencv. El manim 0.19 del usuario
  sigue en `~/.local` por si hay que regenerar vídeos antiguos.
- **Encargos sin preguntas, con el crédito promocional de la API** (2026-12-20): el crédito mensual que viene con el
  plan de Marcos vale para el Agent SDK y **no para Claude Code**; nunca decirle que lance `claude` con
  `ANTHROPIC_API_KEY` exportada (gastó su saldo de pago). Los encargos de leer e informar (auditorías, comparaciones) los
  lanza Marcos desde un terminal con `~/.venvs/agentes/bin/python ../coordinacion/herramientas/lanza_encargo.py tmp/HANDOFF_x.md --leer ...`
  (allí desde el 2026-12-21, con sus reglas en `../coordinacion/coordinacion-entre-repositorios.md`; `lib/lanza_encargo.py`
  solo lo llama). Uso en la cabecera del programa: solo escribe en `tmp/`, no lanza subagentes, tope de gasto. Lo que pregunta, cambia fuentes o
  renderiza sigue en una sesión normal. Aviso a las demás sesiones en `../coordinacion/para-*/`. Desde el 2026-12-21 el
  lanzador pide al agente crear el informe al empezar, con la primera línea «INFORME SIN TERMINAR», y ampliarlo según
  comprueba; si un lanzamiento se corta, repetir la misma orden continúa ese informe (y admite mensajes de 50 MiB: una
  imagen leída ya no lo para). El encargo debe dar siempre el nombre del fichero del informe.
- `lib/.env` (ignorado por git) contiene las claves de Azure y DeepL.
  Nunca copiar claves a ficheros versionados ni a la salida.
- Voces: Azure `es-ES-Tristan:DragonHDLatestNeural` (ES) y
  `en-GB-Ollie:DragonHDLatestNeural` (EN), elegidas el 2026-10-12 entre
  ocho voces de cada idioma (V01-V04 llevan Álvaro y Ryan). Ollie por su
  ritmo pausado: el grupo en inglés no es angloparlante. Para pruebas
  usar `GTTSService` (gratis): Azure cobra por carácter y la caché
  `lib/media/voiceovers/cache.json` evita resintetizar. Las voces HD ya
  pausan solas en los dos puntos (`BREAK_DOS_PUNTOS` vacío) y devuelven
  límites de palabra, que es lo que hace funcionar las marcas; Marta
  (MAI) no los devuelve. Mayúsculas descartadas para las letras: en las
  lecciones siguientes la mayúscula es una matriz.

## Letras sueltas en la narración (a, b, c): casuística medida 2026-10-12

Las voces HD deciden por contexto y **no son deterministas**: la misma
frase sintetizada seis veces dio la 'a' en 10, 30, 10, 340, 340 y 40 ms.
No hay reglas fijas por frase; hay posiciones seguras, posiciones malas
y un procedimiento. Medir siempre sobre el audio (duración de la letra
con las marcas de palabra de Azure y la envolvente del mp3):
`tmp/analiza_letras.py` (una escena, tres formas por letra) y
`tmp/optimiza_letras_en.py` (todas las frases, combinaciones de
comillas, usa la caché real para que el audio elegido sea el del vídeo).

- **Posiciones seguras** (la letra sale entera casi siempre): delante
  de coma o punto ("el opuesto de a,", "the number 'a'."), tras "de"/"of"
  o "the number", y "la suma, 'a' más b" / "the sum, 'a' plus 'b'".
- **Posiciones malas**: letra pegada a un verbo o a una preposición
  débil ("sumar a", "add a", "move segment b", "at a plus b"), 'a'
  delante de "hay" u otra vocal (Tristan la enlaza: "a hay" suena "ar"),
  "a a" (preposición + letra: se funden), "ab" escrito junto (se lee
  como sílaba: decir "a por b" o, a final de frase, entrecomillar),
  "cero. a" (Tristan lee "punto": entrecomillar la letra), y dos letras
  entrecomilladas seguidas ("'a' y 'b'": añade pausas).
- **Comillas simples**: en español, Tristan lee bien casi todas las 'a'
  sin ellas y solo las necesita delante de "más"; en inglés las comillas
  arreglan la mitad de los sitios y no empeoran; `b` y `c` casi nunca
  las necesitan. Nunca entrecomillar la preposición/artículo. No llegan
  al subtítulo. `say-as characters` lo ignoran las voces HD.
- **Pausas**: Tristan y Ollie pausan solos en los dos puntos (sin
  `<break>`); una coma basta para una pausa breve; evitar "Mire" y
  "Fíjese" al principio de frase (Tristan los entona como interjección
  con 250-500 ms de silencio detrás; "Observe ahora" no).
- **Procedimiento**: escribir la frase con las letras en posiciones
  seguras; medir; si una letra sale corta, probar comillas y
  reformulación; si la frase es buena pero la toma salió mal,
  **repetir la tirada** añadiendo al final una marca invisible
  (`<bookmark mark='v2'/>`: cambia la clave de la caché, no el audio
  pedido) y quedarse con la mejor toma. Umbral práctico: 150 ms.

## Frases que Tristan entona mal (V06, 2026-10-14)

Lo que Marcos oyó mal al escuchar V06 con Azure, y la versión que funcionó.
Escribir las frases nuevas ya en la forma buena.

- **Nada de preguntas en la voz**, ni directas ni encadenadas ("¿Son
  estos...? ¿O son...?"): reformular en afirmativo con "podría(n)":
  "Estos comportamientos podrían ser una característica particular de
  los ejemplos, o propiedades generales." La pregunta va en pantalla.
- **Interrogativa indirecta con complemento detrás del verbo**: "da
  igual qué pareja sumemos primero" pausa 350-580 ms antes de "primero",
  que suena aislado. Terminar la frase en el verbo: "da igual por qué
  pareja empecemos" (0 ms en todas las tiradas). En general, no dejar un
  adverbio o complemento corto colgando detrás de "qué ... + subjuntivo".
- **"Un vector más su opuesto da..."** (el "más" de fórmula entre
  sustantivos) se entona mal; con verbo suena natural: "sumar un vector y
  su opuesto da un vector nulo". Mejor el verbo "sumar" que el "más"
  leído, salvo entre letras. Confirmado con números: "un número más su
  opuesto es cero" pausa 210-380 ms antes de "su" en las tres tiradas;
  "sumar un número y su opuesto da cero", 0 ms.
- **Letra vocal (a, i) junto a otra vocal = sinalefa**, aunque haya coma
  en medio: "Como i es" suena "comoi"; "cualquier i, 'a' más" funde la
  'i' con la 'a'; "Por tanto, 'a'" se traga la 'a' (20-70 ms). Poner
  delante de la letra una palabra acabada en consonante ("cualquier i",
  "Así pues, 'a' más") y detrás un punto ("Esto vale para cualquier i.
  Por tanto, ..."). Fórmula definitiva de las conclusiones (V06 y V07): sin letra
  suelta, "Como esto es cierto para cualquier componente del vector, los
  dos vectores son iguales" / "..., 'a' más el vector nulo es a" ('a' tras
  coma, medida 200-220 ms); en inglés "Since this holds for any component
  of the vector, ...".
  Y la 'i' sola delante de una pausa larga (dos puntos) suena "ie" aunque
  dure 210 ms ("para cualquier i: así..."): mejor nombrar la cosa
  ("para cualquier componente:") y dejar la letra en pantalla.
  La duración de la 'i' se mide mejor con las marcas de palabra de Azure
  (`duration_milliseconds` y hueco hasta la siguiente) que con la
  envolvente, que la mezcla con la pausa del punto.
- **"para cualquier i." al final de frase** suena "cualquiera i" o "cualquier ei" aunque la 'i'
  dure 200 ms (Marcos, V06 y V07, 2026-10-15): repetir la tirada no lo arregla. Funcionan
  "sea cual sea i." (la elegida en V07), "para cualquier 'i'." y "sea cual sea el índice i.".
  No sustituirla por "en todas las posiciones": diría que el vector es constante.
- **Ollie: "And by property three/eight of the reals we can..."** pausa 220-270 ms
  entre "property" y el número en todas las tiradas (Marcos lo oyó en V06 y V07).
  Funciona "And property eight of the reals lets us drop the one." (0 ms; queda
  una pausa natural tras "of the reals"). Ya no queda ningún "by property N" en
  los vídeos en inglés.
- **Órdenes "n por m"** (V10, 2026-11-01): Tristan dijo "m por m" en "es de orden n por m" (la n
  delante de "por" se asimila a m), y la m final sonaba "meme". Funcionó entrecomillar las dos
  letras, "es de orden 'n' por 'm'", eligiendo de oído una de tres tiradas. Escribir así los órdenes
  desde el principio y que Marcos escuche las tomas: la duración de la letra no lo detecta.
  En inglés (V12, 2026-11-04), Ollie funde «'n' columns» en «ncolumns» (n de 120 ms en todas las tiradas, también
  con «and with»): decir «of order 'm' by 'n'» (n 240-280 ms; Marcos: «se entiende»). `tmp/parte_toma.py` parte una
  toma por palabras en dos entradas de caché para resintetizar solo una frase de un voiceover.
- **Final en suspenso** (V13, 2026-11-18): Marcos oyó dos frases que «parecían continuar» («...seleccionamos primero
  la columna.», «...ahora obtenemos una columna.»). Se mide con `tmp/f0_final.py CACHE N` (tono de la última palabra):
  las buenas bajan hasta ~70-80 Hz sin pico alto; las malas suben a 145-200 Hz en la tónica o acaban por encima de
  85 Hz. Tres o cuatro tiradas de dos o tres redacciones, mandar a Marcos las que cierran y que elija de oído; «antes»
  delante del verbo («donde antes obteníamos») dio la única toma sin pico.
- Las letras a final de frase ("las de a.") quedan en 110-150 ms en todas
  las tiradas: es la caída natural del final, no hace falta perseguirla.
- Cuando algo "suena raro", **medirlo**: `tmp/huecos.py` (silencio
  delante de cada palabra), `tmp/mide_cache.py` (duración de letras o
  palabras sobre las tomas reales de la caché), `tmp/tiradas.py` (N
  tiradas de una frase en `tmp/pruebas_azure/v06`; la primera, sin marca,
  tiene la misma clave que el render, así que se puede copiar a
  `lib/media/voiceovers` con su entrada de `cache.json` sin pagar otra
  vez). Probar 3-4 redacciones con tres tiradas cada una: distingue una
  toma mala (otra tirada lo arregla) de una frase mala (falla siempre).
- Tras sintetizar frases nuevas, pasar `tmp/pausas_raras.py CACHE [horas]`:
  lista los silencios >= 300 ms entre palabras sin puntuación. Los de
  enumeración ("..., y") son normales; uno de 500-700 ms antes de la
  última palabra ("sumemos | primero", "factor it | out") es el fallo
  que se oye: repetir la tirada y, si persiste, reformular. Si la toma
  buena es la primera tirada (sin marca), sustituye a la mala en la
  caché real con el mismo nombre y sin tocar el org.
- **Mover una marca sin pagar ni perder la toma aprobada**: la clave de
  la caché es el texto con marcas *y* el SSML, y quitar una marca deja
  sus espacios en el SSML, así que moverla cambia la clave y Azure
  sintetiza una toma nueva (distinta). Para conservar la buena: renderizar
  una vez (crea la entrada nueva), copiar en la entrada de la toma buena
  el `input_text` nuevo y el `ssml` nuevo (en `ssml` y en
  `input_data.ssml`) y dejarla en `cache.json` antes que la nueva (gana la
  primera coincidencia). Hecho en las conclusiones de V06 (2026-10-14). Script: `tmp/injerta_marca.py CACHE
  "inicio del texto" "<bookmark mark='x'/>"` (render, injerto, render). Ojo (2026-11-03): `cache.json` acumula
  una entrada repetida, con el mismo mp3, cada vez que un render reutiliza una toma (unas 7.000 entradas por
  idioma para 1.250 mp3), y tras un injerto queda además la toma sobrante con el mismo texto: la «buena» es la
  **primera en orden** con ese texto, nunca la más reciente. **Deduplicadas el 2026-11-03** con
  `tmp/dedup_cache.py CACHE --escribe` (es 7.015 → 1.268 entradas, 33 → 5,6 MB; en 7.575 → 1.259, 34 → 4,9 MB;
  copias en `tmp/cache_{es,en}_antes_dedup.json`, borradas el 2026-11-05; **repetida el 2026-11-05**: es 1.791 → 1.386, en 1.827 → 1.398, copias junto a cada caché en `cache.json.antes_dedup_20261105`; **y el 2026-12-07**: es 3.598 → 2.701, en 2.283 → 2.067, copias `cache.json.antes_dedup_20261207`; ese día se borraron también 15 copias `cache.json.antes_*` de vídeos publicados y las dedup anteriores; render de prueba de `L02_V03_E05_Resumen` en los dos idiomas sin ningún mp3 nuevo): conserva la primera entrada de cada `input_data` (la que gana
  la búsqueda) y la primera de cada mp3, comprueba que ninguna búsqueda cambia y que todo mp3 sigue con entrada.
  Repetirlo cuando la caché vuelva a crecer (sin renders en marcha); una prueba de render no debe crear mp3.
- **Una marca al principio del texto se dispara al final.** manim-voiceover
  interpola el tiempo de una marca en la posición 0 (antes de la primera
  palabra) y la manda al final del audio (aviso "TimeInterpolator received
  weird input"): `<bookmark mark='cc'/> Como esto es...` destacaba los
  extremos de la cadena cuando la frase ya había acabado. `concluye` de V06
  lo corrige (marca con `tracker.bookmark_distances[m] == 0` = ya, sin
  esperar); copiarla así en V07 y en cualquier función que espere una marca
  inicial. Comprobarlo siempre con una tira de fotogramas.
- **Toma cortada por Azure** (V07 en, 2026-10-17: "...the order of the f"): la última
  palabra llega con `duration_milliseconds` 0 y el mp3 acaba ~0,3 s después de su
  inicio, con la voz aún sonando. Ni el render ni el montaje la cortan; es la síntesis.
  `tmp/tomas_cortadas.py CACHE...` lista las candidatas (en una letra final, 0,2 s es
  normal; en una palabra larga, no). Se arregla repitiendo la tirada: la primera
  (misma clave) sustituye a la mala en la caché con el mismo nombre.
- **Palabras repetidas que no salen en las marcas** (V12, 2026-11-04): una tirada dijo «...de orden m por n. por n.
  Su transpuesta...»; la segunda «por n» no tenía marca de palabra y el recorte para escuchar empezaba en «Su», así que
  pasó. Los recortes para elegir de oído empiezan una frase antes, y antes de injertar una toma se mide la energía de los
  huecos entre marcas (voz donde no hay palabra = repetición). Si la repetición está entre silencios, se corta del mp3 y
  se desplazan las marcas posteriores.
- Varias sesiones pueden escribir a la vez en el mismo `cache.json`: no
  renderizar dos vídeos con Azure en paralelo en el mismo repo.

## Estilo de los vídeos (acordado 2026-10-11)

- Esqueleto fijo: portada, arranque que dice qué se va a ver (en una o dos frases; lo de vídeos
  anteriores se nombra solo donde se usa, no en el arranque: Marcos, 2026-11-02, V11), cuerpo, resumen con el resultado en pantalla, una frase que
  anuncie el siguiente vídeo, créditos. Menos de diez minutos.
- **Cada vídeo se sostiene solo** (Marcos, 2026-11-03, V11): quien llegue suelto desde una búsqueda debe poder
  seguirlo. Ningún objeto heredado de un vídeo anterior («la matriz B») aparece sin construirlo en pantalla y
  nombrarlo como si fuera nuevo («Tomemos una matriz A y formemos otra matriz B...»); lo que sí se puede recordar
  en una frase es una regla ya vista («en el vídeo anterior vimos que da igual el orden...»), porque la pantalla
  la escenifica. La notación del curso se enlaza en la descripción (`Comprobaciones.org`, pasada 6).
- **Título y cabeceras** (Marcos, 2026-10-19): la escena 1 lleva arriba el título del vídeo
  (`Title(TITULO)`, como en V05-V10) y cada escena siguiente una cabecera corta
  (`Tex(..., font_size=44).set_color(COLOR_TITULO).to_edge(UP)`), salvo donde la cabecera corte el
  hilo de una historia continua (V08: cena, cesta, PIB, sin cabeceras). Comprobarlo en cada vídeo nuevo.
- La voz manda y la animación acompaña (`tracker.duration`). Nada aparece
  en pantalla sin que la voz lo mencione; en pantalla van fórmulas y
  rótulos cortos, la explicación va en la narración. Para que algo
  aparezca justo cuando la voz lo nombra: `<bookmark mark='x'/>` en el
  texto y `self.wait_until_bookmark("x")` dentro del `with` (exacto con
  Azure, estimado con gTTS; `MiEscenaConVoz.voiceover` se encarga).
- Los dos puntos en la narración producen una pausa de medio segundo
  (`MiEscenaConVoz.voiceover` inserta un `<break>` SSML para Azure). Para
  una pausa breve en otro sitio, con Tristan HD, vale una coma o un
  `<break time="250ms"/>` (medido 2026-10-12: Tristan no se traga la
  palabra anterior; Álvaro sí la dejaba en 70 ms al 11 %). El subtítulo
  ignora el `<break>` y gTTS lo convierte en coma. Las palabras a final
  de frase suenan más flojas por naturaleza.
  Azure no acentúa los interrogativos indirectos (`qué`, `cómo`: "estudiar
  qué propiedades", "vimos cómo multiplicar"): mejor evitarlos ("estudiar
  las propiedades que...", "vimos una construcción que multiplica...").
  La letra `a` sola la puede leer como preposición ("Ponemos a en el
  eje"); entre comillas simples (`'a'`) se entona como letra. Qué forma
  conviene depende de la voz y se mide sobre el audio con
  `tmp/analiza_letras.py` (se le pasa la clase de la escena; sintetiza
  cada letra sin comillas, con comillas y con coma, y mide duración,
  volumen y silencios). Reglas medidas para Tristan HD (2026-10-12):
  casi siempre lee bien la 'a' sin comillas; comillas solo delante de
  "más" ("la suma, 'a' más b", "en 'a' más b", "Primero 'a' más b");
  nunca en `b` ni `c` ni en la 'a' preposición (las comillas la
  silencian); las comillas no llegan al subtítulo
  (`MiEscenaConVoz.voiceover` las quita en español). Con Álvaro las
  reglas eran otras (comillas delante de "más/y/es/en", 'a' tragada tras
  un `<break>`): no extrapolar entre voces. Pruebas rápidas de entonación: sintetizar frases con
  `AzureService.generate_from_text` en `tmp/` y escucharlas.
- Frases pensadas para la voz sintética: cortas, una idea por frase, sin
  giros locales, sin LaTeX leído ("R n", "alfa"); tratamiento de usted en
  español. La traducción es frase a frase dentro de `tr()`.
- Código de colores de la serie (chunk `Código de colores`): `COLOR_A`
  azul, `COLOR_B` naranja, `COLOR_C` verde, `COLOR_ESCALAR` amarillo
  (escalares, preguntas, tarjeta de pausa), `COLOR_RESULTADO` blanco,
  `COLOR_REGLA` teal (pasos que usan una propiedad de los reales),
  `COLOR_TITULO` azul.
- Las demostraciones cortas se proponen como ejercicio con
  `self.pausa_para_pensar(pista=..., pista_voz=...)`: tarjeta única en
  toda la serie, pausa, pista, pausa, y después la demostración paso a paso.
  La voz de la primera tarjeta dice **qué** hay que intentar
  (`invitacion_voz="Pause el vídeo e intente demostrar la propiedad
  conmutativa."`), no solo "inténtelo".
- **Demostraciones con panel de herramientas** (acordado con Marcos el
  2026-10-13 sobre V06; modelo: clase `Panel` y funciones `linea`,
  `coloca_cadena`, `paso`, `concluye` de `L01-V06-PropiedadesDeLaSumaDeVectores.org`):
  - Panel fijo arriba: definiciones a la izquierda (suma y producto por
    escalar siempre visibles; nulo y opuesto atenuados al 30 % hasta la
    escena en que entran en juego), propiedades de los reales a la
    derecha, en pequeño (28 pt). Enunciado sin numerar (el número va en la
    cabecera "Propiedad N: ...") centrado en el hueco entre los paneles y
    a media altura entre la cabecera y la cadena; la cadena debajo, en
    el centro, con las líneas de pasos con reales en `COLOR_REGLA`.
  - Pista = las piezas necesarias pasan a amarillo **y** se recuadran
    (el amarillo solo no se ve en baja resolución). Orden de cada paso:
    la voz nombra la regla, la pieza parpadea en el panel, se escribe la
    línea y entonces sube el contador (insignia: disco azul con el
    número, separado de la fórmula; nunca "×2" pegado, que parece un
    factor) con la campanita `lib/sonidos/campanita.wav`
    (`self.add_sound`). La conclusión dice la cuenta ("dos usos de la
    definición de suma y uno de la conmutativa"), no "dos definiciones",
    y **cada contador parpadea cuando la voz nombra su pieza**, con una marca
    delante de cada una, no los dos a la vez (Marcos, 2026-11-03, V11; aplicado
    también a V12). **Desde V14 la conclusión ya no enumera los usos** (Marcos,
    2026-11-20: los contadores ya están en pantalla y volver a contarlos en la voz se hace
    pesado): la cadena sigue subiendo cada contador con su insignia y campanita, y tras
    «...son iguales» se pasa a lo siguiente. La enumeración la conservan V06, V07, V11 y V12 (V13 ya no la tiene).
  - Al usar una definición del selector, la voz dice **en qué sentido**
    se reescribe (semilla de V01-V04; Marcos, 2026-10-14): "Por la
    definición de suma podemos distribuir el selector" (de izquierda a
    derecha) / "...podemos sacar el selector como factor común" (de
    derecha a izquierda);
    "Por la definición de producto (o de opuesto) podemos desplazar los
    paréntesis" (en los dos sentidos). Al presentar las definiciones, decir ya qué hace
    cada una: "la suma, que distribuye el selector, el producto por un
    escalar, que desplaza los paréntesis, ... y el opuesto, que también
    desplaza los paréntesis". Giro preferido por Marcos para **todos** los pasos,
    también los de los reales: "por [regla] podemos [acción]" ("Ya todo
    son números reales, así que podemos aplicar la asociativa"), más
    natural que "Regla: acción" o que nombrar la regla a secas. Que el alumno asocie selector distribuido ⇄ factorizable.
  - Pausas: dos en las dos primeras propiedades (intentar, pista,
    intentar), una en las siguientes (pista y pausa).
- **Cada expresión nace de la anterior** (Marcos, 2026-10-30; modelo: escena 2 de V11, entonces escena 5 de V10, y la
  técnica de V02). En las cadenas de igualdades y en las expresiones que se completan, se escribe
  la fórmula entera con `MathTex` y se trabaja con los índices de sus glifos (sacarlos con una
  imagen numerada): nada se mueve de sitio ni desaparece un instante. En cada paso, la parte que
  no cambia se copia (`TransformFromCopy`) mientras la voz nombra la regla, y la que cambia se
  transforma (un glifo en otro, o viajando de lado) en una marca `<bookmark>` cuando la voz
  describe el cambio. Lo que se quita (paréntesis, una transposición) simplemente no aparece. Variante
  (demostración de (Aᵀ)ᵀ = A en V11, entonces V10, funciones `copia_literal` y `transforma_copia`): al nombrar la
  regla se copia la expresión anterior tal cual, y sobre la copia desaparece lo que se quita mientras
  lo demás va a su sitio; útil cuando lo que se quita es justo lo que el paso enseña. Una
  expresión que se completa muestra primero unos glifos y después el resto, en su sitio. La
  sincronización fina se comprueba con Azure: con gTTS las marcas se estiman por caracteres.
- **«Los paréntesis», en plural** (Marcos, 2026-10-19): lo que se desplaza o se quita es la pareja,
  así que «podemos desplazar los paréntesis», «los paréntesis de la derecha», «sobran y podemos
  quitarlos». En singular, «el paréntesis de la derecha» parece el signo «)». V06 (publicado) conserva
  el singular.
- **Narración directa y mínima** (criterio de Marcos, 2026-10-14): cada
  frase dice una cosa y solo se dice lo que el vídeo va a usar. Fuera
  los apuntes laterales ("observe que reescalar por menos uno da el
  opuesto, pero no lo usaremos"), las justificaciones de lo que se
  admite ("estas propiedades no las demostramos: las admitimos"), los
  conectores de relleno ("Pero antes...", "Así que, para...") y las
  frases descolgadas de resumen ("distinga los tres tipos de cosas").
  Si dos frases consecutivas dicen lo mismo con distinto énfasis, una
  sobra. Modelo: "El vector nulo es el que tiene todas sus componentes
  nulas, y lo escribimos con un cero en negrita. Por ejemplo, el vector
  nulo de R2 tiene dos ceros, y el de R3 tiene tres. En las
  demostraciones usaremos que toda componente de un vector nulo es
  cero." Los ejemplos en pantalla se eligen para que se vean de un
  vistazo ((0, 1, 2) y su opuesto) y no se describen.
- **No volver a contar lo del vídeo anterior** (Marcos, 2026-10-30): lo ya contado en la serie
  solo se repite si hace falta recordarlo para entender el vídeo, y como recuerdo breve, no como
  algo nuevo (V10 repetía vector/matriz columna/matriz fila de V09; el selector por la izquierda
  ya estaba en V01). Comprobarlo con el guion del vídeo anterior (`Comprobaciones.org`).
- **«Este», no «un», para lo que está en pantalla** (Andrés, hermano de Marcos, 2026-11-03, V10): «lo hemos
  visto en un ejemplo» hacía buscar un ejemplo anterior; «en este ejemplo» señala el de la pantalla. Lo mismo
  con «esta matriz», «este vector»: el artículo indeterminado solo para lo que no se ve.
- **Discurso natural, no lectura de puntos** (Marcos, 2026-10-14): frases
  completas y enlazadas, como hablaría un profesor. Nada de titulares
  sueltos ("Definición de suma.", "La componente i-ésima del lado
  izquierdo.", "Las piezas que necesita: ...", "Tres usos de ..."):
  "Por la definición de suma podemos distribuir el selector", "Empezamos
  por la componente i-ésima del lado izquierdo", "Para demostrarla
  necesitará ...", "Hemos usado tres veces la definición de producto ...".
  Directo no significa telegráfico.
- **«Demostrar» frente a «comprobar»** (criterio del libro desde el 2026-11-14, recuadro de la Sección 1.4.5;
  sustituye al del 2026-11-02, que nació en V11): una regla que se deduce de las definiciones se *demuestra*,
  aunque la deducción sea breve y aunque sea una regla de reescritura (i|Aᵀ|j = j|A|i, el escalar a la derecha).
  Las definiciones y los convenios de notación no se demuestran. *Comprobar* es verificar una igualdad en un
  caso concreto, y eso no la demuestra para todos. Vale para los guiones y fichas nuevos; V11 (publicado) dice
  «Por tanto...» en la voz; su descripción en YouTube pasó a «demostramos la regla» / «we prove» el 2026-11-15.
  V15 la demuestra con una cadena breve con rótulos, sin panel ni tarjeta (tres pasos, vídeo corto).
- **Igualdad «columna a columna» y «componente a componente», nunca «las mismas componentes»** (Marcos, 2026-11-03, V12):
  «dos matrices son iguales cuando tienen las mismas componentes» es falso como está dicho (como conjunto, [1 0] y [0 1]
  tienen las mismas componentes). Decir «son iguales si lo son columna a columna» / «si lo son componente a componente»,
  y con la misma fórmula cada vez que se use la igualdad (criterio, cadena, conclusión de una demostración); en inglés
  «equal column by column» / «component by component». Lo mismo para vectores: «iguales componente a componente».
- **Las componentes de un vector en las definiciones de `Ab` y de `a·b`, con subíndice** (Marcos, 2026-12-05 por la
  tarde, L02-V06): `Ab = A|1 b_1 + ⋯ + A|n b_n` (sin paréntesis desde esa noche) y `x·y = x_1y_1 + ⋯ + x_ny_n`, como el libro. Esa mañana se probó el
  selector (`(b|1)`, para enlazar con L02-V01, que escribe `(a|i)(b|i)`) y se descartó al verlo en la demostración de
  L02-V06: demasiados paréntesis; colorear el selector `i|` y su operando tampoco lo arregló. El selector se mantiene
  donde la cadena lo necesita (L02-V02: la definición del producto por un escalar actúa sobre `(λx)|i`). En las cadenas
  con paréntesis anidados, los de dentro con estrella de nacal (tamaño normal), los de fuera `\big`, y `\Big` solo para
  los que encierran una suma entera (primer paso de L02-V06).
- **Criterio de escritura de las demostraciones** (decidido por Marcos en la sesión del libro el 2026-12-06; Sección 1.6 y
  Apéndice B del libro, `../coordinacion/para-los-videos/respuesta-criterio-de-escritura-de-las-demostraciones-desde-el-libro.md`):
  (1) Lección 1, todos los paréntesis y una propiedad por paso. (2) Desde la Lección 2 se omiten los paréntesis cuya posición
  no cambia el resultado por una regla **ya demostrada** (`λx_1z_1`, `i|A|1 b_1`); omitirlos no es un paso. (3) Se mantienen
  cuando el paso aplica una regla que conviene ver, cuando separan grupos de sumandos y cuando sin ellos se lee mal
  (`(A|j)1`, `a_1(1|B)`). (4) Subíndice para la componente de un vector con nombre (`x_i`), selector cuando el vector es una
  expresión (`(λx)|i`, `(i|A)|1`); pasar de uno a otro no es un paso. (5) Definiciones y reglas de reescritura, una por
  paso; propiedades de los reales, varias en un paso si se nombran. (6) Una expresión no se escribe sin paréntesis antes de
  demostrar su regla: en la Lección 2, `i|(Ab)` y `A(B|j)`; en los vídeos de la Lección 3, al demostrar cada regla la voz dice
  que desde ahí se escribe sin paréntesis (tabla en el Apéndice B). `Ab = A|1 b_1 + ⋯ + A|n b_n`. (7) El símbolo de transposición y el exponente −1 afectan solo
  a la letra sobre la que están escritos, como el exponente de un número (aviso del libro del 2026-12-06, Secciones 1.4.5 y 5.1; la 3.2 ya no dice que `ABᵀ` sea ambigua: la transposición afecta solo a **B**, y para transponer el producto, `(AB)ᵀ`):
  `AᵀA`, `S⁻¹AS`, `AA⁻¹` sin paréntesis; para transponer una expresión, entre paréntesis, `(Aᵀ)ᵀ`; y desde el aviso del
  2026-12-07 (`aviso-transpuesta-e-inversa-de-un-producto-sin-parentesis-desde-el-libro.md`) también los enunciados van sin paréntesis en el segundo miembro: `(AB)ᵀ = BᵀAᵀ`, `(AB)⁻¹ = B⁻¹A⁻¹` (Introducción, Proposiciones 3.2.3, 5.1.2 y 5.1.3, Apéndice B.3). La Sección 1.6 pone ahora `λ(i|A)` como ejemplo de paréntesis que se mantienen y añade que estos criterios «son una guía y no una norma». En español, **«asociativo
  respecto al producto por un escalar»** en los vídeos nuevos (el libro dice «respecto a»; L01-V14, publicado, dice «con», y en inglés «with» también en la escena 5; la V15 que se publicó el 2026-12-06 ya dice «respecto a»).
- **La condición de órdenes se dice una vez** (Marcos, 2026-12-03, L02-V04): la voz dice la condición para que una
  operación exista («tantas columnas como componentes tiene el vector») cuando *define* la operación; en los usos
  posteriores, en ese vídeo y en los siguientes, no se repite en la voz: se escribe en pantalla junto a la fórmula
  («I de orden n», `a ∈ ℝⁿ`, legible). Para pasar del ejemplo a lo general, enunciar la regla sin cuantificador y **sin «En general»** (Marcos, 2026-12-12, L02-V10: si es cierto siempre, sobra;
  «La matriz identidad por un vector da ese mismo vector»; L02-V06 lo quitó el 2026-12-09 y L02-V05 el 2026-12-12): al hablar del producto ya se supone que existe. Ni «con
  cualquier vector» ni «siempre», que piden la condición otra vez.
- **No leer en voz alta lo que ya está en pantalla.** La voz describe o
  nombra ("la propiedad conmutativa: el orden de los sumandos no altera
  la suma", "definición de suma", "este vector y su opuesto"), no recita
  la fórmula ("a más b es igual a b más a", "la componente i-ésima de a
  más la componente i-ésima de b"). Leerlo alarga el vídeo y aburre.
  Sin preguntas en la voz (Azure las entona mal): la pregunta va en
  pantalla y la voz la parafrasea en afirmativo. Las observaciones
  generales van en el resumen final, no intercaladas en una demostración.
- **Nada que ya no toca puede verse ni un instante** (Marcos, 2026-11-02, V11: al volver de 3|A|3 a
  i|A|i asomaba 1|A|1). Causa: `Transform`/`ReplacementTransform(x, y)` deforma los puntos de `x`
  hacia `y`, así que `x` deja de ser lo que era; si después se usa `x` como destino de otro
  `Transform`, se anima hacia su forma deformada. Regla: un objeto que ya fue *origen* de una
  transformación no vuelve a ser *destino*; para volver a una forma anterior, transformar hacia una
  copia hecha al crearla (`a_ii_fin = a_ii.copy()` antes de cualquier animación). Comprobar cada
  transformación encadenada con una tira de fotogramas recortada a la fórmula (2-3 fps).
  Qué animación elegir (comparadas el 2026-11-02 en la diagonal de V11):
  - `ReplacementTransform`: se ven glifos a medio deformar ("2" volviéndose "3") y deja inservible
    el origen. Solo cuando se quiere *ver* un glifo convertirse en otro o viajar a su sitio.
  - `TransformMatchingTex`: deja quietas las partes comunes, pero exige partir la fórmula en
    trozos y eso **cambia el espaciado** de las macros nacal (`i | A | i` en vez de `i|A|i`). No usar
    con fórmulas nacal.
  - **Lo preferido** para cambiar parte de una fórmula: una `MathTex` entera por estado, alineadas
    por un glifo común, y `FadeTransform` solo de los glifos que cambian (índices de la imagen
    numerada); después `self.remove(actual, *actual[0]); self.add(nuevo)`. Conserva la composición
    del libro, lo común no se mueve y no deforma nada (V12, escena 2; entonces V11).
- **La pantalla acompaña cada palabra de la narración** (Marcos, 2026-11-03; modelo: V10 escena 2 y V11
  escena 2, retocadas ese día, cuando eran V09 escena 7 y V10 escena 2). Al escribir cada frase:
  1. Cada cosa que la voz nombra se señala en su palabra: marca justo delante del sintagma («una fila de la
     transpuesta», «los índices de la fila», «el siete») y resaltado sostenido con el color de la serie (fila
     amarillo, columna verde), que dura hasta la siguiente cosa nombrada o 0,8 s. Cambio de color y tamaño
     inmediato (0,25 s), no `Indicate`, que llega tarde.
  2. Cada acción que la voz dice se anima en su verbo («podemos quitar los paréntesis», «desplazar»,
     «seleccionar primero»): la transformación arranca en esa marca, no al empezar la frase. Al empezar la
     frase solo aparece el rótulo de la regla.
  3. Cada regla que se recuerda se escenifica, no solo se nombra: «da igual el orden de selección» = los
     paréntesis de los dos lados viajan a la otra colocación y vuelven (`Transform` con
     `there_and_back_with_pause`, 2 s); «vectores iguales, mismas componentes» = los dos selectores aparecen a
     la vez. Misma animación que cuando se enseñó la regla, para que se reconozca.
  4. La pantalla se ordena como la frase: lo que la fórmula pone a la izquierda está a la izquierda arriba
     (V10: Aᵀ bajo (Aᵀ)|i y A bajo i|A).
  4b. Cuando la voz nombra alternativas («primero la fila o la columna»), la pantalla enseña cada una en su
     palabra: se mueve solo la expresión que no la muestra ya, y la que ya la muestra se queda quieta
     (V10 resumen, 2026-11-03: con las dos expresiones viajando a la vez, la de la izquierda enseñaba «columna
     primero» justo cuando la voz decía «la fila»). Si la voz no nombra alternativas sino la regla («da igual el
     orden de los selectores»), sí pueden viajar los dos lados (V11, escena 2).
  5. Mover una marca o añadirla no obliga a resintetizar: injertar el `input_text` y el `ssml` nuevos en la
     entrada de la toma buena (véase «Mover una marca sin pagar»). Comprobar cada frase con marcas con una
     tira de fotogramas a 3-4 fps recortada a la fórmula.
- Nada aparece en pantalla y luego se recoloca: cada elemento se crea ya
  en su posición final (los `set_x`/`arrange` antes de la primera
  animación que lo muestre).
- Legible en un móvil: fórmulas con `font_size` >= 40 en 1080p, márgenes,
  no más de un bloque de texto y una fórmula grande a la vez.
- **Primero un ejemplo, después lo simbólico** (Marcos, 2026-11-02, V11): el curso es para principiantes
  con poca experiencia matemática y la notación sola no basta. Cada escena que define, enuncia o
  demuestra algo empieza con un ejemplo numérico en pantalla (V11: S = Sᵀ antes de A = Aᵀ ⇒ a_ij = a_ji;
  una D diagonal transpuesta antes del ejercicio).
- Decir explícitamente cuándo una escena ilustra y cuándo demuestra.
- Música solo de entrada y salida (lo hace `montaje`); silencio durante
  el contenido y en las pausas para pensar.
- Subir a YouTube con `lib/subir_youtube.py` y una ficha TOML por vídeo
  en `fichas/` (título, descripción con capítulos, etiquetas, lista,
  mp4 y srt de cada idioma; modelo: `fichas/L01_V05.toml`). Modos:
  `subir` (mp4 + todo) y `actualizar --id` (metadatos, subtítulos y lista
  sobre un vídeo subido a mano). Credenciales OAuth en
  `lib/client_secret_youtube.json` y `lib/token_youtube.json`
  (ignorados). Los capítulos salen de los "empieza en" del `montaje`.
  Título (formato desde el 2026-11-02, `Comprobaciones.org` pasada 6): "Tema del vídeo | Álgebra lineal 1.9" /
  "Topic | Linear algebra 1.9", menos de 60 caracteres; **V05-V08 retitulados el 2026-11-03** con `actualizar`
  (título antiguo comentado en la ficha), con la descripción completa (anterior/siguiente, lista, notación con enlace
  a V01, música, licencia, fuentes) y miniatura; **V01-V04 también, el mismo día**, con fichas nuevas
  (`fichas/L01_V01.toml`...; sin `subtitulos`: los suyos, de 2026-10-13, no se tocan) y `actualizar --solo-metadatos`
  (metadatos anteriores en `tmp/metadatos_V01-V04_antes.txt`; capítulos los de la descripción anterior; «Zeta» suena en
  los cuatro en español y en V03-V04 en inglés, no en V01-V02 en). Las fichas inglesas enlazan desde el 2026-12-17 a la edición inglesa del libro
  (`libro-en.pdf`, lecciones 1 a 10, mismas anclas que `libro.pdf`; las lecciones 11 en adelante, a `libro.pdf` con «(the book is in Spanish)»). Al borrar y volver a subir subtítulos, YouTube tarda unos segundos
  en liberar la pista (409 `captionExists`): el script reintenta. Resumen de una línea, ordinal del vídeo,
  capítulos, enlace a la sección del libro y a los notebooks; categoría
  Educación; listas «Curso de Álgebra Lineal» (es) y «Linear Algebra
  Course» (en), por título en la ficha; la lista antigua «Álgebra Lineal»
  (confinamiento) se deja como está hasta rehacer los determinantes.
  Licencia: `actualizar` conserva la que tenga el vídeo (estándar de YouTube; la CC BY-SA 4.0 va en la
  descripción y los créditos, `Comprobaciones.org` 6a).
  `actualizar ... --solo-metadatos` (desde el 2026-11-03) pone título, descripción, etiquetas, idioma y lista sin
  tocar subtítulos ni miniatura: usarlo para añadir cada semana el «Siguiente vídeo» al anterior (el modo completo
  borra y resube la pista de subtítulos y el vídeo puede quedarse un rato sin ella) y siempre en V01-V04.
- **Miniaturas** (plantilla elegida por Marcos el 2026-11-03, variante F): `lib/miniatura.py` (cabecera
  documentada) genera `miniaturas/<clave>_<idioma>.png` (van a git) con el número en un disco, el título
  corto de la ficha (`titulo_miniatura`), «Álgebra lineal» debajo y un dibujo del vídeo (`MOTIVOS`):
  `cd lib && ~/.venvs/manim/bin/python miniatura.py L01_V12`. La ficha la cita con `miniatura = "..."` en
  cada idioma y `subir`/`actualizar` la envían; `subir_youtube.py miniatura ID FICHERO.png` pone solo la
  miniatura (V01-V04, sin ficha). Para un vídeo nuevo: añadir su motivo, generar y mirar a 320 px de ancho. Idioma de un vistazo (Marcos, 2026-11-05): en español disco claro con número oscuro, en inglés disco y franja `BLUE_E` con número blanco, y «(Esp)» / «(Eng)» tras el nombre de la asignatura (`COLORES_IDIOMA`, `ETIQUETA_IDIOMA`); las 24 regeneradas y las 19 de los vídeos ya subidos (V01-V09 es/en, V10 es) puestas en YouTube ese día con `subir_youtube.py miniatura` (50 unidades de cuota cada una).

- **Reglas de los repasos de noviembre y diciembre** (sacadas de la crónica, que está en `Historial.md` con el vídeo
  y la fecha de cada una). Pantalla:
  - Una definición o un enunciado que la voz lee se señala pieza a pieza, cada una en su palabra.
  - Cuando lo que no cambia, solo, se leería como una igualdad falsa durante un preámbulo («= ( A )»), baja atenuado y
    sin el igual, y el igual aparece cuando llega lo que el paso mueve (`nace(..., tenue=True)`).
  - Cuando una frase resume dos resultados, los dos están en pantalla y se señalan en su palabra. Tras resaltar un
    resultado, un respiro antes de resaltar el siguiente.
  - Al resumir una línea de la cadena antes del paso siguiente, se señalan solo los símbolos que pasan a la línea
    siguiente.
  - **Una indicación dura lo que la voz tarda en hablar de la cosa** (Marcos, 2026-12-14, L02-V06): la pieza del panel
    que un paso usa queda señalada (amarilla y algo mayor) desde que la voz la nombra hasta que acaba la frase, no un
    parpadeo al empezar; y no se señala antes de usarla. Modelo: `paso(..., nombra=marca)` y `Panel.sostiene`/`suelta` de
    `L02-V06-ComponentesDeAb.org`; aplicarlo a L02-V07, V08 y V10 cuando se toquen, y comprobarlo en cada auditoría.
  - **En una demostración, primero se oye y después se ve** (Andrés y Marcos, 2026-12-29, P00): cada paso es una locución
    propia; mientras la voz lo dice, solo se enciende el nombre del paso o la pieza del panel (lo que ya está en pantalla);
    la línea nueva nace cuando la frase ha acabado, y hay medio segundo de respiro antes del paso siguiente. Ver nacer la
    línea mientras la voz la explica bloquea la atención de quien ve el vídeo por primera vez (quien lo ha hecho no lo nota:
    ya sabe lo que viene). Sustituye, para las líneas de una cadena, a «la transformación arranca en el verbo». Señalar algo
    que ya está en pantalla sigue yendo en su palabra. Modelo: `paso_oido` de `P00-LaNotacion.org`. Aplicarlo a los vídeos
    del curso que no estén publicados cuando se toquen, y a todos los nuevos.
  - **En una demostración, cada paso copia la expresión anterior y el cambio ocurre sobre la copia** (Marcos, 2026-12-29,
    P00): la línea anterior baja tal cual, con lo que va a moverse en amarillo, y sobre esa copia se desplazan, se duplican
    o desaparecen los símbolos. Lo que se desplaza viaja en arco, por encima de la línea, para no pisar a los demás símbolos
    (arco calculado según la distancia: `_arco`). Modelo: `baja_y_transforma` y `baja_y_desplaza` de `P00-LaNotacion.org`.
  - Al acabar una cadena, se señalan sus dos extremos (no un lado del enunciado) y la voz concluye sin pausa; el
    enunciado se destaca en la palabra que lo nombra.
  - En toda cadena las letras llevan color desde la primera versión, el mismo en todas las fórmulas del vídeo.
  - **Una fila o una columna de una matriz se señala con una franja translúcida que la recorre** (Marcos, 2026-12-19,
    L02-V09; `franja_fila`, `franja_columna`, `recorre`, como en L01-V10 y V11), no haciendo crecer sus componentes: la
    franja tiene orientación y se ve si se habla de filas o de columnas. Un recuadro alrededor de la fila también vale.
  - **Lo que se señala junto a algo amarillo no se pone amarillo** (Marcos, 2026-12-19, L02-V09: los vectores de las
    filas, señalados en amarillo, dejaban de distinguirse de sus coeficientes): crece con su color y lo amarillo de al
    lado se atenúa mientras tanto (`destaca(escena, mobs, atenua=...)` de `L02-V09-VectorPorMatriz.org`). Nunca todo
    amarillo a la vez: el destacado deja de funcionar.
  - Un resultado que se enuncia en otra forma (el escalar a la izquierda) se deriva en pantalla paso a paso, una frase
    por paso.
  - Antes de una cadena cuyo resultado no se ha enunciado, un preámbulo dice qué se va a ver, con el resultado en
    pantalla.
  - Si la pista ya está en pantalla, la tarjeta de pausa no la repite ni añade la segunda pausa.
  - El selector aparece donde actúa la definición y, en la misma línea, se funde en subíndice (`funde`, L02-V02).
  - En una demostración con escalares, el escalar se escribe a la derecha cuando así basta desplazar los paréntesis.

  Narración:
  - Entre escenas, 1,2-1,5 s de silencio, no más.
  - No anunciar una demostración si lo que viene es otro ejemplo.
  - Decir siempre de qué producto por un escalar se habla: de un vector o de una matriz.
  - «Los mismos pasos» solo si usan las mismas propiedades; si no, «parecidos».
  - «Desplazar los paréntesis» solo cuando nada más cambia de sitio; si el escalar cruza al selector o a la matriz, «el
    escalar y el selector intercambian sus posiciones» o «podemos sacar el escalar».
  - Las propiedades de la linealidad se nombran: «distributivo respecto a la suma» y «asociativo respecto al producto
    por un escalar» (Marcos, 2026-12-12, L02-V10), no «podemos sacar el escalar» al enunciarlas ni al citarlas en un
    paso («Por la propiedad asociativa, el escalar pasa delante del producto»). Las piezas del panel, sin paréntesis
    que el criterio de escritura no pida (`i|I = I|i`). Si el panel ya presenta las propiedades, los pasos las citan
    en pocas palabras, y con tres o más piezas la voz no las recita una a una.
  - El paso que reescribe con el selector se nombra «la propiedad distributiva/asociativa del selector», y puede decirse
    de qué definición sale (desde el 2026-12-09; L02-V02, publicado, nombra la definición).
  - Con varios objetos en pantalla, ni «el vector», ni «los datos», ni «este producto» a secas: se nombran por su letra
    o por lo que son («el vector de pesos», «las notas de los exámenes»). Sin «cualesquiera» si hay una condición; la
    voz no dice un resultado que la pantalla ya enseña; antes de una demostración se nombra la propiedad concreta.
  - Desde L02-V08 las demostraciones no acaban con «Hemos llegado a la misma componente... Como esto es cierto para
    cualquier componente...», pero sí con la frase que dice lo demostrado («Así pues, ...»). Un ejemplo ya visto (la
    cena de Omega) solo se repite si aporta algo nuevo.
  - Una frase nominal corta con «Ahora, ...» no cierra: empezar con verbo («Veamos ahora...»).
  - En una frase con verbo elidido («y los pesos en un vector») no escribir la coma: Tristan pausa en ella.
  - Una letra entre comas («el vector, a, tiene») deja 360 ms de pausa delante: «el vector 'a' por».
  - No escribir «por eso» si invierte la causa (resumen de V15 es).
  - «Múltiplo» se puede usar.
  - Una pregunta directa corta, sola en su locución, puede funcionar con Tristan: medirla (debe subir al final) y que
    Marcos la elija de oído.

  Medidas y herramientas:
  - Un énfasis raro se mide con el tono máximo de cada palabra (marcas de Azure): se oyen picos de 200 Hz o más en
    palabras que no lo piden (`tmp/mide_tomas.py`: finales, picos y pausas de las últimas N tomas; `tmp/f0_de.py`).
    Un acento mal puesto («véctor»): energía y tono de las dos mitades de la palabra.
  - `tmp/tiradas_reales.py` sintetiza las tiradas directamente en la caché real (se elige poniendo la marca en el org);
    quitar antes las frases repetidas de la lista. `tmp/injerta_local.py` injerta marcas sin sintetizar. Al partir una
    toma (`tmp/parte_toma.py`), buscar la entrada por su texto exacto.

## Reglas

- **Copias de lo no versionado** (acordado con Marcos el 2026-10-30). `lib/media` de los dos
  idiomas y los mp4/srt finales no van a git; se protegen solo en el Synology. Tras publicar un
  vídeo en los dos idiomas:
  - **Borrar** sus renders, que se regeneran: `lib/media/videos/<fichero>/`, y `Tex` e `images`
    (en total eran 3,6 GB entre los dos idiomas el 2026-10-30).
  - **Conservar** su caché de voz (`lib/media/voiceovers`, las entradas de `cache.json` y sus
    mp3: ~250 MB por idioma para toda la serie) y el mp4 y el srt finales (YouTube solo devuelve
    una versión recomprimida). La caché es lo único que no se regenera igual: Azure no repite la
    misma toma, y algunas se eligieron entre varias tiradas. Sirve para retocar un vídeo publicado
    sin volver a revisar el audio (V07 se retocó tras aprobarse).
  - Copia extra opcional en el OneDrive de la UCM (decisión de Marcos), sobre todo de las cachés de
    voz mientras los vídeos están en producción.

- **Erratas y mejoras del libro** (Marcos, 2026-11-01): todo lo que se detecte en el libro al
  preparar un vídeo (huecos en demostraciones, notación usada antes de justificarla, erratas) se
  apunta como `TODO` en `../CursoDeAlgebraLineal-SRC/PendientesDesdeLosVideos.org`, con el vídeo,
  las líneas del `.tex` y la solución que se usó en el vídeo. No se corrige el libro: Marcos lo hará
  al acabar los vídeos de la lección 1.
- No hacer commit ni push sin que Marcos lo pida. Los `.mp4`, `media/`,
  `tmp/` y `music/` están ignorados y así deben seguir.
- Los descartes se guardan en `descartes/ZZ_Basura_*.org`, no se borran.
- Español primero para la revisión pedagógica; el inglés se genera del
  mismo org (objetivo: una sola fuente bilingüe).

## Calendario de publicación en YouTube (acordado con Marcos el 2026-10-18)

Un vídeo por semana: español el **jueves a las 15:00** (Madrid; antes 18:00, cambiado por Marcos el
2026-10-19) e inglés el **sábado a las 15:00**. Se mantienen dos o tres vídeos de reserva. **No subir nada (ni en privado) hasta que Marcos dé
el último repaso** a cada vídeo, unos días después de aprobarlo.

| Vídeo   | Título                                  | Español       | Inglés        |
|---------+-----------------------------------------+---------------+---------------|
| L01-V01 | Vectores                                | `HWaQrbSc8WA` | `9Je758iM6Dc` |
| L01-V02 | Suma de vectores                        | `LvcerzXX3IM` | `k-eMu1gxLRE` |
| L01-V03 | Interpretación geométrica de la suma    | `kSgd-davYhw` | `yrwrxVB9uto` |
| L01-V04 | Multiplicar un vector por un escalar    | `SG4ZwRAIQLY` | `SHu1-X0MWk0` |
| L01-V05 | Los reales con regla y compás           | `nfftYHyi0hU` | `gAWXJVMWO7M` |
| L01-V06 | Propiedades de la suma de vectores      | `Hrkks90PbVE` | `WudpCJUYBiA` |
| L01-V07 | Propiedades del producto por escalares  | `GOqglYkmOiA` | `cNfCZMC8QcM` |
| L01-V08 | Los vectores como datos                 | `w62nh5CvJtM` | `C2QvSW4yX-Y` |
| L01-V09 | Matrices                                | `9w6gEv3XrTc` | `t40aDUbc1oE` |
| L01-V10 | Filas, columnas y componentes           | `gpVJnl4nAdU` | `LTM7l1w0yY4` |
| L01-V11 | La transposición                        | `P6B-AIrPugs` | `MVSR4d0SwNc` |
| L01-V12 | Tipos de matrices                       | `zKef0mF4YHQ` | `OqIOSLtdpyo` |
| L01-V13 | Operaciones con matrices                | `njXt9S3kfWU` | `dgQOm-e1StY` |
| L01-V14 | Fila a fila y transposición             | `FsV2U01RHmM` | `qB6fE-WuoAU` |
| L01-V15 | El escalar a la derecha                 | `Kpxu5AfbA40` | `k-xW1ubd06Y` |
| L02-V01 | El producto punto                       | `PQo3GPQ1TPc` | `gcULJkUWARo` |
| L02-V02 | Linealidad del producto punto           | `7ny6z_KdxXQ` | `E8wsvGDd7ew` |
| L02-V03 | Combinaciones lineales                  | `XNrTCQzW8II` | `uE6J6nSSqBc` |
| L02-V04 | Rectas y planos                         | `zO7zypxwjNc` | `T81VVs6soM8` |
| L02-V05 | Matriz por vector                       | `oeXxoVnB-Ek` | `An-S6JNwAzc` |
| L02-V06 | Matriz por vector, por componentes      | `og6u2dYrXIU` | `mPPrWHpCwcQ` |
| L02-V07 | Matriz por vector: lineal en el vector  | `8QCGzqQpk7Y` |               |

Ids sacados de las fichas (`youtube = ...` en cada idioma), que son la referencia. L01-V14 es y L01-V15 es/en se
sustituyeron el 2026-12-06 (ids antiguos `Y1Fgr43z_cw`, `TzMJx2767EI`, `4pREKEpa7Qc`, ahora en la lista de sustituidos).
Al publicar un vídeo, añadir aquí su fila (o su id inglés) y el detalle de la subida en `Historial.md`.

Desde el 2026-11-03 todos los vídeos publicados (V01-V08) llevan la miniatura de la serie, el título
«Tema | Álgebra lineal 1.N» y la descripción completa; todos tienen ficha. V09 es publicado el 2026-11-03 y enlazado desde V08 es; al subir V09 en, lo mismo en la sección `[en]` de V08
(`actualizar --solo-metadatos`) y su enlace inglés en `README.org`/`index.html`. En cada subida, mismo patrón con el anterior.

**Recordatorio:** al empezar cada sesión, mirar la fecha. Si quedan tres días o menos para la
próxima publicación y ese vídeo no está subido, recordárselo a Marcos antes de nada.
Subida: `lib/subir_youtube.py subir FICHA IDIOMA` (mp4, metadatos, subtítulos y lista de una vez).
Pese al aviso del script, la API publica en **público** (V05 y V07 es, 2026-10-22): no programa, así que
se lanza a la hora de publicar. El token caduca cada semana: si da `invalid_grant`, apartar
`lib/token_youtube.json` y repetir; se abre el navegador para autorizar. La pantalla final, en Studio.
Después se apunta el id en la ficha y se añaden la entrada de `README.org`/`index.html` y el html del org.
**Inserción en otras webs** (2026-11-16): `videos.update` con `part=status` pone a `False` lo que no se envía, y cada `actualizar`
dejaba el vídeo sin poder insertarse (los Notebooks en Binder mostraban «El propietario ha inhabilitado su reproducción en otros sitios
web»). `cuerpo()` envía ya `embeddable` y `publicStatsViewable` a `True`; V01-V11 corregidos ese día. Las descripciones enlazan desde
entonces al Notebook de la sección con Binder (V01 → 1.1, V02-V08 → 1.2, V09-V12 → 1.4, V13-V15 → 1.5) y, debajo, a la web de los Notebooks (`mbujosab.github.io/nacal-Jupyter-Notebooks/`; hasta el 2026-11-24, al
repositorio). Reglas de enlaces entre repositorios: sección final de `../coordinacion/coordinacion-entre-repositorios.md`.
**Y se avisa a los Notebooks** (desde el 2026-11-21, a petición suya): fecha e identificadores de los dos idiomas, al final de
`../coordinacion/para-los-notebooks/encargo-desde-los-videos.md` (se crea si no existe; hasta el 2026-11-27 estaba en la raíz de su
repositorio), **sin hacer commit**: lo hace la sesión de los Notebooks cuando ha enlazado el vídeo. No anotarlo en
`encargo-desde-los-notebooks.md` de nuestra subcarpeta: allí su aviso automático no salta (V12 es estuvo cuatro días sin enlazar). Sitios previstos: V12 en «Tipos de matrices» del Notebook 1.4; en el 1.5, V13 en «Suma
de matrices y producto por un escalar», V14 en «Operaciones fila a fila» y V15 en un apartado nuevo sobre la Sección 1.6; si cambia la
partición V14/V15, avisarles. En inglés, «Lección N» es *Lecture N* (vocabulario del libro): las descripciones dicen «first lecture».
Al publicar un vídeo, actualizar esta tabla.
**Tarjetas** (2026-11-24): la API de YouTube no permite tarjetas ni pantallas finales; se ponen en Studio, a mano o con Claude in
Chrome (`/chrome` en la sesión; probado con éxito ese día). Primeras tarjetas: V13 es, 3:02 → V06 es («Propiedades de la suma» /
«Demostraciones: vídeo 1.6») y 5:24 → V07 es («Propiedades del producto» / «Demostraciones: vídeo 1.7»). En el editor, el tiempo
es **minutos:segundos:fotogramas** (escribir «3:02:00», no «0:03:02», que da 3 s); mensaje y teaser, 30 caracteres como mucho.
Criterio: una tarjeta donde la voz se apoya en un vídeo anterior, buscando el minuto en el `.srt` (V01-V04 no lo tienen: transcripción
de la página pública del vídeo). **Registro de todas las tarjetas en `Tarjetas.org`** (Marcos, 2026-11-24): apuntar cada una al guardarla.
Se van poniendo en orden desde V02 (V02-V13 es/en hechas el 2026-11-24; V13 espera a V14 para la tarjeta y la pantalla final al siguiente). Además, en cada vídeo, una tarjeta al **siguiente** donde la voz lo anuncia («En el próximo vídeo...», teaser «Siguiente: vídeo 1.N» / «Next: video 1.N») y una **pantalla final** con el vídeo siguiente, la lista del curso y suscribirse; **ningún elemento empieza antes de que la imagen pase a los créditos** (Marcos: no tapar fórmulas ni la voz final; mirar la vista previa en ese segundo, la hora de la ficha es aproximada). **Al publicar un vídeo**, añadirlo a la pantalla final del anterior y poner en este la tarjeta hacia atrás si la voz se apoya en uno anterior.


## Pendiente

Estado a 2026-12-10. El detalle de cada vídeo (versiones, tomas, copias de la caché, tiempos) está en `Historial.md`;
consultarlo antes de retocar un vídeo. Al terminar una tanda, el detalle va allí y aquí solo el estado.

- **Producto matriz-vector en inglés: «by», no «and»** (Marcos, 2026-12-14, como la tabla de vocabulario, filas 130 y
  146): «the product of a matrix by a vector», «the product of a vector by a matrix», también con «the» y «this»; cambiado
  en los `tr()` de L02-V04 a V10 y P00. El producto punto sigue con «and» («the dot product of a row ... and the vector»).
- **L02-V05**: auditoría 5 aplicada y escucha de Marcos hecha (2026-12-11); el 2026-12-12 se quitó «En general» de los
  dos enunciados de la escena 5 (480p vuelto a montar); el 2026-12-13, auditoría 6 (lista para el HD) con H2 y H3 aplicados (marcas injertadas, sin tomas nuevas; Marcos escuchó el primer enunciado y vio el 480p ese día: bien). **Español cerrado**, a falta del HD. El HD, Marcos ha pedido no
  renderizarlo todavía. **Inglés (2026-12-14)**: guion revisado (ocho arreglos), Azure 480p
  (`../videoMath2/L02_V05_MatrixTimesVector_azure480p.mp4`, 4:56), informe `tmp/auditoria_L02V05_en_1.md`. **Marcos vio los 480p de los dos idiomas el 2026-12-14: bien.** Faltan HD,
  ficha y miniatura. **2026-12-17**: la escena 5 arranca con `Ia` y `A(I|j)`, cada una en su palabra, que se
  convierten en el primer ejemplo; las letras de la escena 4 y las fórmulas generales de la escena 5 llevan los colores de
  sus ejemplos (matriz blanca, vector amarillo). Solo imagen (marca injertada); 480p de los dos idiomas vueltos a montar
  (4:55 y 4:56); **Marcos los vio ese día: «Perfecto», se sube**. HD de los dos idiomas del 2026-12-17
  (`L02_V05_MatrizPorVector.mp4`, 4:56; `../videoMath2/L02_V05_MatrixTimesVector.mp4`, 4:57), ficha `fichas/L02_V05.toml`
  y miniaturas `miniaturas/L02_V05_{es,en}.png` (vistas y aprobadas por Marcos el 2026-12-17). **Español publicado el
  jueves 2026-12-17** (`oeXxoVnB-Ek`), con tres tarjetas hacia atrás, pantalla final, y tarjeta y vídeo siguiente en
  L02-V04 es (`Tarjetas.org`). **Inglés publicado el sábado 2026-12-19** (`An-S6JNwAzc`, a las 13:35, adelantado de las
  15:00 a petición de Marcos), con el HD del 2026-12-19 (cruce en arco en la escena 2), tres tarjetas hacia atrás,
  pantalla final, y tarjeta y vídeo siguiente en L02-V04 en. **Publicado en los dos idiomas.**
- **L02-V04** (`L02-V04-RectasYPlanos.org`): **publicado en los dos idiomas**: español el 2026-12-13 (`zO7zypxwjNc`),
  inglés el martes 2026-12-15 (`T81VVs6soM8`, adelantado del sábado 19 a petición de Marcos), con tarjetas y pantallas
  finales en Studio (`Tarjetas.org`).
- **L02-V06**: auditoría externa 4 hecha el 2026-12-14 (`tmp/auditoria_L02V06_fila_a_fila_4.md`) y aplicada ese día con
  tres repasos de Marcos (detalle en `Historial.md`): resumen «...es un vector de R uno: una lista con un solo número.»,
  «han hecho un examen parcial y otro final», panel presentado sin recitar las piezas, la matriz de una fila como sistema de
  vectores `[(1,); (2,); (3,);]` en la escena 5, «seleccionamos la fila primero»; tercer repaso: ejemplo `[1 2 3](2,1,1) = (7,)` en el resumen e indicación sostenida
  de las piezas del panel. Azure 480p español 4:28. **Marcos vio los 480p de los dos idiomas el 2026-12-14: bien**
  (las tres redacciones opcionales del inglés no se aplican); faltan HD, ficha y miniatura. **2026-12-22** (Marcos): el
  arranque decía «otra manera de calcular el producto...: fila a fila», que no tiene sentido (el producto es un vector y
  se calcula componente a componente); ahora «...: componente a componente.» (se probó añadir «cada una con el producto
  punto de una fila por el vector» y no se entendía por larga; toma nueva por idioma, es t1, en v2, en 0:09 de los
  480p, es 4:28, en 4:26). Ese día, también por Marcos, las columnas de la matriz de las escenas 2 y 4 llevan cada una
  su color (azul, naranja, verde) y lo conservan en la combinación lineal y en los productos punto, con los sumandos en columnas y los «+» unos encima
  de otros (`alinea_sumas`; solo imagen; escena 2
  en 0:49 / 0:51, escena 4 en 2:36 / 2:35); el vector sigue en amarillo (Marcos prefirió eso a colorear sus componentes como su columna, variante
  descartada en `tmp/L02V06_E04_varianteB_vector_coloreado.mp4`). Título y cabecera de la escena 2 cambiados ese día a «Matriz por vector, componente a componente» / «Matrix
  times vector, component by component» y «Componente a componente» (Marcos); con «| Álgebra lineal 2.6» el título de
  YouTube pasa de 60 caracteres: decidir al hacer la ficha. La portada, con el título en dos líneas; y el enunciado de la
  demostración (escena 3), arriba y centrado entre los paneles, como en L02-V07 (estaba bajo y a la derecha). El 2026-12-23, al final de la escena 4, en «cada componente» (marca injertada),
  se recuadran como ejemplo la primera fila, el vector y la primera suma de productos (es 2:58, en 2:57), y la escena acaba con 1,9 s de silencio para verlo.
  **Auditoría externa 5** (2026-12-23, Fable, `tmp/auditoria_L02V06_5.md`: español listo para el HD, inglés con un
  retoque) aplicada ese día: arranque inglés con «calculating» (toma nueva, t1 `f908cc2a`, sin escuchar), recuadro del
  vector en blanco en las escenas 1 y 5, ejemplo de la escena 2 atenuado al nacer la fórmula general (es 1:13, en 1:14),
  y títulos de YouTube en el org («Matriz por vector, por componentes» / «Matrix times vector, by components»). Org puesto al día ese día. **HD de los dos idiomas del 2026-12-23**
  (`L02_V06_ComponentesDeAb.mp4`, 4:29; `../videoMath2/L02_V06_ComponentsOfAb.mp4`, 4:27, con sus `.srt`; sin tomas
  nuevas; escenas desde es 0:06, 0:49, 1:22, 2:36, 3:02, 3:40 / en 0:06, 0:50, 1:22, 2:35, 3:01, 3:40). Ficha
  `fichas/L02_V06.toml` y miniaturas `miniaturas/L02_V06_{es,en}.png` del 2026-12-23, sin ver por Marcos. **Español publicado el
  miércoles 2026-12-23** (`og6u2dYrXIU`, por la API a petición de Marcos), con «Siguiente vídeo» en la ficha de L02-V05 es
  (`actualizar --solo-metadatos` hecho), fila en `README.org` e `index.html`, html del org exportado y aviso a los Notebooks.
  Tarjetas y pantallas finales de L02-V06 es y L02-V05 es puestas en Studio el 2026-12-23 (`Tarjetas.org`). **Inglés publicado el sábado 2026-12-26** (`mPPrWHpCwcQ`), aprobado ese día por Marcos (arranque, 2:49, 3:12 y miniatura), con tarjetas y pantallas finales. **Publicado en los dos idiomas.** **Inglés (2026-12-14)**:
  guion revisado (siete arreglos de calcos; el verbo de la lección 2 en inglés es «calculate», también en los `tr()` de L02-V05), Azure 480p
  (`../videoMath2/L02_V06_ComponentsOfAb_azure480p.mp4`, 4:26), informe `tmp/auditoria_L02V06_en_1.md`.
  **L02-V05** (mismo día): fórmulas generales con la matriz en naranja y el vector en azul, como V06 a V10, salvo las letras
  de la escena 1, que van con los colores del ejemplo (matriz blanca, pesos amarillos) (solo imagen;
  480p vuelto a montar, 4:55). Cachés deduplicadas el 2026-12-14 (copias `cache.json.antes_dedup_20261214`).
- **L02-V07**: **español publicado el domingo 2026-12-27** (`8QCGzqQpk7Y`, adelantado del jueves a petición de Marcos), tras dos auditorías
  externas más y varios retoques de ese día (detalle en `Historial.md`), con HD, ficha `fichas/L02_V07.toml` y miniaturas aprobadas. Tarjetas y pantallas
  finales puestas ese día (`Tarjetas.org`).
  **Inglés**: auditoría externa 2 (Fable, `tmp/auditoria_L02V07_en_2_fable.md`: se puede publicar) aplicada; 480p del 2026-12-27
  (`../videoMath2/L02_V07_MatrixVectorLinearity_azure480p.mp4`, 6:02). Faltan que Marcos lo vea y escuche (tomas nuevas en 0:06, 2:04,
  2:09, 3:43 y 5:01), el HD (repasar con él los capítulos de la ficha) y publicarlo.
- **L02-V08**: auditoría externa 1 (2026-12-17, `tmp/auditoria_L02V08_1.md`: funciona, retoques pequeños) aplicada el
  2026-12-18 con las indicaciones de Marcos (detalle en `Historial.md`): colores del bloque (**A** naranja, **B** morado,
  **b** azul, **c** verde; a prueba), `paso`/`nace_l` de L02-V07 (indicación sostenida, el «=» con la línea), enunciado
  en el hueco entre los paneles, `destaca` en las λ de la escena 4, marcas de «intercambian» injertadas, cinco tomas
  nuevas (H8-H11 y H13, elegidas por medida entre tres tiradas; en `tmp/escucha_L02V08_aud1/`) y org al día. Primer repaso de Marcos
  ese día: **c** en un verde más vivo (`#57E05A`), cada pieza del panel señalada mientras la voz la presenta
  (`Panel.presenta`) y fuera `destaca` (con lo demás atenuado no se veía qué posición ocupa el escalar). Los 3 s
  antes del resumen y el cierre de la escena 3 se quedan (Marcos). Azure 480p español 5:01; **Marcos lo vio y escuchó el
  2026-12-18: todo bien. Español cerrado**, a falta del HD. **Inglés (2026-12-18)**: cuatro arreglos de calcos en los
  `tr()`, Azure 480p (`../videoMath2/L02_V08_MatrixLinearity_azure480p.mp4`, 5:07, 27 tomas de Ollie, ninguna cortada;
  la pausa de 1,0 s del resumen no existe: desajuste de las marcas). Auditoría externa del inglés hecha y aplicada ese día
  (`tmp/auditoria_L02V08_en_1.md`: funciona): cuatro frases nuevas («the product of a matrix by a vector is also linear in
  the matrix», «That row belongs to a matrix...», «the vector stays on the right of the matrix», «And when we multiply...»,
  y «and that vector» en la escena 2, pedida por Marcos; elegidas por medida entre tres tiradas) y la marca de «factor the scalar» injertada; 480p vuelto a montar (5:08). Faltan
  HD, ficha y miniatura (**Marcos, 2026-12-18: «el vídeo está bien»**). **2026-12-19**: la escena «Sin paréntesis» se rehízo en los dos
  idiomas como la de L02-V10 (el recordatorio del escalar va antes y da `(Ab)λ` en la primera fila; después bajan las tres
  expresiones sin paréntesis; paréntesis señalados sin amarillo): español 5:03 sin tomas nuevas, inglés 5:10 con una toma nueva
  (`tmp/escucha_L02V08_sinparentesis/`); **Marcos, ese día: los cambios le parecen bien** en los dos idiomas. En los org de L02-V09 y V10 (sin sintetizar): «on the
  left», «move the parentheses» y «the vector stays on the left of the matrix». La cabecera del resumen inglés es «Key Takeaways» en toda la serie
  (L02-V09 y V10 decían «Summary»; cambiado en sus org ese día, sin renderizar).
- **L02-V05 a L02-V08**: Azure 480p español con el repaso de Marcos del 2026-12-09 (y en V05, V06 y V09 las notas
  nuevas: parcial (3, 4, 5), final (8, 9, 10)). Faltan, en cada uno, su escucha o visionado, la auditoría externa, el
  inglés con Azure, HD, ficha y miniatura. Los HD del 2026-12-06 de V04-V06 están obsoletos. Encargos de auditoría externa
  redactados el 2026-12-13, sin lanzar: `tmp/HANDOFF_L02V06_auditoria4_es.md`, `tmp/HANDOFF_L02V07_auditoria1_es.md` y
  `tmp/HANDOFF_L02V08_auditoria1_es.md` (los de V07 y V08 sustituyen a los del 2026-12-07, guardados como
  `.antes_20261213.md`).
- **L02-V09** (`L02-V09-VectorPorMatriz.org`, «Vector por matriz», Sección 2.3 sin la 2.3.1): primera versión del
  2026-12-09 con el repaso de Marcos del 2026-12-10. **Auditoría externa 1** (`tmp/auditoria_L02V09_1.md`: funciona)
  **aplicada el 2026-12-18** (detalle en `Historial.md`): retoques de imagen, tres marcas injertadas y dos tomas nuevas
  (H2, la definición como la de L02-V05; H3, «Ya vimos que...» en el tercer paso de la segunda cadena; copias en
  `tmp/escucha_L02V09_aud1/`). Repaso de Marcos ese día aplicado (órdenes en dos frases, «en la escena anterior»,
  paréntesis del tercer paso de la escena 4, «notas medias», seis tomas nuevas elegidas por el tono final; escucha en
  `tmp/escucha_L02V09_aud1b/`). Azure 480p español 4:26 (2026-12-19: «que hemos demostrado antes», no «en la escena anterior»). Faltan la escucha de Marcos de esas tomas y su decisión sobre el color del vector de coeficientes (amarillo en el ejemplo, azul en las fórmulas).
  **Inglés (2026-12-18)**: guion auditado antes de sintetizar (`tmp/auditoria_L02V09_en_1.md`) y aplicado entero; Azure 480p
  (`../videoMath2/L02_V09_VectorTimesMatrix_azure480p.mp4`, 4:23), cinco tomas elegidas por medida en `tmp/escucha_L02V09_en/`;
  **Marcos escuchó los dos idiomas el 2026-12-19: bien**; ese día, franjas para señalar filas y columnas (solo imagen, los
  dos 480p vueltos a montar; falta que las vea); y escena 3 nueva, «Cuándo está definido el producto», como la de L02-V05
  (ejemplo de las notas, «un coeficiente por cada fila», contraejemplo; tres tomas nuevas por idioma sin escuchar; las
  escenas siguientes pasan a E04-E06; 480p es 4:41, en 4:37). Faltan HD, ficha y miniatura. La escritura `aB = Bᵀa` está
  confirmada por el libro (2026-12-10).
- **L02-V10** (`L02-V10-PropiedadesVectorPorMatriz.org`, «Propiedades del vector por matriz», Sección 2.3.1; inglés
  `L02_V10_VectorTimesMatrixProperties`): **último vídeo de la lección 2**. Primera versión del 2026-12-11 con el primer
  repaso de Marcos del 2026-12-12 (regla «transponer la matriz, o quitar la transposición, cambia de lado el vector» en
  todas las cadenas; las dos propiedades en pantalla al resumir cada linealidad; sin «En general»; una sola tarjeta de
  pausa (escena 5, que arranca «La misma operación también es lineal en la matriz»): la linealidad en el vector se demuestra y la de la matriz se propone; panel de herramientas con contadores en las escenas 2 a 5, como L02-V06 y V07, en vez de rótulos a la derecha: las propiedades, en las esquinas superiores, se presentan antes de la cadena y de la tarjeta),
  Azure 480p español (`L02_V10_PropiedadesVectorPorMatriz_azure480p.mp4`, 7:27 entonces; la escena «Sin paréntesis» acaba como la de L02-V08: `λaB = aλB = aBλ`, «lo único que no cambia es que el vector multiplica a la matriz por la izquierda»), nada aprobado; decisiones por validar al principio
  del org (seis propiedades en un vídeo, `a(λB) = λ(aB)` con la regla de L02-V08 en vez de la cadena del libro, **C** en
  morado). **Puesto al día el 2026-12-19** con las reglas posteriores (indicación sostenida del panel, franjas, nada
  amarillo junto a lo amarillo; cinco tomas repetidas y elegidas por el tono final, en `tmp/escucha_L02V10_aldia/`):
  **auditoría externa 1** (`tmp/auditoria_L02V10_1.md`: funciona, retoques pequeños) **aplicada ese día** (detalle en
  `Historial.md`: retoques de imagen, tres marcas injertadas, seis tomas nuevas elegidas por medida, en
  `tmp/escucha_L02V10_aud1/`; y en la escena 1 el resultado de `Bᵀa` se escribe también en horizontal, bajo el de `aB`; y en la escena 2 el ejemplo de `aI` lleva el paso intermedio de L02-V05, con dos tomas nuevas en `tmp/escucha_L02V10_identidad/`; en la escena 5, `(λB)ᵀa = λ(Bᵀ)a`; y en la escena 6 el recordatorio del escalar va antes y da `(aB)λ` en la primera fila, de la que bajan `λaB = aBλ = aλB`, con dos tomas nuevas en `tmp/escucha_L02V10_sinparentesis/`).
  480p español 7:59. **Marcos lo vio entero el 2026-12-19: bien. Español cerrado**, a falta del HD. **Inglés
  (2026-12-20)**: guion auditado antes de sintetizar (`tmp/auditoria_L02V10_en_1.md`: funciona) y aplicado entero, opcional
  incluido; Azure 480p (`../videoMath2/L02_V10_VectorTimesMatrixProperties_azure480p.mp4`, 8:02), doce tomas elegidas por
  medida en `tmp/escucha_L02V10_en/` y dos frases con otra redacción porque Ollie pausaba tras «it is» en todas las
  tiradas («it distributes over ... addition, and it is associative...», escenas 4 y 5). **2026-12-22** (Marcos): la regla ya no
  se llama «la regla de reescritura»: las cuatro presentaciones del panel dicen «Usaremos que transponer la matriz cambia
  de lado el vector» y el título del panel es «Transponer cambia de lado / el vector» (cuatro tomas nuevas por idioma,
  elegidas por medida; 480p es 8:01, en 8:14; frases en 1:34, 2:33, 3:26, 4:57 / 1:34, 2:36, 3:31, 5:06). Faltan que
  Marcos lo vea y lo escuche, HD, ficha y miniatura. El siguiente vídeo es el primero de la lección 3 (producto de matrices).
- **Repaso de la lección 1 frente al libro y las clases** (2026-12-21, como el de la lección 2 del día 20): los dos
  encargos se lanzaron ese día (informes `tmp/recomendaciones_L01_vectores.md` y `tmp/recomendaciones_L01_matrices.md`;
  citas comprobadas después en las fuentes). Las mejoras de los vídeos publicados están en `MejorasVideosPublicados.org`
  (qué se apunta, arreglos que no necesitan sustituir el vídeo y orden en que se rehacerían: el 1.4 primero, por una
  errata de la voz en 7:50); lo que se detecte en un vídeo publicado se añade allí. Borradores para el libro y las
  clases reunidos en `tmp/recomendaciones_L01/`, a falta de que Marcos diga cuáles se envían. Las clases no quieren en
  las transparencias enlaces a los vídeos ni sus ejemplos (respuesta del 2026-12-21 al encargo de la lección 2).
- **Para vídeos futuros**: el caso de una sola fila de L02-V06 (escena 5) se recordará en la proyección sobre una
  recta con la misma frase. Los avisos del libro sobre las lecciones 3 a 19 (numeración, letras, erratas, cadenas que
  copiar) están en `Historial.md`, apartado «Avisos del libro para las lecciones siguientes»: leer el de la lección
  antes de escribir su guion. El último `libro.pdf` publicado es el del 2026-12-17 (363 páginas).
- **Personajes**: Omega y sus dos amigos Delta (Δ, `DELTA_COLOR`) y Theta (Θ, `THETA_COLOR`), en `Comunes.org`; la
  voz no los nombra.
- **Iconos** (`aviso(tipo)`, `icono(tipo)` en `Comunes.org`): L02-V04 usa «ilustra» y «pregunta»; los demás, sin usar.
- **P00, vídeo de la notación para profesores** (`P00-LaNotacion.org`): siete auditorías externas, dos del inglés, comentarios de Andrés y
  más de cuarenta repasos de Marcos aplicados (detalle en `Historial.md`). **Estado a 2026-12-30**: los cuatro vídeos están al día con todos
  los cambios: español `P00_LaNotacion_azure480p.mp4` (26:13) y HD `P00_LaNotacion.mp4` (26:16); inglés `../videoMath2/P00_Notation_azure480p.mp4`
  (26:22) y HD `../videoMath2/P00_Notation.mp4` (26:25), del 2026-12-30. **Marcos escuchó y dio por buenos los dos idiomas el 2026-12-30.**
  Ficha `fichas/P00.toml` (capítulos de esos HD; descripción sin revisar por Marcos; sin lista, por decidir) y miniaturas
  `miniaturas/P00_{es,en}.png`. **No se publica hasta que la última versión de NAcAL esté en PyPI** (Marcos, 2026-12-30: el vídeo enlaza a
  su web); entonces, comprobar las dos líneas de código del vídeo con esa versión y subir. Si cambia algo, repetir la escena en 480p y HD de los dos idiomas
  (`tmp/p00_herramientas/rend.py`, `rend_en.py`, `rend_hd.py`, `rend_hd_en.py`; montaje `tmp/montaje_p00_{es,en}.sh`). Criterio para este
  vídeo: tras cada idea, pausa; cada cosa nombrada se señala; los órdenes o tipos, escritos bajo cada símbolo. A Marcos, las escenas se le
  nombran por su título y el minuto del vídeo montado, no por su número.
- **Vídeos fuera del curso** (P00 y los que vengan; Marcos, 2026-12-27): miniatura sin disco y en ámbar (`MiniaturaSuelta` de `lib/miniatura.py`), título de
  YouTube con gancho («¿Número o matriz? Una notación asociativa para el álgebra lineal», elegido por Marcos) y música propia: Variación Goldberg 18 de Bach por Kimiko
  Ishizaka (CC0), con `musica = ...` en `ZCreditosFinales`. El curso sigue con «Zeta»; propuesta sin decidir: cambiarla al empezar la lección 3.
- **Serie X** (ampliación): X01 = el apéndice de ℝ⁰; X02, ℝ^(m×n) como ℝ^(mn); X03, la notación como programa (no
  hasta que Marcos decida sobre los nombres de NAcAL). Plan en `NotacionNacal.org`.
- **Libro, más adelante**: mantener al día el glosario inglés de `NotacionNacal.org`; centralizar el pie común de las
  descripciones de YouTube en un fichero por idioma que lea `subir_youtube.py`.
