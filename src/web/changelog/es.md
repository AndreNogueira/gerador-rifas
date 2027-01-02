# Changelog (resumen en español)

Resumen traducido de `../CHANGELOG.md`: mismas versiones, secciones y puntos, más breves. El texto completo está en portugués.

## 4.0.0 — 2026-12-19

- Ahora puede [hacer el sorteo](/sorteio), compartir el resultado y descargar la tarjeta del ganador.
- Ahora puede [hacer el cartel de la fiesta](/cartaz), en A4, A3 o A2.
- Ahora puede [planificar un calendario de actividades](/calendario-de-atividades), listo para imprimir.
- Ahora puede [guardar la plantilla y las opciones con un nombre](/criar), en «Mis guardados».
- Ahora puede [elegir el diseño de la rifa en una galería](/criar), sin abrir Canva.

### Novedades
- **[Guía de ejemplo resuelto](/exemplo-de-rifa-resolvido)**: nueva página con un caso completo e inventado, de principio a fin: la rifa de Navidad de un colegio, con la meta, el precio, la tirada, las series por clase, las tres semanas de venta y el sorteo, todo con cifras concretas.
- **[Guía «rifa u otra forma»](/rifa-ou-outra-forma-de-angariar-fundos)**: nueva página que compara una rifa con la venta de pasteles, el crowdfunding y la cuota extra — el esfuerzo, el rendimiento y la rendición de cuentas de cada método.
- **Enlace de promoción en la página de verificación del QR**: la página que confirma el código de un boleto ahora también muestra un enlace al sitio, invitando a quien la ve a crear su propia rifa gratis.
- **Firma opcional en el boleto**: nueva casilla (desactivada por omisión) que muestra la dirección del sitio en una línea pequeña al pie de cada boleto, para que quien lo fotografíe o lo guarde también encuentre el generador.
- **Nueva página de inicio**: `/` ahora explica el servicio; el generador pasa a `/criar`, con redirecciones desde los enlaces antiguos.
- **Menú superior reorganizado** por categorías (Crear, Aprender, Herramientas), ahora a todo lo ancho de la cabecera.
- **Aviso de cookies**: el idioma, el tema y el contraste pasan a guardarse en cookies, con un aviso discreto la primera vez.
- **Calendario de actividades**: nueva herramienta para planear varios días de la semana, cada uno con su propia configuración.
- **Etiquetas numeradas con plantilla propia**: tamaño y formato a elegir, con numeración automática.
- **Blog**: página en `/blog`, en 23 idiomas, con un artículo largo por cada uno de los nueve vídeos del canal. El vídeo solo se conecta con YouTube después de hacer clic en él.
- **Cartel de la fiesta**: nuevo generador en A4/A3/A2, con el programa de la fiesta, imagen de fondo propia y un código QR (por ejemplo, para la lista de precios).
- **Leer el número sorteado en voz alta**: botón en la página del Sorteo.
- **Tarjeta del ganador**: PDF con el premio, el número sorteado y el código QR de verificación.
- **Hoja de pedido para la imprenta**: PDF de 1 página con las especificaciones del lote.
- **Mensaje listo para WhatsApp** al comprador, con el número del boleto y la hora del sorteo.
- **Conciliación de ventas en efectivo** en la calculadora de rentabilidad.
- **Rifa con varios premios**, cada uno con su propio código público verificable.
- **API: adhesión self-service** a claves con cuota pequeña, sin contactar al propietario.
- **API: callback al terminar el lote**, en vez de solo consultar periódicamente.
- **API: ventana de peticiones, clave de idempotencia, validación sin coste, vales y etiquetas por lote**.
- **Página de divulgación de la API** (`/api-publica`, enlazada en el pie), que explica para qué sirve y enlaza con la documentación Swagger, donde ya se puede pedir una clave.
- **Mis guardados**: un nuevo botón guarda la plantilla, los dígitos y todas las opciones con un nombre, para reutilizarlos más tarde — todo queda en el navegador. Solo si pide un código (válido 90 días) para llevar las opciones (no los archivos) a otro dispositivo, el servidor guarda esas opciones y el nombre.
- **Clave de la API sin esperar a nadie:** quien pide una clave recibe un código y la recoge por su cuenta, una sola vez, tras la aprobación. Sin cuenta ni correo.
- **Guías con autor y fecha:** cada guía «cómo hacer» indica quién la escribió y cuándo se actualizó.
- **Panel del propietario:** rifas generadas por tamaño, robots contados aparte y aviso cuando fallan las generaciones, incluso con la base de datos caída.
- **Compartir el resultado del sorteo:** un botón envía los números y el enlace para que cualquiera pueda comprobarlos.
- **Hoja para el ayuntamiento:** la guía del sorteo describe el método en una hoja, para imprimir y adjuntar a la solicitud de autorización.
- **Cuántos boletos caben en una hoja A4:** la guía sobre la cantidad de boletos tiene una tabla con varios tamaños.
- **Canva y Word:** las preguntas frecuentes explican cómo numerar rifas hechas con estos programas.
- **Editor en el móvil:** una lista permite elegir cualquier elemento de la rifa, sin tener que acertar con el dedo en el dibujo.
- **Boletos más pequeños:** en la galería elija 5, 8 o 10 boletos por hoja A4 y vea enseguida cuántas hojas va a gastar.
- **Precio y autorización en el boleto:** dos campos opcionales en los diseños de la galería. El número de la autorización sale en letra pequeña.
- **Cuánto va a recaudar:** escriba el precio de cada boleto y vea la cuenta, si los vende todos.
- **Empezar por un diseño:** en la página de inicio, toque un diseño para abrir el generador con él ya elegido.
- **Identificador de la rifa en el QR:** distingue su rifa de otras con el mismo nombre. Guárdelo para reimprimir la misma rifa.
- **Citar un comentario:** al comentar, puede autorizarnos a citarlo. Es opcional y viene desactivado.
- **Plantillas de rifa para imprimir:** una página nueva con los 25 diseños por ocasión; cada uno abre el generador ya elegido.
- **Hoja de rifa de 100 números:** una hoja A4 con 100 casillas, de 00 a 99 o de 1 a 100, para escribir a mano el nombre de quien se queda con cada número. Al final, enlaza con el sorteo.
- **Guía para imprentas:** una página para quienes imprimen rifas para sus clientes, desde el pedido hasta la entrega, enlazada desde la página de inicio, la API y la hoja de pedido.
- **Numerar por pila:** corte juntas las hojas de cada PDF y cada montón de boletos sale ya en orden. Se elige en «Orden de los números».
- **Hoja de entrega de talonarios:** indique cuántos boletos lleva cada talonario y descargue un PDF con una fila por talonario y espacio para vendedor, fecha, vendidos, devueltos y firma.
- **Sortear solo los boletos vendidos:** en el [sorteo](/sorteio), abra la lista de boletos o pegue los números y solo entran esos. Los nombres no salen de su dispositivo, y quien recibe el enlace confirma qué lista entró.
- **Sorteo a pantalla completa:** para proyectar en la fiesta. En el [sorteo](/sorteio), el título, una cuenta atrás corta y el número ganador en letras enormes, un premio cada vez.
- **Numerar de 2 en 2 y sufijo:** cuente de 2 en 2, de 5 en 5 o con otro intervalo, y añada un texto después de las cifras (0001-A). Está en «De cuánto en cuánto» y «Sufijo».
- **[Credenciales, diplomas y tarjetas de mesa](/crachas-e-certificados):** pegue una lista de nombres y descargue un único PDF en A4; los nombres largos se reducen y la lista no se guarda.
- **Tablero de números libres y ocupados:** en el [tablero](/quadro-de-numeros), marque los que ya tienen dueño, comparta una imagen solo con números y, al final, sortee entre los ocupados. Los nombres se quedan en su dispositivo.
- **Texto en el reverso del boleto:** escriba las reglas, la recogida de premios o los contactos en «Texto del reverso» y, después de cada hoja, el PDF trae la del reverso, lista para imprimir a doble cara.
- **Imagen del sorteo:** en el [sorteo](/sorteio), haga una imagen cuadrada o vertical del resultado para las redes sociales. Los sorteos que haga quedan en una lista solo en este dispositivo.
- **Comprobante del boleto en imagen:** en el mensaje para el comprador, cree una imagen con el nombre de la rifa, el número y la fecha del sorteo, para compartir o descargar. Sin el nombre del comprador ni el precio, y avisa de que no sustituye al boleto en papel.
- **Sortear nombres:** en el [sorteo](/sorteio), pegue una lista de nombres y gire la ruleta, o vea pasar los nombres si la lista es larga. Puede quitar a quien ya ha salido, y los nombres no salen de su dispositivo si no lo pide.
- **[Cartones de bingo y sorteador](/cartoes-de-bingo):** cartones de 75 o 90 números, o con palabras, todos distintos y en un solo PDF. El día de la fiesta, saque los números a pantalla completa, con voz, y compruebe el cartón ganador. Sin cantidades de dinero.
- **Hojas precortadas:** elija el formato por sus medidas, imprima la página de prueba y corrija el desvío de la impresora: cada boleto cae en su tarjeta.
- **El sorteo en su sitio web:** en el [sorteo](/sorteio), «Ponerlo en mi sitio web» da el código HTML para mostrar el resultado, o un sorteo sin rellenar, en la página de su asociación. No usa cookies ni guarda nada.
- **Código de barras en el boleto:** el número en Code 128, para que un lector lo escriba por usted, en los diseños de la galería y en las etiquetas numeradas. No sustituye al QR de verificación.
- **Pulseras numeradas:** las etiquetas numeradas tienen el tamaño «Pulsera de papel» (19 × 256 mm, 10 por hoja A4), con el extremo del pegamento en blanco y el número a la vista.
- **[Hojas de organización](/folhas-de-organizacao):** rellene en pantalla o imprima en blanco las listas de asistencia, de tareas y de quién trae qué, en PDF A4.
- **Plano de mesas:** en el [plano de mesas](/mapa-de-mesas), pegue los nombres, repártalos en mesas e imprima el plano y la lista. Avisa cuando faltan asientos, y los nombres se quedan en su dispositivo.
- **Equipos, parejas y amigo invisible:** en el [sorteo](/sorteio), pegue los nombres y forme equipos o parejas, o haga el amigo invisible con reglas sobre a quién no le puede tocar quién. Cada persona recibe su enlace y los nombres no van a nuestro servidor.
- **Invitación para el móvil y calendario:** en el [cartel de la fiesta](/cartaz), descargue una imagen cuadrada o vertical y un archivo para el calendario de Google, Apple u Outlook.
- **Un nombre en cada boleto:** abra una hoja de cálculo en CSV y elija la columna y la posición: cada fila da un boleto. Los nombres largos se encogen, se avisa de las filas de más o de menos y la lista no se guarda.
- En el sorteo, quien anunció una hora o una ronda de drand ya puede pedir exactamente esa, y el resultado muestra la ronda y la hora.

### Mejorado
- **Tutorial y Ayuda unificados** en una sola sección.
- **Panel de administración**: tabla de registros diarios paginada.
- **Correos del informe unificados**; más países y robots aparecen con su nombre en las estadísticas.
- **Estimación de hojas de papel** en el resumen, antes de generar.
- **Aviso de la licencia** en el primer paso del generador.
- **API: cabeceras de límite de peticiones** en todas las respuestas.
- **Aviso de sesión a punto de caducar**: en el paso «Crear», un aviso discreto avisa cuando quedan pocos minutos por inactividad, con un botón para continuar sin perder el trabajo.
- **Página de inicio más completa**: cómo funciona en tres pasos, casos de uso con enlace a las guías y un resumen de las preguntas frecuentes.
- **Página de inicio con imágenes**: la hoja numerada, un recorte de cada paso y diseños de la galería, en el idioma elegido. Los textos son más cortos.
- **Sin Microsoft Clarity**: el sitio deja de usar esta herramienta de análisis de visitas, que guardaba cookies de terceros.
- **Código público del sorteo**: las guías, la ayuda y las preguntas frecuentes recomiendan ahora la aleatoriedad pública de drand en lugar de la lotería.
- **Páginas más rápidas:** la cabecera aparece en menos de un segundo, incluso con una red lenta, y las páginas ya no dan saltos al cargar.
- **App instalada:** se abre directamente en el generador, en el idioma elegido, y funciona sin conexión desde la primera visita.
- **Menú «Crear» a la vista en portátiles:** en la cabecera, el idioma pasa a ser un globo con su código.
- **Calculadora:** los resultados se destacan, entiende valores como «1.500» o «2 €» y avisa cuando no entiende lo escrito.
- **Cartel:** en A3 y A2 tiene la misma composición que en A4, con letra grande, y un título largo pasa a dos líneas.
- **Aviso antes de usar el ejemplo:** la galería y el cartel preguntan antes de usar los textos de ejemplo cuando aún no se ha escrito nada.
- **API pública:** la cuota del día vuelve cuando falla un lote, y la documentación permite cargar los archivos y explica los errores.
- **Guías para colegios y asociaciones:** indican el límite de 30.000 números, y la de colegios empieza con un resumen de los pasos.
- **Un sorteo más fácil de entender:** la «semilla» pasa a llamarse «código público del sorteo», y obtenerlo de drand es el primer paso.
- **Pregunta antes de borrar:** «Empezar de nuevo» y «Limpiar todo» piden confirmación cuando hay trabajo que perder.
- **Descargas:** los botones muestran que el archivo se está preparando y no lo descargan repetido.
- **Compartir:** el botón de la cabecera envía la página en la que está, y los enlaces se abren en su idioma.
- **Guías enlazadas con las herramientas:** los pasos llevan al sorteo, al editor, a la calculadora y a las demás páginas.
- **Autorización en Portugal:** las preguntas frecuentes dicen que se pide al ayuntamiento (câmara municipal), con un enlace a la norma.
- **Errores junto al campo:** en «Crear», la explicación aparece debajo de lo que hay que corregir, y «Generar PDF» sin nombre lleva directamente al campo.
- **Resultado a la vista:** el progreso y los archivos listos quedan justo debajo de «Generar PDF», y la pantalla le lleva hasta allí.
- **Imprimir al tamaño correcto:** al descargar, le recordamos que debe elegir «Tamaño real» o 100 %.
- **Hoja de pedido para la imprenta:** indica que la numeración ya viene en el PDF y tiene espacio para el perforado y los talonarios.
- **Política de privacidad:** dice cuánto tiempo se guarda cada cosa, qué queda en las copias de seguridad y cuándo el sorteo se conecta a un servicio externo.
- **Fallos en su navegador:** el sitio sabe que una página ha fallado solo por tres códigos, sin nada que le identifique.
- **El sorteo explicado:** la página dice cómo sortear, por qué se puede comprobar el resultado y cómo dejar fuera los boletos sin vender.
- **Herramientas conectadas:** desde la lista de precios, el cartel, el calendario y la calculadora se llega al generador, y la calculadora lleva la cantidad de boletos.
- **Barra del navegador:** en el móvil, toma el color del tema elegido.
- **«Modelo» en vez de «template»:** en la versión portuguesa, el archivo de Canva tiene ahora el mismo nombre en todas las páginas.
- **Mensajes de error:** dicen qué hacer a continuación, con los nombres de los botones de Canva en su idioma.
- **Página de inicio, «Acerca de» y preguntas frecuentes:** todas dicen 23 idiomas y explican mejor qué pasa con su plantilla.
- **Hoja de control de ventas:** el nombre de la rifa y los encabezados se leen en ruso, griego, polaco, checo, chino, japonés y coreano.
- **Calculadora:** por encima del límite de números por pedido, indica en cuántos pedidos dividir y prepara el primero.
- **Resultados de búsqueda:** las descripciones de las páginas son más completas en varios idiomas.
- **Logotipo y QR en su sitio:** con la posición «Automático», se colocan en un espacio libre de la rifa. Si tapan un número, la vista previa avisa.
- **Precios como se escriben:** el precio del boleto y la calculadora reconocen más monedas, como «kr. 5» o «50.000đ». Un precio mal escrito se rechaza en lugar de adivinarse.
- **Vales por tamaño:** en una lista de precios con dos tamaños, sale un vale para cada uno, con su precio.
- **Sorteo y licencia:** la guía y las preguntas frecuentes explican drand y recuerdan que, en Portugal, el método debe acordarse con el ayuntamiento antes de vender.
- **Tarjeta del ganador:** acepta el identificador de la rifa, y las leyendas se leen bien en todos los idiomas.
- **Panel del dueño:** las metas que se están escribiendo ya no se pierden, y una caída breve de la base de datos ya no deja huecos en las estadísticas.
- **Crear rifas, más fácil:** solo se ve lo esencial; el resto está en «Más opciones» y «Listas y compartir», que se abren solos cuando hace falta. Cada paso completado lleva una marca, se indica lo que falta para generar y, tras descargar, se sugieren la hoja de control y el sorteo.
- **Menos ruido arriba:** los comentarios y el informe de problemas pasan al menú, y el pie enlaza las licencias.
- La página de inicio muestra en cuatro tarjetas lo que puede hacer, las ventajas aparte y una descripción de cada herramienta.
- Los títulos y descripciones de los buscadores hablan primero del generador de rifas y menos de Canva.

### Corregido
- **Boletos de la galería en el idioma elegido**: «N.º», «Nombre:», «Tel.:» y el texto de ejemplo salían siempre en portugués. Las letras «Đ», «Ď» y «ď» ya no salen como un cuadrado. Las miniaturas del selector de diseños también cambian con el idioma.
- **Un sitio más seguro**: nuevos límites para archivos e imágenes enormes, PDF dañados y exceso de peticiones. Las direcciones IP dejan de aparecer en los registros del servidor, y la página del QR avisa de que un boleto copiado muestra el mismo código.
- **Dos rifas a la vez:** cada pestaña tiene su propio trabajo y los diseños ya no se mezclan.
- **Recargar la página:** se conservan el prefijo, los números a saltar, el nombre y todas las demás opciones.
- **La red falla a medias:** la generación avisa y se reanuda sola, y un fallo ya no deja el sitio en blanco ni borra lo escrito.
- **Mensajes sin conexión:** las herramientas dicen qué falló y las vistas previas vuelven al recuperar la conexión.
- **Aviso de sesión caducada:** solo aparece a quien perdió archivos, nunca en las páginas que no generan nada.
- **Boletos de la galería:** un título largo ya no queda bajo el número, y todos los premios tienen la misma letra, legible incluso con 10.
- **Cartel más legible:** el nombre de la asociación y las líneas libres se leen bien en todos los diseños, y sin título se indica qué falta.
- **Calendario de actividades:** cada día ocupa una fila alineada y las opciones usan el color del tema.
- **Letra grande y móvil:** tocar un campo en el iPhone ya no amplía la página, y con la letra al doble ya no hay que arrastrar a los lados.
- **Navegar con el teclado:** el contorno se ve bien en la cabecera en todos los temas, y la cabecera ya no ocupa dos líneas.
- **Copia de seguridad:** incluye los códigos de «Mis guardados» y los diseños compartidos por enlace.
- **Enlace del sorteo:** lleva siempre al resultado que estaba en pantalla, aunque después se cambien los campos.
- **Archivos de la sesión:** ya no desaparecen a los 30 minutos mientras se está usando la página.
- **Cambiar de plantilla con el servidor ocupado:** o cambia todo o queda como estaba; las dos ya no se mezclan.
- **«Mis guardados»:** guarda siempre lo que está en pantalla y recupera todas las opciones, incluidos el QR, la firma y las marcas de corte.
- **Lista de precios:** avisa junto al campo cuando un precio no es válido, y cambiar la ocasión ya no borra los artículos con precio o foto.
- **Lista de precios o diseño compartido:** abrir el enlace ya no borra lo que estaba preparando; puede volver a lo suyo.
- **Tarjeta del ganador:** los premios y números largos ya no salen cortados.
- **Lectores de pantalla y teclado:** los números sorteados se anuncian, y la foto de un artículo de la lista de precios se añade sin ratón.
- **Editor en otros idiomas:** la plantilla inicial aparece en el idioma del sitio.
- **Ejemplo resuelto:** la guía dice que el caso es inventado y las cuentas están bien.
- **Páginas de ayuda:** el registro de cambios pliega las versiones antiguas, «Contacto» indica siempre una vía que funciona, y «Página no encontrada» lleva al inicio y a las guías.
- **Número entre otras palabras:** si el número de ejemplo está en el mismo cuadro de texto que otras palabras, estas se quedan en su sitio y el número ya no sale encima.
- **Dígitos con un diseño listo:** quien usa la galería ya no los ve como obligatorios.
- **Textos con «0001»:** la galería explica qué cambiar cuando un texto se confunde con el número del boleto.
- **Hoja de pedido para la imprenta:** ya no dice «solo en negro» cuando las rifas son en color, y se lee en ruso, griego, chino, japonés y coreano.
- **Copias de seguridad:** en el cambio de año también se sustituyen al cabo de 8 semanas.
- **Tutorial:** todos los temas quedan en la página, así que la búsqueda del navegador los encuentra.
- **Vídeos:** los que se veían en blanco antes de reproducirse tienen ahora una imagen de portada.
- **Singular y plural:** con una sola rifa se lee «1 número» y «1 página», y el tamaño de los archivos usa la coma o el punto de su idioma.
- **Dinero en la calculadora:** en Portugal se escribe «1500,00 €», y el beneficio muestra el porcentaje que entró en las cuentas.
- **Calendario de actividades:** empieza en el día de hoy donde usted está, y «Añadir día» ya no repite días.
- **Título del cartel:** se lee con cualesquiera colores que elija.
- **Enlaces y códigos:** cuando no se puede guardar o abrir, el mensaje lo dice así, y un enlace que no es de un diseño ya no provoca un error inesperado en el editor.
- **Sin JavaScript:** el aviso sale en el idioma de la página, y también están los enlaces a los Términos, la Privacidad y el registro de cambios.
- **Política de privacidad:** dice que el nombre dado a un guardado también queda en el servidor cuando pide un código.
- **Licencia en Brasil:** en portugués de Brasil, las guías, las preguntas frecuentes y el aviso del generador remiten al Ministério da Fazenda, y no al ayuntamiento.
- **Sesión caducada:** la página avisa y retira la descarga que ya no funcionaba.
- **Vista previa:** el título muestra los números que hay en la hoja, incluso con saltos y series, y si el servidor está ocupado vuelve a intentarlo sola.
- **Muchas rifas por hoja:** con más de 24, «Generar PDF» pide siempre confirmación.
- **Plantillas giradas o recortadas:** los números salen derechos, o la página indica por qué el PDF no sirve.
- **Series parecidas:** «a-» y «A-» ya no se borran los archivos la una a la otra, y un prefijo con barra ya funciona.
- **Nombre de la rifa en el QR:** las letras con tilde se mantienen, sin la tilde, en lugar de desaparecer.
- **Valores no válidos:** algunos daban un error inesperado; ahora el mensaje dice qué corregir.
- **Editor de rifas:** el contorno sigue los textos girados, y «Duplicar» respeta el límite de imágenes.
- **Cartel de ejemplo:** respeta el formato, los colores, el logotipo y el fondo que eligió.
- **Lista de precios sin pérdidas:** lo que escribe mientras se prepara una fotografía se conserva, y el título y los combos siguen el idioma.
- **Sorteo con varios premios:** el código de drand va al premio correcto, y un campo vacío ya no cuenta como cero.
- **Un solo boleto:** se lee «1 boleto» en el importe a recaudar, y los avisos ya no tienen palabras con «(s)».
- **App de Windows (próxima versión):** cambiar el tema o el idioma ya no cierra la lista de precios, el cartel, el calendario ni el editor, y salir con cambios sin guardar pregunta antes. Los archivos guardados vuelven a abrirse iguales.
- **Política de privacidad:** explica qué ocurre cuando ve un vídeo de YouTube en el blog.
- **Series en los diseños listos:** el prefijo («A-») cabe dentro del recuadro del número y en el talón, sin tapar el «N.º».
- **Aviso de sesión:** «caducará pronto» ya no aparece mientras escribe en el generador.
- **Imágenes en el cartel y en el editor:** el mensaje de una imagen rechazada indica el límite correcto, y el editor nunca pasa de 5 imágenes.
- **Lista de precios en la app de Windows (próxima versión):** abrir un archivo o elegir otra ocasión ya no borra el trabajo sin preguntar.
- **Textos:** corregidos el portugués de Brasil, las etiquetas de recogida en ruso, polaco y ucraniano, y lo que dice el tutorial sobre el sangrado.
- **Accesibilidad y aspecto:** mejor contraste en algunos temas, opciones más fáciles de tocar en el móvil, mejor uso con lector de pantalla y teclado, y la página ya no se desplaza de lado con nombres largos en los comentarios ni en Safari.
- **Generador y QR:** los mensajes de error indican el límite correcto, se avisa cuando el nombre de la rifa pierde letras en la página del QR, un código alterado ya no parece confirmado, la galería dice cuántos PDF salen y la vista previa se rehace al volver a cargar un diseño.
- **Archivos descargados:** el nombre sale en el idioma del sitio.
- **Lista de precios, calendario y editor:** con dos tamaños ya nada se superpone, las horas y etiquetas se leen mejor, en hindi las páginas se abren sin error, una actividad nueva empieza en un día que cuenta, cada pestaña guarda su lista, el enlace antiguo deja de verse tras cambiar algo y en el editor ya se puede escribir el ancho, el alto y el tamaño de la letra.
- **Textos:** nombres de botones corregidos en ucraniano, alemán y sueco, portugués de Brasil sin restos de Portugal, mensajes en chino sin «lotería», «1 artículo» en singular y guías con prefijos que el generador acepta.
- Aplicación de Windows: en el editor, una medida imposible se corrige al momento en lugar de bloquear el diseño; en el calendario, una actividad nueva empieza en el primer día que cuenta y la etiqueta «No cuenta» se lee entera.
- En neerlandés, italiano, rumano y catalán, el texto trata ahora a quien lee siempre del mismo modo, en la interfaz, los tutoriales y las páginas de ayuda.

## 3.104.0 — 2026-12-04

### Novedades
- **Glosario de errores en el panel de administración** (pestaña «Erros»): cada firma del libro de errores tiene ahora una explicación en lenguaje sencillo de lo que suele significar y si el responsable puede ignorarla o debe revisar el código, junto al tipo, la ruta, la clase y el sitio que ya aparecían. Sin datos nuevos: solo interpreta lo que el panel ya tenía.

## 3.103.0 — 2026-12-03

### Mejorado
- **Más países y robots con nombre en las estadísticas:** el informe diario y el panel de administración ahora muestran el nombre de cualquier país (antes solo unos 20 lo tenían) y, en las visitas de robots, el nombre de los conocidos (Googlebot, Bingbot, Facebook, AhrefsBot, SemrushBot, PetalBot, Applebot, DuckDuckBot o «Otro robot»). El navegador en bruto nunca se guarda: solo este nombre de una lista cerrada llega a las estadísticas.

## 3.102.0 — 2026-12-03

### Novedades
- **Nueva página «Preguntas frecuentes»** (`/perguntas-frequentes`, en el menú «Ayuda»): 12 preguntas y respuestas reales sobre el servicio — si es gratis, las cuentas, qué pasa con los archivos subidos, los límites de números y tamaño, qué demuestra el código QR del boleto, cómo es verificable el sorteo, el móvil y la instalación como app, los idiomas, la app de Windows y la licencia de la rifa. En los 23 idiomas, con datos estructurados `FAQPage`.

## 3.101.0 — 2026-12-03

### Novedades
- **Calculadora de rentabilidad de la rifa** (`/calculadora-de-rifa`): una herramienta de planificación, solo en el navegador, para calcular la ganancia antes de fijar el precio del boleto — escriba el costo de los premios, otros costos, el precio del boleto y cuántos espera vender, y vea la facturación, la ganancia y cuántos boletos necesita vender solo para cubrir los costos.

## 3.100.0 — 2026-12-03

### Novedades
- **Nuevo glosario de términos de la rifa** (`/glossario-de-rifas`): una página de referencia que explica en lenguaje sencillo los términos del sitio y del generador — serie y prefijo, talón, sangrado, hoja de control, sorteo verificable y su semilla, galería de diseños, plantilla, marcas de corte, QR de verificación, número a saltar, hoja y boleto, lote de la API, lista de precios, vale de fichas, el archivo de los dígitos, etiquetas de recogida y el editor de plantillas. Enlazado desde el menú «Ayuda» y el índice «Cómo hacer».

## 3.98.0 — 2026-11-28

### Mejorado
- **Guía «Cómo hacer una rifa para la asociación» reescrita**: deja de nombrar a otros públicos (clubes, bomberos) en su propia introducción; ahora habla de la junta que responde ante la asamblea general, los estatutos, las cuotas de los socios y el tesorero que revisa las cuentas antes de la asamblea.

## 3.97.0 — 2026-11-27

### Mejorado
- **Guías «Cómo hacer una rifa para el colegio» y «…para los bomberos» reescritas**: dejan de compartir la estructura y las frases de las demás guías por público. La del colegio habla ahora de quién decide (la asociación de padres o el consejo escolar), del calendario escolar (reunión de padres, fin de trimestre), y advierte, en el propio texto y no solo en un consejo, de no escribir nunca el nombre de un alumno ni otros datos personales en el boleto. La de los bomberos habla de la propia dirección o mando del cuerpo, de un motivo concreto (un vehículo, mangueras, equipo de protección), de la venta de puerta en puerta de uniforme y del código QR de verificación para mantener la confianza de quienes compran año tras año.

## 3.96.0 — 2026-11-27

### Mejorado
- **Las guías del club y de la fiesta de barrio tienen ahora contenido propio**: `/rifas-para-clubes` y `/rifas-para-festas` dejan de repetir casi el mismo texto de las demás guías por público; ahora hablan de la realidad de cada una: la junta y los colores del club, los patrocinadores; la comisión de vecinos (o solo un grupo de vecinos, sin asociación formal) y quién se responsabiliza del dinero hasta el sorteo.

## 3.95.0 — 2026-11-27

### Corregido
- **Título de la página inicial tras cargar**: solo mostraba «Gerador de Rifas» en vez del título completo que el servidor ya envía a quien no ejecuta JavaScript; React ahora repone el título correcto.
- **Salto visual en la cabecera**: medir qué cabe junto al nombre de la app podía, por un instante, hacer que la cabecera pasara a dos líneas y empujara el resto de la página hacia abajo; se encontró la causa real (no eran los anuncios) y se corrigió.

### Mejorado
- **La página inicial no pierde la explicación ni los guías al montarse**: «Cómo funciona», el tutorial, el vídeo, «Acerca de» y los guías «Cómo hacer» también viven ahora en el cuerpo de la página, no solo en el menú «Ayuda».
- **Los idiomas cargan en paralelo**: pedir los textos de la interfaz ya no espera a la lista de idiomas solo para decidir el idioma de la página, lo que adelanta la 1.ª pintura con contenido en móviles y conexiones lentas.
- **Guía «Cómo hacer una rifa para la parroquia» con voz más propia**: decidir con el consejo parroquial, el sorteo verificable como respuesta a la confianza de quien compra, y ya no nombra una autoridad local concreta (varía según la región).

## 3.94.0 — 2026-11-26

### Corregido
- **Letra pequeña en la galería de diseños, en el móvil**: dentro del panel «¿Sin plantilla? Elija uno de la galería», la lista «Cuántos premios», el formato de la fecha y el campo «texto antes de la fecha» aparecían a 14 px, como los tres campos ya corregidos en la versión anterior. Ahora tienen al menos 16 px.
- **El paso 2 solo dice «(obligatorio)» cuando realmente falta**: al elegir un diseño de la galería (que ya trae los dígitos listos), el título del paso 2 deja de decir «(obligatorio)» mientras el campo esté relleno.

### Mejorado
- **La descripción de la página de inicio ya no exige Canva**: la descripción que aparece en los buscadores solo hablaba de la plantilla de Canva; ahora también dice que se puede elegir un diseño ya hecho de la galería, sin necesitarlo.

## 3.93.0 — 2026-11-26

### Corregido
- **Letra pequeña en tres campos en el móvil**: los campos del máximo por archivo, el color de los números y el nombre de los archivos mostraban el texto por debajo de 16 px, lo que hace que iOS Safari amplíe automáticamente al enfocar. Ahora tienen el mismo tamaño que los campos vecinos.

### Mejorado
- **«Acerca de» dice quién hace el Generador de Rifas**: cuando el responsable del servicio se identifica (la misma configuración de los Términos y la Privacidad), la página «Acerca de» dice ahora quién lo creó y lo mantiene, y que la app para Windows llegó primero.

## 3.92.0 — 2026-11-26

### Corregido
- **Texto del paso 4 («Destino») en el sitio**: el tutorial y la página de inicio decían «elija la carpeta donde guardar los PDF», cierto solo en la app de Windows — en el sitio, los archivos se descargan automáticamente por el navegador. El texto del sitio ya no habla de ninguna carpeta.

## 3.91.0 — 2026-11-26

### Mejorado
- **La galería de diseños gana el mismo peso visual que subir la plantilla**: en la página de inicio, elegir un diseño ya hecho (sin necesitar Canva) deja de ser un enlace secundario escondido debajo de la subida del PDF — ahora tiene una caja con el mismo protagonismo.
- **Más enlaces entre páginas**: las guías del sorteo y del preçario pasan a enlazar con su propia herramienta (`/sorteio`, `/precario`) en lugar del generador de rifas, y la página de inicio también enlaza ahora con el índice de guías «Cómo hacerlo» (`/como-fazer`).

## 3.90.0 — 2026-11-26

### Corregido
- **La página en portugués ya no cambia de idioma sola**: visitar una dirección sin prefijo (`/`, `/tutorial`, …) sin que el navegador diga que el idioma es portugués — el caso de muchos rastreadores de buscadores y de algunos navegadores — hacía que el sitio reescribiera solo la URL y todo el contenido a inglés. Sin prefijo significa siempre portugués, como estaba previsto; los 21 idiomas con prefijo siguen funcionando igual. El `robots.txt` también deja de bloquear del todo `/api/linguas`, `/api/textos`, `/api/guia(s)` y la documentación de la API pública (`/api/v1/docs`), para que los buscadores puedan renderizar e indexar bien el sitio.

### Mejorado
- **Selector de idioma más rápido**: los nombres nativos de los idiomas en el selector (como «Tiếng Việt» o «Čeština») ahora usan la letra del sistema en vez de la de la marca, así la página ya no tiene que bajar glifos extra solo para mostrarlos — eso retrasaba el texto principal y a veces lo movía.

## 3.89.0 — 2026-11-26

### Mejorado
- **Tres bibliotecas de imágenes de contorno más en el preçario: Tabler Icons, Lucide y Material Symbols** (sin exigir crédito): más de 100 artículos ganaron alternativas de estas bibliotecas, elegidas una a una para representar de verdad el artículo (a diferencia de las anteriores, no hay forma automática de encontrarlas). A diferencia de las imágenes en color, estas se pintan del color del texto del momento — del sitio, de la app Windows o del papel elegido en el PDF — para no quedar nunca invisibles en un tema oscuro o un papel oscuro.

## 3.88.0 — 2026-11-21

### Mejorado
- **Dos bibliotecas más de imágenes en el preçario: Twemoji y OpenMoji**: se suman al Noto Emoji y al Fluent Emoji 3D, sin quitar ninguna imagen que ya hubiera — el selector ahora agrupa las imágenes por biblioteca, con el nombre de cada una. El Twemoji (CC BY 4.0) y el OpenMoji (CC BY-SA 4.0) piden crédito a los autores, que aparece en la Política de privacidad y, solo cuando se usa de verdad una de esas imágenes, en el pie del PDF y de las etiquetas de recogida generados.

## 3.87.0 — 2026-11-21

### Mejorado
- **Más imágenes a elegir en el preçario, del Fluent Emoji 3D de Microsoft (licencia MIT, sin exigir crédito)**: los 93 artículos del catálogo ganaron, además de las imágenes Noto Emoji de siempre, una alternativa en estilo 3D allí donde exista para ese código, sin quitar ninguna de las que ya había.

## 3.86.0 — 2026-11-21

### Mejorado
- **Espacio entre las rifas y marcas de corte entre cada una**: al activar las marcas de corte, el hueco que antes solo agrandaba el margen pasa a ser espacio entre cada rifa, y las marcas (antes solo en los márgenes de la hoja) aparecen ahora también entre cada rifa.

## 3.85.0 — 2026-11-21

### Corregido
- **Página 404 de verdad**: un enlace erróneo mostraba el generador escondido bajo el estado 404. Ahora aparece una página real de «Página no encontrada», traducida, con el enlace para volver.
- **Icono de reserva (favicon.ico)**: para herramientas antiguas que solo miran esa ruta.

## 3.84.0 — 2026-11-21

### Novedades
- **Diseño «Cumpleaños» en la galería y en el preçario**: globos, banderines y confeti en rosa, turquesa y amarillo — el 25.º diseño que se suma a los ya existentes, para que la fiesta de cumpleaños tenga su propio estilo en las rifas, el preçario y los vales.

## 3.83.0 — 2026-11-21

### Mejorado
- **Más imágenes a elegir por artículo del preçario**: cada artículo del catálogo puede tener ahora hasta 8 imágenes (antes 5) — los 93 ganaron al menos una alternativa nueva, elegida a juego (el agua ganó una ola, el café un mate, la tarta confeti…).

## 3.82.0 — 2026-11-20

### Corregido
- **Márgenes desiguales al llenar la hoja con menos rifas de las que cabían**: pedir menos rifas por hoja que el máximo las dejaba pegadas arriba a la izquierda, con todo el hueco abajo a la derecha — la guillotina recta ya no las separaba bien. Ahora quedan siempre centradas, con el mismo margen en los cuatro lados.

## 3.81.0 — 2026-11-20

### Novedades
- **Etiquetas de recogida**: ¿se paga en un sitio y se recoge en otro? En la página de la lista de precios, cada artículo se convierte en una etiqueta con la imagen, el nombre, el precio (si quiere) y la zona donde se recoge (la barra, la cocina…), con las copias que elija, 24 por hoja A4 con guías de corte y un color por zona. Un combo da una etiqueta por artículo, cada una en la zona de su sección (sitio y app de Windows; con tutorial y vídeos).

## 3.80.0 — 2026-11-20

### Novedades
- **Combos entre secciones en la lista de precios**: una de 2 a 4 artículos del catálogo, incluso de secciones distintas (por ejemplo, un bocadillo y una bebida), en un solo precio. El combo aparece en una sección nueva, «Menús y combos», con las imágenes de los artículos una junto a otra, y puede tener un nombre propio (sitio y app de Windows).

## 3.79.0 — 2026-11-20

### Novedades
- **Colores y logotipo en la lista de precios**: puede cambiar el color principal, el de acento y el del papel del diseño (los precios se ajustan solos para leerse siempre) y poner el logotipo de su asociación (PNG o JPG) en la cabecera, a la izquierda o a la derecha, o en el pie (sitio y app de Windows). Los colores y el sitio quedan en el archivo de la lista y en el enlace compartido; el logotipo solo sirve para dibujar la vista previa y el PDF y nunca se guarda.

## 3.78.0 — 2026-11-20

### Novedades
- **Hasta 5 imágenes a elegir por artículo**: en la lista de precios, pulse la imagen de un artículo del catálogo y elija la que más le guste entre hasta 5 (el agua puede ser una gota, un grifo, hielo, un vaso…). La elección se ve en el PDF y se guarda en el archivo de la lista y en el enlace compartido (sitio y app de Windows).

## 3.77.0 — 2026-11-20

### Mejorado
- **Listas y filas de la lista de precios más ordenadas**: todas las listas desplegables del sitio tienen ahora el aspecto de los demás campos, con una flecha que sigue el tema (claro y oscuro). En la lista de precios, la × para quitar un artículo y el botón de la foto ocupan mucho menos espacio, los precios ya no saltan a una segunda línea y, en el móvil, el nombre queda arriba y los campos debajo.

## 3.76.0 — 2026-11-20

### Novedades
- **Fotos propias en la lista de precios**: en cada artículo puede pulsar «Foto» y poner una imagen suya (PNG o JPG) en lugar del icono (hasta 20 por lista; sitio y app de Windows). La foto se reduce en su ordenador y solo sirve para dibujar la vista previa y el PDF: no se guarda en el servidor, ni en el archivo de la lista, ni en el enlace compartido.

## 3.75.0 — 2026-11-20

### Novedades
- **Compartir la lista de precios por enlace** (en el sitio, cuando el servicio tiene base de datos): «Compartir por enlace» en la página de la lista crea un enlace que cualquiera puede abrir para ver y continuar su lista (textos, artículos, precios y diseño). Se guarda 90 días desde el último acceso, sin nada sobre quién la comparte; la Política de privacidad se actualizó.

## 3.74.0 — 2026-11-20

### Novedades
- **Dos tamaños en la lista de precios**: active «Dos tamaños (dos precios por artículo)» (sitio y app de Windows) para escribir dos precios en cada artículo (por ejemplo, pequeño y grande, o el artículo y el menú). Las dos columnas salen alineadas, con los nombres que elija encima («Pequeño» y «Grande» por defecto), y se guardan en el archivo de la lista.

## 3.73.0 — 2026-11-20

### Novedades
- **Tarjetas de mesa**: en el formato de la lista de precios elija «Tarjetas de mesa (4 por hoja A4)» (sitio y app de Windows) y la lista sale en tarjetas A6, cuatro en una hoja A4 con guías de corte, listas para imprimir y cortar para las mesas (hasta 12 artículos).

## 3.72.0 — 2026-11-20

### Novedades
- **Lista de precios en «pizarra»**: un diseño nuevo en la lista «Ocasión y tema» (y en la app de Windows): fondo verde oscuro de pizarra escolar, marco de madera y texto a tiza (blanco y amarillo), ideal para el puesto, la terraza o el aula.

## 3.71.0 — 2026-11-20

### Novedades
- **Vales de fichas numerados** (en la lista de precios, con una moneda inventada; y «Extras → Lista de precios… → Vales numerados…» en la app de Windows): elija cuántas fichas vale cada vale, el título y una nota, vea el vale con el diseño de la lista y créelos. Continúa en el generador de rifas, que numera los vales con series, QR de verificación y hojas listas para imprimir.

## 3.70.0 — 2026-11-20

### Novedades
- **Generador de listas de precios para fiestas** (`/precario`, y «Extras → Lista de precios…» en la app de Windows): elija la ocasión (se sugiere la de la época) y los artículos de un catálogo con imágenes, escriba los precios en la moneda de su país o en una inventada (fichas…) y descargue el PDF (o una imagen) listo para imprimir, en A5, A4 o A3 y con los 24 diseños de la galería. También hay una guía nueva: «Cómo hacer la lista de precios de una fiesta».

## 3.69.0 — 2026-11-19

### Novedades
- **Portugués de Brasil** (`/pt-br`): el sitio, las guías y las páginas legales existen también en portugués de Brasil, con su vocabulario, una Política de privacidad adaptada a la LGPD brasileña y el idioma elegido solo cuando el navegador está en pt-BR. El portugués de Portugal sigue igual, sin prefijo en la dirección.

## 3.68.0 — 2026-11-19

### Novedades
- **Tres guías nuevas, por tema** (no por público): cómo numerar los boletos de una rifa, cómo hacer un sorteo verificable (enlaza con la página «Sorteo») y cuántos boletos hacer y a qué precio. Están en «Todas las guías» (`/como-fazer`), en 22 idiomas.

## 3.67.0 — 2026-11-19

### Novedades
- **Índice de guías «Cómo hacer»** (`/como-fazer`): una página con todas las guías y un resumen de cada una; cada guía termina con enlaces a las demás. También en el menú «Ayuda» («Todas las guías»).
- Las guías y el índice indican a Google su ruta (Inicio › Cómo hacer › guía) para mostrarla en los resultados.

## 3.66.0 — 2026-11-19

### Novedades
- **Invitación a dejar un comentario:** después de descargar las rifas, aparece (una sola vez por dispositivo) un aviso discreto que invita a dejar un comentario, anónimo si lo desea. Puede descartarlo con «Ahora no».

## 3.65.0 — 2026-11-19

### Mejorado
- **Un sitio más ligero y más seguro:** quien solo genera rifas descarga un 24 % menos de código (el panel de administración, el editor de plantillas y el sorteo solo se cargan al abrir la página). El sitio también envía ahora cabeceras de seguridad y responde a verificadores de enlaces y a vistas previas al compartir.

## 3.64.0 — 2026-11-19

### Novedades
- **Copia de seguridad semanal de los datos del panel de administración:** cada lunes el servicio guarda, en el almacenamiento del mismo proveedor de la base de datos, una copia del historial, los objetivos, el registro de acciones, los comentarios y los textos de SEO (últimas 8 semanas), con un script para restaurarla.

## 3.63.0 — 2026-11-19

### Novedades
- **Rendimiento real del sitio en las estadísticas:** el panel de administración muestra, por día, cuánto tarda en aparecer la página, cuánto se mueve el contenido y cuánto tarda en responder a un clic, medido en los navegadores de los visitantes (móvil y ordenador). Solo tres números anónimos por visita; se actualizó la Política de privacidad.

## 3.62.0 — 2026-11-19

### Novedades
- **Origen de las visitas en las estadísticas:** el panel de administración muestra ahora de dónde vienen las visitas, en categorías generales (búsqueda, redes sociales, correo, otros sitios o directas) y por campaña (utm_source), para medir una difusión. Nunca se guarda la dirección de la página de origen ni la IP; se actualizó la Política de privacidad.

## 3.61.0 — 2026-11-19

### Novedades
- **Registro de acciones en el panel de administración:** se guarda durante 400 días quién hizo qué y cuándo en el panel (entradas, comentarios borrados u ocultos, claves de la API, textos de SEO, objetivos), sin datos de visitantes ni contraseñas.

## 3.60.0 — 2026-11-19

### Novedades
- **Objetivos diarios en el panel de administración:** el responsable fija una meta por día (sesiones, generaciones, números generados, descargas…) y ve si el último día la cumplió, la media de los últimos 7 días y en cuántos se alcanzó; el informe diario por correo lleva la misma sección.

## 3.59.0 — 2026-11-19

### Novedades
- **Comentarios con estado en el panel de administración:** el responsable puede marcar cada comentario como leído, favorito u oculto (un comentario oculto deja de aparecer en la página pública, pero no se pierde), filtrar por estado y ver cuántos quedan por leer.

## 3.58.0 — 2026-11-19

### Novedades
- **Cuotas del alojamiento gratuito en el panel de administración:** muestra cuántas de las 750 horas mensuales de Render ha gastado el servicio (con la proyección hasta fin de mes) y cuánto espacio ocupa la base de datos en el plan gratuito de Neon, con aviso en el informe diario por correo antes de que se agoten.

## 3.57.0 — 2026-11-19

### Novedades
- **Marcas de versión en los gráficos del panel de administración:** cada gráfico diario señala el día en que llegó una versión nueva de la app (y el informe diario dice cuál), para relacionar una subida de errores o del tiempo de respuesta con la actualización que la causó.

## 3.56.0 — 2026-11-19

### Novedades
- **Resumen semanal y mensual por correo para el responsable del sitio:** los lunes llega el resumen de la semana y el día 1 el del mes, con los totales comparados con el período anterior y una miniatura de cada día. Leen del historial permanente. Solo recuentos.

## 3.55.0 — 2026-11-19

### Novedades
- **Alertas inmediatas por correo para el responsable del sitio:** si hay una racha de errores del servidor, reinicios del motor, memoria cerca del límite o la base de datos sin respuesta, llega un aviso al instante (sin esperar al informe diario y sin repetirse durante 6 horas). Solo recuentos.

## 3.54.0 — 2026-11-19

### Novedades
- **Historial permanente en el panel de administración:** tras la medianoche se guarda un resumen de cada día, por lo que la evolución diaria muestra ahora meses y hasta 2 años (antes solo 90 días). Solo recuentos, como el resto del panel.

## 3.53.0 — 2026-11-19

### Novedades
- **Informe diario por correo para el responsable del sitio:** cada día, justo después de la medianoche, llega un correo con todo lo registrado en el día que acaba de terminar (uso, público, errores y recursos del servidor), comparado con la media de los 7 días anteriores, para seguir la app sin abrir el panel. Solo recuentos: nunca datos de los visitantes.

## 3.52.0 — 2026-11-19

### Mejorado
- **Comentarios sin dirección IP:** en lugar de la IP, se guarda solo el país desde el que se envió el comentario (solo lo ve el responsable del sitio). La dirección IP ya no se guarda: las de los comentarios anteriores se borraron y se actualizó la Política de privacidad.

## 3.51.0 — 2026-11-19

### Novedades
- **Comentarios:** una página «Comentarios» donde todos ven lo que opinan los demás del generador, y una página para dejar el suyo: puede permanecer anónimo/a o mostrar un nombre (sin nombre aparece «Visitante n.º …»). La dirección IP se guarda solo para el responsable del sitio, para frenar abusos, nunca se muestra y se borra a los 90 días.
- **Informar de un problema:** nueva página donde describe un error y, al pulsar «Abrir», se crea directamente en el GitHub del proyecto, sin necesidad de cuenta (su IP no se envía y la información técnica del navegador solo va si la añade).
- Las dos páginas y los botones «Comentarios» e «Informar de un problema» están a la vista en la cabecera, el menú y el pie de página; la Política de privacidad (22 idiomas) explica qué se guarda.

## 3.50.0 — 2026-11-18

### Mejorado
- **Cabecera que se adapta a la pantalla:** todas las opciones quedan a la derecha, en una sola fila y sin huecos, y a medida que la pantalla se reduce pasan una a una a un menú «hamburguesa» (primero el modo claro/oscuro y el estilo, al final el donativo). En el móvil solo quedan el nombre de la aplicación y el botón del menú, que se abre con las páginas, la ayuda, compartir y los ajustes.

## 3.49.0 — 2026-11-18

### Novedades
- **Panel con la evolución día a día:** una nueva vista «Evolución diaria» muestra, a lo largo de hasta 90 días, todo lo que el servidor guarda en la base de datos (sesiones, generaciones, números generados, idiomas, países, estilos, galería, editor, API, peticiones, tiempos de respuesta, CPU y memoria…), con la tendencia de cada indicador y la descarga de todo en CSV. Es una función del panel del propietario: los visitantes no notan diferencia.

## 3.48.0 — 2026-11-18

### Mejorado
- **Menú «Ayuda» en la cabecera:** el tutorial, el vídeo y las guías «Cómo hacerlo» pasan a una sola pestaña, «Ayuda». La cabecera es más corta y el nombre de la aplicación se ve siempre completo y en una sola línea, en cualquier idioma y tamaño de pantalla.

## 3.47.0 — 2026-11-15

### Mejorado
- **Galería de plantillas:** la lista de diseños ya no queda cortada ni fuera de sitio en algunos temas; cada premio tiene su número; todos los cuadros de texto muestran el límite de caracteres (por ejemplo 12/50); y el botón «Usar esta plantilla» ya no queda pegado al último cuadro.
- **Fecha del sorteo en un calendario propio:** en vez del campo del navegador (que mostraba «dd/mm/aaaa» y un selector en un idioma distinto del del sitio), hay un calendario en los 22 idiomas, con los meses y los días de la semana en el idioma elegido, la fecha escrita como la escribe ese idioma, el primer día de la semana correcto y los botones «Hoy» y «Borrar». Funciona con el teclado (flechas, Re Pág/Av Pág, Inicio/Fin, Intro y Esc).
- **«Acerca de» más completo:** el texto se ha reescrito, en los 22 idiomas, y explica para quién es el generador, qué hace, qué hacer tras imprimir, cómo protege la privacidad y dónde se puede usar.

## 3.46.0 — 2026-11-15

### Mejorado
- **Donativo más a la vista:** cuando el servicio tiene un enlace de donativo, el botón aparece ahora en la cabecera (junto a «Compartir») y, tras generar los archivos, con una frase de invitación. También sigue en el pie de página.

## 3.45.0 — 2026-11-14

### Mejorado
- **Galería de plantillas en una sola línea:** los 24 diseños se eligen ahora en una caja de una línea en la que cada opción muestra un mini dibujo de la plantilla, en vez de una larga lista de botones. Funciona con ratón, toque y teclado (flechas, Inicio/Fin, una letra, Intro y Esc).

## 3.44.0 — 2026-11-14

### Mejorado
- **Privacidad:** los recuentos de uso incluyen ahora el país de la visita (solo el código, deducido por la red del alojamiento; la dirección IP sigue sin guardarse). La Política de privacidad lo explica en las 22 lenguas.

## 3.43.1 — 2026-11-14

### Mejorado
- **Pie de página más limpio:** las guías «Cómo hacer» ahora solo aparecen en el grupo de la cabecera; ya no se repiten al final de la página.

## 3.43.0 — 2026-11-14

### Mejorado
- **Fecha del sorteo en un calendario:** en la galería de plantillas eliges la fecha en un calendario y luego cómo aparece en la rifa (31/12/2026, 31 dic 2026, 31 de diciembre de 2026 o con el día de la semana), escrita en el idioma del sitio. También se puede escribir a mano, ahora hasta 60 caracteres.
- **Textos más anchos:** las páginas de texto (guías, tutorial, términos…) ocupan ahora todo el ancho de la página, con menos líneas y párrafos.

## 3.42.0 — 2026-11-14

### Mejorado
- **Cabecera:** el nuevo grupo «Cómo hacer», junto al tutorial, reúne las guías (escuelas, asociaciones, clubes, bomberos, fiestas de barrio y parroquias). El botón «Compartir» pasó del pie a la cabecera, destacado, y su lista muestra los iconos de WhatsApp, Telegram, Facebook, correo y «Copiar enlace».

## 3.41.0 — 2026-11-14

### Mejorado
- **Vista previa automática:** al cambiar la plantilla, los dígitos, el logotipo o cualquier campo que altere la página final (números, dígitos, hoja, series, colores, QR…), la vista previa con números reales se rehace sola, sin pulsar «Vista previa». Si algo falla, el motivo aparece junto al visor, sin ventanas.

## 3.40.0 — 2026-11-14

### Novedades
- **De 3 a 10 premios en la galería:** en los 24 diseños de la galería eliges cuántos premios lleva la rifa (de 3 a 10; antes eran 3 como máximo). A partir de 6 pasan a dos columnas. También en la app de Windows.

## 3.39.0 — 2026-11-13

### Novedades
- **App de Windows 2.7:** la galería y el editor de plantillas aceptan ahora latín extendido, vietnamita, griego, cirílico, chino, japonés y coreano, como el sitio desde la 3.37 (el hindi, el árabe y el hebreo siguen sin estar). Se descarga desde la página del Changelog.

## 3.38.0 — 2026-11-13

### Novedades
- **Botón «Compartir»:** en el pie y, tras generar los archivos, en la tarjeta de entrega. Abre una lista corta (compartir del móvil o del ordenador, WhatsApp, Telegram, Facebook, correo y «Copiar enlace») para dar a conocer el generador a otras asociaciones, colegios y comisiones de fiestas. Los enlaces llevan solo la dirección del sitio en el idioma en que está: sin rastreo y sin guardar nada. Tiene tema en el tutorial y vídeo.

## 3.37.0 — 2026-11-13

### Novedades
- **Más letras en la galería y en el editor de plantillas:** los textos pueden usar ahora latín extendido (polaco, checo, rumano, turco…), **vietnamita, griego, cirílico (ruso, ucraniano)**, **chino, japonés y coreano**. El hindi, el árabe y el hebreo siguen sin estar (necesitan una tecnología de escritura que el generador de PDF no tiene) y dan un aviso en vez de una imagen estropeada. En los PDF solo cambia el texto escrito por quien usa; lo que ya salía igual sigue igual.

## 3.36.0 — 2026-11-13

### Novedades
- **Guía «Cómo hacer» para parroquias:** «Para parroquias» (enlace en el pie), con el paso a paso para hacer una rifa para la parroquia: fiestas del patrón, verbenas, obras, cestas de Navidad y catequesis. Está en las 22 lenguas y recuerda consultar en el ayuntamiento si la rifa necesita licencia.

## 3.35.0 — 2026-11-13

### Novedades
- **App de Windows 2.6:** el menú «Extras» gana «Guardar pedido…» y «Abrir pedido…» (un archivo .rifas con los números, el nombre, las series, los colores y las marcas de corte, sin plantilla ni rutas), el editor de plantillas puede añadir imágenes (PNG o JPG) y «Ver → Visual» pasa de 2 a los 14 temas del sitio (solo los colores). Incluye también lo que llegó desde la 2.4: el editor, los 24 diseños de la galería y las 22 lenguas.

## 3.34.0 — 2026-11-13

### Novedades
- **Tres guías «Cómo hacer» nuevas:** «Para clubes», «Para bomberos» y «Para fiestas de barrio» (enlaces en el pie), con el paso a paso para hacer una rifa en cada caso. Están en las 22 lenguas y recuerdan consultar en el ayuntamiento si la rifa necesita licencia.

## 3.33.0 — 2026-11-13

### Novedades
- **API pública por lotes** (`/api/v1`, con Swagger en `/api/v1/docs`): permite que otros programas generen varios pedidos de rifas a partir de una sola plantilla, con clave, cuotas diarias y límites. Quien usa el sitio pasa siempre primero.
- **Cuatro idiomas nuevos:** catalán, ucraniano, indonesio y vietnamita. El sitio y la app de Windows pasan a tener 22 idiomas, con tutorial, términos, privacidad, guías «cómo hacerlo» y capturas.
- **Textos para los buscadores editables por idioma:** el dueño edita en el panel de administración los títulos, las descripciones y las guías de cada idioma, guardados en la base de datos y sin nuevo despliegue.

## 3.32.0 — 2026-11-13

### Novedades
- **20 plantillas nuevas en la galería (24 en total):** Páscoa, Carnaval, Santos Populares, Coração, Praia, Halloween, Magusto, Futebol, Escola, Festival, Solidária, Bombeiros, Retro, Minimalista, Vindima, Arraial, Tesouro, Primavera, Inverno, Cinema. Todas dibujadas desde cero para este proyecto, con talón, en el sitio y en la app de Windows (donde la galería pasa a ser una lista desplegable).

## 3.31.0 — 2026-11-13

### Novedades
- **Editor de plantillas v2:** deshacer y rehacer (Ctrl+Z, Ctrl+Y), duplicar (Ctrl+D), cambiar el orden de dibujo, añadir el logotipo (PNG o JPG) y **compartir el diseño por enlace**: se guarda 90 días desde el último acceso, sin imágenes y sin datos de quien comparte (solo aparece cuando el servicio tiene base de datos). La Política de privacidad lo dice.
- **App de Windows 2.5:** incorpora el editor de plantillas (menú Extras) y pasa a Python 3.15.

### Mejorado
- El Changelog tiene un enlace para descargar la app de Windows.

## 3.30.0 — 2026-11-12

### Novedades
- **Páginas «Cómo hacer»:** dos guías escritas, «Para colegios» y «Para asociaciones» (enlaces en el pie), con el paso a paso para hacer una rifa: diseñar el boleto, una serie por clase o vendedor, imprimir con marcas de corte, controlar las ventas y hacer un sorteo verificable. Están en las 18 lenguas y recuerdan consultar en el ayuntamiento si la rifa necesita licencia.

## 3.29.0 — 2026-11-12

### Mejorado
- **Anuncios en los laterales:** cuando los anuncios están activos (por ahora no lo están), en pantallas anchas aparecen a ambos lados del contenido, uno a cada lado, fijos y sin mover la página; en las demás pantallas queda un solo bloque al final de la página. Siguen sin aparecer en el editor, en los archivos generados ni en la app de Windows.

## 3.28.0 — 2026-11-12

### Novedades
- **Anuncios de Google (preparados, desactivados):** el sitio puede mostrar un bloque de anuncios de Google (AdSense) al final de la página de inicio, del tutorial, de «Acerca de», del sorteo y del changelog. Nunca aparecen en el editor, en los archivos generados, en la verificación de boletos, en el panel ni en la app de Windows, y en el Espacio Económico Europeo y el Reino Unido solo después de elegir en el mensaje de consentimiento de Google. La Política de privacidad lo dice, en las 18 lenguas, cuando los anuncios están activos; por ahora están desactivados hasta que el dueño del servicio los configure.

## 3.27.0 — 2026-11-12

### Novedades
- **Editor de plantillas:** en lugar de usar una plantilla de Canva, diseñe la rifa en el sitio (página «Editor de plantillas», enlazada desde el paso 1): añada textos, rectángulos, líneas y el número 0001 (una vez, o dos si tiene talón), arrastre cada elemento con el ratón o las flechas, cambie colores, tamaños y el fondo, y pulse «Usar esta plantilla». La pantalla usa la letra Vera, la misma del PDF, así que lo que ve es lo que sale; el borrador queda solo en el navegador. Los textos no pueden contener secuencias como 0123, que el programa confundiría con el número del boleto (la pantalla y el servidor avisan).

## 3.26.0 — 2026-11-12

### Novedades
- **Cinco temas nuevos:** Halloween, Playa, Periódico antiguo, Terminal verde y Cartel de circo, cada uno en claro y oscuro. El sitio pasa a tener 14 temas; la estructura es la misma en todos (solo cambian los colores y el aspecto).

## 3.25.0 — 2026-11-08

### Novedades
- **Una dirección por idioma para los buscadores:** cada idioma tiene su propia dirección (/en, /ja/tutorial…) con título, descripción y texto en ese idioma, y el sitio indica a Google qué versiones son equivalentes (hreflang). El portugués sigue en /. El idioma elegido aparece ahora en la barra de direcciones.

## 3.24.1 — 2026-11-08

### Mejorado
- **Casillas alineadas:** «Un color por serie» y las demás casillas quedan junto a su texto, no al otro extremo de la tarjeta.

## 3.24.0 — 2026-11-08

### Mejorado
- **Tutorial con capturas del sitio:** los temas básicos del tutorial muestran ahora el propio sitio, en las 18 lenguas, en lugar de la app de Windows.

## 3.23.0 — 2026-11-08

### Novedades
- **Tutorial y vídeo de cada función:** el tutorial tiene un tema por función (series, lista y hoja de control, marcas de corte, galería, marca propia, QR, sorteo, guardar y compartir, instalar como app, temas), cada uno con un vídeo corto grabado en la propia interfaz, en portugués e inglés.
- **Changelog, Términos, Privacidad y Contacto en 18 idiomas:** el texto aparece en el idioma elegido. El Changelog trae un resumen traducido de cada versión (el completo es el portugués); los textos legales son traducciones sin revisión nativa y, si hay diferencias, prevalece la versión portuguesa.
- **App de Windows 2.4** con lo que el sitio ha ganado desde la 3.10: menú «Extras» con series, prefijos y color por serie, números omitidos, color de los números, logotipo, marcas de corte, galería de plantillas, sorteo verificable y exportación de la lista (CSV) y de la hoja de control; y el aspecto navideño automático en diciembre. El QR de verificación e instalar como app quedan solo en el sitio.

## 3.22.0 — 2026-11-08

### Mejorado
- **Contraste de los 9 temas medido de verdad:** una prueba en un navegador mide el texto contra los píxeles reales del fondo, en claro y oscuro (WCAG AA), y se corrigió lo que no pasaba.
- Los grandes números decorativos de cada paso ya no los leen los lectores de pantalla.

## 3.21.0 — 2026-11-08

### Novedades
- **Sorteo verificable** (página «Sorteo»): sortea números de un intervalo (con números a omitir) de modo que cualquiera pueda repetirlo y obtener el mismo resultado, con una semilla pública. Se hace en el navegador y «Copiar enlace» comparte el mismo sorteo.
- El método está documentado paso a paso, con una implementación de referencia que da los mismos números que el sitio.

## 3.20.0 — 2026-11-08

### Novedades
- **QR en cada boleto:** un código QR de verificación en una esquina de cada boleto (plantillas de un solo boleto), con opciones de esquina y tamaño. Al leerlo se abre una página que confirma que este servicio emitió el código para ese boleto. Va firmado con una clave que solo tiene el servidor; no hay base de datos. No prueba el pago ni un premio.
- Solo aparece cuando el dueño del servicio configura la clave. Los pedidos con QR tienen un tope de 10 000 números.

## 3.19.0 — 2026-11-08

### Novedades
- **Marca propia:** el color de los números (en cualquier plantilla; el color de la serie gana) y el **logotipo** de la asociación en cada boleto (PNG o JPG de hasta 2 MB, plantillas de un solo boleto), con esquina y tamaño (10 a 40 %). El PNG conserva la transparencia.
- El logotipo queda solo en la sesión (se borra con ella y con «Borrar todo») y se ve en la vista previa.

## 3.18.0 — 2026-11-08

### Novedades
- **Galería de plantillas:** elija uno de cuatro diseños (Bosque, Quermesse, Natal y Gala), escriba título, organización, hasta tres premios y fecha, mire la vista previa y pulse «Usar esta plantilla»: plantilla y dígitos quedan listos. Cada diseño es un boleto con talón.
- Los diseños son originales de este proyecto, en la letra libre Vera. La letra solo tiene alfabeto latino: con otras letras sale un aviso.

## 3.17.0 — 2026-11-08

### Novedades
- **Marcas de corte:** una casilla en el panel de la hoja (plantillas de un solo boleto) dibuja trazos cortos en los márgenes, prolongando cada línea de corte. Pide al menos 3 mm de margen.
- El **talón** (el número dos veces en cada boleto) ya funcionaba: ahora está probado y documentado.
- El **sangrado** ya se respeta: si el PDF de Canva tiene una TrimBox menor que la página, el boleto es solo lo que queda dentro.

## 3.16.0 — 2026-11-08

### Novedades
- **Exportar la lista de boletos (CSV):** un archivo para Excel o Calc, un boleto por fila (serie, número y columnas Nombre, Contacto y Pagado vacías), con prefijos, series y números omitidos.
- **Hoja de control de ventas (PDF):** una tabla A4 para imprimir y rellenar a mano (36 boletos por página, con casilla de «pagado»). En los idiomas cuyas letras el PDF no puede escribir, los encabezados salen en inglés.
- Nada se guarda en el servidor: la lista sale solo del formulario.

## 3.15.0 — 2026-11-08

### Novedades
- **Series y prefijos:** un texto antes de los dígitos (A- da A-0001). Con varias series separadas por comas, cada una repite el intervalo y tiene sus propios PDF. El prefijo admite letras, espacio, punto, guion y barra (hasta 6 caracteres, sin dígitos).
- **Omitir números:** 13, 100-110 quita esos números de la secuencia (el resumen, los archivos y la verificación cuentan solo lo que se imprime).
- **Un color para cada serie.**
- Todo esto también va en «Copiar enlace» y en la vista previa.

## 3.14.0 — 2026-11-08

### Novedades
- **Instalar como app (PWA):** instale el sitio en el móvil o el ordenador; la carcasa de la app abre incluso sin red (generar sigue necesitando el servidor). Un service worker sencillo guarda solo la página, los archivos de la app y los textos de la interfaz, y nunca toca sus archivos ni los pedidos de generación.

## 3.13.0 — 2026-11-08

### Novedades
- **Recordar el archivo de dígitos:** quien vuelve al año siguiente no lo repite. Se guarda solo en su navegador (nunca en el servidor) y se reutiliza con una plantilla nueva; elegir otro lo cambia y «Borrar todo» lo elimina.
- **Copiar enlace:** un botón que copia un enlace con los valores del formulario (desde, hasta, modo, máximo por archivo, papel, margen y nombre). Quien lo abre ve los mismos valores; los archivos nunca van en el enlace.

## 3.12.0 — 2026-11-08

### Novedades
- Páginas de **Términos de uso**, **Política de privacidad** y **Contacto**, enlazadas en el pie. Son versiones provisionales, por revisar con apoyo jurídico antes de cobrar.
- **Botón de donación** en el pie: solo aparece cuando el dueño configura el enlace. El correo de contacto y el nombre del responsable también vienen de la configuración del servidor, nunca del código.

## 3.11.0 — 2026-11-08

### Novedades
- **Embudo de uso** en el panel de administración: cuántos eventos hay en cada etapa (sesión, plantilla, dígitos, vista previa, generación, descarga) y qué parte de la etapa anterior llegó a la siguiente. Muestra dónde abandonan las personas. Cuenta eventos, no personas.

## 3.10.0 — 2026-11-08

### Novedades
- Esta página: el **Changelog**, con todo lo que cambia, versión a versión.
- En **diciembre** el tema visual automático es la **Navidad** (para quien nunca eligió uno). Elegir otro tema sigue quedando guardado.

### Mejorado
- Una dependencia menos en el servidor (`python-multipart` ya no se usaba: los archivos llegan en cuerpo crudo).

## 3.9.0 — 2026-11-08

### Novedades
- Diseño pensado para **pantallas grandes** (4K, ultra-wide) y **móviles recientes**: cabecera compacta y botones de 44 px.
- La vista previa muestra una imagen cuando el navegador no puede mostrar PDF dentro de la página (Chrome de Android).
- El panel de administración registra el **tipo de pantalla** (clase, tamaño, familia) sin guardar nada personal.
- El servicio se llama a sí mismo cada 10 minutos para no dormirse.

## 3.8.0 — 2026-11-08

### Novedades
- **Panel de administración** (solo para el dueño, con contraseña) con gráficos y explicaciones del sistema y del uso: solo agregados, nunca datos personales.

## 3.7.0 — 2026-11-08

### Novedades
- **SEO**: título, descripción y texto por página, `robots.txt`, `sitemap.xml` y un 404 de verdad en las páginas que no existen.

## 3.6.0 — 2026-11-08

### Mejorado
- El sitio entrega **un solo archivo de JavaScript**, ofuscado y precomprimido: lo que viaja es bastante menor que antes.

## 3.5.0 — 2026-11-08

### Novedades
- Tema visual **Matrix Gamer**: lluvia de caracteres verdes y brillo de neón.

## 3.4.0 — 2026-11-08

### Mejorado
- Los estilos pasan a **Sass** y salen en **un único CSS**. La estructura de la página es igual en todos los temas: un tema solo cambia colores y formato.

## 3.3.0 — 2026-11-07

### Novedades
- **Temas visuales**: Premiado (el nuevo aspecto por defecto) y siete más (Quermesse, Arcade, Brutalista, Risografia, Janela 98, Gala y Natal), cada uno en claro y oscuro.
- Nuevo icono de la aplicación.
