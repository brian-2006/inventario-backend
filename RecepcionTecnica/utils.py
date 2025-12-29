#Se importan los tipos de datos
from datetime import datetime, date
from decimal import Decimal
from typing import Iterable, Literal

from django.db.models import ObjectDoesNotExist
from django.template.utils import InvalidTemplateEngineError
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Lote.models import  Loteinsumo, Lote
from InventarioPrincipal.models import Inventarioprincipal, Tipoinventario

#aqui se importan tipos de datos 
from ast import List
from decimal import Decimal


def insumoInstanciaMedicamento():
    instancia = Insumo.objects.get(pk = 1)
    return instancia

def insumoInstanciaDm():
    instancia = Insumo.objects.get(pk = 2)
    return instancia

def create_medicamento(nombre: str, estado_invima: str, principio_activo: str|None = None ) -> Medicamento:
    fk = insumoInstanciaMedicamento()
    objeto = Medicamento.objects.create(
        idinsumo = fk,
        nombregenerico = nombre,
        estadoregistroinvima = estado_invima,
        principioactivo = principio_activo
    )
    #objeto.save()
    return objeto

def crear_dm(nombre: str) -> Dm:
    fk = insumoInstanciaDm()
    objeto = Dm(
        nombredm = nombre,
        idinsumo = fk
    )
    objeto.save()

    return objeto

def crear_presentacion(medicamento: Medicamento, concentracion: str, formulaFarmaceutica: str, presentacionComercial: str, unidadMedida: str|None = None) -> Presentacion:
    objeto = Presentacion.objects.create(
        concentracion = concentracion,
        formulafarmaceutica = formulaFarmaceutica,
        presentacioncomercial =  presentacionComercial,
        id_medicamento = medicamento,
        unidadmedida = unidadMedida
    )

    print(f'el tipo de presentacion: {type(objeto)} y su valor es {objeto}')

    return objeto

def create_clasificacion(dm: Dm, clasificacionRiesgo: str, vidaUtil: str, presentacionComercial: str|None = None, serie: str|None = None ) -> Clasificaciondm:

    objeto = Clasificaciondm.objects.create(
        clasificacionriesgo = clasificacionRiesgo,
        vidautil = vidaUtil,
        id_dm = dm,
        presentacioncomercial = presentacionComercial,
        serie = serie
    )
    
    return objeto
    
#Funcion para crear instancia de LoteInsumo
def crear_insumo_lote(lote: Lote, composicion: Presentacion | Clasificaciondm) -> Loteinsumo:
    if isinstance( composicion, Presentacion):

        objeto = Loteinsumo.objects.create(
            idlote = lote,
            id_presentacion = composicion
        )
        return objeto

    elif isinstance( composicion, Clasificaciondm):             

        objeto = Loteinsumo.objects.create(
                idlote = lote,
                id_clasificaciondm = composicion
        )
        return objeto

    else:

        raise ValueError('el argumento presentacion debe ser una instancia del modelo Presentación o ClasificaciónDm')

    

    #Funcion para crear el nombre completo del insunmo

def get_full_name(composicion: Presentacion | Clasificaciondm) -> str:
    print("Tipo de objeto recibido:", type(composicion))
    
    if composicion is None:
        raise ValueError("La composición no puede ser None")
    
    if isinstance(composicion, Presentacion):
        name = ""
        full_name_list = [
            str(composicion.id_medicamento.nombregenerico) if composicion.id_medicamento.nombregenerico else "",
            str(composicion.concentracion) if composicion.concentracion else "",
            str(composicion.presentacioncomercial) if composicion.presentacioncomercial else "",
            str(composicion.formulafarmaceutica) if composicion.formulafarmaceutica else "",
        ]

        name = " ".join(i for i in full_name_list if i not in (None, "", "None"))
        print(f'tipo: {type(name)} y su valor es {name}')

        return name

    elif isinstance(composicion, Clasificaciondm):
        name = ""
        full_name_list = [
            str(composicion.id_dm.nombredm) if composicion.id_dm.nombredm else "",
            str(composicion.clasificacionriesgo) if composicion.clasificacionriesgo else "",
            str(composicion.vidautil) if composicion.vidautil else "",
        ]

        name = " ".join(i for i in full_name_list if i not in (None, "", "None"))

        return name

    else:
        raise ValueError('no se aceptan instancias diferentes a clasificacion o presentacion')




#########################################
# Función para convertir diferentes tipos a date
#########################################

def parse_to_date(fecha) -> date:
    """Convierte distintos tipos de entrada a date.

    Acepta:
    - date -> se devuelve tal cual
    - datetime -> se toma solo la parte de fecha
    - str en formato 'YYYY-MM-DD' (y variantes ISO) -> se parsea
    """
    if fecha is None:
        raise ValueError("Fecha inválida. No puede ser None.")

    # Si ya es date
    if isinstance(fecha, date) and not isinstance(fecha, datetime):
        return fecha

    # Si es datetime, tomar solo la fecha
    if isinstance(fecha, datetime):
        return fecha.date()

    # Si es string, intentar varios formatos razonables
    if isinstance(fecha, str):
        fecha = fecha.strip()
        if not fecha:
            raise ValueError("Fecha inválida. Cadena vacía.")

        formatos = [
            "%Y-%m-%d",          # 2027-05-30
            "%Y-%m-%d %H:%M:%S", # 2027-05-30 12:34:56
        ]

        for fmt in formatos:
            try:
                return datetime.strptime(fecha, fmt).date()
            except ValueError:
                continue

        # Intento final: fromisoformat (maneja 'YYYY-MM-DD' y variantes ISO)
        try:
            return date.fromisoformat(fecha)
        except Exception as e:
            raise ValueError("Fecha inválida. El formato esperado base es 'YYYY-MM-DD'.") from e

    # Tipo no soportado
    raise ValueError(f"Tipo de fecha no soportado: {type(fecha)}")

# funcion para crear lote

def create_lote(numero_lote: str, cantidad: int, fecha_vencimiento, precio_unitario: float, fabricante: str, invima: str, vencimiento_invima=None) -> Lote:
    # fecha_vencimiento es obligatoria
    vencimiento = parse_to_date(fecha_vencimiento)

    # vencimiento_invima puede ser opcional/None
    if vencimiento_invima is not None:
        vencimiento_invima = parse_to_date(vencimiento_invima)
    try:
        fecha_vencimiento =  vencimiento
        vencimiento_invima = vencimiento_invima
        lote = Lote(
            numerolote = numero_lote,
            cantidadtotal = cantidad,
            fechavencimiento = fecha_vencimiento,
            preciounitario = precio_unitario,
            preciototal = cantidad * precio_unitario,
            fabricante_id = int(fabricante),
            registroinvima = invima,
            fechavencimietnoinvima = vencimiento_invima,
            activate = 1
        )

        lote.full_clean()
        lote.save()
        return lote
    except (ValueError, TypeError) as e:
        raise ValueError(f'error al crear el lote: {e}')


def sumar_precios_lotes(lotes: Iterable[Lote]) -> Decimal:
    precio_total: Decimal = Decimal("0.00")  # inicializar como Decimal

    for i in lotes:
        if i.preciototal is not None:  # por si hay nulos en la BD
            precio_total += Decimal(i.preciototal)

    return precio_total



#suma y retorna el stock de un conjunto de lotes
def sumar_cantidad_lotes(lotes: Iterable[Lote]) -> int:
    
    cantidad  = 0
    for lote in lotes:
        cantidad = cantidad + lote.cantidadtotal
    return cantidad

def create_in_inventory(inventory: Tipoinventario, insumo: Presentacion | Clasificaciondm, cantidad: int, precio: Decimal ):

    # El campo 'medicamento' en Inventarioprincipal es FK a Presentacion
    # El campo 'dm' en Inventarioprincipal es FK a Clasificaciondm
    if isinstance(insumo, Presentacion):

        objeto = Inventarioprincipal.objects.create(
            id_tipoinventario = inventory,
            cantidadtotal = cantidad,
            preciototal = precio,
            medicamento = insumo
        )
        return objeto

    elif isinstance(insumo, Clasificaciondm):
        objeto = Inventarioprincipal.objects.create(
            id_tipoinventario = inventory,
            cantidadtotal = cantidad,
            preciototal = precio,
            dm = insumo
        )
        return objeto
            
def get_nombre_generico_by_lote(lote: Lote, tipoInsumo: Literal['medicamentos', 'dispositivos medicos']) -> dict:
    
    datos = {}
    if tipoInsumo == 'medicamentos':
        #print(f'ingresa a obtenner datos del insumo')
        loteComposicion = Loteinsumo.objects.get(idlote = lote)
        print(f'\n {loteComposicion} \n')
        composicion = Presentacion.objects.get(pk = loteComposicion.id_presentacion_id)
        formulaFarmaceutica = composicion.formulafarmaceutica
        datos['formulaFarmaceutica'] = formulaFarmaceutica
        concentracion = composicion.concentracion
        datos['concentracion'] = concentracion
        presentacion = composicion.presentacioncomercial
        datos['presentacion'] = presentacion
        estadoRegistroInvima = composicion.id_medicamento.estadoregistroinvima
        datos['estadoRegistroInvima'] = estadoRegistroInvima
        principioActivo = composicion.id_medicamento.principioactivo
        datos['principioActivo'] = principioActivo
        unidadMedida = composicion.unidadmedida
        datos['unidadMedida'] = unidadMedida
        nombre_generico = composicion.id_medicamento.nombregenerico
        datos['nombre'] = nombre_generico

        return datos


    elif tipoInsumo == 'dispositivos medicos':
        
        loteComposicion = Loteinsumo.objects.get(idlote = lote)
        composicion = Clasificaciondm.objects.get(pk = loteComposicion.id_clasificaciondm_id)
        clasificacionRiesgo = composicion.clasificacionriesgo
        datos['clasificacionRiesgo'] = clasificacionRiesgo
        vidaUtil = composicion.vidautil
        datos['vidaUtil'] = vidaUtil
        serie = composicion.serie
        datos['serie'] = serie
        presentacionComercialDm = composicion.presentacioncomercial
        datos['presentacionComercialDm'] = presentacionComercialDm
        nombre_dm = composicion.id_dm.nombredm
        datos['nombre'] = nombre_dm
        return datos