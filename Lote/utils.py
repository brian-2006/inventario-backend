from .models import Lote, Loteinsumo
from Insumo.models import Presentacion, Clasificaciondm


#funcion que retorna la cantidad de lotes por insumo (suma de los lotes asociados a ese inventario)
def lotes_total_por_insumo(insumo: Presentacion | Clasificaciondm ) -> int:
    if insumo is None:
        return 0
    if isinstance(insumo, Presentacion):

        return Loteinsumo.objects.filter(id_presentacion = insumo).count()
        

    elif isinstance(insumo, Clasificaciondm):
        
        return Loteinsumo.objects.filter(id_clasificaciondm = insumo).count()