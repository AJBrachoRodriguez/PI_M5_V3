import pandas as pd
import os

def cargar_datos():

    # 1. Ruta absoluta del directorio actual donde se encuentra este script (src)
    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    print(f"Ruta actual del script: {ruta_actual}")

    # 2. Subir un nivel para llegar a la carpeta donde está la base de datos 
    ruta_proyecto = os.path.dirname(ruta_actual)
    print(f"Ruta del proyecto: {ruta_proyecto}")

    # 3. Construir la ruta completa al archivo Excel
    ruta_excel = os.path.join(ruta_proyecto, "Base_de_datos.xlsx")

    # 4. Cargamos los datos desde el archivo Excel y los imprimimos
    df = pd.read_excel(ruta_excel)
    print("Datos cargados desde el archivo Excel:")
    print(df.head())

    return df 

if __name__ == "__main__":
    datos = cargar_datos()
    print("Datos cargados correctamente.")
    print("Muestra de los datos:")
    print(datos.head())
