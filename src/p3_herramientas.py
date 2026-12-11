# SECCIÓN 3 · HERRAMIENTAS DE BOUTIQUE IA
import re

from langchain_core.tools import tool
import mesa
from motor import buscar_en_mcp, llamar_api


# ============================================================
# A) HERRAMIENTA PROPIA: ANALIZAR UNA PRENDA
# ============================================================

@tool
def analizar_prenda(prenda_id: str) -> dict:
    """Analiza una prenda registrada y devuelve una ficha resumida
    con precio, inventario y características para preparar su promoción.
    Úsala cuando la dueña solicite evaluar una prenda antes de promocionarla."""
    if not mesa._id_valido(prenda_id):
        return {"error": "Identificador inválido. Usa el formato P-001."}

    prenda = mesa._ticket(prenda_id.strip().upper())

    if not prenda:
        return {"error": f"No existe la prenda {prenda_id}."}

    precio = prenda["precio"]
    inventario = prenda["inventario"]

    if inventario == 0:
        disponibilidad = "Sin existencias"
    elif inventario <= 3:
        disponibilidad = "Existencias bajas"
    else:
        disponibilidad = "Disponible"

    return {
        "id": prenda["id"],
        "nombre": prenda["nombre"],
        "categoria": prenda["categoria"],
        "color": prenda["color"],
        "talla": prenda["talla"],
        "precio": precio,
        "inventario": inventario,
        "disponibilidad": disponibilidad,
        "recomendacion": (
            "Verificar existencias antes de promocionar."
            if inventario <= 3 else
            "Puede prepararse una propuesta promocional."
        )
    }


# ============================================================
# B) SERVICIO EXTERNO 1: API DE PYPI
# ============================================================

@tool
def version_en_pypi(paquete: str) -> dict:
    """Consulta en PyPI la versión más reciente de una librería de Python.
    Úsala cuando la dueña o el equipo técnico pregunte por la versión
    de una dependencia utilizada en el proyecto Boutique IA."""
    if not isinstance(paquete, str) or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}", paquete.strip()
    ):
        return {"error": "Nombre de paquete inválido."}

    r = llamar_api(
        f"https://pypi.org/pypi/{paquete.strip()}/json",
        timeout=10,
        intentos=3
    )

    if not r["ok"]:
        if r.get("codigo") == 404:
            return {"error": f"PyPI no tiene un paquete llamado {paquete.strip()}."}
        return {
            "error": f"PyPI no está disponible ({r['error']}). No inventes la versión."
        }

    info = r["datos"].get("info", {})
    return {
        "paquete": info.get("name"),
        "version_mas_reciente": info.get("version"),
        "requiere_python": info.get("requires_python"),
        "fuente": "pypi.org"
    }


# ============================================================
# C) SERVICIO EXTERNO 2: SERVIDOR MCP EN LÍNEA
# ============================================================

MCP_SERVIDORES = {
    "documentacion": {
        "transport": "streamable_http",
        "url": "https://docs.langchain.com/mcp"
    }
}

MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca información en la documentación oficial de LangChain y LangGraph
    mediante un servidor MCP en línea. Úsala cuando se necesite consultar
    cómo implementar o mantener componentes técnicos del agente Boutique IA."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "La consulta debe tener entre 3 y 300 caracteres."}

    r = buscar_en_mcp(
        MCP_SERVIDORES,
        MCP_HERRAMIENTA,
        consulta.strip()
    )

    if not r["ok"]:
        return {
            "error": f"El servidor MCP no respondió ({r['error']}). No inventes información."
        }

    return {
        "fuente": MCP_SERVIDORES["documentacion"]["url"],
        "texto": r["texto"][:1500]
    }


# ============================================================
# D) REGISTRO DE HERRAMIENTAS, RIESGOS Y SERVICIOS
# ============================================================

HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [
    analizar_prenda,
    version_en_pypi,
    buscar_documentacion
]

# 1 = consulta; 2 = modificación acotada; 3 = acción sensible
TIER = {
    **mesa.TIER_MESA,
    "analizar_prenda": 1,
    "version_en_pypi": 1,
    "buscar_documentacion": 1
}

TIPO = {
    **{nombre: "propia" for nombre in mesa.TIER_MESA},
    "analizar_prenda": "propia",
    "version_en_pypi": "API",
    "buscar_documentacion": "MCP"
}

SERVICIOS = [
    {
        "nombre": "PyPI (API JSON)",
        "tipo": "API REST",
        "url": "https://pypi.org/pypi/<paquete>/json",
        "para": "Consultar versiones de las dependencias técnicas del proyecto."
    },
    {
        "nombre": "Documentación oficial de LangChain",
        "tipo": "Servidor MCP",
        "url": MCP_SERVIDORES["documentacion"]["url"],
        "para": "Consultar documentación técnica para implementar y mantener el agente."
    }
]


# ============================================================
# E) ENTRADAS MALFORMADAS PARA PROBAR VALIDACIONES
# ============================================================

ENTRADAS_MALAS = {
    "consultar_prenda": [
        {"prenda_id": ""},
        {"prenda_id": None},
        {"prenda_id": 12345},
        {"prenda_id": "../../etc/passwd"},
        {"prenda_id": "P-999"}
    ],
    "registrar_prenda": [
        {
            "nombre": "",
            "categoria": "Blusa",
            "color": "Rosa",
            "talla": "M",
            "precio": 100,
            "inventario": 2,
            "descripcion": "Blusa de prueba"
        },
        {
            "nombre": "Blusa",
            "categoria": "Blusa",
            "color": "Rosa",
            "talla": "M",
            "precio": -100,
            "inventario": 2,
            "descripcion": "Blusa de prueba"
        }
    ],
    "guardar_propuesta": [
        {
            "prenda_id": "P-999",
            "texto_promocional": "Texto promocional de prueba",
            "hashtags": "#moda",
            "modo_imagen": "modo_no_permitido"
        }
    ],
    "decidir_propuesta": [
        {
            "propuesta_id": "PR-999",
            "decision": "aprobar",
            "motivo": "Prueba de validación"
        }
    ],
    "analizar_prenda": [
        {"prenda_id": ""},
        {"prenda_id": "../../etc/passwd"}
    ],
    "version_en_pypi": [
        {"paquete": ""},
        {"paquete": "../../admin"},
        {"paquete": "a" * 300}
    ],
    "buscar_documentacion": [
        {"consulta": ""},
        {"consulta": "x" * 1000}
    ]
}
