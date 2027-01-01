"""Términos, privacidad y contacto en español: traducción de `pt.py` (mismas páginas, secciones, párrafos y {marcadores}). Sin revisión nativa; prevalece el portugués."""
FRASES = {
    "responsavel_com": "El servicio lo gestiona {nome}.",
    "responsavel_sem": "El servicio lo gestiona su autor, la persona que lo ofrece en línea.",
    "contacto_com": "Puede contactarnos en {email}.",
    "contacto_sem": "De momento no hay un contacto público.",
    "contacto_pagina_com": "Para dudas, errores o sugerencias, escriba a {email}. ¿Representa a una asociación, un ayuntamiento o una imprenta? Escríbanos también.",
    "contacto_pagina_sem": "De momento no hay un contacto público. Puede dejar un comentario en el sitio; los comentarios son públicos, así que no escriba allí datos de contacto.",
    "atualizado": "1 de enero de 2027",
}

AVISO = ("Versión provisional, pendiente de revisión con apoyo jurídico. Si algo de aquí difiere de lo que hace el servicio, pídanos que lo corrijamos. "
         "Es una traducción sin revisión nativa: si las versiones difieren, prevalece la portuguesa.")

TEXTOS = {
    "termos": {
        "titulo": "Términos de uso",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Qué es este servicio",
             "paragrafos": ["El Generador de Rifas crea boletos numerados y otros materiales para fiestas y recaudaciones, como listas de precios, vales, etiquetas, carteles y calendarios. También tiene una página para sortear números. No vende boletos, no recibe el dinero de la rifa y no guarda listas de participantes. El sorteo no tiene, por sí solo, valor legal.",
                            "{responsavel}"]},
            {"titulo": "Quien organiza la rifa es responsable de ella",
             "paragrafos": ["Las rifas, tómbolas y sorteos están sujetos a normas legales (por ejemplo, licencias del ayuntamiento y reglas para asociaciones) que varían según el caso. "
                            "Quien organiza la rifa es el único responsable de cumplir la ley, de cobrar y de entregar los premios. Este servicio no da asesoramiento jurídico."]},
            {"titulo": "Uso permitido",
             "paragrafos": ["El servicio es gratuito y para uso razonable. No puede usarse para generar boletos de fraudes ni para sobrecargar el servidor: hay límites de tamaño de los archivos, "
                            "de números por pedido ({max_numeros}) y de pedidos por minuto, y una generación cada vez."]},
            {"titulo": "Sus archivos",
             "paragrafos": ["La plantilla y los dígitos sirven solo para generar sus rifas y se borran del servidor pasados {validade} minutos sin actividad, o al pulsar «Borrar todo». "
                            "No los usamos para nada más. Siguen siendo suyos: solo debe tener derecho a usar lo que sube (imágenes, letras, logotipos)."]},
            {"titulo": "Sin garantías",
             "paragrafos": ["El servicio se ofrece «tal cual», sin garantía de que esté siempre disponible o libre de errores. Compruebe siempre los PDF antes de imprimir (el servicio verifica "
                            "los números generados, pero la comprobación final es suya). En la medida que permita la ley, no respondemos por pérdidas ligadas al uso del servicio."]},
            {"titulo": "Cambios",
             "paragrafos": ["Estos términos pueden cambiar; la fecha de la última actualización es {atualizado}. Si algún día el servicio pasa a ser de pago, se dirá con claridad antes de cobrar."]},
            {"titulo": "Contacto", "paragrafos": ["{contacto}"]},
        ],
    },
    "privacidade": {
        "titulo": "Política de privacidad",
        "aviso": AVISO,
        "seccoes": [
            {"titulo": "Resumen",
             "paragrafos": ["No hay cuentas, ni anuncios, ni herramientas de seguimiento de terceros. Sus archivos se borran del servidor en {validade} minutos. "
                            "Las estadísticas de uso son solo números agregados."]},
            {"titulo": "Qué datos tratamos",
             "paragrafos": ["Los archivos que sube (plantilla y dígitos) se tratan solo para generar las rifas, quedan en una carpeta temporal del servidor y se borran pasados {validade} minutos "
                            "sin actividad o al pulsar «Borrar todo»."
                            " Los textos que escribe para los boletos, como el del reverso, solo sirven para hacer los PDF y se borran con ellos; no entran en las estadísticas ni en los registros, y el del reverso tampoco va en el código para otro dispositivo."
                            " Si pone un texto distinto en cada boleto (nombres de invitados, por ejemplo), la columna elegida se envía al servidor solo para hacer la vista previa y el PDF. Se trata en memoria y no se guarda una vez recibida la respuesta: ni en disco, ni en los registros, las estadísticas o los mensajes de error.",
                            "Para saber cómo se usa el servicio registramos recuentos: cuántas visitas, generaciones y descargas, el idioma y el tema elegidos y el tipo de pantalla. "
                            "También registramos el país de la visita (solo el código, por ejemplo «PT»), que la red del alojamiento deduce de la dirección IP; la propia IP no la guardamos. Nunca registramos direcciones IP, nombres de archivos, el contenido de los archivos ni la identificación completa del navegador.",
                            "La dirección IP se usa solo en memoria, unos instantes, para limitar el número de pedidos por minuto, y no la guardamos. El proveedor de alojamiento "
                            "(Render, en Fráncfort, Unión Europea) puede registrar direcciones IP en sus registros técnicos.",
                            "En las credenciales, diplomas y tarjetas de mesa, la lista de nombres y los textos se envían al servidor solo para hacer el PDF y no se guardan. En los recuentos solo entra el diseño elegido y cuántos nombres había, por tramos."]},
            {"titulo": "En su navegador",
             "paragrafos": ["Guardamos en su navegador (almacenamiento local) sus preferencias: el idioma, el tema visual, el modo claro u oscuro y los últimos valores del formulario. "
                            "Para no repetir el trabajo de un año a otro, el archivo de dígitos también puede quedar guardado en su navegador (nunca en nuestro servidor); «Borrar todo» lo elimina. "
                            "No usamos cookies de publicidad ni de seguimiento.",
                            "Los sorteos que haga en la página del sorteo (fecha, título, números sorteados y enlace) quedan en una lista en su navegador, solo en este dispositivo y sin nombres de compradores; puede borrar cada uno o todos en la propia página.",
                            "Los vídeos del blog están en YouTube, de Google. El reproductor solo se abre cuando hace clic en el vídeo; a partir de ese momento, YouTube recibe su dirección IP y aplica sus propias normas de privacidad."]},
            {"titulo": '«Mis guardados»',
             "paragrafos": ['El botón «Guardar para la próxima vez» guarda la plantilla, los dígitos y las opciones, con el nombre que elija, solo en su propio navegador; nunca llegan a nuestro servidor, y puede eliminarlos en cualquier momento en la misma ventana.',
                            'Si pide un código para usar el mismo guardado en otro dispositivo, solo las opciones y el nombre que le dio (nunca archivos) quedan en el servidor, durante 90 días; pasado ese plazo el código deja de funcionar solo.']},
            {"titulo": "Base legal y conservación",
             "paragrafos": ["Tratamos estos datos por interés legítimo en prestar el servicio y mantenerlo seguro (RGPD, artículo 6.1.f). Los archivos duran minutos; "
                            "los recuentos agregados no identifican a nadie."]},
            {"titulo": "Tablero de números",
             "paragrafos": ["En la página «Tablero de números», los números ocupados, los nombres que escriba y el nombre de la rifa se guardan solo en su navegador (almacenamiento local), hasta que pulse «Borrar todo» o borre los datos de este sitio; algunos navegadores los borran solos tras un tiempo sin visitas. No los enviamos a nuestro servidor ni entran en las estadísticas.",
                            "Los nombres solo salen de la página cuando usted los lleva: en el archivo o en la lista que guarde, o en la imagen, si elige mostrarlos. Al sorteo pasan solo números. Son datos de otras personas: corresponde a quien organiza la rifa guardarlos solo mientras los necesite y mostrarlos solo a quien deba verlos."]},
            {"titulo": "Cartones de bingo",
             "paragrafos": ["En la página «Cartones de bingo», las palabras y el nombre de la fiesta se envían al servidor solo para hacer el PDF y no se guardan allí. En los recuentos entra únicamente el tipo de bingo y cuántos cartones fueron, por intervalos. Las opciones, las palabras y lo que ya ha salido quedan en su navegador (almacenamiento local), para que el juego no se pierda, hasta que pulse «Empezar de nuevo» o borre los datos de este sitio."]},
            {"titulo": "Hojas de organización",
             "paragrafos": ["En las hojas de organización (asistencia, tareas y quién trae qué), lo que escriba se envía al servidor solo para hacer el PDF y no se guarda. En los recuentos entra solo la hoja elegida y si salió en blanco."]},
            {"titulo": "Plano de mesas",
             "paragrafos": ["En la página «Plano de mesas», los nombres que pegue, el nombre de la cena y las mesas se guardan solo en su navegador (almacenamiento local), hasta que pulse «Borrar todo» o borre los datos de este sitio. No los enviamos a nuestro servidor ni entran en las estadísticas. Los nombres solo salen de ahí si los imprime. Son datos de otras personas: guárdelos solo mientras los necesite."]},
            {"titulo": "Sus derechos",
             "paragrafos": ["Tiene derecho de acceso, rectificación, supresión y oposición, y a presentar una reclamación ante su autoridad de protección de datos (en Portugal, la CNPD, cnpd.pt). "
                            "Como no guardamos datos que lo identifiquen, en la práctica hay poco que consultar o borrar; si tiene dudas, hable con nosotros."]},
            {"titulo": "Quién responde", "paragrafos": ["{responsavel}", "{contacto}"]},
            {"titulo": "Actualización", "paragrafos": ["Última actualización: {atualizado}."]},
        ],
    },
    "contacto": {
        "titulo": "Contacto",
        "aviso": "",
        "seccoes": [
            {"titulo": "Hable con nosotros",
             "paragrafos": ["{contacto_pagina}",
                            "Si encuentra un error, díganos qué hizo y qué esperaba; no envíe su plantilla si contiene datos personales."]},
        ],
    },
}
