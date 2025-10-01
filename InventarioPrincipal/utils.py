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
    
    if typeInventory_id.tipo == 'medicamentos':
        
        rows =[] 

        for inv in inventory_list:
            total_lotes = loteUtils.lotes_total_por_insumo(inv.medicamento)
            rows.append([
                inv.id,
                str(inv.medicamento),
                inv.cantidadtotal,
                total_lotes,
                str(inv.preciototal),
            ])
        return rows


    elif typeInventory_id.tipo in ['dispositivos medicos', 'control especial', 'aseo', 'bioseguridad', 'varios']:
        

        rows =[] 

        for inv in inventory_list:
            total_lotes = loteUtils.lotes_total_por_insumo(inv.dm)
            rows.append([
                inv.id,
                str(inv.dm),
                inv.cantidadtotal,
                total_lotes,
                str(inv.preciototal),
            ])
        return rows
    



def get_list_inventory_lot_rows(nombre_tipo_inventario: str) -> List[List[Dict[str, any]]]:
  
    typeInventory_id = selectors.get_id_tipo_inventario_principal(nombre_tipo_inventario)
    inventory_list = inventorySelectors.get_inventory_list(typeInventory_id)

    if typeInventory_id.tipo == 'medicamentos':
        rows = []
        
        for row in inventory_list:

            lotes = selectors.lotes_por_insumo(row.medicamento)

            for lote in lotes:
                rows.append([{
                    'id': lote.id,
                    'numero lote':lote.numerolote,
                    'cantidad total':lote.cantidadtotal,
                    'fecha vencimiento':lote.fechavencimiento,
                    'precio total':str(lote.precio_total_calculado),
                    'fabricante':lote.fabricante,
                    'registro invima':lote.registroinvima,
                    'fecha vencimiento invima':lote.fechavencimietnoinvima,
                }])
        return rows

    elif typeInventory_id.tipo in ['dispositivos medicos', 'control especial', 'aseo', 'bioseguridad', 'varios']:
        rows = []
        
        for row in inventory_list:

            lotes = selectors.lotes_por_insumo(row.dm)

            for lote in lotes:
                rows.append([{
                    'id': lote.id,
                    'numero lote':lote.numerolote,
                    'cantidad total':lote.cantidadtotal,
                    'fecha vencimiento':lote.fechavencimiento,
                    'precio total':str(lote.precio_total_calculado),
                    'fabricante':lote.fabricante,
                    'registro invima':lote.registroinvima,
                    'fecha vencimiento invima':lote.fechavencimietnoinvima,
                }])
        return rows
       

