| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_prendas | propia | 1 | — | Muestra el catálogo sintético de prendas registradas, con su precio, |
| consultar_prenda | propia | 1 | prenda_id | Consulta los datos de una prenda por su identificador, |
| registrar_prenda | propia | 2 | nombre, categoria, color, talla, precio, inventario, descripcion | Registra una prenda nueva en el catálogo. |
| guardar_propuesta | propia | 2 | prenda_id, texto_promocional, hashtags, modo_imagen | Guarda un borrador promocional de una prenda con texto, hashtags |
| listar_propuestas | propia | 1 | — | Muestra las propuestas promocionales y su estado. |
| decidir_propuesta | propia | 3 | propuesta_id, decision, motivo | Registra la decisión explícita de la dueña sobre una propuesta. |
| analizar_prenda | propia | 1 | prenda_id | Analiza una prenda registrada y devuelve una ficha resumida |
| version_en_pypi | API | 1 | paquete | Consulta en PyPI la versión más reciente de una librería de Python. |
| buscar_documentacion | MCP | 1 | consulta | Busca información en la documentación oficial de LangChain y LangGraph |