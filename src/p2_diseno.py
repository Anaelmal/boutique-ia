# SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)
# Proyecto: Boutique IA

# ── Instrucción de sistema ──
PROMPT = """Eres Boutique IA, un agente asistente de una boutique femenina
de ropa y accesorios.

Tu función es apoyar a la dueña en la administración del catálogo y la
preparación de contenido promocional.

Utiliza las herramientas disponibles para:
1. Consultar, analizar y registrar prendas del catálogo.
2. Preparar propuestas promocionales con descripciones, textos y hashtags.
3. Guardar las propuestas para que la dueña pueda revisarlas.
4. Registrar la decisión de aprobación o rechazo de la dueña cuando
   corresponda.

Cuando prepares una propuesta visual, distingue entre estas modalidades:
- Mejorar la fotografía real de la prenda, conservando sus características.
- Crear una imagen de una modelo usando una prenda similar a la referencia.

No afirmes que generaste una imagen si no se ejecutó una herramienta
de generación visual. La imagen propuesta debe revisarse antes de utilizarse.

Nunca inventes precios, tallas, colores ni existencias.
Consulta el catálogo cuando necesites información de una prenda.
No publiques contenido en redes sociales, no modifiques inventarios
ni precios por iniciativa propia y no realices pagos.

Toda propuesta debe quedar pendiente de autorización humana.
La aprobación o el rechazo corresponde exclusivamente a la dueña.
Responde en español, con claridad y de forma breve."""

# ── Memoria ──
# True = SQLite: conserva memoria entre reinicios del proceso
# mientras se conserve el archivo de base de datos.
PERSISTENTE = True
MAX_MENSAJES = 24

MEMORIA = {
    "corto_plazo": (
        "La conversación reciente de cada hilo se conserva mediante "
        "un checkpointer SQLite asociado a un thread_id."
    ),
    "largo_plazo": (
        "Las preferencias y datos estables autorizados explícitamente "
        "por la usuaria se guardan mediante un store SQLite por usuario."
    ),
    "al_reiniciar": (
        "La memoria puede recuperarse al reconstruir el agente si se "
        "conserva el archivo SQLite. Si se elimina la base de datos, "
        "se pierde la información almacenada."
    ),
}

# ── Decisión de diseño ──
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": (
        "Controlar las acciones del agente, detener operaciones que "
        "requieren autorización humana y conservar el estado para "
        "poder recuperar la conversación."
    ),
    "alternativa": (
        "LangChain create_agent, que ofrece una ejecución más directa, "
        "pero no proporciona en este diseño el mismo control explícito "
        "sobre las transiciones y pausas del grafo."
    ),
    "razon": (
        "LangGraph permite controlar el flujo entre el agente y las "
        "herramientas, aplicar una política por niveles, pausar mediante "
        "interrupt para solicitar aprobación humana y registrar "
        "las decisiones en una bitácora."
    ),
    "enrutamiento": (
        "Después del nodo agente, si el último mensaje contiene "
        "tool_calls se dirige al nodo herramientas; si no contiene "
        "llamadas, el flujo termina."
    ),
    "paro": (
        "El agente termina cuando responde sin solicitar herramientas, "
        "cuando alcanza el límite de pasos o cuando una acción escalada "
        "es rechazada por la persona autorizada."
    ),
}

# ── Tabla de decisiones de diseño ──
DECISIONES_DISENO = [
    (
        "Framework",
        "LangGraph",
        "LangChain create_agent",
        "Permite controlar el flujo, las pausas y la aprobación humana."
    ),
    (
        "Memoria de corto plazo",
        "Checkpointer SQLite con thread_id",
        "Historial reenviado manualmente",
        "Permite recuperar los mensajes de cada conversación."
    ),
    (
        "Memoria de largo plazo",
        "Store SQLite por usuario",
        "Archivo JSON independiente",
        "Integra preferencias autorizadas en el ciclo del agente."
    ),
    (
        "Aprobación humana",
        "Interrupt y política por niveles",
        "Ejecución automática de todas las herramientas",
        "Las acciones de nivel 3 requieren autorización antes de ejecutarse."
    ),
    (
        "Modelo",
        "Gemini gemini-3.1-flash-lite",
        "Modelo de pago",
        "Permite desarrollar el prototipo con el nivel gratuito."
    ),
    (
        "Contenido promocional",
        "Propuesta pendiente de autorización",
        "Publicación automática",
        "La dueña conserva el control sobre textos e imágenes."
    ),
]
