# RUN.md - MercadoLibre API

## Requisitos

Antes de correr la aplicación, asegúrate de tener:

- Python 3.10 o superior

- pip instalado

- Visual Studio Code (opcional, recomendado)

- Git (opcional, para clonar el proyecto)

## Clonar o preparar el proyecto
```bash
git clone <https://github.com/danielvargass97/mercadolibre_api>
cd mercadolibre_api
```

## Crear y activar el entorno virtual

- Windows (CMD)

```bash
python -m venv venv
venv\Scripts\activate.bat
```

- Linux / macOS

```bash
python -m venv venv
source venv/bin/activate
```

## Instalar dependencias

```bash
pip install fastapi uvicorn pydantic
```

## Estructura de carpetas
```bash
mercadolibre_api/
├─ app/
│  ├─ controllers/
│  │  └─ item_controller.py
│  ├─ services/
│  │  └─ item_service.py
│  ├─ models/
│  │  └─ item_detail.py
│  └─ main.py
├─ data/
│  ├─ products.json
│  ├─ reviews.json
│  └─ shipping.json
├─ tests/
├─ requirements.txt
└─ README.md
```
## Correr la API
```bash
uvicorn app.main:app --reload
```

- ```--reload``` permite que la API se reinicie automáticamente cuando hagas cambios en el código.

- La API estará disponible en: ```http://127.0.0.1:8000```

## Probar endpoints
- Item Detail
```bash
GET /api/items/{item_id}
Ej: http://127.0.0.1:8000/api/items/MLA1001
```

- Todos los Items
```bash
GET /api/items
```

- Buscar Items
```bash
GET /api/items/search?q=iphone&category_id=C1&seller_id=S1
```

- Items por vendedor
```bash
GET /api/items/seller/{seller_id}
Ej: http://127.0.0.1:8000/api/items/seller/S1
```

- Items por categoría
```bash
GET /api/items/category/{category_id}
Ej: http://127.0.0.1:8000/api/items/category/C1
```

## Ejecutar pruebas (opcional)
```bash
pytest tests/
```

## Visualización de documentación

FastAPI genera OpenAPI / Swagger UI automáticamente:

Abre: ```http://127.0.0.1:8000/docs``` → Swagger UI

Abre: ```http://127.0.0.1:8000/redoc``` → Redoc