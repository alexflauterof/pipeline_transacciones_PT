# config/variables.py
import os
from dotenv import load_dotenv

# Cargar variables desde el archivo .env si existe
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

# Variables de configuración (con valores por defecto)
ProjectRoot = os.getenv("PROJECT_ROOT", os.getcwd())  # Usa el actual si no está definido
RawPath = os.getenv("RAW_PATH", "medallion/raw/")
BronzePath = os.getenv("BRONZE_PATH", "medallion/bronze/")
SilverPath = os.getenv("SILVER_PATH", "medallion/silver/")
GoldPath = os.getenv("GOLD_PATH", "medallion/gold/")
ProcessedPath = os.getenv("PROCESSED_PATH", "medallion/processed/")

FileName = os.getenv("FILE_NAME", "transactions_50k.jsonl")


# Cambiar el directorio de trabajo al raíz del proyecto
if os.getcwd() != ProjectRoot:
    os.chdir(ProjectRoot)

# Construir ruta completa para archivos
#FilePath = os.path.join(ProjectRoot, RawPath, FileName)

# Crear rutas absolutas a las carpetas
RawDir       = os.path.join(ProjectRoot, RawPath)
BronzeDir    = os.path.join(ProjectRoot, BronzePath)
SilverDir    = os.path.join(ProjectRoot, SilverPath)
GoldDir      = os.path.join(ProjectRoot, GoldPath)
ProcessedDir = os.path.join(ProjectRoot, ProcessedPath)

# Rutas completas de los archivos
FilePath    = os.path.join(RawDir, FileName)
BronzeFile  = os.path.join(BronzeDir,  FileName.replace(".jsonl", "_bronze.parquet"))
SilverFile  = os.path.join(SilverDir,  FileName.replace(".jsonl", "_silver.parquet"))
GoldFile    = os.path.join(GoldDir,    FileName.replace(".jsonl", "_gold.parquet"))

# Crear las carpetas si no existen 
for folder in [RawDir, BronzeDir, SilverDir, GoldDir, ProcessedDir]:
    os.makedirs(folder, exist_ok=True)