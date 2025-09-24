from Common.models import Tipoinventario
from Common.models import Inventarioprincipal
from typing import List

def list_type_inventory_options():
    return Tipoinventario.objects.all()

def consultar_inventario(tipo_inventario: Tipoinventario) -> List[Inventarioprincipal]:
    registros = Inventarioprincipal.objects.filter(id_tipoinventario = tipo_inventario.id)
    return registros