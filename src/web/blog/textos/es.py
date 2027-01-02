ARTIGOS = {
    "passos": {
        "titulo": "Cómo hacer boletos de rifa numerados en 4 pasos",
        "resumo": "Guía completa del generador: cargar la plantilla, elegir los números, generar el PDF, controlar las ventas y sortear al ganador, sin crear cuenta.",
        "seccoes": [
            {"titulo": "Antes de empezar", "paragrafos": [
                "Una rifa reúne tres tareas: hacer los boletos, saber quién se quedó con cada número y sortear sin discusiones. Este artículo sigue ese orden, con un ejemplo que puede copiar: una asociación que quiere 1000 boletos para la fiesta de verano.",
                "Necesita un ordenador o un teléfono con navegador. No necesita cuenta. La licencia de la rifa se pide a la autoridad local, y las normas cambian de un país a otro. Confírmelo antes de vender el primer boleto.",
                "Si va a usar su propio diseño, prepare dos archivos: la plantilla del boleto en PDF y un segundo archivo con las cifras del 0 al 9 con la misma letra. Si no tiene ningún diseño, hay {desenhos} listos en la web.",
            ]},
            {"titulo": "Paso 1: la plantilla del boleto", "paragrafos": [
                "Abra la página {criar:para crear las rifas}. En Canva, o en otro programa, escriba el número de ejemplo 0001 en el talón y en la parte principal del boleto, y descargue el PDF. El número tiene que ser texto, no una imagen. Solo se usa la primera página.",
                "Puede entregar un boleto suelto o una hoja ya montada con 0001, 0002, 0003 y así sucesivamente. Cuando la plantilla tiene un solo boleto, el generador llena la hoja con copias, las que quepan, y muestra los campos {t:lay_papel}, {t:lay_margem} y {t:lay_por_folha}. Si caben más de 24, avisa de que quedarán pequeños y difíciles de recortar.",
                "Sin diseño, tiene dos salidas en el mismo paso: la galería de {modelos:plantillas listas} o el {editor}. En los dos casos las cifras quedan preparadas y se salta el paso 2.",
            ]},
            {"titulo": "Paso 2: la letra de los números", "paragrafos": [
                "El generador escribe los números con la misma letra de su diseño, así que necesita ver las diez cifras. Lo mejor es un PDF con el texto 0123456789, con la misma letra y grosor, porque el resultado queda nítido a cualquier tamaño. También acepta PNG o JPG, con las cifras en una fila y un pequeño espacio entre ellas. Cada archivo puede tener hasta {upload_mb} MB.",
                "Cuando haya subido los dos archivos, el análisis indica cuántos boletos encuentra por página y qué números de ejemplo ha leído. Si no encuentra el 0001, vuelva al diseño y compruebe que el número es texto.",
            ]},
            {"titulo": "Paso 3: los números", "paragrafos": [
                "En el ejemplo de la asociación, escriba 1 en {t:de} y 1000 en {t:ate}. El campo {t:algarismos} indica con cuántas cifras se escribe: con 4, el primero sale como 0001. Si quiere vender bloques distintos, escriba un prefijo en {t:web_prefixos}: A- da A-0001. Con A- y B-, cada serie repite el intervalo y tiene sus propios PDF. En {t:web_saltar} puede quitar números, por ejemplo 13, 100-110.",
                "Si va a cortar las hojas con guillotina, active {t:web_marcas}. Si escribe el precio en {t:web_preco_cada}, el sitio muestra cuánto rinde la rifa si se vende todo. Con 1000 boletos a 2 euros son 2000 euros, antes de descontar los gastos.",
                "Hay dos formas de recibir el resultado. {t:modo_varios} divide el trabajo en archivos con un máximo de números, que tiene que ser múltiplo de los boletos por hoja. {t:modo_unico} junta todo en un solo archivo.",
            ]},
            {"titulo": "Paso 4: generar e imprimir", "paragrafos": [
                "Escriba el {t:nome_ficheiros}, que es obligatorio. Pulse {t:previa} para ver la primera hoja con números reales y comprobar la letra, el tamaño y la posición. Después pulse {t:gerar}. Cada PDF se verifica al final: páginas y números.",
                "Si sale un solo archivo, se descarga un PDF. Si salen varios, se descarga un ZIP con todos. Los nombres siguen lo que escribió, con el intervalo, por ejemplo «Fiesta de verano - 0001 - 0300.pdf». Al imprimir, elija «Tamaño real» o 100 %, nunca «Ajustar a la página», o los boletos cambiarán de tamaño.",
            ]},
            {"titulo": "Controlar las ventas", "paragrafos": [
                "Numerar es la mitad del trabajo. {t:web_exportar_csv} da un archivo que se abre en Excel o en Calc, con un boleto por línea y columnas en blanco para el nombre, el contacto y el pago. {t:web_folha_controlo} da lo mismo en PDF, para imprimir y rellenar a mano en una caseta sin ordenador.",
                "El botón {t:web_copiar_ligacao} copia una dirección con los números y las opciones que eligió. No lleva su plantilla ni las cifras: quien la abra tiene que subir los archivos. Sirve para pasar la configuración a un compañero o para no tener que volver a escribirla.",
            ]},
            {"titulo": "El sorteo y las otras herramientas", "paragrafos": [
                "Después de vender, use la página {sorteio}. Escriba el primer y el último número, quite los que no se vendieron y use un código público que nadie controle. Cualquiera puede repetir el cálculo y confirmar el resultado.",
                "Alrededor de la rifa hay más herramientas: la {calculadora} para elegir el precio, el {cartaz} para anunciarla, el {precario} para el puesto de comida y el {calendario}. El sitio está en {n_linguas} idiomas. Si prefiere aprender con imágenes, vea el {tutorial:tutorial paso a paso}.",
            ]},
            {"titulo": "Lista para el día en que imprima", "paragrafos": ["Antes de enviar todo a la impresora, dedique cinco minutos a esto:"], "lista": [
                "Licencia o comunicación previa confirmada, si es necesaria.",
                "Fecha del sorteo, premios y contacto visibles en el boleto.",
                "Vista previa revisada, con las cifras en la letra correcta.",
                "Una hoja de prueba impresa al 100 % y medida con una regla.",
                "Lista CSV u hoja de control descargada.",
            ]},
        ],
    },
    "editor": {
        "titulo": "Diseñar una rifa sin instalar programas",
        "resumo": "¿No tiene Canva? Diseñe el boleto en el editor del sitio: textos, formas, talón y número. Empiece en blanco o con un ejemplo y genere el PDF numerado.",
        "seccoes": [
            {"titulo": "Cuándo el editor es la mejor opción", "paragrafos": [
                "El {editor} sirve para quien necesita un boleto en unos días y no quiere aprender un programa de diseño. Dibuja en el navegador, con el ratón o el dedo, y el resultado entra directamente en el generador como plantilla.",
                "Si ya tiene un diseño de Canva que le gusta, no necesita el editor: expórtelo a PDF y súbalo. Si solo quiere escribir el título y los premios en un diseño hecho, la galería de {modelos:plantillas listas} es más rápida. El editor queda entre las dos: libertad para colocar cada cosa donde quiera, sin instalar nada.",
            ]},
            {"titulo": "Empezar en blanco o con un ejemplo", "paragrafos": [
                "El botón {t:web_editor_modelo} pone en pantalla un boleto completo: nombre de la asociación y lugar, título, dos premios, la fecha del sorteo, el número en su sitio y un talón para quien vende. Son textos de ejemplo para sustituir. En la mayoría de las rifas es más fácil cambiar este que empezar de cero.",
                "Si prefiere empezar en blanco, hay pocas piezas, y bastan:",
            ], "lista": [
                "{t:web_editor_texto}, con tamaño, color, negrita y alineación.",
                "{t:web_editor_retangulo}, para marcos y franjas de color.",
                "{t:web_editor_linha}, por ejemplo para marcar dónde se separa el talón.",
                "{t:web_editor_numero}, el número de ejemplo que el generador va a sustituir.",
                "{t:web_editor_imagem}, para el logotipo, en PNG o JPG de hasta 1 MB.",
            ]},
            {"titulo": "El número y el talón", "paragrafos": [
                "Hay una regla que conviene recordar. El número 0001 aparece una vez, o dos si el boleto tiene talón. Con talón, la misma numeración sale en los dos lados: uno se queda con quien vende y el otro va con quien compra. El día del sorteo, eso es lo que resuelve las dudas.",
                "Los demás textos no pueden tener secuencias como 0123, porque el generador las confundiría con el número del boleto. Las fechas no son problema. En un teléfono, un grupo suelto que empiece por cero, como el 000 de «612 000 123», se rechaza: escriba el número sin espacios.",
            ]},
            {"titulo": "Colocar las piezas", "paragrafos": [
                "Arrastre cada elemento a su sitio. Si algo ha quedado escondido detrás de un rectángulo, use {t:web_editor_frente}. Para repetir una línea de premio, use {t:web_editor_duplicar} y cambie solo el texto. Si se equivoca, tiene {t:web_editor_desfazer} y {t:web_editor_refazer}. También puede elegir el color de fondo, girar un texto 90 grados (útil en el talón) y cambiar el tamaño del boleto.",
                "Un consejo práctico: pocos colores y letra grande. Un boleto de rifa se lee en la mano, muchas veces con prisa. Ponga el premio principal destacado, la fecha bien visible y el número con espacio alrededor.",
            ]},
            {"titulo": "Pasar al generador", "paragrafos": [
                "Cuando esté listo, pulse {t:web_galeria_usar}. El diseño pasa a ser su plantilla, las cifras quedan preparadas y solo falta {criar:elegir los números}. A partir de ahí es igual que cualquier otra rifa: intervalo, prefijo si lo quiere, marcas de corte, vista previa y PDF.",
                "Por ejemplo, una clase quiere 200 boletos. Diseñe el boleto con talón, elija del 1 al 200, compruebe la hoja en la vista previa y genere. Si caben 5 boletos por hoja, imprime 40 hojas. Si caben 8, imprime 25.",
                "Antes de imprimir todo, imprima la primera hoja al 100 %, corte un boleto y compruebe si el tamaño le convence y si el texto pequeño se lee. Ese es el momento de volver al editor, no después de cortar las 40.",
            ]},
            {"titulo": "Qué escribir en un boleto", "paragrafos": [
                "El editor no le obliga a nada, así que conviene tener una lista a mano antes de diseñar. En la parte que se lleva el comprador, ponga quién organiza, el título de la rifa, el precio, los premios, la fecha, la hora y el lugar del sorteo, y el número. Si la licencia tiene un número, escríbalo también; pregunte a la autoridad local qué debe llevar el boleto.",
                "En el talón, lo esencial es el número y un espacio en blanco para escribir a mano el nombre y el contacto de quien compra. Dibuje dos líneas largas para eso. Deje un margen entre los textos y el borde del boleto, para que un corte algo torcido no se lleve letras.",
            ]},
            {"titulo": "Guardar el diseño para más tarde", "paragrafos": [
                "Cuando el servicio lo permite, el botón {t:web_editor_partilhar} copia un enlace al diseño. Se guarda 90 días, sin las imágenes, y quien tenga el enlace puede abrirlo, así que no escriba allí datos personales. Es una buena forma de pedir a un compañero que revise los textos.",
                "Si la tirada es grande, lea también la {graficas:guía de impresión en imprenta}: unas comprobaciones de márgenes y corte pueden ahorrar una reimpresión.",
            ]},
        ],
    },
    "galeria": {
        "titulo": "Plantillas de rifa listas para quien no usa Canva",
        "resumo": "Hay {desenhos} diseños de rifa con talón en el propio generador. Elija uno, escriba título, premios y fecha, y salga con el PDF numerado para imprimir.",
        "seccoes": [
            {"titulo": "Un diseño listo, sin exportar nada", "paragrafos": [
                "Hacer un boleto desde cero lleva tiempo, y acertar con el talón lleva todavía más. Por eso el generador incluye {desenhos} diseños originales, ya con talón y con el número en su sitio. No necesita Canva, ni exportar PDF, ni el archivo de las cifras: la galería se encarga de todo.",
                "Hay diseños para Navidad, Semana Santa, carnaval, fiestas de verano y vendimia, otros para escuelas, bomberos y fútbol, y algunos más neutros, como Gala o Minimalista. Puede verlos todos en la página de {modelos:plantillas de rifa}.",
            ]},
            {"titulo": "Abrir la galería y elegir", "paragrafos": [
                "En la página {criar:para crear las rifas}, pulse {t:web_galeria}. Recorra los diseños y elija el que mejor encaje con la ocasión. Piense también en la impresora: los fondos claros gastan menos tinta, y en blanco y negro un diseño con mucho contraste aguanta mejor.",
            ]},
            {"titulo": "Rellenar sus datos", "paragrafos": [
                "Cada diseño pide pocas cosas:",
            ], "lista": [
                "{t:web_galeria_titulo}: por ejemplo, «Rifa de Navidad».",
                "{t:web_galeria_organizacao}: la asociación, la clase o la parroquia.",
                "{t:web_galeria_premios}: de 3 a 10 casillas, según lo que elija en {t:web_galeria_n_premios}.",
                "{t:web_galeria_data}: elegida en el calendario o escrita a mano.",
                "El precio del boleto y el número de la licencia, si los quiere impresos.",
            ]},
            {"titulo": "Fecha, premios y letras", "paragrafos": [
                "La fecha puede salir en el formato de su idioma, con un texto delante, como «Sorteo el». Los premios llevan todos la misma letra, que se encoge cuando son muchos o largos, así que escriba corto: «Cesta de Navidad» se lee mejor que una frase. Los textos pueden ir en alfabeto latino, griego o cirílico, y también en chino, japonés o coreano. En hindi, árabe o hebreo aparece un aviso, porque los diseños no tienen esas letras.",
                "El número de la licencia es opcional y sale en letra pequeña. El sitio no lo comprueba: pregunte a la autoridad local qué debe llevar el boleto.",
            ]},
            {"titulo": "Cuántos boletos por hoja", "paragrafos": [
                "En {t:web_galeria_tamanho} hay tres opciones. Con 5 por hoja A4, cada boleto mide unos 189 por 54 mm, cómodo para escribir el nombre y el teléfono en el boleto. Con 8 quedan cerca de 98 por 70 mm y con 10 cerca de 98 por 56 mm, lo que ahorra papel.",
                "Haciendo cuentas para 500 boletos: a 5 por hoja son 100 hojas, a 8 son 63 y a 10 son 50. En una rifa pequeña la diferencia es poca; en una grande, merece la pena pensarlo.",
                "Un detalle si elige 8 por hoja. El máximo de números por archivo tiene que ser múltiplo de 8, y el valor habitual, 300, no lo es. El sitio lo avisa y sugiere 296.",
            ]},
            {"titulo": "Del diseño al PDF", "paragrafos": [
                "Revise la vista previa y, cuando esté bien, pulse {t:web_galeria_usar}. El diseño queda como boleto, exactamente igual que si hubiera subido un PDF suyo. A partir de ahí elija {t:de} y {t:ate}, un prefijo si vende por bloques, {t:web_marcas} si va a cortar, el nombre de los archivos y {t:gerar}.",
                "Si deja los campos de texto vacíos, el sitio pregunta si quiere usar el texto de ejemplo. Lea bien esa pregunta: nadie quiere imprimir 500 boletos con premios inventados.",
                "Al imprimir, elija «Tamaño real» o 100 %. Para boletos que vayan a llevarse en el bolsillo, un papel de 160 g/m² aguanta mejor que el papel normal; compruebe lo que acepta su impresora.",
            ]},
            {"titulo": "Un ejemplo de principio a fin", "paragrafos": [
                "La comisión de una fiesta de barrio quiere vender 400 boletos a 1 euro, con una cesta, un jamón y una botella de vino como premios. Abre la galería, elige Arraial, escribe el título y el nombre de la comisión, los tres premios, la fecha del último día de la fiesta y el precio. Elige 5 boletos por hoja.",
                "Después de usar el diseño, introduce los números del 1 al 400, activa las marcas de corte y pone a los archivos el nombre «Arraial». Salen 80 hojas en dos PDF, el primero con 300 números y el segundo con 100, en un ZIP. Imprime, corta una hoja cada vez y reparte bloques de 20 boletos a cada vendedor, anotando en la hoja de control quién tiene cada bloque.",
            ]},
            {"titulo": "Si la galería no basta", "paragrafos": [
                "Los diseños listos permiten cambiar el texto, el color de los números y añadir un logotipo, pero no mover las piezas. Si lo necesita, use el {editor} y diseñe el suyo, o hágalo en el programa que prefiera y suba el PDF.",
                "Cuando los boletos estén hechos, un {cartaz} con los mismos premios y la misma fecha ayuda a venderlos.",
            ]},
        ],
    },
    "milhares": {
        "titulo": "Numerar miles de boletos de rifa sin duplicar páginas",
        "resumo": "Cómo numerar 5000 boletos o más: archivos separados, cuentas de hojas, series para vendedores, corte, control de ventas e imprenta.",
        "seccoes": [
            {"titulo": "El problema de las rifas grandes", "paragrafos": [
                "Con cincuenta boletos todavía se pueden escribir los números a mano. Con 5000, duplicar páginas en un programa de diseño y cambiar número a número lleva horas, y basta un despiste para que haya dos boletos iguales. El día del sorteo, dos dueños para el mismo número es lo peor que puede pasar.",
                "El generador hace lo contrario: dibuja el boleto una vez y escribe cada número en su sitio. Acepta hasta {max_numeros} números por petición.",
            ]},
            {"titulo": "Preparar el pedido", "paragrafos": [
                "En la página {criar:para crear las rifas}, suba la plantilla en PDF y el archivo de las cifras, o elija un diseño de la galería. Después escriba 1 en {t:de} y 5000 en {t:ate}. Compruebe {t:algarismos}: con 4, el primero sale 0001 y el último 5000. Si quiere cinco cifras en todos los boletos, escriba 5.",
                "Antes de generar, el resumen debajo de los campos indica cuántos números, cuántos PDF y cuántas hojas van a salir. Es el lugar para detectar un cero de más.",
            ]},
            {"titulo": "Cuántas hojas y cuántos archivos", "paragrafos": [
                "El número de hojas depende de cuántos boletos quepan en cada una. Para 5000 boletos:",
            ], "lista": [
                "5 por hoja: 1000 hojas.",
                "8 por hoja: 625 hojas.",
                "10 por hoja: 500 hojas.",
            ]},
            {"titulo": "Por qué salen varios PDF", "paragrafos": [
                "Por defecto está elegido {t:modo_varios}, con un máximo de 300 números por archivo. Con 5000 boletos y 5 por hoja salen 17 archivos: dieciséis con 300 números y el último con los 200 finales, del 4801 al 5000. La numeración sigue de un archivo al siguiente, y todo se descarga en un ZIP.",
                "Los archivos pequeños son útiles: entregue uno a cada voluntario, repita solo el que se atascó en la impresora y abra cada uno sin esperar. Si la imprenta prefiere un solo documento, elija {t:modo_unico}. El máximo por archivo tiene que ser múltiplo de los boletos por hoja; si no lo es, el sitio lo indica y sugiere un valor.",
                "En cuanto al tiempo: en nuestras mediciones, con el alojamiento actual, 5000 números estuvieron listos en unos diez segundos. Puede tardar más, porque el servidor hace una generación cada vez y puede haber alguien delante.",
            ]},
            {"titulo": "Series para varios vendedores", "paragrafos": [
                "En {t:web_prefixos}, escriba por ejemplo A-, B-, C-. Cada serie repite el intervalo y tiene sus propios PDF: A-0001, B-0001, C-0001. Ojo con las cuentas: tres series de 1 a 1000 son 3000 boletos. El prefijo admite letras, espacio, punto, guion y barra, hasta 6 caracteres, sin cifras.",
                "Si prefiere una numeración única, no use prefijo y reparta intervalos: del 1 al 100 para una persona, del 101 al 200 para otra. Después es más fácil sortear.",
            ]},
            {"titulo": "Cortar sin mezclar", "paragrafos": [
                "Active {t:web_marcas} si la plantilla es de un solo boleto: el generador separa los boletos y dibuja líneas cortas en los márgenes para la guillotina. Necesita al menos 3 mm de margen.",
                "Los números siguen el orden de lectura de cada hoja: la primera tiene del 0001 al 0005, la segunda del 0006 al 0010. Si corta un taco entero de una vez, cada montón tendrá números de cinco en cinco. Para tener bloques seguidos, corte una hoja cada vez, o cuente con el tiempo de juntar los montones en orden.",
            ]},
            {"titulo": "Una hoja de prueba ahorra una resma", "paragrafos": [
                "Antes de imprimir cientos de hojas, imprima la primera y la última. Mida un boleto, recórtelo, lea el número en el talón y en la parte principal y compruebe que la impresora no ha cortado nada junto al borde. Confirme también que el último archivo acaba en el número que pidió.",
                "Guarde el ZIP hasta el sorteo. Si un taco se moja o se pierde, imprima de nuevo solo el archivo de ese intervalo, sin generar todo otra vez y sin crear números repetidos.",
            ]},
            {"titulo": "Controlar y enviar a la imprenta", "paragrafos": [
                "Descargue la lista con {t:web_exportar_csv} y la {t:web_folha_controlo}, que lleva 36 boletos por página. Con series y números saltados, ambas siguen el mismo pedido.",
                "Si es para una imprenta, el botón {t:web_ficha_descarregar} crea un resumen del encargo para rellenar y enviar con los PDF. La numeración ya va incluida: avise para que no vuelvan a numerar. Pida una prueba y confirme que imprimen al 100 %.",
                "Quien genere muchos conjuntos desde un programa puede usar la {api:API pública}.",
            ]},
        ],
    },
    "marca": {
        "titulo": "Rifas con el logotipo y los colores de su club",
        "resumo": "Ponga el logotipo en cada boleto, cambie el color de los números y distinga las series por color. Sirve con plantillas de Canva, galería o editor.",
        "seccoes": [
            {"titulo": "Por qué merece la pena", "paragrafos": [
                "En un pueblo pequeño puede haber tres rifas circulando la misma semana. Un boleto con el escudo del club y los colores de la casa se reconoce antes de leer el número, y da más confianza a quien compra.",
                "No necesita rehacer el diseño para eso. El generador pone el color y el logotipo sobre la plantilla que ya tiene, sin mover la posición de los números. La plantilla puede venir de Canva, de la galería o del {editor}.",
            ]},
            {"titulo": "El color de los números", "paragrafos": [
                "En el paso de los números está el campo {t:web_cor_numeros}. Elija un color y todos los números saldrán en ese color en vez del original. Funciona con cualquier plantilla, también con hojas ya montadas.",
                "Elija un color oscuro. El amarillo o el naranja claro sobre fondo blanco se leen mal, sobre todo de noche en una fiesta. Si el color del club es claro, úselo en el diseño y deje los números oscuros.",
            ]},
            {"titulo": "El logotipo", "paragrafos": [
                "El campo {t:web_logotipo} aparece cuando la plantilla es de un solo boleto, repetido en la hoja. Es el caso de los diseños de la galería, del editor y de muchas plantillas de Canva. Acepta PNG o JPG de hasta 2 MB, y el PNG mantiene la transparencia, así que un escudo sin fondo queda mejor.",
                "En {t:web_logo_posicao}, la opción {t:web_precario_auto} busca un sitio donde el escudo no tape el número; si lo prefiere, elija una esquina. Ajuste el tamaño en {t:web_logo_tamanho}, entre el 10 % y el 40 % de la altura del boleto. El logotipo sale en todos los boletos, no solo en el primero.",
                "Si su PDF ya tiene varios boletos por página, el campo no aparece. En ese caso, ponga el escudo en el diseño antes de exportar, o exporte un solo boleto y deje que el generador monte la hoja.",
            ]},
            {"titulo": "Colores por serie", "paragrafos": [
                "Si vende bloques distintos, escriba los prefijos en {t:web_prefixos}, por ejemplo A- y B-, y active {t:web_cor_serie}. Cada serie tiene su color en el prefijo y en las cifras. En ese caso, el color de la serie gana al color de los números.",
                "Es útil para separar boletos de adultos y de niños, dos secciones del club o dos sorteos el mismo día. Quien está en el puesto ve enseguida de qué serie es el talón que tiene en la mano.",
            ]},
            {"titulo": "Ver antes de imprimir", "paragrafos": [
                "Pulse {t:previa} después de cada cambio. Compruebe que el escudo no tapa el número, el precio ni la fecha. Si tapa un número, el sitio lo avisa; cambie de esquina o reduzca el tamaño. Una imagen pequeña estirada sale borrosa en el papel, así que use el archivo original y no una captura tomada de una red social.",
                "Si va a imprimir en blanco y negro, imagine el resultado: dos colores distintos pueden dar el mismo gris. En ese caso confíe en el prefijo, no en el color, para distinguir las series.",
            ]},
            {"titulo": "Tres ejemplos", "paragrafos": [
                "Un club de fútbol con camiseta azul usa un diseño claro de la galería, números en azul marino y el escudo en la esquina superior derecha. Son 800 boletos, 160 hojas a 5 por hoja, todos con la misma imagen.",
                "Un colegio vende boletos para la fiesta y para el viaje de fin de curso. Usa el mismo modelo, prefijos F- y P-, color por serie y el logotipo de la asociación de padres. En el puesto nadie confunde los bloques, y el dinero de cada uno se cuenta por separado.",
                "Una parroquia ya tiene el diseño hecho en Canva, con la vidriera de la iglesia. No quiere cambiar nada del diseño: solo elige un rojo oscuro para los números, igual que el del título, y genera.",
            ]},
            {"titulo": "Lo que queda guardado", "paragrafos": [
                "El logotipo sirve para generar y sigue las reglas de los demás archivos de la sesión: sale del servidor con {t:limpar} o después de {min} minutos sin actividad. El enlace copiado lleva el color elegido, pero nunca el logotipo.",
                "Hay además una casilla opcional, {t:web_assinatura}, desactivada por defecto. Si prefiere un boleto con solo el nombre del club, déjela así.",
                "Para anunciar la rifa con la misma imagen, haga un {cartaz} y use también el escudo ahí, para que la gente lo reconozca enseguida. Después, {criar:genere los boletos}.",
            ]},
        ],
    },
    "preco": {
        "titulo": "¿Qué precio poner a la rifa? Haga las cuentas antes",
        "resumo": "Calcule ingresos, beneficio y los boletos necesarios para cubrir gastos antes de imprimir, con ejemplos y un margen para los que no se vendan.",
        "seccoes": [
            {"titulo": "La pregunta que se salta", "paragrafos": [
                "Se elige un premio, se dice «vendemos a 2 euros» y se imprimen los boletos. Solo al final se descubre que había que vender casi todos para pagar el premio. La {calculadora} responde antes: cuántos boletos hay que vender para no perder dinero y cuánto queda si todo sale bien.",
                "Todo se calcula en su navegador. Ninguno de estos valores se envía al servidor, y puede elegir la moneda.",
            ]},
            {"titulo": "Qué rellenar", "paragrafos": [
                "Son cinco campos:",
            ], "lista": [
                "{t:web_calc_custo_premios}: lo que pagará por los premios. Los premios donados cuentan como cero.",
                "{t:web_calc_outros_custos}: impresión, papel, licencia, alquiler del puesto.",
                "{t:web_calc_preco_bilhete}: el precio que está pensando pedir.",
                "{t:web_calc_n_bilhetes}: cuántos pondrá a la venta.",
                "{t:web_calc_percentagem}: qué parte cree que venderá.",
            ]},
            {"titulo": "Un ejemplo con cuentas", "paragrafos": [
                "Una asociación gasta 250 euros en premios y 50 euros en impresión y licencia. Piensa en 500 boletos a 2 euros. Los gastos son 300 euros. Vendiendo todo, el ingreso es de 1000 euros y el beneficio, de 700. Para cubrir los gastos bastan 150 boletos.",
                "Ahora la versión prudente. Si vende el 70 %, son 350 boletos, 700 euros de ingreso y 400 de beneficio. Es esta cifra la que conviene usar para prometer algo, como equipamiento nuevo o el viaje. Lo demás es un extra.",
            ]},
            {"titulo": "Cuando las cuentas no cuadran", "paragrafos": [
                "Otra idea: premios de 600 euros, 50 de otros gastos y 500 boletos a 1 euro. Vendiendo todo entran 500 euros y salen 650. La calculadora avisa de que hay pérdida, en vez de dejar que un número negativo pase desapercibido. Para cubrir gastos harían falta 650 boletos, más de los que hay.",
                "Hay tres salidas: subir el precio a 2 euros (bastan 325 boletos), bajar el costo de los premios o pedir a los comercios de la zona que los regalen. Pruebe cada una; los resultados cambian mientras escribe.",
            ]},
            {"titulo": "Elegir el precio", "paragrafos": [
                "El precio adecuado es el que la gente paga sin pensarlo mucho en ese lugar. Un euro se vende rápido, pero exige mucha gente. Cinco euros piden un premio que se vea. Piense también en el cambio: los precios redondos evitan líos en un puesto.",
                "En cuanto al número de boletos, cuente vendedores y tiempo. Diez personas que vendan 40 boletos cada una son 400, no 2000. Imprimir de más cuesta papel y deja más números sin dueño en el sorteo.",
            ]},
            {"titulo": "Los gastos que se olvidan", "paragrafos": [
                "Las cuentas casi siempre fallan por abajo. Además de los premios, piense en el papel y la tinta o la factura de la imprenta, en la licencia o comunicación, cuando sea obligatoria, y en cualquier comisión de pago que use. Sume todo en {t:web_calc_outros_custos}.",
                "Un premio donado no cuesta dinero, pero conviene acordar quién lo entrega y hasta cuándo. Si la donación falla, es la asociación la que tiene que comprarlo, así que haga una segunda cuenta con ese valor incluido.",
                "Compare también escenarios antes de decidir. Con los 300 euros de gastos del ejemplo, 500 boletos a 1 euro vendidos al 70 % dejan 50 euros. A 2 euros, con el mismo porcentaje, dejan 400. Si cree que a 2 euros solo vende la mitad, quedan 200, aun así cuatro veces más.",
            ]},
            {"titulo": "Después de vender: revisar el dinero", "paragrafos": [
                "En la misma página, la sección {t:web_reconciliar_titulo} compara el dinero entregado con el esperado. Escriba el precio, cuántos boletos vendió la persona y cuánto entregó. Si vendió 40 a 2 euros, se esperan 80; si entregó 76, faltan 4.",
                "Hacerlo vendedor a vendedor, en el momento de la entrega, evita buscar la diferencia al final, cuando ya nadie se acuerda.",
            ]},
            {"titulo": "De la calculadora a los boletos", "paragrafos": [
                "Cuando las cifras tengan sentido, el botón de crear boletos lo lleva al {criar:generador} con el intervalo ya preparado. Allí, si rellena {t:web_preco_cada}, vuelve a ver lo que rinde la rifa.",
                "La calculadora no incluye impuestos ni conoce las normas de su localidad. Si la rifa es grande, hable con quien lleva las cuentas de la asociación y confirme la licencia.",
                "Guarde las cifras que usó junto con el acta o las cuentas. Al año siguiente sabrá cuánto gastó, cuántos boletos puso a la venta y cuántos vendió de verdad, y el porcentaje deja de ser una suposición. Si el primer año vendió 310 de 500, empiece el segundo con un 60 %.",
            ]},
        ],
    },
    "qr": {
        "titulo": "Código QR de verificación en cada boleto de rifa",
        "resumo": "Qué confirma el QR del generador al leerlo, qué no confirma, cómo activarlo y qué hacer para evitar discusiones en la puerta y en el sorteo.",
        "seccoes": [
            {"titulo": "Qué es", "paragrafos": [
                "El generador puede poner un código QR en una esquina de cada boleto. Cada código es distinto y va firmado: une la rifa, la serie y el número. Quien lo lea con la cámara del móvil abre una página sencilla que muestra a qué rifa y a qué número corresponde, y si el código es válido.",
                "Si alguien inventa un número o altera el contenido del código, la firma no coincide y la página dice que el código no es válido o que ha sido alterado. No hace falta ninguna aplicación ni equipo especial.",
            ]},
            {"titulo": "Lo que no confirma", "paragrafos": [
                "Conviene ser claro con todo el mundo. La página no dice que el boleto esté pagado ni que haya ganado: eso sigue siendo cosa de quien organiza. Un boleto copiado o rehecho por otra persona muestra el mismo código, así que el QR no sirve por sí solo para decidir quién tiene razón.",
                "En caso de duda, lo que resuelve es el talón y la lista de ventas: quién se quedó con ese número, cuándo pagó y a quién. El QR ayuda a confirmar los datos del boleto, pero no sustituye ese registro.",
            ]},
            {"titulo": "Cómo activarlo", "paragrafos": [
                "En el {criar:generador de rifas}, elija la plantilla y los números como de costumbre. Si la plantilla es de un solo boleto repetido en la hoja, aparece la casilla {t:web_qr} entre las opciones. Actívela. En {t:web_qr_posicao}, la opción {t:web_precario_auto} evita los números; también puede elegir una esquina y cambiar {t:web_qr_tamanho}. Mire siempre la vista previa, para que el código no tape nada importante.",
                "Tiene un límite propio: hasta {max_qr} números por petición con QR, menos que los {max_numeros} sin él. Si la casilla no aparece, o la plantilla ya tiene varios boletos por página, o la opción no está activa en el servicio.",
            ]},
            {"titulo": "El identificador de la rifa", "paragrafos": [
                "Al activar el QR, el campo {t:web_qr_id} se rellena con ocho caracteres. Aparece en la página que abre el código y distingue su rifa de otras con el mismo nombre: hay muchas «Rifas de Navidad».",
                "Publíquelo en el cartel o en las redes de la asociación, para que quien compra pueda comparar. Si coincide, solo demuestra que la rifa es la misma, no que el boleto sea auténtico. Guárdelo también para usted: para reimprimir la misma rifa tiene que usar el mismo identificador.",
            ]},
            {"titulo": "Probar antes de imprimir todo", "paragrafos": [
                "Imprima una hoja al 100 % y lea dos o tres códigos con móviles distintos. Si cuesta leerlos, aumente el tamaño del QR o cámbielo a una zona de fondo claro. El papel brillante y la poca luz dificultan la lectura.",
                "Compruebe que el número de la página es el mismo que está impreso en el boleto. Es una prueba de un minuto y detecta, por ejemplo, una hoja antigua mezclada con las nuevas.",
            ]},
            {"titulo": "Cómo usarlo el día", "paragrafos": [
                "En una puerta con mucha gente, lea el código de los boletos que generen dudas, no de todos. Compare tres cosas: el nombre de la rifa, el identificador y el número. Después busque el número en su hoja de control.",
                "Cuando entregue un premio, pida el boleto, revise el talón correspondiente y solo después el QR. Para el sorteo en sí, está la {sorteio:página del sorteo}. Si aparecen dos boletos con el mismo número, decida por el registro de ventas, no por quien enseña primero el código.",
            ]},
            {"titulo": "Reimprimir sin confusiones", "paragrafos": [
                "A veces falta un taco, o la impresora estropea una hoja. Genere de nuevo solo el intervalo que falta, con el mismo nombre de archivos, los mismos prefijos y el mismo identificador. Así la página a la que lleva el código seguirá diciendo lo mismo que la de los boletos ya repartidos.",
                "Destruya las hojas estropeadas. Dos boletos iguales sueltos son la discusión que se quería evitar, con o sin QR.",
            ]},
            {"titulo": "¿De verdad necesita QR?", "paragrafos": [
                "Para una rifa de clase con 100 boletos vendidos a compañeros y familiares, el talón basta y sobra. El QR tiene más sentido cuando los boletos pasan por muchas manos, se venden a desconocidos o tienen un premio de valor, y cuando hay alguien que los confirme en la puerta.",
                "Si usa QR, explique a los vendedores qué hace y qué no hace. Una frase basta: confirma los datos del boleto, no el pago. Así nadie promete al comprador más de eso.",
            ]},
        ],
    },
    "sorteio": {
        "titulo": "Sorteo de rifa que cualquiera puede comprobar",
        "resumo": "Cómo sortear los números de una rifa de forma repetible: código público de drand, números sin vender, varios premios y el enlace para comprobarlo.",
        "seccoes": [
            {"titulo": "Por qué surgen las desconfianzas", "paragrafos": [
                "Alguien saca un papel de una bolsa, gana el primo del tesorero, y hay quien no lo cree. Aunque todo fuera honrado, quien no estaba allí no tiene forma de saberlo. La solución no es pedir confianza: es hacer un sorteo que se pueda repetir.",
                "La página {sorteio} funciona así. El resultado depende solo de cuatro cosas: el intervalo de números, los números dejados fuera, cuántos se sortean y un código público del sorteo. Con los mismos datos salen siempre los mismos números, en cualquier móvil. El cálculo se hace en el navegador.",
            ]},
            {"titulo": "El código público del sorteo", "paragrafos": [
                "Quien pudiera elegir el código a su gusto podría probar varios hasta que saliera el que quisiera. Por eso el código solo debe conocerse después de cerrar las ventas, y nadie debe poder controlarlo.",
                "Nuestra sugerencia es drand, una fuente pública de números al azar que publica un valor nuevo a intervalos regulares. El botón {t:web_sorteio_drand} escribe algo que empieza por «drand:», con el número de la ronda y su valor. Usar el botón conecta su navegador con un servicio externo, que recibe su dirección IP.",
                "Lo importante es anunciarlo antes: «el sorteo usa drand el sábado a las 21 h, después de cerrar las ventas». Si escribe un código a mano, tiene que ser algo que nadie controle.",
            ]},
            {"titulo": "Paso a paso", "paragrafos": ["En el ejemplo, se han vendido los números del 1 al 500, menos algunos, y hay tres premios."], "lista": [
                "Escriba 1 en {t:de} y 500 en {t:ate}.",
                "En {t:web_sorteio_quantos}, escriba 3.",
                "En {t:web_saltar}, escriba los que no se vendieron, por ejemplo 13, 100-110.",
                "Muestre esa lista a los participantes antes de obtener el código.",
                "A la hora anunciada, pulse {t:web_sorteio_drand}.",
                "Pulse {t:web_sorteio_sortear} y lea los números en el orden en que salen.",
            ]},
            {"titulo": "Un premio cada vez", "paragrafos": [
                "Si quiere crear expectación y sortear cada premio en un momento distinto, active {t:web_sorteio_premios}. Cada premio tiene su propio código y se comprueba por separado. El botón {t:web_sorteio_ler_voz} lee el número en voz alta, lo que ayuda en una sala con ruido.",
                "Si la rifa tiene series, como A- y B-, acuerden antes si hay un sorteo por serie. La página sortea números, no letras.",
            ]},
            {"titulo": "Un ejemplo de anuncio", "paragrafos": [
                "Ponga en el cartel y en las redes una frase como esta: «Ventas hasta el sábado a las 20 h. Sorteo a las 21 h, en la sede, con el código de drand obtenido en ese momento. Los números sin vender quedan fuera y la lista se publica antes.» Todo queda acordado antes de que haya un ganador, que es lo que da fuerza al resultado.",
            ]},
            {"titulo": "Lo que este sorteo no hace", "paragrafos": [
                "Una página que sortea números no da validez legal a una rifa ni sustituye a una licencia. La licencia la concede la autoridad local, que puede exigir otra forma de sortear o la presencia de testigos. Acuerde el método con ella antes de vender.",
                "Tampoco sabe quién compró qué. Entran números, salen números. La lista de quién pagó sigue siendo suya, en la hoja de control o en el CSV. Antes de entregar un premio, compruebe el talón con el número.",
            ]},
            {"titulo": "Compartir y comprobar", "paragrafos": [
                "Después de sortear, copie o comparta el enlace con {t:web_sorteio_partilhar}. Quien lo abra ve los mismos datos y el mismo resultado, aunque no haya estado en la sala. Publique también el intervalo, la lista de números dejados fuera y el código.",
                "Quien quiera ir más allá puede confirmar en drand el valor de esa ronda y repetir el cálculo con el método descrito en la propia página, sin depender de este sitio.",
                "Para la ceremonia, también puede descargar una {t:web_cartao_titulo}, con el premio y el número sorteado, para mostrarla en el escenario.",
            ]},
            {"titulo": "Qué decir en la sala", "paragrafos": [
                "Explique el sorteo en tres frases antes de pulsar el botón: estos son los números vendidos, el código procede de una fuente que nadie de la organización controla y cualquiera puede repetir el sorteo en casa con el enlace. Después proyecte la pantalla o enseñe el móvil a quien está cerca.",
                "No repita el sorteo porque el ganador no esté presente. Lo acordado es lo que salió. Escriba en las bases, antes de vender, qué pasa con un premio que nadie recoge y hasta cuándo se puede recoger. ¿Todavía no tiene boletos? {criar:Créelos aquí}.",
            ]},
        ],
    },
    "semconta": {
        "titulo": "Generador de rifas sin cuenta: qué se guarda",
        "resumo": "Sin registro ni contraseña. Sepa qué pasa con su plantilla, los PDF y lo que queda en el navegador, y cómo borrarlo todo al terminar.",
        "seccoes": [
            {"titulo": "Sin registro", "paragrafos": [
                "Para hacer rifas no debería hacer falta dar un correo electrónico. En el generador no hay cuentas ni contraseñas: abre la página, sube los archivos, elige los números y descarga. Un colegio, una asociación o una imprenta lo usan de la misma manera.",
                "Sin cuenta hay una consecuencia que conviene saber: no existe un archivo suyo en el sitio. El PDF que descargó es su copia. Guárdelo.",
            ]},
            {"titulo": "Qué pasa con sus archivos", "paragrafos": [
                "La plantilla y las cifras van a una sesión temporal en el servidor, porque ahí es donde se generan los PDF. Se borran después de {min} minutos sin actividad, o en cuanto pulse {t:limpar}. El sitio avisa cuando la sesión está a punto de caducar y le deja seguir.",
                "Si cierra la página sin querer y vuelve poco después en el mismo navegador, la sesión puede recuperarse. Pasado el plazo, suba los archivos otra vez.",
            ]},
            {"titulo": "Limpiar todo", "paragrafos": [
                "El botón {t:limpar} borra la plantilla, las cifras y los archivos generados, y restablece los campos. También borra la copia de las cifras guardada en el navegador. Úselo cuando trabaje en un ordenador compartido, como el de la junta de vecinos, la biblioteca o el colegio.",
                "Descargue primero los PDF. Después de limpiar, no hay forma de recuperarlos.",
            ]},
            {"titulo": "Qué queda en su navegador", "paragrafos": [
                "Para no repetir el trabajo, el navegador recuerda el idioma, el tema, los últimos valores del formulario y puede guardar el archivo de las cifras. Nada de eso va a una cuenta.",
                "Si pulsa {t:web_guardados_guardar}, la plantilla, las cifras y las opciones quedan con un nombre en la sección {t:web_guardados_titulo}, solo en ese navegador. Para pasarlas a otro aparato puede pedir un código: solo viajan el nombre y las opciones, nunca los archivos, y el código dura 90 días.",
                "Hay dos enlaces que también guardan algo. {t:web_copiar_ligacao} mete los números y las opciones en la propia dirección. Compartir un diseño del {editor}, cuando está disponible, lo guarda 90 días sin las imágenes.",
            ]},
            {"titulo": "Lo que cuenta el sitio", "paragrafos": [
                "Para saber si el servicio se usa, se registran recuentos: visitas, generaciones, descargas, el idioma, el tema, el tipo de pantalla y el código del país. La política dice que no se guardan direcciones IP, nombres de archivos ni su contenido. La dirección IP se usa en memoria, por un momento, para limitar peticiones y frenar abusos, y el proveedor de alojamiento puede registrarla en sus registros técnicos.",
                "La {privacidade:política de privacidad} es el texto que vale. Léala, sobre todo si representa a un colegio o a una entidad con normas propias sobre datos.",
                "En los artículos del blog, la imagen del vídeo viene de este sitio. El reproductor de YouTube solo se abre después de pulsar en ella, y a partir de ahí su navegador se comunica con YouTube.",
            ]},
            {"titulo": "Trabajar entre varias personas", "paragrafos": [
                "Sin cuentas, compartir se hace con archivos. Quien prepara la rifa envía el PDF a quien imprime, y la lista CSV a quien registra las ventas. Para que otra persona repita el trabajo, junte la plantilla, el archivo de las cifras y el enlace copiado, que lleva los números y las opciones.",
                "Cada pestaña del navegador tiene su propia sesión, así que puede preparar dos rifas distintas una al lado de la otra sin que una sustituya a la otra.",
            ]},
            {"titulo": "Los límites", "paragrafos": [
                "Gratuito y sin cuenta no significa sin límites. Cada archivo puede tener hasta {upload_mb} MB, cada petición hasta {max_numeros} números, hay un máximo de peticiones por minuto y el servidor hace una generación cada vez. Para el uso normal de una rifa casi no se nota.",
                "Si le preocupan los datos de los compradores, tenga en cuenta que el generador no los pide. La lista de nombres y contactos es suya: queda en el CSV o en el papel. Trátela con cuidado, recoja solo lo que necesita y destrúyala cuando ya no haga falta.",
                "Cuando esté listo, {criar:empiece por aquí}. Si le quedan dudas, están las {faq:preguntas frecuentes}.",
            ]},
            {"titulo": "Una rutina para un ordenador de todos", "paragrafos": [
                "En la sede de una asociación, el mismo ordenador sirve a varias personas. Una rutina corta evita que el trabajo de una aparezca en la siguiente:",
            ], "lista": [
                "Genere los PDF y descargue el ZIP.",
                "Copie los archivos a una memoria USB o envíelos a quien los vaya a imprimir.",
                "Pulse {t:limpar}.",
                "Borre el ZIP de la carpeta de descargas, que es del ordenador y no del sitio.",
            ]},
        ],
    },
}
