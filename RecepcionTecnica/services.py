#se importan tipos de datos
from math import e
import pandas as pd
from decimal import Decimal
from typing import List, Dict, Any, Literal, Iterable

from django.utils.encoding import NoneType
from django.utils import timezone
from django.db import transaction
from django.utils.dateparse import parse_date
from django.http import HttpResponse
from django.core.exceptions import ValidationError


#se importan los modelos que usaran los metodos de la clase
from RecepcionTecnica.models import Recepciontecnica
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Lote.models import Lote, Loteinsumo
from Usuarios.models import Usuarios
from InventarioPrincipal.models import Inventarioprincipal, Tipoinventario

#se importan las demas capas
from . import selectors
from . import utils as tools


@transaction.atomic
class RecepcionTecnicaService:
    
    def __init__(self, lote, fechaVencimiento,  cantidad, precioUnitario, fabricante,
                id_insumo, nombreInventario, tipoIsumo, registroInvima = None, fechaVencimietnoInvima = None):
        self.lote = lote
        self.fechaVencimiento = fechaVencimiento
        self.cantidad = cantidad
        self.precioUnitario = precioUnitario
        self.fabricante = fabricante
        self.id_insumo = id_insumo
        self.nombreInventario = nombreInventario
        self.tiopoIsumo = tipoIsumo
        self.registroInvima = registroInvima
        self.fechaVencimientoInvima = fechaVencimietnoInvima

    def registrar_insumo(self, nombreGenerico, estadoRegistroInvima, concentracion=None,
                            formulaFarmaceutica = None, presentacionComercial= None, unidadMedida=None, vidaUtil=None, 
                            clasificacionRiesgo=None, serie= None, principioActivo=None,
                            presentacionComercialDm=None
                        ):

        # 1. Validar si el insumo existe o no
        insumo = self.id_insumo # variable global para hacer referencia al insumo
        lote = '' # variable global para el lote
        
        
        instace = ''
        if selectors.product_exists(
            product_id=self.id_insumo,
            presentacion=presentacionComercial,
            concentracion=concentracion,
            formulaFarmaceutica=formulaFarmaceutica,
            unidadMedida=unidadMedida,
        ) == 'medicamento':
            instace = 'medicamento'

        elif selectors.product_exists(
            product_id=self.id_insumo,
            clasificacionRiesgo=clasificacionRiesgo,
            vidaUtil=vidaUtil,
            serie=serie,
            presentacionDm=presentacionComercialDm,
        ) == 'dm':
            instace = 'dm'

        else:
            instace = False

        # Sincronizar el tipo de insumo "real" detectado con el tipo
        # que usará la vista para escoger el serializer de respuesta.
        # De esta forma, si por ejemplo se envía tipo_insumo="dm" pero
        # el id corresponde en BD a un Medicamento, self.tiopoIsumo se
        # actualiza a "medicamento" y la vista no intentará serializar
        # la respuesta con RecepcionTecnicaDmResponseSerializer
        # (que espera la clave "clasificacion").
        if instace in ('medicamento', 'dm'):
            self.tiopoIsumo = instace

        
        #2. si existe, validar si la presentacion o clasificacion existe y crearla en caso contrario
        presentacion = None
        clasificacion = None

        if instace == 'medicamento':
            insumo = selectors.get_instance(Medicamento, self.id_insumo)

            if selectors.exists_presentation(self.id_insumo, presentacionComercial,concentracion, formulaFarmaceutica) == True:
                print('presentacion existe')

                #se tiene que buscar presentacion y agregar al lote 
                try:
                    presentacion = selectors.get_presentation(concentracion, formulaFarmaceutica, presentacionComercial, self.id_insumo)
                except Presentacion.DoesNotExist:

                    instancia = selectors.get_instance(Medicamento, self.id_insumo)
                    presentacion = tools.crear_presentacion(instancia, concentracion, formulaFarmaceutica, presentacionComercial, unidadMedida)
                    
                # Buscar un lote ACTIVO con este numero_lote y ESTA presentacion
                lote = selectors.get_lote_for_composicion(self.lote, presentacion)

                if lote is not None:
                    # Ya existe un lote para este numero y esta presentacion -> se reutiliza
                    lote.cantidadtotal += self.cantidad
                    lote.preciototal += (self.cantidad * self.precioUnitario)
                    lote.save()

                    # Asegurar que exista el enlace Loteinsumo (idempotente)
                    if not selectors.assigned_lote_exists(presentacion.id, lote.id):
                        try:
                            print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, presentacion_id={presentacion.id})")
                            tools.crear_insumo_lote(lote, presentacion)
                        except Exception as e:
                            print(f"[ERROR] creando Loteinsumo medicamento: {e}")
                            raise
                else:
                    # No existe un lote para este numero + presentacion.
                    # Aunque ya existan otros lotes con el mismo numero para otras composiciones,
                    # se permite crear un NUEVO lote con el mismo numero.
                    lote = tools.create_lote(
                        self.lote,
                        self.cantidad,
                        self.fechaVencimiento,
                        self.precioUnitario,
                        self.fabricante,
                        self.registroInvima,
                        self.fechaVencimientoInvima,
                    )

                    try:
                        print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, presentacion_id={presentacion.id})")
                        tools.crear_insumo_lote(lote, presentacion)
                    except Exception as e:
                        print(f"[ERROR] creando Loteinsumo medicamento (nuevo lote): {e}")
                        raise                                   #ahora creamos la relacion entre lote y el insumo
           
            else:
                # Si no existe la presentación, crear una nueva
                instancia = selectors.get_instance(Medicamento, self.id_insumo)
                presentacion = tools.crear_presentacion(instancia, concentracion, formulaFarmaceutica, presentacionComercial, unidadMedida)
                
                if selectors.lote_exists(self.lote):
                    lote = selectors.get_lote(self.lote)
                    if not selectors.assined_lote_to_differnt_comopsicion(lote.id, presentacion):
                        # El lote NO tiene esta misma presentación asignada
                        # Interpretamos que ya tiene otra composición diferente
                        raise ValidationError(
                            f"El lote {lote.numerolote} ya tiene asignada una presentación/composición diferente."
                        )

                    lote.cantidadtotal += self.cantidad
                    lote.preciototal += (self.cantidad * self.precioUnitario)
                    lote.save()
                    # crear enlace si no existe
                    if not selectors.assigned_lote_exists(presentacion.id, lote.id):
                        try:
                            print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, presentacion_id={presentacion.id}) [presentacion nueva, lote existente]")
                            tools.crear_insumo_lote(lote, presentacion)
                        except Exception as e:
                            print(f"[ERROR] creando Loteinsumo medicamento (presentacion nueva, lote existente): {e}")
                            raise
                else:
                    lote = tools.create_lote(self.lote, self.cantidad, self.fechaVencimiento, self.precioUnitario, self.fabricante, self.registroInvima, self.fechaVencimientoInvima)
                    # crear enlace
                    try:
                        print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, presentacion_id={presentacion.id}) [presentacion nueva, lote nuevo]")
                        tools.crear_insumo_lote(lote, presentacion)
                    except Exception as e:
                        print(f"[ERROR] creando Loteinsumo medicamento (presentacion nueva, lote nuevo): {e}")
                        raise

            
        elif instace == 'dm':
                insumo = selectors.get_instance(Dm, self.id_insumo)
                if selectors.exists_clasificacion(self.id_insumo, vidaUtil, clasificacionRiesgo, serie) == True:

                    clasificacion = selectors.get_clasificacion(clasificacionRiesgo,vidaUtil, self.id_insumo, serie)

                    # Buscar lote por (numero_lote + clasificacion)
                    lote = selectors.get_lote_for_composicion(self.lote, clasificacion)

                    if lote is not None:
                        # Reutilizar lote existente para esta clasificacion
                        lote.cantidadtotal += self.cantidad
                        lote.preciototal += (self.cantidad * self.precioUnitario)
                        lote.save()

                        if not selectors.assigned_lote_exists(clasificacion.id, lote.id):
                            try:
                                print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, clasificacion_id={clasificacion.id})")
                                tools.crear_insumo_lote(lote, clasificacion)
                            except Exception as e:
                                print(f"[ERROR] creando Loteinsumo dm: {e}")
                                raise
                    else:
                        # Crear nuevo lote (aunque el numero exista para otras composiciones)
                        lote = tools.create_lote(
                            self.lote,
                            self.cantidad,
                            self.fechaVencimiento,
                            self.precioUnitario,
                            self.fabricante,
                            self.registroInvima,
                            self.fechaVencimientoInvima,
                        )

                        #ahora creamos la relacion entre lote y el insumo
                        try:
                            print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, clasificacion_id={clasificacion.id})")
                            tools.crear_insumo_lote(lote, clasificacion)
                        except Exception as e:
                            print(f"[ERROR] creando Loteinsumo dm (nuevo lote): {e}")
                            raise
                else:
                    # Si no existe la clasificación, crear una nueva
                    instancia = selectors.get_instance(Dm, self.id_insumo)
                    clasificacion = tools.create_clasificacion(instancia, clasificacionRiesgo, vidaUtil, presentacionComercialDm, serie)
                    
                    # Buscar lote por (numero_lote + clasificacion nueva)
                    lote = selectors.get_lote_for_composicion(self.lote, clasificacion)

                    if lote is not None:
                        # Reutilizar lote existente para esta clasificacion
                        lote.cantidadtotal += self.cantidad
                        lote.preciototal += (self.cantidad * self.precioUnitario)
                        lote.save()

                        # crear enlace si no existe (debería existir si get_lote_for_composicion lo encontró,
                        # pero mantenemos la verificación por seguridad)
                        if not selectors.assigned_lote_exists(clasificacion.id, lote.id):
                            try:
                                print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, clasificacion_id={clasificacion.id}) [clasificacion nueva, lote existente]")
                                tools.crear_insumo_lote(lote, clasificacion)
                            except Exception as e:
                                print(f"[ERROR] creando Loteinsumo dm (clasificacion nueva, lote existente): {e}")
                                raise
                    else:
                        # No existe lote para este numero + clasificacion -> crear uno nuevo
                        lote = tools.create_lote(
                            self.lote,
                            self.cantidad,
                            self.fechaVencimiento,
                            self.precioUnitario,
                            self.fabricante,
                            self.registroInvima,
                            self.fechaVencimientoInvima,
                        )
                        # crear enlace
                        try:
                            print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, clasificacion_id={clasificacion.id}) [clasificacion nueva, lote nuevo]")
                            tools.crear_insumo_lote(lote, clasificacion)
                        except Exception as e:
                            print(f"[ERROR] creando Loteinsumo dm (clasificacion nueva, lote nuevo): {e}")
                            raise
            

        # 3. sino existe el insumo, se crea 
       
        elif instace == False:

            if self.tiopoIsumo == 'medicamento':
                insumo = tools.create_medicamento(
                    nombre = nombreGenerico,
                    estado_invima = estadoRegistroInvima,
                    principio_activo = principioActivo
                )

                presentacion = tools.crear_presentacion(insumo, concentracion, formulaFarmaceutica, presentacionComercial, unidadMedida)

            elif self.tiopoIsumo == 'dm':
                insumo =tools.crear_dm(nombreGenerico)

                clasificacion = tools.create_clasificacion(insumo, clasificacionRiesgo, vidaUtil, presentacionComercialDm, serie)

        #4 buscar instancia de inventario al que se quiere agregar
        typeInventory: Tipoinventario = selectors.get_id_tipo_inventario_principal(self.nombreInventario)

        #5 validar si el insumo existe en ese inventario
        in_inventory = ''
        full_name = '' #variable para obtener el nombre completo
        inventory = ''

        if insumo.idinsumo.tipoinsumo == 'medicamento':
            if presentacion is None:
                raise ValueError("La presentación no puede ser None para medicamentos")
            # Verificar existencia en InventarioPrincipal con la Presentacion
            in_inventory = selectors.insumo_exists_inventory(presentacion, typeInventory)
            full_name = presentacion #*obtener el nombre con el que se guardaria en el inventario
           

        elif insumo.idinsumo.tipoinsumo == 'dm':
            if clasificacion is None:
                raise ValueError("La clasificación no puede ser None para dispositivos médicos")
            # Verificar existencia en InventarioPrincipal con la Clasificaciondm
            in_inventory = selectors.insumo_exists_inventory(clasificacion, typeInventory)
            print(in_inventory)
            full_name = clasificacion #*obtener el nombre con el que se guardaria en el inventario
            

        
        #6 si existe, se actualizan cantidades y precios totales
        if in_inventory == True and insumo.idinsumo.tipoinsumo == 'medicamento': #se aunmenta la cantidad al inventario Principal
            
            inventory = selectors.get_inventory(full_name, typeInventory)

            lotes = selectors.lotes_por_insumo(presentacion)
            #se reasignan valor de campos en db

            nuevo_total = tools.sumar_precios_lotes(lotes)
            
            inventory.preciototal += nuevo_total
            inventory.cantidadtotal = tools.sumar_cantidad_lotes(lotes)
            inventory.save()

            return [lote, presentacion, typeInventory]
            
        elif in_inventory and insumo.idinsumo.tipoinsumo == 'dm':

            inventory = selectors.get_inventory(full_name, typeInventory)

            lotes = selectors.lotes_por_insumo(clasificacion)
            #se reasignan valor de campos en db

            nuevo_total = tools.sumar_precios_lotes(lotes)
            
            inventory.preciototal += nuevo_total
            inventory.cantidadtotal = tools.sumar_cantidad_lotes(lotes)
            inventory.save()

            return [lote, clasificacion, typeInventory]

            #7 si no existe, se crea un nuevo registro en inventario principal
        else: #se crea en el inventario y se agregan las cantidades
            
            if insumo.idinsumo.tipoinsumo == 'medicamento':
                lotes = selectors.lotes_por_insumo(presentacion)
                cantidad = tools.sumar_cantidad_lotes(lotes)
                precioTotal = tools.sumar_precios_lotes(lotes) 
                
                inventory = tools.create_in_inventory(typeInventory, presentacion, cantidad, precioTotal)
                return [lote, presentacion, typeInventory]

            elif insumo.idinsumo.tipoinsumo == 'dm': 
                lotes = selectors.lotes_por_insumo(clasificacion)
                cantidad = tools.sumar_cantidad_lotes(lotes)
                precioTotal = tools.sumar_precios_lotes(lotes) 

                inventory = tools.create_in_inventory(typeInventory, clasificacion, cantidad, precioTotal)
                return [lote, clasificacion, typeInventory]


    def registrar_recepcion_tecnica(self,factura, proveedor, estadoEmbalaje, condicionTransporte, quienRealiza, 
        tipo_inventario: Tipoinventario, lote: Lote, composicion: Presentacion | Clasificaciondm, observaciones=None):

        usuario = Usuarios.objects.get(pk = quienRealiza)

        # Asegurar que 'lote' esté sincronizado con la BD antes de serializar
        try:
            if isinstance(lote, Lote):
                lote.refresh_from_db()
        except Exception:
            pass

        # Debug de bases de datos de las instancias relacionadas
        try:
            print({
                "usuario_db": getattr(usuario._state, 'db', None),
                "tipo_inventario_db": getattr(tipo_inventario._state, 'db', None),
                "lote_db": getattr(lote._state, 'db', None),
            })
        except Exception:
            pass

        if isinstance(composicion, Presentacion):
            objeto = Recepciontecnica.objects.using('default').create(
                numerofactura = factura,
                proveedor_id = int(proveedor),
                estadoembalaje = estadoEmbalaje,
                condiciontransporte = condicionTransporte,
                quienrealiza = usuario,
                observaciones = observaciones,
                id_inventarioprincipal = tipo_inventario,
                id_lote = lote, #no es el id como tal sino el numero del lote
                tipoacta = 'medicamentos'
            )
            
            

            return {
                "recepcion": objeto,       # instancia de Recepciontecnica
                "lote": lote,              # instancia de Lote
                "presentacion": composicion # instancia de Presentacion o Clasificaciondm
            }
            
        elif isinstance(composicion, Clasificaciondm):
            objeto = Recepciontecnica.objects.using('default').create(
                numerofactura = factura,
                proveedor_id = int(proveedor),
                estadoembalaje = estadoEmbalaje,
                condiciontransporte = condicionTransporte,
                quienrealiza = usuario,
                observaciones = observaciones,
                id_inventarioprincipal = tipo_inventario,
                id_lote = lote, #no es el id como tal sino el numero del lote
                tipoacta = 'dispositivos medicos'
            )
       
            
            return {
                "recepcion": objeto,       # instancia de Recepciontecnica
                "lote": lote,            # instancia de Lote
                "clasificacion": composicion # instancia de Presentacion o Clasificaciondm
            } 


def get_recepcion_rows(recepciones: Iterable[Recepciontecnica], tipoInsumo: Literal['medicamentos', 'dispositivos medicos']) ->List[Dict[str, Any]]:
    cont = 0
    if tipoInsumo == 'medicamentos':
        json = []
        print(f'se ingresa a medicamentos {cont} vez \n')
        cont += 1

        for i in recepciones:
            datos = tools.get_nombre_generico_by_lote(i.id_lote, tipoInsumo)
            #print(f'se obtienen datos {datos} \n')
            json.append({
                'fecha': i.fecha,
                'hora': i.hora,
                'numeroFactura': i.numerofactura,
                'proveedor': str(i.proveedor),
                'nombre': datos['nombre'],
                'principioActivo': datos['principioActivo'],
                'formulaFarmaceutica': datos['formulaFarmaceutica'],
                'concentracion': datos['concentracion'],
                'presentacion': datos['presentacion'],
                'unidadMedida': datos['unidadMedida'],
                'laboratorio': str(i.id_lote.fabricante),
                'lote': str(i.id_lote),
                'fechavencimiento': i.id_lote.fechavencimiento,
                'registroInvima': i.id_lote.registroinvima,
                'fechaVencimientoRegistroInvima': i.id_lote.fechavencimietnoinvima,
                'estadoRegistroInvima': datos['estadoRegistroInvima'],
                'cantidad': i.id_lote.cantidadtotal,
                'precioUnitario': i.id_lote.preciounitario,
                'estadoEmbalaje': i.estadoembalaje,
                'condicionTransporte': i.condiciontransporte,
                'quienRealiza': str(i.quienrealiza),
                'observaciones': i.observaciones,
                'idInventarioPrincipal': str(i.id_inventarioprincipal),
                'tipoActa': i.tipoacta

            })
            cont += 1
            print(f'se agrega a json {json} por {cont} vez \n ')
        return json

    elif tipoInsumo == 'dispositivos medicos':
        json = []
        print('se ingresa a dispositivos medicos \n' )

        for i in recepciones:
            datos = tools.get_nombre_generico_by_lote(i.id_lote, tipoInsumo)
            #print(f'se obtienen datos {datos} \n')
            json.append({
                'fecha': i.fecha,
                'hora': i.hora,
                'numeroFactura': i.numerofactura,
                'proveedor': str(i.proveedor),
                'serire': datos['serie'],
                'laboratorio': str(i.id_lote.fabricante),
                'nombre': datos['nombre'],
                'vidaUtil': datos['vidaUtil'],
                'clasificacionRiesgo': datos['clasificacionRiesgo'],
                'presentacionComercialDm': datos['presentacionComercialDm'],
                'lote': str(i.id_lote),
                'fechavencimiento': i.id_lote.fechavencimiento,
                'registroInvima': i.id_lote.registroinvima,
                'fechaVencimientoRegistroInvima': i.id_lote.fechavencimietnoinvima,
                'cantidad': i.id_lote.cantidadtotal,
                'precioUnitario': i.id_lote.preciounitario,
                'estadoEmbalaje': i.estadoembalaje,
                'condicionTransporte': i.condiciontransporte,
                'quienRealiza': str(i.quienrealiza),
                'observaciones': i.observaciones,
                'idInventarioPrincipal': str(i.id_inventarioprincipal),
                'tipoActa': i.tipoacta

            })
            cont += 1
            print(f'se agrega a json {json} por {cont} vez \n ')
        return json



def generar_reporte(startDate, endDate, searchTerm):
    # # 1️⃣ Obtener los filtros
    start = startDate
    end = endDate
    q = searchTerm

    # 2️⃣ Convertir fechas
    start_date = pd.to_datetime(start) if start else None
    end_date = pd.to_datetime(end) if end else None
    print(start_date)
    print(end_date)
    print(type(start_date))
    print(type(end_date))

    # 3️⃣ Construir queryset dinámico
    queryset = Recepciontecnica.objects.filter(tipoacta = "medicamentos").values(
        #atributos de recepcion
        'fecha',
        'hora',
        'numerofactura',
        'proveedor__nombreproveedor', #Proveedor
        'id_lote__loteinsumo__id_presentacion__id_medicamento__nombregenerico', #nombre de registro
        'id_lote__loteinsumo__id_presentacion__concentracion', #concentracion
        'id_lote__loteinsumo__id_presentacion__formulafarmaceutica', #froma farmaceutica
        'id_lote__fabricante__nombrelaboratorio', #Laboratorio
        'id_lote__loteinsumo__id_presentacion__presentacioncomercial', #presentacion comercial
        'id_lote__numerolote', #lote
        'id_lote__fechavencimiento', #fecha vencimiento lote
        'id_lote__registroinvima', #registro invima
        'id_lote__fechavencimietnoinvima', #fcha vencimiento invima
        'id_lote__loteinsumo__id_presentacion__id_medicamento__estadoregistroinvima', #estado registro invima
        'id_lote__cantidadtotal',#cantidad
        'estadoembalaje', #estado embalaje
        'condiciontransporte', #condicion transporte
         #atributos de usuario
        'quienrealiza', #quien realiza
        'observaciones', #observaciones
        'tipoacta', #tipo acta
       
        'id_inventarioprincipal__nombre', #nombre inventario
        
        #atributos de lote
        'id_lote__preciounitario', #precio unitario
        'id_lote__preciototal', #precio total
        #atributos inventario
        
    )
    print(f"queryset: {queryset}")

    if start_date and end_date == None:
        current_date = pd.Timestamp.today().normalize()
        queryset = queryset.filter(fecha__range=(start_date, current_date))
        print(f"query con fechas cuando enddate no esta definido: {queryset}")

    if end_date and start_date == None:
        fecha_inicio_defecto = pd.to_datetime("1970-01-01")

        queryset = queryset.filter(fecha__range =(fecha_inicio_defecto, end_date))
        print(f"queryset cuando no especifica fecha de inicio")

    if start_date and end_date:
        queryset = queryset.filter(fecha__range=(start_date, end_date))
        print(f"queryset con fechas:{queryset}")
    if q:
        queryset = queryset.filter(id_lote__loteinsumo__id_presentacion__id_medicamento__nombregenerico__istartswith=q)
        print(f"queryset con proveedor:{queryset}")

    fields = [
        'FECHA',
        'HORA',
        'NUMERO DE FACTURA',                         # si es DateField, no tiene TZ
        'PROVEEDOR',                          # TimeField tampoco
        'NOMBRE GENERICO',
        'CONCENTRACION',
        'FORMA FARMACEUTICA',
        'LABORATORIO',
        'PRESENTACION COMERCIAL',
        'LOTE',
        'FECHA VENCIMIENTO LOTE',
        'REGISTRO INVIMA',
        'FECHA VENCIMIENTO REGISTRO INVIMA',
        'ESTADO REGISTRO INVIMA',
        'CANTIDAD',
        'ESTADO EMBALAJE',
        'CONDICION TRANSPORTE',
        'QUIEN REALIZA',
        'OBSERVACIONES',
        'TIPO ACTA',
        'TIPO INVENTARIO PRINCIPAL',
        'PRECIO UNITARIO',
        'PRECIO TOTAL',
    ]

    rows = list(queryset)
    columns_map = {
        'fecha': 'FECHA',
        'hora': 'HORA',
        'numerofactura': 'NUMERO DE FACTURA',
        'proveedor__nombreproveedor': 'PROVEEDOR',
        'id_lote__loteinsumo__id_presentacion__id_medicamento__nombregenerico': 'NOMBRE GENERICO',
        'id_lote__loteinsumo__id_presentacion__concentracion': 'CONCENTRACION',
        'id_lote__loteinsumo__id_presentacion__formulafarmaceutica': 'FORMA FARMACEUTICA',
        'id_lote__fabricante__nombrelaboratorio': 'LABORATORIO',
        'id_lote__loteinsumo__id_presentacion__presentacioncomercial': 'PRESENTACION COMERCIAL',
        'id_lote__numerolote': 'LOTE',
        'id_lote__fechavencimiento': 'FECHA VENCIMIENTO LOTE',
        'id_lote__registroinvima': 'REGISTRO INVIMA',
        'id_lote__fechavencimietnoinvima': 'FECHA VENCIMIENTO REGISTRO INVIMA',
        'id_lote__loteinsumo__id_presentacion__id_medicamento__estadoregistroinvima': 'ESTADO REGISTRO INVIMA',
        'id_lote__cantidadtotal': 'CANTIDAD',
        'estadoembalaje': 'ESTADO EMBALAJE',
        'condiciontransporte': 'CONDICION TRANSPORTE',
        'quienrealiza': 'QUIEN REALIZA',
        'observaciones': 'OBSERVACIONES',
        'tipoacta': 'TIPO ACTA',
        'id_inventarioprincipal__nombre': 'TIPO INVENTARIO PRINCIPAL',
        'id_lote__preciounitario': 'PRECIO UNITARIO',
        'id_lote__preciototal': 'PRECIO TOTAL',
    }

    df = pd.DataFrame(rows)
    if not df.empty:
        df = df.rename(columns=columns_map)
        # Asegurar orden de columnas y que existan todas aunque falten algunos campos
        for col in fields:
            if col not in df.columns:
                df[col] = None
        df = df[fields]
    print(df)

    # 5️⃣ Crear respuesta Excel
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename="reporte_recepcion_tecnica_medicamentos_{start}_{end}.xlsx"'

    df.to_excel(response, index=False)
    return response




def generar_reporte_dispositivos_medicos(startDate, endDate, searchTerm):
    # # 1️⃣ Obtener los filtros
    start = startDate
    end = endDate
    q = searchTerm

    # 2️⃣ Convertir fechas
    start_date = pd.to_datetime(start) if start else None
    end_date = pd.to_datetime(end) if end else None
    print(start_date)
    print(end_date)
    print(type(start_date))
    print(type(end_date))

    # 3️⃣ Construir queryset dinámico
    queryset = Recepciontecnica.objects.filter(tipoacta = "dispositivos medicos").values(
        #atributos de recepcion
        'fecha',
        'hora',
        'numerofactura',
        'proveedor__nombreproveedor', #Proveedor
        'id_lote__loteinsumo__id_clasificaciondm__id_dm__nombredm', #nombre de registro
        #'id_lote__loteinsumo__id_clasificaciondm__concentracion', #concentracion
        #'id_lote__loteinsumo__id_presentacion__formulafarmaceutica', #froma farmaceutica
        'id_lote__fabricante__nombrelaboratorio', #Laboratorio
        #'id_lote__loteinsumo__id_presentacion__presentacioncomercial', #presentacion comercial
        'id_lote__numerolote', #lote
        'id_lote__fechavencimiento', #fecha vencimiento lote
        'id_lote__registroinvima', #registro invima
        'id_lote__fechavencimietnoinvima', #fcha vencimiento invima
        #'id_lote__loteinsumo__id_clasificaciondm__id_dm__estadoregistroinvima', #estado registro invima
        'id_lote__loteinsumo__id_clasificaciondm__clasificacionriesgo', #clasificacion de riesgo
        'id_lote__loteinsumo__id_clasificaciondm__vidautil', #vida util
        'id_lote__cantidadtotal',#cantidad
        'estadoembalaje', #estado embalaje
        'condiciontransporte', #condicion transporte
         #atributos de usuario
        'quienrealiza', #quien realiza
        'observaciones', #observaciones
        'tipoacta', #tipo acta
       
        'id_inventarioprincipal__nombre', #nombre inventario
        
        #atributos de lote
        'id_lote__preciounitario', #precio unitario
        'id_lote__preciototal', #precio total
        #atributos inventario
        
    )
    print(f"queryset: {queryset}")

    if start_date and end_date == None:
        current_date = pd.Timestamp.today().normalize()
        queryset = queryset.filter(fecha__range=(start_date, current_date))
        print(f"query con fechas cuando enddate no esta definido: {queryset}")

    if end_date and start_date == None:
        fecha_inicio_defecto = pd.to_datetime("1970-01-01")

        queryset = queryset.filter(fecha__range =(fecha_inicio_defecto, end_date))
        print(f"queryset cuando no especifica fecha de inicio")

    if start_date and end_date:
        queryset = queryset.filter(fecha__range=(start_date, end_date))
        print(f"queryset con fechas:{queryset}")
    if q:
        queryset = queryset.filter(id_lote__loteinsumo__id_clasificaciondm__id_dm__nombredm__istartswith=q)
        print(f"queryset con proveedor:{queryset}")

    fields = [
        'FECHA',
        'HORA',
        'NUMERO DE FACTURA',                         # si es DateField, no tiene TZ
        'PROVEEDOR',                          # TimeField tampoco
        'NOMBRE DM',
        'FABRICANTE',
        'LOTE',
        'FECHA VENCIMIENTO LOTE',
        'REGISTRO INVIMA',
        'FECHA VENCIMIENTO REGISTRO INVIMA',
        'CLASIFICACION RIESGO',
        'VIDA UTIL',
        'CANTIDAD',
        'ESTADO EMBALAJE',
        'CONDICION TRANSPORTE',
        'QUIEN REALIZA',
        'OBSERVACIONES',
        'TIPO ACTA',
        'TIPO INVENTARIO PRINCIPAL',
        'PRECIO UNITARIO',
        'PRECIO TOTAL',
    ]

    rows = list(queryset)
    columns_map = {
        'fecha': 'FECHA',
        'hora': 'HORA',
        'numerofactura': 'NUMERO DE FACTURA',
        'proveedor__nombreproveedor': 'PROVEEDOR',
        'id_lote__loteinsumo__id_clasificaciondm__id_dm__nombredm': 'NOMBRE DM',
        'id_lote__fabricante__nombrelaboratorio': 'FABRICANTE',
        'id_lote__numerolote': 'LOTE',
        'id_lote__fechavencimiento': 'FECHA VENCIMIENTO LOTE',
        'id_lote__registroinvima': 'REGISTRO INVIMA',
        'id_lote__fechavencimietnoinvima': 'FECHA VENCIMIENTO REGISTRO INVIMA',
        'id_lote__loteinsumo__id_clasificaciondm__clasificacionriesgo': 'CLASIFICACION RIESGO',
        'id_lote__loteinsumo__id_clasificaciondm__vidautil': 'VIDA UTIL',
        'id_lote__cantidadtotal': 'CANTIDAD',
        'estadoembalaje': 'ESTADO EMBALAJE',
        'condiciontransporte': 'CONDICION TRANSPORTE',
        'quienrealiza': 'QUIEN REALIZA',
        'observaciones': 'OBSERVACIONES',
        'tipoacta': 'TIPO ACTA',
        'id_inventarioprincipal__nombre': 'TIPO INVENTARIO PRINCIPAL',
        'id_lote__preciounitario': 'PRECIO UNITARIO',
        'id_lote__preciototal': 'PRECIO TOTAL',
    }

    df = pd.DataFrame(rows)
    if not df.empty:
        df = df.rename(columns=columns_map)
        # Asegurar orden de columnas y que existan todas aunque falten algunos campos
        for col in fields:
            if col not in df.columns:
                df[col] = None
        df = df[fields]
    print(df)


    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename="reporte_recepcion_tecnica_medicamentos_{start}_{end}.xlsx"'

    df.to_excel(response, index=False)
    return response