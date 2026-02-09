from .models import Lote, Loteinsumo
from Insumo.models import Presentacion, Clasificaciondm
from InventarioPrincipal.models import Inventarioprincipal

from decimal import Decimal
from django.core.exceptions import ObjectDoesNotExist

from django.db import transaction




#funcion que retorna la cantidad de lotes por insumo (suma de los lotes asociados a ese inventario)
def lotes_total_por_insumo(insumo: Presentacion | Clasificaciondm ) -> int:
    if insumo is None:
        return 0
    if isinstance(insumo, Presentacion):

        return Loteinsumo.objects.filter(id_presentacion = insumo, activate = 1).count()
        

    elif isinstance(insumo, Clasificaciondm):
        
        return Loteinsumo.objects.filter(id_clasificaciondm = insumo).count()

@transaction.atomic
def deactivate_assing_lote(id: int):
    lote = Lote.objects.get(pk=id)

    try:
        asignacion = Loteinsumo.objects.get(idlote=lote)
    except Loteinsumo.DoesNotExist:
        return 
    
    asignacion.activate = 0

    inventario = None
    medicamento = None
    dm = None

    if asignacion.id_presentacion is not None:
        medicamento = asignacion.id_presentacion
        medicamento.activate = 0
        inventario = Inventarioprincipal.objects.get(
            medicamento=asignacion.id_presentacion
        )

    elif asignacion.id_clasificaciondm is not None:
        dm = asignacion.id_clasificaciondm
        dm.activate = 0
        inventario = Inventarioprincipal.objects.get(
            dm=asignacion.id_clasificaciondm
        )

    if inventario is None:
        raise Exception("No se encontró inventario")

    # evitar None
    inventario.preciototal = (inventario.preciototal - lote.preciototal)
    

    if medicamento:
        medicamento.save()
    if dm:
        dm.save()
    asignacion.save()
    inventario.save()