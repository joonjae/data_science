# pip install papermill ipykernel
import sys
import time
import papermill as pm

# 1. Lista secuencial con los nombres correctos de tus archivos
notebooks = [
    ("tfm_tox_prediction_part1.ipynb", "tfm_tox_prediction_part1_ejecutado.ipynb"),
    ("tfm_tox_prediction_part2.ipynb", "tfm_tox_prediction_part2_ejecutado.ipynb"),
    ("tfm_tox_prediction_part3.ipynb", "tfm_tox_prediction_part3_ejecutado.ipynb"),
]

def ejecutar_pipeline():
    print("=== INICIANDO EJECUCIÓN SECUENCIAL DE NOTEBOOKS ===")
    
    for i, (input_nb, output_nb) in enumerate(notebooks, start=1):
        print(f"\n[{i}/{len(notebooks)}] Ejecutando: {input_nb} ...")
        start_time = time.time()
        
        try:
            pm.execute_notebook(
                input_path=input_nb,
                output_path=output_nb,
                progress_bar=True
            )
            
            elapsed_time = (time.time() - start_time) / 60
            print(f"[✔] {input_nb} finalizado con éxito en {elapsed_time:.2f} minutos.")
            
        except Exception as e:
            print(f"\n[❌] ERROR en la ejecución de {input_nb}:")
            print(f"Detalle del error: {e}")
            print("\n[!] Proceso detenido. Los cuadernos posteriores NO se ejecutarán.")
            sys.exit(1)

    print("\n==================================================")
    print("¡Todos los cuadernos se han ejecutado exitosamente!")
    print("==================================================")

if __name__ == "__main__":
    ejecutar_pipeline()