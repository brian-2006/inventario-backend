from ast import List
from typing import Iterable
from typing import Type, Literal
from django.db import models
from django.apps import apps

from django.db.models import QuerySet
from django.db.models.sql import Query
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Lote.models import Lote, Loteinsumo
from .models import Recepciontecnica
from InventarioPrincipal.models import Inventarioprincipal, Tipoinventario

#importe de funciones
from . import utils as tools

from django.core.exceptions import ObjectDoesNotExist

def product_exists(product_id, presentacion = None, concentracion = None, formulaFarmaceutica = None, unidadMedida = None,
                   clasificacionRiesgo = None, vidaUtil = None, serie = None, presentacionDm = None):
    
    if Medicamento.objects.filter(id=product_id).exists():

        instancia = Presentacion.objects.filter(activate=1, concentracion=concentracion, formulafarmaceutica=formulaFarmaceutica, presentacioncomercial=presentacion, id_medicamento=product_id).exists()
        if instancia == True:

            return 'medicamento'
        elif instancia == False:

            instanciaMedicamento = Medicamento.objects.get(id=product_id)
            nuevo_presentacion = Presentacion.objects.create(
                concentracion = concentracion,
                formulafarmaceutica = formulaFarmaceutica,
                presentacioncomercial = presentacion,
                id_medicamento = instanciaMedicamento,
                unidadmedida = unidadMedida    
            )
            return 'medicamento'
        
    
    elif Dm.objects.filter(id=product_id).exists():

        instancia = Clasificaciondm.objects.filter(activate=1, clasificacionriesgo = clasificacionRiesgo, vidautil = vidaUtil, serie = serie).exists()
        if instancia == True:

            return 'dm'
        
        elif instancia == False:
            clasificacion = Dm.objects.get(pk = product_id)

            nueva_clasificacion = Clasificaciondm.objects.create(
                clasificacionriesgo = clasificacionRiesgo,
                vidautil = vidaUtil,
                id_dm = clasificacion,
                presentacioncomercial = presentacionDm,
                serie = serie
            )

        return 'dm'
    
    else:
        return False

def get_id_tipo_inventario_principal(nombre: str) -> Tipoinventario:
    try:
        tipoInventario = Tipoinventario.objects.using('default').get(tipo = nombre) 
        return tipoInventario
    
    except Tipoinventario.DoesNotExist:
        return None

def get_inventory(composicion: Presentacion | Clasificaciondm, id_tipo_inventario: Tipoinventario) -> Inventarioprincipal:

    if isinstance(composicion, Presentacion):
        try:
            objeto = Inventarioprincipal.objects.get(medicamento = composicion, id_tipoinventario = id_tipo_inventario)
            print(f'se retorna objeto: {objeto}')
            return objeto
        except:
            raise ValueError('no existe registro con esos datos')
            
    elif isinstance(composicion, Clasificaciondm):
        try:
            objeto = Inventarioprincipal.objects.get(dm = composicion, id_tipoinventario = id_tipo_inventario)
            print(f'se retorna objeto: {objeto}')
            return objeto
        except:
            raise ValueError('no existe registro con esos datos')
    
def insumo_exists_inventory(composicion: Presentacion | Clasificaciondm, tipo_inventario: Tipoinventario) -> bool:
    if isinstance(composicion, Presentacion):
        return Inventarioprincipal.objects.filter(id_tipoinventario=tipo_inventario, medicamento=composicion).exists()
    elif isinstance(composicion, Clasificaciondm):
        return Inventarioprincipal.objects.filter(id_tipoinventario=tipo_inventario, dm=composicion).exists()
    else:
        return False
    
    
def exists_presentation(id_medicamento, presentacion, concentracion, formulaFarmaceutica):
    if Presentacion.objects.filter(concentracion = concentracion, formulafarmaceutica = formulaFarmaceutica, 
                                   presentacioncomercial = presentacion, id_medicamento = id_medicamento, activate = 1).exists():
        return True
    else:
        return False

def get_presentation(concentracion: str, formulaFarmaceutica: str, presentacionComercial: str, id_medicamento: int) -> Presentacion:
    instancia = Medicamento.objects.get(pk = id_medicamento)
    try:
        presentacion = Presentacion.objects.get(
                        concentracion = concentracion,
                        formulafarmaceutica = formulaFarmaceutica,
                        presentacioncomercial = presentacionComercial,
                        id_medicamento = instancia,
                        activate = 1
                    )

        return presentacion
    except ValueError as e:
        
        raise ValueError(f'error: {e}' )
    
def exists_clasificacion(id_dm, vidaUtil, clasificacionRiesgo, serie):
    if Clasificaciondm.objects.filter(activate = 1, vidautil = vidaUtil, clasificacionriesgo = clasificacionRiesgo, id_dm = id_dm, serie = serie).exists():
        return True
    else:
        return False

def get_clasificacion(riesgo, vidaUtil, idDm, serie) -> Clasificaciondm:
    try:
        clasificacion = Clasificaciondm.objects.get(
            clasificacionriesgo=riesgo,
            vidautil=vidaUtil,
            id_dm=idDm,
            serie = serie,
            activate = 1
        )
        return clasificacion
    except ObjectDoesNotExist:
        raise ValueError("Clasificación no encontrada")
    except ValueError as e:
        raise ValueError(f'error: {e}')



def lote_exists(nombre):
    exists = Lote.objects.filter(numerolote=nombre, activate = 1).exists()
    return exists
    
def lote_exists_by_composicion(numero_lote, composicion):
    if isinstance(composicion, Clasificaciondm):

        return 

        pass
    elif isinstance(composicion, Presentacion):
        pass

def get_lote(number: str):
    instancia_lote = Lote.objects.get(numerolote = number, activate = 1)
    return instancia_lote

def get_lote_for_composicion(
    numero_lote: str,
    composicion: Presentacion | Clasificaciondm
):
    

    # Traemos todos los enlaces para ese número de lote (activos)
    enlaces = Loteinsumo.objects.filter(
        activate=1,
        idlote__numerolote=numero_lote,
        idlote__activate=1,
    )

    # Recorremos todos los enlaces y buscamos coincidencia con la
    # composición entrante
    for enlace in enlaces:
        if isinstance(composicion, Presentacion) and enlace.id_presentacion_id == composicion.id:
            return enlace.idlote
        if isinstance(composicion, Clasificaciondm) and enlace.id_clasificaciondm_id == composicion.id:
            return enlace.idlote

    # Si no se encontró ninguna coincidencia
    return None


def assigned_lote_exists(id_composicion, id_lote):
    return Loteinsumo.objects.filter(activate = 1, idlote = id_lote, id_presentacion = id_composicion, idlote__activate=1).exists() | Loteinsumo.objects.filter(activate = 1, dlote = id_lote, id_clasificaciondm = id_composicion, idlote__activate = 1).exists()

def assined_lote_to_differnt_comopsicion(
    id_lote: int, 
    composicion: Presentacion | Clasificaciondm
) -> bool:
    qs = Loteinsumo.objects.filter(activate = 1, idlote=id_lote, idlote__activate=1)

    # Si es una Presentacion, comparo solo contra id_presentacion
    if isinstance(composicion, Presentacion):
        return qs.filter(id_presentacion=composicion.id).exists()

    # Si es una Clasificaciondm, comparo solo contra id_clasificaciondm
    if isinstance(composicion, Clasificaciondm):
        return qs.filter(id_clasificaciondm=composicion.id).exists()

    # Si no es ninguno de los dos tipos esperados
    return False   

def presentaciones(id_medicine):

    presentaciones = Presentacion.objects.filter(id_medicamento = id_medicine)

    return presentaciones # queryset

def lotes_por_insumo(composicion: Presentacion | Clasificaciondm) -> Iterable[Lote]:
    if composicion is None:
        return []
    if isinstance(composicion, Presentacion):

        lotes_insumo = Loteinsumo.objects.select_related("idlote", "id_presentacion").filter(activate = 1, id_presentacion = composicion.id, idlote__activate = 1)
        lotes: Iterable = []

        for i in lotes_insumo:
            lotes.append(i.idlote)

        return lotes
    

    elif isinstance(composicion, Clasificaciondm):

        lotes_insumo = Loteinsumo.objects.filter(activate = 1, id_clasificaciondm = composicion.id, idlote__activate = 1)
        lotes = list()

        for i in lotes_insumo:
            lotes.append(i.idlote)

        return lotes

def get_instance(model: Type[models.Model], id: int):
    instancia = model.objects.get(pk=id)
    return instancia
    
def get_list_recepcion(tipoRecepcion: Literal['medicamentos', 'dispositivos medicos']) -> Iterable[Recepciontecnica]: 
    
    recepciones = Recepciontecnica.objects.filter(tipoacta = tipoRecepcion).order_by('-fecha')[:10]
    return recepciones
