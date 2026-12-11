"""
Datos y herramientas simuladas de Boutique IA.
No publica contenido en redes ni genera imágenes por sí mismo.
Todas las propuestas requieren autorización humana.
"""

import copy
import re
from typing import Literal
from langchain_core.tools import tool

# ============================================================
# DATOS SINTÉTICOS DE PRENDAS
# ============================================================

PRENDAS_INICIALES = [
    {
        "id": "P-001",
        "nombre": "Blusa satinada",
        "categoria": "Blusa",
        "color": "Rosa",
        "talla": "Mediana",
        "precio": 499.00,
        "inventario": 8,
        "descripcion": "Blusa satinada de manga larga.",
        "estado": "registrada"
    },
    {
        "id": "P-002",
        "nombre": "Vestido floral",
        "categoria": "Vestido",
        "color": "Azul",
        "talla": "Chica",
        "precio": 799.00,
        "inventario": 4,
        "descripcion": "Vestido con estampado floral.",
        "estado": "registrada"
    },
    {
        "id": "P-003",
        "nombre": "Pantalón de vestir",
        "categoria": "Pantalón",
        "color": "Negro",
        "talla": "Grande",
        "precio": 649.00,
        "inventario": 6,
        "descripcion": "Pantalón de corte recto.",
        "estado": "registrada"
    }
]

PRENDAS = []
TICKETS = PRENDAS       # Compatibilidad temporal con la plantilla original
CLIENTES = {}           # Boutique IA no necesita fichas de clientes
PROPUESTAS = []
SALIDA = []             # Bitácora simulada de decisiones, no envía correos

_ID_PRENDA = re.compile(r"^P-\d{3,4}$")
_ID_PROPUESTA = re.compile(r"^PR-\d{3,4}$")

MODOS_IMAGEN = {
    "mejorar_foto_real",
    "modelo_con_prenda_de_referencia"
}


def reiniciar():
    """Restaura los datos sintéticos para repetir pruebas."""
    PRENDAS.clear()
    PRENDAS.extend(copy.deepcopy(PRENDAS_INICIALES))
    PROPUESTAS.clear()
    SALIDA.clear()


def _id_valido(prenda_id):
    return isinstance(prenda_id, str) and bool(
        _ID_PRENDA.fullmatch(prenda_id.strip().upper())
    )


def _ticket(prenda_id):
    """Compatibilidad temporal con algunas celdas de la plantilla."""
    return next(
        (p for p in PRENDAS if p["id"] == prenda_id.strip().upper()),
        None
    ) if isinstance(prenda_id, str) else None


def _propuesta(propuesta_id):
    return next(
        (p for p in PROPUESTAS if p["id"] == propuesta_id.strip().upper()),
        None
    ) if isinstance(propuesta_id, str) else None


# ============================================================
# HERRAMIENTA 1: CONSULTAR PRENDAS
# ============================================================

@tool
def listar_prendas() -> list:
    """Muestra el catálogo sintético de prendas registradas, con su precio,
    talla, inventario y estado. Úsala cuando la dueña pregunte qué prendas hay."""
    return [
        {
            "id": p["id"],
            "nombre": p["nombre"],
            "categoria": p["categoria"],
            "color": p["color"],
            "talla": p["talla"],
            "precio": p["precio"],
            "inventario": p["inventario"],
            "estado": p["estado"]
        }
        for p in PRENDAS
    ]


# ============================================================
# HERRAMIENTA 2: CONSULTAR UNA PRENDA
# ============================================================

@tool
def consultar_prenda(prenda_id: str) -> dict:
    """Consulta los datos de una prenda por su identificador,
    por ejemplo P-001. No modifica el catálogo."""
    if not _id_valido(prenda_id):
        return {"error": "Identificador inválido. Usa el formato P-001."}

    prenda = _ticket(prenda_id)

    if not prenda:
        return {"error": f"No existe la prenda {prenda_id}."}

    return copy.deepcopy(prenda)


# ============================================================
# HERRAMIENTA 3: REGISTRAR UNA PRENDA
# ============================================================

@tool
def registrar_prenda(
    nombre: str,
    categoria: str,
    color: str,
    talla: str,
    precio: float,
    inventario: int,
    descripcion: str
) -> dict:
    """Registra una prenda nueva en el catálogo.
    Requiere nombre, categoría, color, talla, precio, inventario y descripción.
    No inventes datos que la dueña no haya proporcionado."""
    campos = [nombre, categoria, color, talla, descripcion]

    if any(not isinstance(x, str) or not x.strip() for x in campos):
        return {"error": "Todos los campos de texto son obligatorios."}

    if any(len(x.strip()) > 120 for x in campos):
        return {"error": "Un campo de texto supera los 120 caracteres."}

    try:
        precio = float(precio)
        inventario = int(inventario)
    except (TypeError, ValueError):
        return {"error": "Precio e inventario deben ser valores numéricos."}

    if precio <= 0 or precio > 100000:
        return {"error": "El precio debe ser mayor que cero y no superar 100000."}

    if inventario < 0 or inventario > 10000:
        return {"error": "El inventario debe estar entre 0 y 10000."}

    numero = len(PRENDAS) + 1
    prenda_id = f"P-{numero:03d}"

    while _ticket(prenda_id):
        numero += 1
        prenda_id = f"P-{numero:03d}"

    nueva = {
        "id": prenda_id,
        "nombre": nombre.strip(),
        "categoria": categoria.strip(),
        "color": color.strip(),
        "talla": talla.strip(),
        "precio": precio,
        "inventario": inventario,
        "descripcion": descripcion.strip(),
        "estado": "registrada"
    }

    PRENDAS.append(nueva)

    return {
        "ok": True,
        "mensaje": "Prenda registrada correctamente.",
        "prenda": copy.deepcopy(nueva)
    }


# ============================================================
# HERRAMIENTA 4: GUARDAR PROPUESTA PROMOCIONAL
# ============================================================

@tool
def guardar_propuesta(
    prenda_id: str,
    texto_promocional: str,
    hashtags: str,
    modo_imagen: Literal[
        "mejorar_foto_real",
        "modelo_con_prenda_de_referencia"
    ]
) -> dict:
    """Guarda un borrador promocional de una prenda con texto, hashtags
    y modalidad visual elegida. La imagen queda pendiente de generación
    y revisión: esta herramienta NO genera imágenes ni publica contenido."""
    if not _id_valido(prenda_id):
        return {"error": "Identificador inválido. Usa el formato P-001."}

    prenda = _ticket(prenda_id)

    if not prenda:
        return {"error": f"No existe la prenda {prenda_id}."}

    if not isinstance(texto_promocional, str) or not (10 <= len(texto_promocional.strip()) <= 1200):
        return {"error": "El texto promocional debe tener entre 10 y 1200 caracteres."}

    if not isinstance(hashtags, str) or len(hashtags.strip()) > 500:
        return {"error": "Los hashtags deben ser texto de máximo 500 caracteres."}

    if modo_imagen not in MODOS_IMAGEN:
        return {"error": "Modalidad de imagen no permitida."}

    numero = len(PROPUESTAS) + 1
    propuesta_id = f"PR-{numero:03d}"

    propuesta = {
        "id": propuesta_id,
        "prenda_id": prenda_id.strip().upper(),
        "texto_promocional": texto_promocional.strip(),
        "hashtags": hashtags.strip(),
        "modo_imagen": modo_imagen,
        "estado": "Pendiente de autorización",
        "estado_imagen": "Pendiente de generación y revisión",
        "fecha_decision": None,
        "motivo_decision": None
    }

    PROPUESTAS.append(propuesta)

    return {
        "ok": True,
        "mensaje": "Borrador guardado. Requiere revisión y autorización humana.",
        "propuesta": copy.deepcopy(propuesta),
        "nota_visual": (
            "No se ha generado ninguna imagen. La modalidad seleccionada "
            "queda registrada para el siguiente proceso visual."
        )
    }


# ============================================================
# HERRAMIENTA 5: CONSULTAR PROPUESTAS
# ============================================================

@tool
def listar_propuestas() -> list:
    """Muestra las propuestas promocionales y su estado.
    Úsala cuando la dueña quiera revisar borradores pendientes o decisiones."""
    return copy.deepcopy(PROPUESTAS)


# ============================================================
# HERRAMIENTA 6: APROBAR O RECHAZAR UNA PROPUESTA
# ============================================================

@tool
def decidir_propuesta(
    propuesta_id: str,
    decision: Literal["aprobar", "rechazar"],
    motivo: str
) -> dict:
    """Registra la decisión explícita de la dueña sobre una propuesta.
    Requiere identificador, decisión y motivo. Aprobar NO publica en redes:
    únicamente cambia el estado de autorización."""
    if not isinstance(propuesta_id, str) or not _ID_PROPUESTA.fullmatch(propuesta_id.strip().upper()):
        return {"error": "Identificador inválido. Usa el formato PR-001."}

    propuesta = _propuesta(propuesta_id)

    if not propuesta:
        return {"error": f"No existe la propuesta {propuesta_id}."}

    if propuesta["estado"] != "Pendiente de autorización":
        return {"error": "Esta propuesta ya tiene una decisión registrada."}

    if decision not in ("aprobar", "rechazar"):
        return {"error": "La decisión debe ser aprobar o rechazar."}

    if not isinstance(motivo, str) or not (5 <= len(motivo.strip()) <= 500):
        return {"error": "Escribe un motivo de entre 5 y 500 caracteres."}

    from datetime import datetime, timezone

    propuesta["estado"] = (
        "Aprobada" if decision == "aprobar" else "Rechazada"
    )
    propuesta["fecha_decision"] = datetime.now(timezone.utc).isoformat()
    propuesta["motivo_decision"] = motivo.strip()

    SALIDA.append({
        "propuesta_id": propuesta["id"],
        "decision": decision,
        "motivo": motivo.strip(),
        "fecha": propuesta["fecha_decision"]
    })

    return {
        "ok": True,
        "propuesta_id": propuesta["id"],
        "estado": propuesta["estado"],
        "fecha_decision": propuesta["fecha_decision"],
        "nota": "La decisión quedó registrada. No se publicó contenido."
    }


# ============================================================
# REGISTRO DE HERRAMIENTAS Y NIVELES DE RIESGO
# ============================================================

HERRAMIENTAS_MESA = [
    listar_prendas,
    consultar_prenda,
    registrar_prenda,
    guardar_propuesta,
    listar_propuestas,
    decidir_propuesta
]

TIER_MESA = {
    "listar_prendas": 1,
    "consultar_prenda": 1,
    "registrar_prenda": 2,
    "guardar_propuesta": 2,
    "listar_propuestas": 1,
    "decidir_propuesta": 3
}

reiniciar()
