PROMPTS.md - GenAI Prompts para MercadoLibre API

Este archivo contiene ejemplos de prompts que puedes usar con ChatGPT o cualquier otra herramienta de IA para generar código, tests, documentación o ideas para la API.

1. Generación de endpoints

- ```Actúa como un desarrollador backend experto en FastAPI. Genera un endpoint GET para listar productos de un JSON, filtrando por categoría, vendedor y texto de búsqueda. Devuelve el esquema Pydantic correspondiente.```

- ```Crea un endpoint POST para agregar un producto al JSON, incluyendo validación de Pydantic y manejo de errores si ya existe un producto con el mismo ID.```

2. Generación de modelos Pydantic
- ```Genera un modelo Pydantic para un producto que tenga: id, title, price, category, seller, shipping y reviews. Cada subobjeto debe ser un modelo separado. Incluye validaciones básicas.```

3. Generación de tests
- ```Escribe pruebas unitarias usando pytest para los endpoints de productos de FastAPI. Incluye test de búsqueda por texto, categoría y vendedor.```

4. Mejoras de código
- ```Analiza este servicio de FastAPI y sugiere mejoras de arquitectura y separación por capas. Incluye recomendaciones sobre controladores, servicios y modelos.```

- ```Sugiere formas de mejorar la carga de datos desde JSON y evitar errores al serializar objetos con Pydantic.```

5. Documentación y diagramas
- ```Genera un README completo para esta API, incluyendo endpoints, estructura de carpetas y pasos para correrla en local. Incluye un diagrama de flujo en texto o Mermaid.```

- ```Crea un diagrama de arquitectura para la API usando Mermaid, mostrando capas Controllers, Services y Models, así como la relación con los JSON de productos, reviews y shipping.```

6. Estrategia técnica y productividad
- ```Escribe un apartado de estrategia técnica explicando por qué se eligió FastAPI, Pydantic y archivos JSON. Explica cómo GenAI puede ayudar a mejorar la eficiencia en desarrollo y pruebas.```

- ```Sugiere prompts de ChatGPT para generar endpoints adicionales, documentación o tests automáticos para APIs basadas en JSON.```
