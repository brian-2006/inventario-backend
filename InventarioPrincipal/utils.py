#importacion de modelos
from .models import Tipoinventario
from .models import Inventarioprincipal
from Lote.models import Loteinsumo, Lote
from Insumo.models import Presentacion, Clasificaciondm

#importacion de utlidades de otras apps
from . import selectors as inventorySelectors
from RecepcionTecnica import selectors, utils
from Lote import utils as loteUtils

#importacion de tipos para notacion
from typing import List, Iterable, Dict, Any

def get_inventory_rows(nombre_tipo_inventario: str) ->List[List[any]]:
    typeInventory_id = selectors.get_id_tipo_inventario_principal(nombre_tipo_inventario)
    inventory_list = inventorySelectors.get_inventory_list(typeInventory_id)
    
    if typeInventory_id.tipo in ['medicamentos', 'control especial']:
        
        rows =[] 

        for inv in inventory_list:
            total_lotes = loteUtils.lotes_total_por_insumo(inv.medicamento)
            rows.append([
                #inv.id,
                str(inv.medicamento),
                inv.cantidadtotal,
                total_lotes,
                str(inv.preciototal),
            ])
        return rows


    elif typeInventory_id.tipo in ['dispositivos medicos', 'aseo', 'bioseguridad', 'varios', 'respiratorio', 'reactivo', 'equipos biomedicos']:

        rows = []

        for inv in inventory_list:
            # Puede haber registros de inventario sin clasificacion DM asociada
            # (dm == None). En ese caso, evitamos romper y simplemente
            # continuamos o rellenamos con valores vacíos.
            if inv.dm is None:
                # Si prefieres que no aparezcan en la tabla, descomenta el continue
                # continue
                nombre_dm = ""
                vida_util = ""
                clasificacion_riesgo = ""
                total_lotes = 0
            else:
                nombre_dm = str(inv.dm)
                vida_util = inv.dm.vidautil
                clasificacion_riesgo = inv.dm.clasificacionriesgo
                total_lotes = loteUtils.lotes_total_por_insumo(inv.dm)

            rows.append([
                # inv.id,
                nombre_dm,
                inv.cantidadtotal,
                total_lotes,
                str(inv.preciototal),
                vida_util,
                clasificacion_riesgo,
            ])

        print(rows)
        return rows
    



def get_list_inventory_lot_rows(nombre_tipo_inventario: str) -> List[List[Dict[str, any]]]:
  
    typeInventory_id = selectors.get_id_tipo_inventario_principal(nombre_tipo_inventario)
    inventory_list = inventorySelectors.get_inventory_list(typeInventory_id)

    if typeInventory_id.tipo in ['medicamentos', 'control especial']:
        rows: List[List[Dict[str, Any]]] = []
        
        for row in inventory_list:

            lotes = selectors.lotes_por_insumo(row.medicamento)

            sub_lista: List[Dict[str, Any]] = []
            for lote in lotes:
                
                sub_lista.append({
                    'id': lote.id,
                    'numero lote':lote.numerolote,
                    'cantidad total':lote.cantidadtotal,
                    'fecha vencimiento':lote.fechavencimiento,
                    'precio unitario':lote.preciounitario,
                    'precio total':str(lote.precio_total_calculado),
                    'fabricante':str(lote.fabricante),
                    'registro invima':lote.registroinvima,
                    'fecha vencimiento invima':lote.fechavencimietnoinvima,
                })
            rows.append(sub_lista)
        print(f'datos: {rows}, tipo de estructura: {type(rows)}')
        return rows

    elif typeInventory_id.tipo in ['dispositivos medicos', 'aseo', 'bioseguridad', 'varios', 'respiratorio', 'reactivo', 'equipos biomedicos']:
        rows: List[List[Dict[str, Any]]] = []
        
        for row in inventory_list:

            sub_lista: List[Dict[str, any]] = []
            
            lotes = selectors.lotes_por_insumo(row.dm)
            for lote in lotes:
                sub_lista.append({
                    'id': lote.id,
                    'numero lote':lote.numerolote,
                    'cantidad total':lote.cantidadtotal,
                    'fecha vencimiento':lote.fechavencimiento,
                    'precio unitario':lote.preciounitario,
                    'precio total':str(lote.precio_total_calculado),
                    'fabricante':str(lote.fabricante),
                    'registro invima':lote.registroinvima,
                    'fecha vencimiento invima':lote.fechavencimietnoinvima,
                })

            rows.append(sub_lista)
        print(f'datos: {rows}, tipo de estructura: {type(rows)}')
        return rows
       

