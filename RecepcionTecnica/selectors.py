from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Common.models import Inventarioprincipal, Tipoinventario, Lote, Loteinsumo

def product_exists(product_id, presentacion = None, concentracion = None, formulaFarmaceutica = None, 
                   clasidicacionRiesgo = None, vidaUtil = None):
    
    if Medicamento.objects.filter(id=product_id).exists():

        nombreGenerico = Medicamento.objects.get(id=product_id).nombregenerico

        instancia = Presentacion.objects.filter(concentracion=concentracion, formulaFarmaceutica=formulaFarmaceutica, presentacionComercial=presentacion, id_medicamento=product_id).exists()
        if instancia == True:

            return #sale de la condicion 
        elif instancia == False:
            nuevo_presentacion = Presentacion.objects.create(
                concentracion = concentracion,
                formulaFarmaceutica = formulaFarmaceutica,
                presentacionComercial = presentacion,
                id_medicamento = product_id
            )
        
        return 'medicamento'
    
    elif Dm.objects.filter(id=product_id).exists():
        return 'dm'
    
    else:
        return False

def get_id_inventario_principal(nombre: str):
    try:
        tipoInventario = Tipoinventario.objects.get(tipo = nombre)
        return tipoInventario.id
    except Inventarioprincipal.DoesNotExist:
        return None
    
def medicine_exists_inventory(id_medicine ,id_tipo_inventario, presentacionComercial = None, 
                            formulaFarmaceutica = None,concentracion = None, ):
    
        medicamento = Medicamento.objects.get(pk = id_medicine)
        presentacionMed = Presentacion.objects.get(id_medicamento = id_medicine, presentacioncomercial = presentacionComercial, 
                                    formulafarmaceutica = formulaFarmaceutica, concentracion = concentracion)
        
        nombre_array = [medicamento.nombregenerico, presentacionMed.concentracion, presentacionMed.presentacioncomercial, presentacionMed.formulafarmaceutica]
        nombre_completo = ''

        for i in nombre_array:
            if i is not None or i != '':
               nombre_completo += str(i) + ' '

        
        in_inventory = Inventarioprincipal.objects.filter(nombrecompleto = nombre_completo, id_tipoinventario = id_tipo_inventario).exists()
        dic ={ 'nombreCompleto':nombre_completo,
              'existencia': in_inventory,
              'id': id_medicine,
              'presentacion': Presentacion.objects.filter(pk = id_medicine)}

        return dic

def dm_exists_inventory(idDm, id_tipo_inventario, vidaUtil = None, clasificacion = None):

        dm = Dm.objects.get(pk = idDm)
        clasificacionDm = Clasificaciondm.objects.get(id_dm = idDm, vidautil = vidaUtil, clasificacionriesgo = clasificacion)

        nombre_array = [dm.nombredm, clasificacionDm.clasificacionriesgo, clasificacionDm.vidautil]

        nombre_completo = ''
        for i in nombre_array:
            if i is not None and i != '':
                nombre_completo += str(i) + ' '


        in_inventory = Inventarioprincipal.objects.filter(nombrecompleto = nombre_completo, id_tipoinventario = id_tipo_inventario).exists()

        dic ={ 'nombreCompleto':nombre_completo,
              'existencia': in_inventory,
              'id': idDm,
              'clasificacion': Clasificaciondm.objects.filter(pk = idDm) }

        return dic
    
    
def exists_presentation(id_medicamento, presentacion, concentracion, formulaFarmaceutica):
    if Presentacion.objects.filter(concentracion = concentracion, formulafarmaceutica = formulaFarmaceutica, 
                                   presentacioncomercial = presentacion, id_medicamento = id_medicamento).exists():
        return True
    else:
        return False
    
def exists_clasificacion(id_dm, vidaUtil, clasificacionRiesgo):
    if Clasificaciondm.objects.filter(vidautil = vidaUtil, clasificacionriesgo = clasificacionRiesgo, id_dm = id_dm).exists():
        return True
    else:
        return False

def lote_exists(id_lote):
    exists = Lote.objects.filter(id=id_lote).exists()
    return exists

def lote_exists_by_number(number: str):
    instancia_lote = Lote.object.get(numerolote = number)
    return instancia_lote


def assigned_lote_exists(id_composicion, id_lote):
    return Loteinsumo.objects.filter(idlote = id_lote, id_presentacion = id_composicion).exists() | Loteinsumo.objects.filter(idlote = id_lote, id_clasificaciondm = id_composicion).exists()

    

def presentaciones(id_medicine):

    presentaciones = Presentacion.objects.filter(id_medicamento = id_medicine)

    return presentaciones # queryset
