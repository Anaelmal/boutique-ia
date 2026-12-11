# SECCION 1 - PROBLEMA Y ALCANCE (15 pts)
# Proyecto: Boutique IA

PROYECTO = {
    "nombre": "Boutique IA - Gestion de prendas y marketing inteligente",

    # Situacion, brecha, impacto y necesidad
    "situacion": (
        "Una boutique de ropa y accesorios necesita registrar sus prendas, "
        "revisar la informacion de cada producto y preparar contenido para "
        "promocionarlo en redes sociales. Actualmente estas actividades se "
        "realizan manualmente y requieren tiempo de la persona encargada."
    ),

    "brecha": (
        "La informacion de las prendas, la redaccion promocional y la preparacion "
        "de imagenes se trabajan por separado. No existe un proceso automatizado "
        "que valide los datos, genere propuestas consistentes y registre las "
        "decisiones de autorizacion en un solo flujo."
    ),

    "impacto": (
        "El proceso manual aumenta el tiempo de preparacion de las publicaciones, "
        "puede ocasionar errores en precios, tallas o caracteristicas y dificulta "
        "dar seguimiento a las propuestas pendientes de autorizacion."
    ),

    "necesidad": (
        "Se necesita un agente de IA que valide y registre informacion de prendas, "
        "genere contenido promocional y prepare propuestas visuales en dos "
        "modalidades: mejorar la presentacion de la fotografia original o utilizar "
        "la prenda como referencia para generar una modelo con una prenda similar. "
        "Todas las propuestas deben quedar pendientes de autorizacion humana "
        "antes de utilizarse o publicarse."
    ),

    # Tres tareas verificables
    "tareas": [
        (
            "Validar los datos obligatorios de una prenda y crear un registro "
            "en estado Borrador cuando la informacion sea suficiente.",
            False,
            ""
        ),
        (
            "Generar una propuesta promocional con descripcion, texto comercial, "
            "hashtags e imagen en la modalidad visual seleccionada, utilizando "
            "exclusivamente la informacion validada.",
            False,
            ""
        ),
        (
            "Presentar la propuesta a la duena, registrar su aprobacion o rechazo "
            "y guardar la fecha y el estado de la decision.",
            True,
            "La responsable debe verificar que los datos, el texto y la imagen "
            "representen correctamente el producto antes de autorizar su uso."
        ),
    ],

    # Acciones que requieren autorizacion humana
    "aprobaciones_humanas": [
        (
            "Autorizar la incorporacion definitiva de una prenda al catalogo.",
            "Evitar registros incorrectos o productos con informacion incompleta."
        ),
        (
            "Aprobar los textos y hashtags promocionales.",
            "Verificar que la comunicacion comercial sea correcta y adecuada."
        ),
        (
            "Aprobar las imagenes promocionales.",
            "Comprobar que la imagen represente adecuadamente la prenda."
        ),
        (
            "Autorizar cualquier publicacion en redes sociales.",
            "Evitar publicaciones no autorizadas o informacion comercial incorrecta."
        ),
    ],

    # Acciones que el agente no debe realizar
    "no_hace": [
        "No inventa precios, tallas, colores, materiales, existencias ni caracteristicas.",
        "No modifica precios ni inventarios sin una instruccion autorizada.",
        "No procesa pagos ni solicita datos bancarios o personales de clientes.",
        "No publica automaticamente contenido en redes sociales.",
        "No utiliza propuestas promocionales sin aprobacion humana.",
        "No garantiza que una imagen generada con modelo conserve todos los detalles de la prenda original.",
    ],

    # Requisitos funcionales
    "requisitos_funcionales": [
        "Validar los datos obligatorios de cada prenda antes de registrarla.",
        "Crear registros preliminares y consultar los productos existentes.",
        "Generar descripciones, textos promocionales y hashtags basados en datos validados.",
        "Preparar propuestas visuales mediante mejora de fotografia original o generacion de modelo.",
        "Guardar cada propuesta con estado Pendiente de autorizacion.",
        "Registrar aprobaciones y rechazos, incluyendo fecha e identificador de la propuesta.",
        "Impedir la publicacion o utilizacion comercial sin autorizacion humana.",
    ],

    # Requisitos no funcionales
    "requisitos_no_funcionales": [
        "Utilizar inicialmente un modelo de Gemini y controlar sus limites y disponibilidad.",
        "Establecer como objetivo una respuesta menor a 60 segundos para la generacion de texto, sujeto a la disponibilidad del servicio.",
        "Conservar prendas, propuestas y decisiones mediante almacenamiento persistente.",
        "Proteger las API Keys mediante secretos o variables de entorno; nunca incluirlas en el codigo ni en GitHub.",
        "Utilizar datos sinteticos para las pruebas y evitar informacion personal de clientes.",
        "Validar entradas, manejar errores y evitar registros duplicados.",
        "Controlar costos mediante limites de llamadas, reutilizacion de resultados cuando sea posible y seguimiento del consumo.",
        "Requerir autorizacion humana antes de utilizar o publicar cualquier propuesta promocional.",
    ],
}

# Enlace del repositorio (se completara cuando creemos GitHub)
ENLACE_REPO = "https://github.com/TU-USUARIO/TU-REPOSITORIO"

