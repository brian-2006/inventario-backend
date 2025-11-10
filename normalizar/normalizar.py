import pandas as pd
from Insumo.models import Laboratorio, Proveedor, Concentracion, Formafarmaceutica, Presentacioncomercial


# Ruta de tu archivo Excel
file_path = r"C:\Users\SISTEMAS\Desktop\angeles-inventario-almacen-portal\backEnd\Insumo\RecepcionTecnica.xlsx"

# Leer el archivo Excel
df = pd.read_excel(file_path, engine='openpyxl', dtype=str)

# Mostrar las columnas para verificar
print(df.columns)

# Suponiendo que la columna se llama "Laboratorio"
presentaciones = df['PRESENTACIÓN COMERCIAL'].dropna().unique().tolist()


for presentacion in presentaciones:
    Presentacioncomercial.objects.get_or_create(nombrepresentacion=presentacion)
    print(presentacion)
