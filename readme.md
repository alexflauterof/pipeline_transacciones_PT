# 🧠 Proyecto ETL - Procesamiento de Transacciones (Wompy)

Este proyecto implementa un pipeline ETL estructurado en tres capas (**Bronze → Silver → Gold**) para la lectura, transformación, limpieza y agregación de datos de transacciones.  
El flujo está desarrollado en **Jupyter Notebooks** y puede ejecutarse de forma secuencial mediante un script en Python (`run_pipeline.py`).

---

## 📂 Estructura del Proyecto

pipeline_transacciones_PT/
│
├── config/
│ ├── .env # Variables de entorno (rutas, archivos)
│ └── variables.py # Carga de variables desde .env
│
├── data/
│ ├── raw_data/ # Archivos fuente (.jsonl, .csv, etc.)
│ ├── bronze/ # Datos leídos sin transformar
│ ├── silver/ # Datos limpios y aplanados
│ └── gold/ # Resultados agregados listos para análisis
│
├── notebooks/
│ ├── 1_bronze_leer_datos.ipynb
│ ├── 2_silver_transformar_datos.ipynb
│ └── 3_gold_resultado.ipynb
│
├── run_pipeline.py # Script para ejecutar el pipeline completo
├── requirements.txt # Dependencias del proyecto
└── README.md # 📘 Este archivo



---

## ⚙️ Requisitos previos

1. **Python 3.10+**
2. **Pip** (gestor de paquetes)
3. **Entorno virtual recomendado**

---

## 🧩 Instalación y Configuración

### 1️⃣ Clonar o copiar el proyecto

```bash
git clone https://github.com/tu-usuario/pipeline_transacciones_PT.git
cd pipeline_transacciones_PT


2️⃣ Crear y activar un entorno virtual

python -m venv .venv
.venv\Scripts\activate       # En Windows
# source .venv/bin/activate  # En Linux/Mac


3️⃣ Instalar dependencias
pip install -r requirements.txt

🔧 Configuración de variables
Crea un archivo .env en la carpeta config/ con el siguiente contenido (ajustando las rutas según tu estructura local):

PROJECT_ROOT=C:/ruta/pipeline_transacciones_PT/

# Estructura medallon o capas del datalake
RAW_PATH=medallion/raw/
BRONZE_PATH=medallion/bronze/
SILVER_PATH=medallion/silver/
GOLD_PATH=medallion/gold/
PROCESSED_PATH=medallion/processed/

FILE_NAME=transactions_50k.jsonl



El archivo variables.py se encargará de leer automáticamente estas variables y exponerlas a los notebooks. Ejemplo: (Pero el archivo ya está configurado)

# Rutas principales
RAW_PATH=data/raw_data/
BRONZE_PATH=data/bronze/
SILVER_PATH=data/silver/
GOLD_PATH=data/gold/

# Archivos
FILE_NAME=transactions_50k.jsonl

# Archivos Parquet resultantes
BRONZE_FILE=data/bronze/transactions_50k_bronze.parquet
SILVER_FILE=data/silver/transactions_50k_silver.parquet
GOLD_FILE=data/gold/transactions_50k_gold.parquet


🚀 Ejecución del Pipeline
Puedes ejecutar los notebooks individualmente desde Jupyter Lab / VS Code, o ejecutar todo el flujo automáticamente con el script run_pipeline.py:
python run_pipeline.py  --> Desde una terminal con el ambiente activo (.venv)

Pero debe tener en cuenta que debe ejecutarlo desde una terminal 

El proceso ejecutará los siguientes pasos:

1️⃣ Bronze → Lectura del archivo .jsonl y guardado como Parquet sin transformar.

2️⃣ Silver → Limpieza, aplanamiento de columnas y estandarización.

3️⃣ Gold → Agregación final (por BIN y día), filtrando solo transacciones aprobadas.

Si todo finaliza correctamente, verás:

🎯 Pipeline completado exitosamente ✅


Y encontrarás el archivo transactions_50k_gold.parquet en la carpeta data/gold/.

📊 Resultado Esperado (Gold)

Ejemplo de 3 registros de la vista agregada:

bin	    dia		    cantidad_transacciones_aprobadas	monto_total_aprobado
453987	2025-11-06	145					                12,570,000
457901	2025-11-06	87					                6,320,000
453987	2025-11-07	101					                8,750,000


🧠 Exite la carpeta processed que es donde debe quedar el archivo ya procesado con la fecha de procesamiento. El proceso que lo realiza esta comentariado en el notebook (1_bronze_leer_datos.ipynb) para que se pueda ejecutar varias veces el proceso, ya se adecuo para que le cambie el nombre al archivo original para identificar si ya se ejecutó, pero para efectos de este ejemplo se ejecutará muchas veces garantizando la idempotencia.  


🧠 Ejecución desde Airflow (futuro)

Este pipeline puede integrarse fácilmente en Apache Airflow como un DAG con tres tareas secuenciales:

task_bronze → Ejecuta 1_bronze_leer_datos.ipynb

task_silver → Ejecuta 2_silver_transformar_datos.ipynb

task_gold → Ejecuta 3_gold_resultado.ipynb

Para ello, se puede reutilizar el contenido de run_pipeline.py dentro de un DAG, o convertir cada notebook en una función Python.

🧰 Dependencias Principales

pandas → Manipulación de datos

pyarrow → Lectura/escritura de Parquet

nbformat, nbconvert → Ejecución programática de notebooks

python-dotenv → Carga de variables desde .env

jupyter → Ejecución y desarrollo interactivo

🧩 Autor

Diter Flautero
📍 Proyecto técnico ETL
🕓 Última actualización: Noviembre 2025