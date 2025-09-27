
# Proyecto: Análisis de Datos - Momento 2

## Descripción breve
Repositorio de ejemplo para el **Momento 2**: contiene un pequeño conjunto de datos de ejemplo (productos y envíos) con inconsistencias intencionadas para practicar preprocesamiento y análisis. Incluye un módulo `preprocess.py` con funciones reutilizables y el script `analisis.py` que responde a las preguntas solicitadas.

## Estructura del proyecto
```
analisis_datos_proyecto/
├─ data/
│  ├─ products.csv
│  └─ shipments.csv
├─ preprocess.py
├─ analisis.py
├─ README.md
└─ .gitignore
```

## Requisitos
- Python 3.8+
- pandas
- numpy

Instalación rápida (recomendado usar virtualenv o venv):
```bash
python -m venv venv
source venv/bin/activate   # Unix/macOS
venv\\Scripts\\activate    # Windows
pip install --upgrade pip
pip install pandas numpy
```

## Ejecutar el análisis
Desde la raíz del proyecto ejecuta:
```bash
python analisis.py
```

El script imprimirá en consola las respuestas a:
1. Producto con mayor número de registros (envíos).
2. Total de unidades por bodega (agregación).
3. Conteo de envíos con estado relacionado a "Retrasado".

## Git Flow (recomendación para entrega)
- Rama protegida: `main` (release)
- Rama de trabajo base: `develop`
- Crear ramas de feature: `feature/<nombre-feature>` para cada tarea (ej: `feature/preprocesamiento`)
- Abrir Pull Requests para fusionar `feature/*` → `develop`. Revisar y aprobar PRs.
- Cuando esté listo para entregar, crear PR de `develop` → `main` (o merge por administrador).

## Notas sobre los datos
- Los CSV contienen valores como `null`, `NULL`, strings de moneda (`$25.00`) y diferencias de mayúsculas/minúsculas para forzar limpieza.
- Puedes extender/modificar los archivos `data/*.csv` para hacer pruebas adicionales.
