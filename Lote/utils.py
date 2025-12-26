from .models import Lote, Loteinsumo
from Insumo.models import Presentacion, Clasificaciondm
from InventarioPrincipal.models import Inventarioprincipal

from decimal import Decimal
from django.core.exceptions import ObjectDoesNotExist

#funcion que retorna la cantidad de lotes por insumo (suma de los lotes asociados a ese inventario)
def lotes_total_por_insumo(insumo: Presentacion | Clasificaciondm ) -> int:
    if insumo is None:
        return 0
    if isinstance(insumo, Presentacion):

        return Loteinsumo.objects.filter(id_presentacion = insumo).count()
        

    elif isinstance(insumo, Clasificaciondm):
        
        return Loteinsumo.objects.filter(id_clasificaciondm = insumo).count()

def unassign_lote(id: int):
    lote = Lote.objects.get(pk=id)

    try:
        asignacion = Loteinsumo.objects.get(idlote=lote)
    except Loteinsumo.DoesNotExist:
        return 

    inventario = None

    if asignacion.id_presentacion is not None:
        inventario = Inventarioprincipal.objects.get(
            medicamento=asignacion.id_presentacion
        )

    elif asignacion.id_clasificaciondm is not None:
        inventario = Inventarioprincipal.objects.get(
            dm=asignacion.id_clasificaciondm
        )

    if inventario is None:
        raise Exception("No se encontró inventario")

    # evitar None
    inventario.preciototal = (
        (inventario.preciototal or Decimal("0.00")) -
        (lote.preciototal or Decimal("0.00"))
    )

    inventario.save()
    asignacion.delete()