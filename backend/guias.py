"""
Guías para familias y docentes (/guias).

Contenido original del sitio. Cada guía tiene: slug (URL), título, resumen, emoji, minutos de
lectura, fecha, cuentos relacionados (ids de cuentos.json) y el cuerpo en HTML.
Para agregar una guía nueva, copia un bloque y cambia el slug.
"""

GUIAS = [
    {
        "slug": "como-ayudar-a-tu-hijo-a-aprender-a-leer",
        "titulo": "Cómo ayudar a tu hijo a aprender a leer con cuentos",
        "resumen": "Siete hábitos sencillos para acompañar los primeros pasos de lectura en casa, sin presión y sin convertirlo en tarea.",
        "emoji": "🌱",
        "color": "menta",
        "minutos": 5,
        "fecha": "2026-12-10",
        "cuentos": [59, 49, 71],
        "cuerpo": """
<p>Aprender a leer no ocurre de un día para otro. Es un camino de varios años que parte mucho antes de la primera letra: cuando un niño escucha cuentos, mira las ilustraciones y descubre que esas marcas negras en la página <em>dicen algo</em>. La buena noticia es que para acompañar ese camino no hace falta ser profesor. Hace falta un rato al día, un cuento y ganas de pasarlo bien.</p>

<h2>1. Lean juntos todos los días, aunque sean diez minutos</h2>
<p>La constancia pesa más que la duración. Diez minutos antes de dormir, todos los días, valen más que una hora el domingo. Elijan un momento fijo para que se vuelva costumbre: después del baño, al acostarse, o en la once.</p>

<h2>2. Sigue el texto con el dedo</h2>
<p>Cuando lees en voz alta, pasa el dedo por debajo de las palabras. Así tu hijo entiende que se lee de izquierda a derecha, que cada grupo de letras es una palabra y que lo que dices sale de ahí. El modo karaoke de nuestros cuentos hace justamente eso: marca cada palabra en el momento en que se pronuncia.</p>

<h2>3. Deja que elija el cuento (aunque sea el mismo de siempre)</h2>
<p>Pedir el mismo cuento veinte veces no es flojera: es la forma en que los niños aprenden. En cada repetición reconocen más palabras, anticipan lo que viene y ganan confianza. Si hoy toca <a href="/cuento/59">Los Tres Cerditos</a> por quinta vez, es una buena señal.</p>

<h2>4. Jueguen con los sonidos</h2>
<p>Antes de leer palabras completas, los niños necesitan escuchar que las palabras están hechas de sonidos. Algunos juegos que sirven en el auto o en la fila del supermercado:</p>
<ul>
  <li>«Veo, veo una cosa que empieza con <em>mmm</em>».</li>
  <li>Buscar palabras que rimen: <em>gato, pato, zapato</em>.</li>
  <li>Aplaudir las sílabas de un nombre: <em>Ca-pe-ru-ci-ta</em>.</li>
</ul>

<h2>5. Túrnense para leer</h2>
<p>Cuando ya reconoce algunas palabras, repártanse el trabajo: tú lees una página y él lee una frase, o él lee solo las palabras que se repiten («¡soplaré y soplaré!»). En nuestros cuentos pueden usar el botón <strong>Lo leo yo</strong> para avanzar a su ritmo y tocar cualquier palabra difícil para escucharla.</p>

<h2>6. No corrijas cada error</h2>
<p>Si se equivoca en una palabra y la frase igual se entiende, déjalo seguir. Si la frase pierde sentido, espera un par de segundos: muchas veces se corrige solo. Interrumpir a cada rato convierte la lectura en un examen, y lo que queremos es que quiera volver mañana.</p>

<h2>7. Celebra el esfuerzo, no la velocidad</h2>
<p>«Leíste esa palabra larga tú solo» funciona mejor que «qué rápido lees». Cada niño tiene su ritmo, y compararlo con un hermano o un compañero solo agrega presión. <a href="/cuento/49">La Liebre y la Tortuga</a> es un buen cuento para conversar sobre esto.</p>

<h2>¿Cuándo pedir ayuda?</h2>
<p>Si notas que tu hijo se frustra mucho, evita los libros o avanza bastante menos que sus compañeros después de un buen tiempo de práctica, conversa con su profesora o profesor. Ellos lo ven leer todos los días y pueden orientarte sobre si conviene una evaluación.</p>
""",
    },
    {
        "slug": "preguntas-para-mejorar-la-comprension-lectora",
        "titulo": "20 preguntas para conversar después de leer un cuento",
        "resumen": "Preguntas listas para usar antes, durante y después de la lectura, ordenadas de las más fáciles a las que hacen pensar.",
        "emoji": "💬",
        "color": "coral",
        "minutos": 4,
        "fecha": "2026-12-10",
        "cuentos": [7, 17, 19],
        "cuerpo": """
<p>Leer bien no es solo decir las palabras en voz alta: es entender lo que pasa, imaginarlo y tener algo que opinar. Eso se entrena conversando. No hace falta hacer las veinte preguntas; con dos o tres por cuento basta. Lo importante es que suene a conversación y no a interrogatorio.</p>

<h2>Antes de leer: despertar la curiosidad</h2>
<ol>
  <li>Mirando la portada, ¿de qué crees que se trata?</li>
  <li>¿Quién crees que es este personaje? ¿Será bueno o tramposo?</li>
  <li>¿Dónde crees que ocurre la historia?</li>
  <li>¿Conoces otro cuento parecido?</li>
</ol>

<h2>Durante la lectura: seguir el hilo</h2>
<ol start="5">
  <li>¿Qué crees que va a pasar ahora?</li>
  <li>¿Por qué crees que hizo eso?</li>
  <li>¿Cómo se siente este personaje en este momento? ¿Cómo lo sabes?</li>
  <li>¿Qué harías tú en su lugar?</li>
</ol>
<p>Estas preguntas funcionan mejor en los momentos de suspenso. En <a href="/cuento/7">Caperucita Roja</a>, por ejemplo, justo antes de que entre a la casa de la abuelita.</p>

<h2>Después de leer: recordar</h2>
<ol start="9">
  <li>¿Quiénes eran los personajes?</li>
  <li>¿Qué pasó primero? ¿Y después? ¿Cómo terminó?</li>
  <li>¿Cuál era el problema del cuento? ¿Cómo se resolvió?</li>
  <li>¿Qué parte te gustó más? ¿Y cuál menos?</li>
</ol>

<h2>Después de leer: pensar más allá</h2>
<ol start="13">
  <li>¿Por qué crees que el personaje cambió de idea?</li>
  <li>¿Qué habría pasado si hubiera dicho la verdad desde el principio?</li>
  <li>¿Qué aprendió el personaje? ¿Te ha pasado algo parecido?</li>
  <li>Si pudieras cambiar el final, ¿cómo sería?</li>
  <li>¿A quién le recomendarías este cuento? ¿Por qué?</li>
  <li>¿Qué le preguntarías al personaje si lo conocieras?</li>
  <li>¿Qué título le pondrías tú?</li>
  <li>¿Qué crees que pasó al día siguiente?</li>
</ol>
<p><a href="/cuento/17">El Pastorcito Mentiroso</a> y <a href="/cuento/19">El Patito Feo</a> dan mucho para conversar con las preguntas 14 y 15.</p>

<h2>Tres consejos para que la conversación resulte</h2>
<ul>
  <li><strong>No hay respuestas malas.</strong> Si dice algo inesperado, pregunta «¿por qué piensas eso?» en vez de corregir.</li>
  <li><strong>Responde tú también.</strong> Cuéntale qué parte te gustó a ti. Así ve que es una conversación entre dos lectores.</li>
  <li><strong>Para a tiempo.</strong> Si se cansó, se terminó. Mañana hay otro cuento.</li>
</ul>
<p>Cada cuento de este sitio termina con un juego de preguntas y trae, más abajo, una sección de preguntas para conversar que puedes usar tal cual en casa o en la sala.</p>
""",
    },
    {
        "slug": "por-que-leer-en-voz-alta",
        "titulo": "Leer en voz alta: por qué seguir haciéndolo cuando ya sabe leer",
        "resumen": "Qué gana un niño cuando le leen, a qué edad dejar de hacerlo (pista: no hay apuro) y cómo leer para que quiera escuchar.",
        "emoji": "🔊",
        "color": "luna",
        "minutos": 4,
        "fecha": "2026-12-10",
        "cuentos": [23, 15, 3],
        "cuerpo": """
<p>Muchas familias dejan de leerles a sus hijos apenas aprenden a leer solos. Tiene lógica: si ya puede, que lo haga. Pero escuchar un cuento y leerlo por cuenta propia son actividades distintas, y la primera sigue sirviendo durante años.</p>

<h2>Lo que un niño gana cuando le leen</h2>
<ul>
  <li><strong>Palabras nuevas.</strong> Los libros usan un vocabulario más rico que el de la conversación diaria. Un niño puede entender de oído historias bastante más complejas que las que logra leer solo.</li>
  <li><strong>El ritmo del idioma.</strong> Al escucharte, aprende dónde van las pausas, cómo suena una pregunta y cómo cambia la voz cuando habla el lobo. Eso después se nota en su propia lectura.</li>
  <li><strong>Ganas de leer.</strong> Si los libros están asociados a un momento agradable contigo, leer deja de ser solo una obligación del colegio.</li>
  <li><strong>Un rato juntos.</strong> Sin pantallas ni apuros. A veces las conversaciones importantes aparecen justo después del cuento.</li>
</ul>

<h2>¿Hasta qué edad?</h2>
<p>Mientras quiera. Cuando ya lee solo, puedes leerle libros un poco más difíciles que los que él elegiría: historias por capítulos, como <a href="/cuento/15">El Mago de Oz</a> o <a href="/cuento/3">Alicia en el País de las Maravillas</a>, que dejan con ganas de saber qué pasa mañana.</p>

<h2>Cómo leer para que quiera escuchar</h2>
<ol>
  <li><strong>Lee más lento de lo que crees necesario.</strong> Los niños necesitan tiempo para imaginar la escena.</li>
  <li><strong>Cambia la voz.</strong> No hace falta ser actor: basta con una voz grave para el gigante y un susurro para el secreto.</li>
  <li><strong>Usa los silencios.</strong> Una pausa antes del momento importante crea más suspenso que cualquier efecto.</li>
  <li><strong>Muestra las ilustraciones.</strong> Deja que las mire con calma antes de dar vuelta la página.</li>
  <li><strong>Deja que interrumpa.</strong> Sus preguntas son señal de que está entendiendo.</li>
</ol>

<h2>¿Y si un día no tienes tiempo o voz?</h2>
<p>Para esos días sirven los cuentos narrados. En este sitio casi todos los cuentos tienen narración grabada, con voz de hombre y de mujer, y el texto se va iluminando palabra por palabra, así tu hijo puede seguir la lectura con los ojos mientras escucha. No reemplaza tu voz, pero es un buen apoyo: pueden escucharlo juntos y conversar después.</p>
<p><a href="/cuento/23">El Principito</a> es una buena opción para escuchar en familia: tiene frases que los adultos también disfrutan.</p>
""",
    },
    {
        "slug": "cuentos-para-trabajar-valores",
        "titulo": "Cuentos para conversar sobre valores: honestidad, esfuerzo y amistad",
        "resumen": "Una selección de fábulas y cuentos clásicos ordenados por el valor que ayudan a conversar, con una pregunta para abrir el diálogo.",
        "emoji": "💛",
        "color": "coral",
        "minutos": 5,
        "fecha": "2026-12-10",
        "cuentos": [17, 41, 11, 19, 43, 45],
        "cuerpo": """
<p>Decirle a un niño «hay que decir la verdad» sirve de poco. Mostrarle a un pastorcito al que ya nadie le cree funciona mucho mejor. Por eso las fábulas han pasado de generación en generación: ponen un problema difícil en una historia corta, con animales, y dejan que quien escucha saque su propia conclusión.</p>
<p>Esta es una selección de cuentos del sitio, ordenados por el tema que permiten conversar. En cada uno va una pregunta para partir.</p>

<h2>Honestidad</h2>
<ul>
  <li><a href="/cuento/17"><strong>El Pastorcito Mentiroso</strong></a>. Un niño miente por diversión hasta que nadie le cree. <em>¿Por qué no le ayudaron la última vez?</em></li>
  <li><a href="/cuento/67"><strong>Pinocho</strong></a>. Las mentiras se notan. <em>¿Cómo te sientes tú cuando alguien te miente?</em></li>
  <li><a href="/cuento/29"><strong>El Traje Nuevo del Emperador</strong></a>. Nadie se atreve a decir lo que ve. <em>¿Por qué fue un niño el único que habló?</em></li>
</ul>

<h2>Esfuerzo y constancia</h2>
<ul>
  <li><a href="/cuento/49"><strong>La Liebre y la Tortuga</strong></a>. Avanzar de a poco también lleva a la meta. <em>¿Qué hizo mal la liebre?</em></li>
  <li><a href="/cuento/41"><strong>La Cigarra y la Hormiga</strong></a>. Prepararse a tiempo. <em>¿Tú habrías compartido la comida con la cigarra?</em></li>
  <li><a href="/cuento/59"><strong>Los Tres Cerditos</strong></a>. El trabajo bien hecho. <em>¿Por qué la tercera casa no se cayó?</em></li>
</ul>

<h2>Amistad y ayuda</h2>
<ul>
  <li><a href="/cuento/11"><strong>El León y el Ratón</strong></a>. Hasta el más pequeño puede ayudar. <em>¿Alguna vez ayudaste a alguien más grande que tú?</em></li>
  <li><a href="/cuento/45"><strong>La Hormiga y la Paloma</strong></a>. Un favor se devuelve con otro. <em>¿Cómo supo la hormiga que tenía que ayudar?</em></li>
  <li><a href="/cuento/61"><strong>Los Músicos de Bremen</strong></a>. Juntos logran lo que solos no podían. <em>¿Qué aportó cada animal?</em></li>
</ul>

<h2>Aceptarse y aceptar a otros</h2>
<ul>
  <li><a href="/cuento/19"><strong>El Patito Feo</strong></a>. Ser distinto no es ser menos. <em>¿Cómo crees que se sentía el patito cuando se reían de él?</em></li>
  <li><a href="/cuento/39"><strong>La Bella y la Bestia</strong></a>. Conocer antes de juzgar. <em>¿Qué vio Bella que los demás no veían?</em></li>
</ul>

<h2>Codicia y gratitud</h2>
<ul>
  <li><a href="/cuento/43"><strong>La Gallina de los Huevos de Oro</strong></a>. Querer todo de una vez. <em>¿Qué habría pasado si hubieran esperado?</em></li>
  <li><a href="/cuento/25"><strong>El Rey Midas</strong></a>. No todo lo valioso es oro. <em>¿Qué cosas tuyas no cambiarías por nada?</em></li>
  <li><a href="/cuento/21"><strong>El Perro y su Reflejo</strong></a>. Valorar lo que ya se tiene. <em>¿Por qué soltó su hueso?</em></li>
</ul>

<h2>Un consejo: no expliques la moraleja</h2>
<p>La tentación de cerrar el cuento con «¿ves? por eso no hay que mentir» es grande. Resiste. Si haces la pregunta y esperas, casi siempre el niño llega solo a la idea, y lo que uno descubre por su cuenta se queda mucho más tiempo. Si no llega hoy, llegará en la tercera lectura.</p>
""",
    },
    {
        "slug": "rutina-de-lectura-antes-de-dormir",
        "titulo": "Cómo armar una rutina de lectura antes de dormir",
        "resumen": "Un paso a paso para que el cuento de la noche se vuelva costumbre, con ideas para los días difíciles y para varios hermanos.",
        "emoji": "🌙",
        "color": "luna",
        "minutos": 4,
        "fecha": "2026-12-10",
        "cuentos": [37, 51, 71],
        "cuerpo": """
<p>El cuento antes de dormir es probablemente la costumbre de lectura más fácil de mantener: ya hay un horario, el niño está quieto y es un cierre amable para el día. Si en tu casa todavía no existe, o existió y se perdió, así puedes armarlo.</p>

<h2>Paso 1: elige una señal de inicio</h2>
<p>Las rutinas funcionan cuando una cosa lleva a la otra. Dientes, pijama, cuento. Siempre en ese orden. A los pocos días, ponerse el pijama ya anuncia que viene la lectura y las negociaciones bajan.</p>

<h2>Paso 2: acuerda cuántos cuentos antes de empezar</h2>
<p>«Hoy son dos» se dice <em>antes</em> del primero, no cuando piden el tercero. Si lo dejas elegir los dos cuentos, siente que decide algo, y aceptar el límite le cuesta menos.</p>

<h2>Paso 3: baja las luces y el ritmo</h2>
<p>Luz cálida, voz más baja, lectura más lenta. Para la noche convienen historias tranquilas, con final feliz: <a href="/cuento/37">La Bella Durmiente</a>, <a href="/cuento/51">La Princesa y el Guisante</a> o <a href="/cuento/71">Ricitos de Oro</a>. Los cuentos con lobos y brujas déjalos para la tarde si notas que le cuesta dormirse.</p>

<h2>Paso 4: cierra siempre igual</h2>
<p>Una frase que se repita cada noche («y colorín colorado…»), un beso y la luz apagada. El cierre fijo evita el «uno más».</p>

<h2>Si usan pantalla para el cuento</h2>
<ul>
  <li>Activa el modo oscuro del sitio (el botón de la luna, arriba) y baja el brillo.</li>
  <li>Dejen la pantalla apoyada, no en sus manos, y mírenla juntos.</li>
  <li>Un cuento y se apaga. El cuento termina y el dispositivo sale de la pieza.</li>
</ul>

<h2>Días difíciles</h2>
<ul>
  <li><strong>Llegaste tarde o sin energía:</strong> un cuento corto vale. Las fábulas duran dos minutos. También pueden escuchar uno narrado, acostados juntos.</li>
  <li><strong>Hermanos de distintas edades:</strong> un cuento para todos, elegido por turnos, y después cada uno puede hojear su propio libro cinco minutos.</li>
  <li><strong>No quiere cuento hoy:</strong> no pasa nada. Pueden inventar uno entre los dos, o contarle algo de cuando eras chico. La rutina es el momento juntos, no el libro.</li>
</ul>

<h2>¿Cuánto demora en hacerse costumbre?</h2>
<p>Depende de cada familia, pero lo normal es que después de un par de semanas sea el propio niño quien lo pida. Y el día que te lo recuerde porque se te olvidó, la rutina ya está instalada.</p>
""",
    },
    {
        "slug": "como-usar-los-cuentos-en-la-sala-de-clases",
        "titulo": "Ideas para usar los cuentos con karaoke en la sala de clases",
        "resumen": "Seis actividades para kínder, primero y segundo básico con un proyector o un computador, desde la lectura coral hasta crear un cuento del curso.",
        "emoji": "🏫",
        "color": "menta",
        "minutos": 5,
        "fecha": "2026-12-10",
        "cuentos": [53, 63, 73],
        "cuerpo": """
<p>Los cuentos de este sitio están pensados para leerse en pantalla grande: el texto es grande, cada palabra se ilumina cuando se pronuncia y todo funciona sin crear cuentas. Estas son seis formas de usarlos con un curso de educación parvularia o primer ciclo básico. Todas se pueden hacer con un proyector y parlantes.</p>

<h2>1. Lectura coral con karaoke</h2>
<p>Proyecta el cuento y pide al curso que lea en voz alta siguiendo la palabra iluminada. Parte con la velocidad más lenta (0,75×). Los niños que leen con más dificultad se apoyan en la voz del grupo y del narrador sin quedar expuestos.</p>
<p><em>Sirve para:</em> fluidez lectora. <em>Cuentos recomendados:</em> los que tienen frases que se repiten, como <a href="/cuento/63">Los Siete Cabritillos</a> o <a href="/cuento/53">La Ratita Presumida</a>.</p>

<h2>2. Escuchar primero, leer después</h2>
<p>Primera pasada: escuchan el cuento completo con la narración. Segunda pasada: modo <strong>Lo leo yo</strong>, sin audio, y distintos estudiantes leen una página cada uno. Como ya conocen la historia, se concentran en decodificar.</p>

<h2>3. Pausa y predicción</h2>
<p>Detén el cuento en un momento de tensión y pregunta: «¿qué creen que va a pasar?». Anota tres predicciones en la pizarra y sigan leyendo para comprobar. Trabaja la comprensión inferencial y mantiene a todos atentos.</p>

<h2>4. Cazadores de palabras</h2>
<p>Antes de leer, entrega una misión: «levanten la mano cada vez que aparezca una palabra con <em>rr</em>» o «cuenten cuántas veces se nombra al gato». Al terminar, toquen en pantalla las palabras encontradas para escucharlas de nuevo una por una.</p>

<h2>5. El juego de preguntas, en equipos</h2>
<p>Cada cuento termina con preguntas de alternativas. Divide al curso en equipos; cada uno discute en voz baja y muestra su respuesta con una tarjeta de color antes de que la marques en pantalla. Más abajo en cada página hay preguntas abiertas para cerrar con una conversación.</p>

<h2>6. Crear el cuento del curso</h2>
<p>En <a href="/crea-tu-cuento">Crea tu cuento</a> el curso puede votar por un personaje, un lugar y un valor, ponerle nombre al protagonista y recibir un cuento nuevo en segundos. Después pueden:</p>
<ul>
  <li>Dibujar la escena que más les gustó.</li>
  <li>Escribir entre todos un final distinto.</li>
  <li>Comparar el cuento creado con un clásico que trate el mismo valor.</li>
</ul>

<h2>Detalles prácticos</h2>
<ul>
  <li><strong>Tamaño de letra:</strong> los botones A− y A+ bajo el cuento agrandan el texto para que se lea desde el fondo de la sala.</li>
  <li><strong>Voz:</strong> la mayoría de los cuentos tiene narración de hombre y de mujer; alternarlas ayuda a mantener la atención.</li>
  <li><strong>Sin internet estable:</strong> abre los cuentos que vas a usar antes de la clase. Las páginas e ilustraciones ya visitadas quedan guardadas en el navegador; el audio sí necesita conexión.</li>
  <li><strong>Duración:</strong> la mayoría de los cuentos toma entre dos y cinco minutos, así que caben al inicio o al cierre de una clase.</li>
</ul>
<p>Si usas los cuentos con tu curso y tienes sugerencias, escríbenos desde la página de <a href="/contacto">contacto</a>.</p>
""",
    },
]

GUIAS_BY_SLUG = {g["slug"]: g for g in GUIAS}
