from ast import List
from typing import Iterable
from typing import Type
from django.db import models

from django.db.models import QuerySet
from django.db.models.sql import Query
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Common.models import Inventarioprincipal, Tipoinventario, Lote, Loteinsumo

#importe de funciones
from . import utils as tools

from django.core.exceptions import ObjectDoesNotExist

def product_exists(product_id, presentacion = None, concentracion = None, formulaFarmaceutica = None, 
                   clasificacionRiesgo = None, vidaUtil = None):
    
    if Medicamento.objects.filter(id=product_id).exists():

        instancia = Presentacion.objects.filter(concentracion=concentracion, formulafarmaceutica=formulaFarmaceutica, presentacioncomercial=presentacion, id_medicamento=product_id).exists()
        if instancia == True:

            return 'medicamento'
        elif instancia == False:

            instanciaMedicamento = Medicamento.objects.get(id=product_id)
            nuevo_presentacion = Presentacion.objects.create(
                concentracion = concentracion,
                formulafarmaceutica = formulaFarmaceutica,
                presentacioncomercial = presentacion,
                id_medicamento = instanciaMedicamento     
            )
            return 'medicamento'
        
    
    elif Dm.objects.filter(id=product_id).exists():

        instancia = Clasificaciondm.objects.filter(clasificacionriesgo = clasificacionRiesgo, vidautil = vidaUtil).exists()
        if instancia == True:

            return 'dm'
        
        elif instancia == False:
            clasificacion = Dm.objects.get(pk = product_id)

            nueva_clasificacion = Clasificaciondm.objects.create(
                clasificacionriesgo = clasificacionRiesgo,
                vidautil = vidaUtil,
                id_dm = clasificacion
            )

        return 'dm'
    
    else:
        return False

def get_id_tipo_inventario_principal(nombre: str):
    try:
        tipoInventario = Tipoinventario.objects.get(tipo = nombre)
        print(tipoInventario)
        return tipoInventario
    
    except Inventarioprincipal.DoesNotExist:
        return None

def get_inventory(nombre: str, id_tipo_inventario: Tipoinventario) -> Inventarioprincipal:
    try:
        objeto = Inventarioprincipal.objects.get(nombrecompleto = nombre, id_tipoinventario = id_tipo_inventario)
        print(f'se retorna objeto: {objeto}')
        return objeto
    except:
        raise ValueError('no existe o hay mas de dos registros con ese nombre ' + nombre)
    
def medicine_exists_inventory(id_medicine ,tipo_inventario: Tipoinventario, presentacionComercial = None, 
                            formulaFarmaceutica = None,concentracion = None, ):
    
        medicamento = Medicamento.objects.get(pk = id_medicine)
        presentacionMed = Presentacion.objects.get(id_medicamento = medicamento, presentacioncomercial = presentacionComercial, 
                                    formulafarmaceutica = formulaFarmaceutica, concentracion = concentracion)


        #for i in nombre_array:
        #    if i is not None and i != '':
        #       nombre_completo += str(i) + ' '

        nombre_completo = tools.get_full_name(presentacionMed)
        print(f"[medicine_exists_inventory] nombre_completo='{nombre_completo}', tipo_inventario={tipo_inventario} ({getattr(tipoinventario := tipo_inventario, 'id', 'sin id')})")

        in_inventory = Inventarioprincipal.objects.filter(
            nombrecompleto = nombre_completo,
            id_tipoinventario = tipo_inventario
        ).exists()
        print(f"[medicine_exists_inventory] exists? {in_inventory}")


        #dic ={ 'nombreCompleto':nombre_completo,
              #'existencia': in_inventory,
              #'id': id_medicine,
              #'presentacion': Presentacion.objects.filter(pk = id_medicine)}

        return in_inventory

def dm_exists_inventory(idDm, id_tipo_inventario, vidaUtil = None, clasificacion = None):

        dm = Dm.objects.get(pk = idDm)
        clasificacionDm = Clasificaciondm.objects.get(id_dm = idDm, vidautil = vidaUtil, clasificacionriesgo = clasificacion)

        #nombre_array = [dm.nombredm, clasificacionDm.clasificacionriesgo, clasificacionDm.vidautil]

        #nombre_completo = ''
        #for i in nombre_array:
        #    if i is not None and i != '':
        #        nombre_completo += str(i) + ' '

        nombre_completo = tools.get_full_name(clasificacionDm)
        print(f"[dm_exists_inventory] nombre_completo='{nombre_completo}', tipo_inventario={id_tipo_inventario} ({getattr(id_tipo_inventario, 'id', 'sin id')})")


        in_inventory = Inventarioprincipal.objects.filter(
            nombrecompleto = nombre_completo,
            id_tipoinventario = id_tipo_inventario
        ).exists()
        print(f"[dm_exists_inventory] exists? {in_inventory}")

        #dic ={ 'nombreCompleto':nombre_completo,
              #'existencia': in_inventory,
              #'id': idDm,
              #'clasificacion': Clasificaciondm.objects.filter(pk = idDm) }

        return in_inventory
    
    
def exists_presentation(id_medicamento, presentacion, concentracion, formulaFarmaceutica):
    if Presentacion.objects.filter(concentracion = concentracion, formulafarmaceutica = formulaFarmaceutica, 
                                   presentacioncomercial = presentacion, id_medicamento = id_medicamento).exists():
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
                        id_medicamento = instancia
                    )

        return presentacion
    except ValueError as e:
        
        raise ValueError(f'error: {e}' )
    
def exists_clasificacion(id_dm, vidaUtil, clasificacionRiesgo):
    if Clasificaciondm.objects.filter(vidautil = vidaUtil, clasificacionriesgo = clasificacionRiesgo, id_dm = id_dm).exists():
        return True
    else:
        return False

def get_clasificacion(riesgo, vidaUtil, idDm) -> Clasificaciondm:
    try:
        clasificacion = Clasificaciondm.objects.get(
            clasificacionriesgo=riesgo,
            vidautil=vidaUtil,
            id_dm=idDm
        )
        return clasificacion
    except ObjectDoesNotExist:
        raise ValueError("Clasificación no encontrada")
    except ValueError as e:
        raise ValueError(f'error: {e}')



def lote_exists(nombre):
    exists = Lote.objects.filter(numerolote=nombre).exists()
    return exists

def get_lote(number: str):
    instancia_lote = Lote.objects.get(numerolote = number)
    return instancia_lote


def assigned_lote_exists(id_composicion, id_lote):
    return Loteinsumo.objects.filter(idlote = id_lote, id_presentacion = id_composicion).exists() | Loteinsumo.objects.filter(idlote = id_lote, id_clasificaciondm = id_composicion).exists()

    

def presentaciones(id_medicine):

    presentaciones = Presentacion.objects.filter(id_medicamento = id_medicine)

    return presentaciones # queryset

def lotes_por_insumo(composicion: Presentacion | Clasificaciondm) -> Iterable[Lote]:
    if isinstance(composicion, Presentacion):

        lotes_insumo = Loteinsumo.objects.filter(id_presentacion = composicion.id)
        lotes: Iterable = []

        for i in lotes_insumo:
            lotes.append(i.idlote)

        return lotes
        

    elif isinstance(composicion, Clasificaciondm):

        lotes_insumo = Loteinsumo.objects.filter(id_clasificaciondm = composicion.id)
        lotes = list()

        for i in lotes_insumo:
            lotes.append(i.idlote)

        return lotes

def get_instance(model: Type[models.Model], id: int):
    instancia = model.objects.get(pk=id)
    return instancia
    