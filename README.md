# Boutique IA – Gestión de prendas y marketing inteligente

## 1. Descripción del proyecto

Boutique IA es un agente de inteligencia artificial diseñado para apoyar la gestión de prendas y la preparación de contenido promocional de una boutique femenina de ropa y accesorios.

Su propósito es integrar en un solo flujo la validación y el registro de productos, la generación de propuestas comerciales y la gestión de su autorización, reduciendo el trabajo manual y manteniendo la supervisión humana.

## 2. Problema que resuelve

Una boutique de ropa y accesorios necesita registrar sus prendas, revisar la información de cada producto y preparar contenido para promocionarlo en redes sociales. Estas actividades suelen realizarse manualmente y de manera separada, lo que requiere tiempo y puede generar inconsistencias.

Boutique IA propone un flujo integrado que valida los datos, genera contenido promocional y registra las decisiones de autorización.

## 3. ¿Qué hace el agente?

- Valida los datos obligatorios de una prenda y crea un registro en estado Borrador cuando la información es suficiente.
- Genera propuestas promocionales con descripción, texto comercial y hashtags, además de preparar la información necesaria para el proceso visual.
- Utiliza la información disponible de los productos para elaborar propuestas.
- Presenta las propuestas a la dueña para su revisión.
- Registra la aprobación o el rechazo, incluyendo el motivo, la fecha y el estado de la decisión.

**Toda propuesta requiere aprobación humana antes de considerarse autorizada.**

## 4. ¿Qué NO hace el agente?

- No debe inventar precios, tallas, colores, materiales, existencias ni características.
- No modifica precios ni inventarios sin una instrucción autorizada.
- No procesa pagos ni solicita datos bancarios o personales de clientes.
- No publica automáticamente contenido en redes sociales.
- No utiliza propuestas promocionales sin aprobación humana.
- No garantiza que una imagen generada con un modelo conserve todos los detalles de la prenda original.

## 5. Arquitectura y herramientas

El proyecto integra un agente con herramientas especializadas para consultar, validar y registrar información.

Servicios externos:
- **PyPI (API REST):** consulta versiones de dependencias técnicas.
- **Documentación oficial de LangChain (MCP):** consulta documentación técnica para implementar y mantener el agente.
- **Gemini:** modelo de inteligencia artificial utilizado para procesar solicitudes y generar propuestas.

## 6. Seguridad y uso responsable

El proyecto incorpora controles para limitar las acciones del agente y reducir riesgos:

- Lista blanca de herramientas autorizadas.
- Validación de parámetros y límites de uso.
- Filtros para identificar instrucciones maliciosas o intentos de manipulación.
- Protección y ocultamiento de información sensible.
- Registro de decisiones y acciones.
- Aprobación humana para las propuestas comerciales.

La autonomía del agente está limitada: puede preparar y organizar información, pero no tiene autorización para publicar contenido automáticamente ni realizar operaciones comerciales sensibles.

## 7. Modelo y proveedor

Modelo: Gemini (`gemini-3.1-flash-lite`).

Proveedor: Google.

La disponibilidad y las condiciones de uso dependen del servicio y del nivel de acceso configurado.

## 8. Instalación y ejecución

### Requisitos
- Python 3.12 estable.
- Acceso a internet.
- Una clave API de Gemini configurada de forma privada.

### Pasos

1. Crear un entorno virtual:

   `python -m venv .venv`

2. Activar el entorno virtual:

   - Windows (CMD): `.venv\Scripts\activate.bat`
   - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   - macOS/Linux: `source .venv/bin/activate`

3. Instalar las dependencias:

   `python -m pip install -r requirements.txt`

4. Configurar las variables de entorno necesarias en un archivo `.env`, tomando como referencia `env_example`. No compartir ni subir llaves privadas.

5. Ejecutar el proyecto:

   `python src/main.py`

## 9. Estructura del repositorio

- `src/`: código fuente del proyecto.
- `src/p1_alcance.py`: definición del alcance.
- `src/p2_diseno.py`: diseño del agente.
- `src/p3_herramientas.py`: herramientas e integraciones.
- `src/p4_casos.py`: casos de prueba.
- `src/p5_controles.py`: controles de seguridad.
- `reporte/`: evidencias y reportes del proyecto.
- `requirements.txt`: dependencias.
- `env_example`: ejemplo de configuración.
- `.gitignore`: archivos excluidos del repositorio.

## 10. Privacidad y datos

El proyecto utiliza datos sintéticos para sus pruebas. Las credenciales se configuran mediante variables de entorno y no deben almacenarse directamente en el código fuente ni compartirse en el repositorio.

## 11. Evaluación

El proyecto contempla pruebas funcionales y evaluaciones de seguridad, incluyendo escenarios de manipulación de instrucciones y verificación de controles antes y después de su implementación.

También se realizaron pruebas de ejecución local para verificar el registro de prendas, la generación de propuestas, la autorización humana, el bloqueo de acciones no autorizadas y la persistencia de las decisiones.

Las pruebas permitieron identificar oportunidades de mejora en la validación de datos proporcionados por el usuario y en la prevención de características no confirmadas.

Los resultados y evidencias se documentan en la carpeta `reporte/`.
