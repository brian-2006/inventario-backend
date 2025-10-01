from . import utils as loteTools
#from RecepcionTecnica import selectors, utils
#importacion de tipos para notacion
from typing import List, Iterable


class InventarioPrincipalService:
    def __init__(self, nombre_tipo_inventario):
        self.nombre_tipo_inventario = nombre_tipo_inventario

    def get_inventory_rows_json(self):
        rows = loteTools.get_inventory_rows(self.nombre_tipo_inventario)
        loteRows = loteTools.get_list_inventory_lot_rows(self.nombre_tipo_inventario)

        return {
            'rows': rows,
            'loteRows': loteRows
        }