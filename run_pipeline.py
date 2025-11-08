import os
import sys
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor 


# ======================================================
#  Script de ejecución secuencial del pipeline
# ======================================================

NOTEBOOKS = [
    "notebooks/1_bronze_leer_datos.ipynb",
    "notebooks/2_silver_transformar_datos.ipynb",
    "notebooks/3_gold_resultado.ipynb"
]

def run_notebook(notebook_path):
    """ Ejecuta un notebook y se detiene si ocurre un error."""
    print(f"\n Ejecutando: {notebook_path}")
    with open(notebook_path, "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    ep = ExecutePreprocessor(timeout=None, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": os.path.dirname(notebook_path) or "."}})
        print(f"Finalizado sin errores: {notebook_path}")
    except Exception as e:
        print(f"Error al ejecutar {notebook_path}: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("Iniciando pipeline completo (Bronze → Silver → Gold)\n")

    for nb_path in NOTEBOOKS:
        run_notebook(nb_path)

    print("\n Pipeline completado exitosamente")
