from django.db.models import ObjectDoesNotExist
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Common.models import Loteinsumo, Lote

def crer_medicamento(nombre: str, estado_invima: str ) -> Medicamento:
    objeto = Medicamento(
        idinsumo = 1,
        nombregenerico = nombre,
        estadoregistroinvima = estado_invima
    )
    objeto.save()
    return objeto

def crear_dm(nombre: str) -> Dm:
    objeto = Dm(
        nombredm = nombre,
        idinsumo = 2
    )
    objeto.save()

    return objeto

def crear_presentacion(medicamento: Medicamento, concentracion: str, formulaFarmaceutica: str, presentacionComercial: str ) -> Presentacion:
    objeto = Presentacion.objects.create(
        concentracion = concentracion,
        formulafarmaceutica = formulaFarmaceutica,
        presentacioncomercial =  presentacionComercial,
        id_medicamento = medicamento.id
    )

    return objeto

def create_clasificacion(dm: Dm, clasificacionRiesgo: str, vidaUtil: str) -> Clasificaciondm:

    objeto = Clasificaciondm.objects.create(
        clasificacionriesgo = clasificacionRiesgo,
        vidautil = vidaUtil,
        id_dm = dm.id
    )
    
    return objeto
    
#Funcion para crear instancia de LoteInsumo
def crear_insumo_lote(lote: Lote, presentacion: Presentacion | Clasificaciondm) -> Loteinsumo:
    if isinstance( presentacion, Presentacion):

        objeto = Loteinsumo.objects.create(
            idlote = lote.id,
            id_presentacion = presentacion.id
        )
        return objeto

    elif isinstance( presentacion, Clasificaciondm):

        objeto = Loteinsumo.objects.create(
                idlote = lote.id,
                id_clasificaciondm = presentacion.id
        )
        return objeto

    else:

        raise ValueError('el argumento presentacion debe ser una instancia del modelo Presentación o ClasificaciónDm')

    

    #Funcion para crear el nombre completo del insunmo

def get_full_name(composicion: Presentacion | Clasificaciondm) -> str:

    if isinstance(composicion, Presentacion):
        name = ''
        full_name_list  = []
        nombre = composicion.id_medicamento.nombregenerico
        concentracion = composicion.concentracion
        presentacion = composicion.presentacioncomercial
        formulaFarmaceutica = composicion.formulafarmaceutica

        full_name_list = [nombre, concentracion, presentacion, formulaFarmaceutica]

        for i in full_name_list:
            if i is not None and i != '':
                name += str(i) + ''

        return name

    elif isinstance(composicion, Clasificaciondm):
        name = ''
        full_name_list = []
        nombre = composicion.id_dm.nombredm
        riesgo = composicion.clasificacionriesgo
        vidaUtil = composicion.vidautil

        full_name_list = [nombre, riesgo, vidaUtil]

        for i in full_name_list:
            if i is not None and i != '':
                name += str(i) + ''

        return name