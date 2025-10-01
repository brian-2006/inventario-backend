from .models import Tipoinventario
from .models import Inventarioprincipal
from typing import List, Iterable


def list_type_inventory_options():
    return Tipoinventario.objects.all()

def get_inventory_list(tipo_inventario: Tipoinventario) -> Iterable[Inventarioprincipal]:
    registros = Inventarioprincipal.objects.filter(id_tipoinventario = tipo_inventario)
    return registros


