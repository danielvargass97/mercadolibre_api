# MercadoLibre API - Backend Technical Test

## Overview

Esta API simula el backend de una página de detalle de productos al estilo MercadoLibre.  
Está diseñada para entregar información de productos, vendedores, categorías, envíos y reviews, usando datos persistidos en archivos JSON.

**Stack utilizado:**  
- Python 3.13  
- FastAPI  
- Pydantic para validación de modelos  
- Uvicorn como servidor ASGI  

La arquitectura está organizada en capas:

- **Controllers:** gestionan las rutas y la entrada/salida de la API  
- **Services:** lógica de negocio y filtrado de datos  
- **Models:** definición de esquemas de datos con Pydantic  
- **Data:** archivos JSON que simulan base de datos local (`products.json`, `reviews.json`, `shipping.json`, etc.)

---

## Endpoints Principales

### Items

| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/api/items/` | Devuelve todos los productos |
| GET | `/api/items/{item_id}` | Devuelve el detalle de un producto |
| GET | `/api/items/seller/{seller_id}` | Lista productos de un vendedor |
| GET | `/api/items/category/{category_id}` | Lista productos de una categoría |

### Shipping

| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/api/shipping/{shipping_id}` | Detalle del tipo de envío asociado a un producto |

### Reviews

| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/api/reviews/{item_id}` | Lista las reviews de un producto |

---

## Setup Instructions

1. Clonar el repositorio:
```bash
git clone <https://github.com/danielvargass97/mercadolibre_api>
cd mercadolibre_api
```
2. Crear y activar el entorno virtual:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate
```
3. Instalar dependencias:
```bash
pip install fastapi uvicorn pydantic
```

4. Levantar la API:
```bash
uvicorn app.main:app --reload
```
5. Probar los endpoints desde:

    - Navegador: http://127.0.0.1:8000/docs (Swagger UI)

    - Postman o cURL

## Architectural Decisions

1. Uso de JSON local:
Para cumplir con el requisito de no usar bases de datos reales y permitir una fácil inicialización de datos.

2. Separación por capas:

    - Controllers → manejo de rutas y validación de query params

    - Services → lógica de negocio y filtrado

    - Models → definición de datos usando Pydantic

    Esto facilita pruebas unitarias y escalabilidad futura.

3. Endpoints específicos antes de dinámicos:
Para evitar conflictos en FastAPI entre rutas como /seller/{id} y /{item_id}.

4. Pydantic para validación:
Todos los modelos (ItemDetail, Seller, Category, Shipping, Review) garantizan respuestas consistentes para el frontend.

## Notes
- Esta API es solo de lectura, los endpoints de creación, edición o borrado no se implementaron ya que no eran requeridos.
- Se priorizó la claridad y escalabilidad del diseño, pensando en cómo se integraría un frontend real.

```mermaid
flowchart TD
    A["Cliente / Frontend"] --> B["FastAPI Controllers"]
    B --> C["Services - Item, Seller, Shipping, Review"]
    C --> D["Models - Pydantic"]
    D --> E["JSON Files: products.json, reviews.json, shipping.json"]

    %% Estilo de capas
    classDef frontend fill:#a2d5f2,stroke:#333,stroke-width:1px,color:#000;
    classDef controllers fill:#b8e6b8,stroke:#333,stroke-width:1px,color:#000;
    classDef services fill:#ffd8a8,stroke:#333,stroke-width:1px,color:#000;
    classDef models fill:#fff2a8,stroke:#333,stroke-width:1px,color:#000;
    classDef data fill:#dcdcdc,stroke:#333,stroke-width:1px,color:#000;

    class A frontend;
    class B controllers;
    class C services;
    class D models;
    class E data;
```

## Technical Strategy
*Backend Technology Choice*

Para esta API, se eligió Python con FastAPI por varias razones:

- Velocidad y rendimiento: FastAPI es un framework moderno basado en ASGI que permite manejar múltiples conexiones de manera eficiente.

- Validación de datos: Integración nativa con Pydantic para asegurar que todas las solicitudes y respuestas cumplan con el esquema definido, evitando errores comunes.

- Documentación automática: Genera OpenAPI / Swagger UI automáticamente, facilitando pruebas y consumo de la API.

- Flexibilidad: Permite dividir el proyecto por capas (Controllers, Services, Models, Data) manteniendo un diseño limpio y escalable.

## Integration of GenAI and Modern Development Tools

Durante el desarrollo, se integraron herramientas modernas y capacidades de GenAI para mejorar eficiencia y calidad:

- Generación de código y estructuras iniciales: Se utilizó GenAI para proponer los modelos Pydantic, endpoints y la arquitectura por capas, acelerando la creación de la base del proyecto.

- Pruebas y validación: GenAI y snippets automáticos ayudaron a generar casos de prueba y ejemplos de JSON, asegurando consistencia entre los datos de prueba y los modelos.

- Documentación y diagramas: Con ayuda de GenAI se crearon diagramas Mermaid y resúmenes de endpoints, reduciendo tiempo de documentación manual.

- Mejores prácticas: Se siguió principios SOLID, Clean Code y DDD gracias a sugerencias de herramientas modernas que recomiendan patrones de diseño eficientes.

## Resumen

El stack y las herramientas elegidas permiten:

- Entregas rápidas sin sacrificar calidad.

- Validación estricta de datos y contratos de API.

- Documentación clara y mantenible.

- Escalabilidad para futuras funcionalidades, como búsqueda avanzada, autenticación o integración con bases de datos reales.