import pandas as pd
import requests
import json
import numpy as np
from datetime import datetime, date

# --- CONFIGURACIÓN ---
API_URL = "http://127.0.0.1:8000/recepcionTecnica/registrarInsumo/" 
HEADERS = {
    "Content-Type": "application/json"
}

def limpiar_entero(valor):
    """Convierte flotantes 58.0 a enteros 58. Si es nulo devuelve None."""
    try:
        if pd.isna(valor) or str(valor).strip() == "": return None
        return int(float(valor))
    except:
        return None

def formatear_fecha_para_api(fecha):
    """
    Toma una fecha del CSV (dd-mm-yyyy, dd/mm/yyyy o yyyy-mm-dd) y la devuelve
    como string 'YYYY-MM-DD', que es lo que espera la API/DRF.
    """
    if pd.isna(fecha) or str(fecha).strip() == "":
        return None

    # Si ya viene como date/datetime, solo la convertimos a string ISO
    if isinstance(fecha, (datetime, date)):
        return fecha.strftime("%Y-%m-%d")

    fecha_str = str(fecha).strip()

    formatos_entrada = [
        "%d-%m-%Y",  # 30-05-2027
        "%d/%m/%Y",  # 28/02/2030
        "%Y-%m-%d"   # 2027-05-30
    ]

    for fmt in formatos_entrada:
        try:
            fecha_date = datetime.strptime(fecha_str, fmt)
            print(f'tipo de fecha date: {type(fecha_date)}')
            print(f'tipo que retorna: {type(fecha_date.strftime("%Y-%m-%d"))}')
            return fecha_date.strftime("%Y-%m-%d")  # Siempre string ISO
        except ValueError:
            continue

    # Si no coincide con ningún formato conocido, la dejamos tal cual
    return fecha_str

def cargar_recepciones_corregido():
    archivo_csv = "faltantes_2.csv" # Asegúrate que este sea el nombre correcto
    
    try:
        print(f"📂 Leyendo archivo: {archivo_csv}...")
        #df = pd.read_csv(archivo_csv, sep=';', encoding='utf-8')
        df = pd.read_csv(archivo_csv, encoding='utf-8')
        
        # Limpieza de nombres de columna
        df.columns = [c.strip() for c in df.columns]
        
        # Detectar columna de INVIMA dinámicamente
        col_vence_invima = None
        posibles = ['FECHA VENCIMIENTO REGISTRO INVIMA', 'Fecha de vencimiento registro INVIMA', 'Vencimiento INVIMA']
        for c in posibles:
            if c in df.columns:
                col_vence_invima = c
                break

        print(f"🚀 Iniciando carga masiva de {len(df)} registros...")

        for index, row in df.iterrows():
            
            # Validar fecha obligatoria
            fecha_cruda = row.get('F. VENTO')
            fecha_lista = formatear_fecha_para_api(fecha_cruda)
            
            if not fecha_lista:
                print(f"⚠️ [Fila {index+1}] SALTADA: Fecha de vencimiento vacía o nula.")
                continue
            
            # Preparar IDs
            id_disp = limpiar_entero(row.get('NOMBRE GENÉRICO'))
            
            payload = {
                "tipo_insumo": "medicamento",
                "id_insumo": id_disp,
                "nombre_generico": f"INSUMO ID {id_disp}", 
                "estado_registro_invima": str(row.get('Estado del registro INVIMA', '')),
                "vida_util": str(row.get('Vida útil', '')),
                "clasificacion_riesgo": "",
                "concentracion": str(row.get('CONCENTRACIÓN')),
                "formula_farmaceutica": str(row.get('F. FARMACÉUTICA')),
                "presentacion_comercial": str(row.get("PRESENTACIÓN COMERCIAL")),

                "numero_lote": str(row.get('LOTE', '')),
                "cantidad": limpiar_entero(row.get('CANTIDAD', 0)),
                
                # --- FECHA CORREGIDA AQUÍ ---
                "fecha_vencimiento": fecha_lista, 
                
                "precio_unitario": float(row.get('precio unitario', 0)),
                "fabricante": limpiar_entero(row.get('LABORATORIO')), 
                "registro_invima": str(row.get('REG. INVIMA', '')),
                
                # Fecha INVIMA también corregida
                "fecha_vencimiento_invima": formatear_fecha_para_api(row.get(col_vence_invima)) if col_vence_invima else None,

                "numero_factura": str(row.get('N° FACTURA', '')),
                "proveedor": limpiar_entero(row.get('PROVEEDOR')),
                "estado_embalaje": str(row.get('ESTADO DEL EMBALAJE', '')),
                "condicion_transporte": str(row.get('CONDICIONES DE TRANSPORTE', '')),
                "quien_realiza": limpiar_entero(row.get('QUIEN REALIZA')),
                "observaciones": str(row.get('OBSERVACIONES', '')) if pd.notna(row.get('OBSERVACIONES')) else "",
                "nombre_inventario": str(row.get('INVENTARIO', ''))
            }
            
            try:
                response = requests.post(API_URL, data=json.dumps(payload, default=str), headers=HEADERS)

                if response.status_code == 201:
                    print(f"✅ [Fila {index+1}] Guardado Exitoso: Lote {payload['numero_lote']}")
                else:
                    # Imprimimos el error y qué fecha se intentó enviar para depurar
                    print(f"❌ [Fila {index+1}] Error API ({response.status_code}): {response.text}")
                    # print(f"   -> Fecha enviada: {payload['fecha_vencimiento']}") 
            
            except requests.exceptions.ConnectionError:
                print(f"🔥 Error de conexión con {API_URL}")
                break
            except Exception as e:
                print(f"⚠️ Error inesperado en fila {index+1}: {e}")

    except FileNotFoundError:
        print(f"❌ El archivo {archivo_csv} no existe en la carpeta.")
    except Exception as e:
        print(f"❌ Error crítico: {e}")

if __name__ == "__main__":
    cargar_recepciones_corregido()