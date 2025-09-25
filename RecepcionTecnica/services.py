#se importan tipos de datos
from math import e
from decimal import Decimal

from django.utils.encoding import NoneType
from django.db import transaction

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
    
    def __init__(self, lote, fechaVencimiento, registroInvima, fechaVencimietnoInvima, cantidad, precioUnitario, fabricante,
                id_insumo, nombreInventario, id_usuario, tipoIsumo ):
        self.lote = lote
        self.fechaVencimiento = fechaVencimiento
        self.registroInvima = registroInvima
        self.fechaVencimientoInvima = fechaVencimietnoInvima
        self.cantidad = cantidad
        self.precioUnitario = precioUnitario
        self.fabricante = fabricante
        self.id_insumo = id_insumo
        self.nombreInventario = nombreInventario
        self.id_usuario = id_usuario
        self.tiopoIsumo = tipoIsumo

    def registrar_insumo(self, nombreGenerico, estadoRegistroInvima, concentracion=None,
                            formulaFarmaceutica = None, presentacionComercial= None, vidaUtil=None, clasificacionRiesgo=None):

        # 1. Validar si el insumo existe o no
        insumo = self.id_insumo # variable global para hacer referencia al insumo
        lote = '' # variable global para el lote
        usuario = selectors.get_instance(Usuarios, self.id_usuario)
        
        instace =''
        if selectors.product_exists(product_id = self.id_insumo, presentacion = presentacionComercial, concentracion =concentracion, formulaFarmaceutica = formulaFarmaceutica) == 'medicamento':
            instace = 'medicamento'

        elif selectors.product_exists(self.id_insumo) == 'dm':
            instace = 'dm'

        else:
            instace = False

        
        #2. si existe, validar si la presentacion o clasificacion existe y crearla en caso contrario
        presentacion = None
        clasificacion = None

        if instace == 'medicamento':
            insumo = selectors.get_instance(Medicamento, self.id_insumo)

            if selectors.exists_presentation(self.id_insumo, presentacionComercial,concentracion, formulaFarmaceutica) == True:
                print('presentacion exisge')

                #se tiene que buscar presentacion y agregar al lote 
                try:
                    presentacion = selectors.get_presentation(concentracion, formulaFarmaceutica, presentacionComercial, self.id_insumo)
                except Presentacion.DoesNotExist:

                    instancia = selectors.get_instance(Medicamento, self.id_insumo)
                    presentacion = tools.crear_presentacion(instancia, concentracion, formulaFarmaceutica, presentacionComercial)
                    
                if selectors.lote_exists(self.lote): #se valida si el lote de entrada existe
                    #se busca el lote
                    lote = selectors.get_lote(self.lote) #si ya existia el lote, solo se actualizan cantidades y totales

                    lote.cantidadtotal += self.cantidad
                    lote.preciototal += (self.cantidad * self.precioUnitario)
                    lote.save()

                    if not selectors.assigned_lote_exists(presentacion.id, lote.id):
                        try:
                            print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, presentacion_id={presentacion.id})")
                            tools.crear_insumo_lote(lote, presentacion)
                        except Exception as e:
                            print(f"[ERROR] creando Loteinsumo medicamento: {e}")
                            raise
                else:
                    lote = tools.create_lote(self.lote, self.cantidad, self.fechaVencimiento, self.precioUnitario, self.fabricante, self.registroInvima, self.fechaVencimientoInvima)  #se crea el lote en caso que no exista
                    
                    try:
                        print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, presentacion_id={presentacion.id})")
                        tools.crear_insumo_lote(lote, presentacion)
                    except Exception as e:
                        print(f"[ERROR] creando Loteinsumo medicamento (nuevo lote): {e}")
                        raise                                   #ahora creamos la relacion entre lote y el insumo
           
            else:
                # Si no existe la presentación, crear una nueva
                instancia = selectors.get_instance(Medicamento, self.id_insumo)
                presentacion = tools.crear_presentacion(instancia, concentracion, formulaFarmaceutica, presentacionComercial)
                
                if selectors.lote_exists(self.lote):
                    lote = selectors.get_lote(self.lote)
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
                if selectors.exists_clasificacion(self.id_insumo, vidaUtil, clasificacionRiesgo) == True:

                    clasificacion = selectors.get_clasificacion(clasificacionRiesgo,vidaUtil, self.id_insumo)

                    if selectors.lote_exists(self.lote): #se valida si el lote de entrada existe 
                        #se busca el lote
                        lote = selectors.get_lote(self.lote) #si ya existia el lote, solo se actualizan cantidades y totales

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
                        lote = tools.create_lote(self.lote, self.cantidad, self.fechaVencimiento, self.precioUnitario, self.fabricante, self.registroInvima, self.fechaVencimientoInvima)  #se crea el lote en caso que no exista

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
                    clasificacion = tools.create_clasificacion(instancia, clasificacionRiesgo, vidaUtil)
                    
                    if selectors.lote_exists(self.lote):
                        lote = selectors.get_lote(self.lote)
                        lote.cantidadtotal += self.cantidad
                        lote.preciototal += (self.cantidad * self.precioUnitario)
                        lote.save()
                        # crear enlace si no existe
                        if not selectors.assigned_lote_exists(clasificacion.id, lote.id):
                            try:
                                print(f"[crear enlace] Loteinsumo (lote_id={lote.id}, clasificacion_id={clasificacion.id}) [clasificacion nueva, lote existente]")
                                tools.crear_insumo_lote(lote, clasificacion)
                            except Exception as e:
                                print(f"[ERROR] creando Loteinsumo dm (clasificacion nueva, lote existente): {e}")
                                raise
                    else:
                        lote = tools.create_lote(self.lote, self.cantidad, self.fechaVencimiento, self.precioUnitario, self.fabricante, self.registroInvima, self.fechaVencimientoInvima)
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
                    estado_invima = estadoRegistroInvima
                )
                

                presentacion = tools.crear_presentacion(insumo, concentracion, formulaFarmaceutica, presentacionComercial)

            elif self.tiopoIsumo == 'dm':
                insumo =tools.crear_dm(nombreGenerico)

                

                clasificacion = tools.create_clasificacion(insumo, clasificacionRiesgo, vidaUtil)

        #4 buscar instancia de inventario al que se quiere agregar
        typeInventory: Tipoinventario = selectors.get_id_tipo_inventario_principal(self.nombreInventario)

        #5 validar si el insumo existe en ese inventario
        in_inventory = ''
        full_name = '' #variable para obtener el nombre completo
        inventory = ''

        if insumo.idinsumo.tipoinsumo == 'medicamento':
            if presentacion is None:
                raise ValueError("La presentación no puede ser None para medicamentos")
            in_inventory = selectors.medicine_exists_inventory(insumo.id, typeInventory, presentacionComercial, formulaFarmaceutica, concentracion)
            full_name = tools.get_full_name(presentacion) #*obtener el nombre con el que se guardaria en el inventario
            print(full_name)

        elif insumo.idinsumo.tipoinsumo == 'dm':
            if clasificacion is None:
                raise ValueError("La clasificación no puede ser None para dispositivos médicos")
            in_inventory = selectors.dm_exists_inventory(insumo.id, typeInventory)
            print(in_inventory)
            full_name = str(insumo.nombredm) #*obtener el nombre con el que se guardaria en el inventario
            print(full_name)

        
        #6 si existe, se actualizan cantidades y precios totales
        if in_inventory == True and insumo.idinsumo.tipoinsumo == 'medicamento': #se aunmenta la cantidad al inventario Principal
            
            inventory = selectors.get_inventory(full_name, typeInventory)

            lotes = selectors.lotes_por_insumo(presentacion)
            #se reasignan valor de campos en db

            nuevo_total = tools.sumar_precios_lotes(lotes)
            
            inventory.preciototal += nuevo_total
            inventory.cantidadtotal += tools.sumar_cantidad_lotes(lotes)
            inventory.save()

            return [lote, presentacion]
            
        elif in_inventory and insumo.idinsumo.tipoinsumo == 'dm':

            inventory = selectors.get_inventory(full_name, typeInventory)

            lotes = selectors.lotes_por_insumo(clasificacion)
            #se reasignan valor de campos en db

            nuevo_total = tools.sumar_precios_lotes(lotes)
            
            inventory.preciototal += nuevo_total
            inventory.cantidadtotal += tools.sumar_cantidad_lotes(lotes)
            inventory.save()

            return [lote, clasificacion]

            #7 si no existe, se crea un nuevo registro en inventario principal
        else: #se crea en el inventario y se agregan las cantidades
            
            if insumo.idinsumo.tipoinsumo == 'medicamento':
                lotes = selectors.lotes_por_insumo(presentacion)
                cantidad = tools.sumar_cantidad_lotes(lotes)
                precioTotal = tools.sumar_precios_lotes(lotes) 
                
                inventory = tools.create_in_inventory(typeInventory, insumo, full_name, cantidad, precioTotal)
                return [lote, presentacion]

            elif insumo.idinsumo.tipoinsumo == 'dm': 
                lotes = selectors.lotes_por_insumo(clasificacion)
                cantidad = tools.sumar_cantidad_lotes(lotes)
                precioTotal = tools.sumar_precios_lotes(lotes) 

                inventory = tools.create_in_inventory(typeInventory, insumo, full_name, cantidad, precioTotal)
                return [lote, clasificacion]


    def registrar_recepcion_tecnica(self,fecha, hora, factura, proveedor, estadoEmbalaje,
                condicionTransporte, quienRealiza, lote: Lote, composicion: Presentacion | Clasificaciondm, observaciones=None):

        # Asegurar que 'lote' esté sincronizado con la BD antes de serializar
        try:
            if isinstance(lote, Lote):
                lote.refresh_from_db()
        except Exception:
            pass

        if isinstance(composicion, Presentacion):
            objeto = Recepciontecnica.objects.create(
                fecha = fecha,
                hora = hora,
                numerofactura = factura,
                proveedor = proveedor,
                estadoembalaje = estadoEmbalaje,
                condiciontransporte = condicionTransporte,
                quienrealiza = quienRealiza,
                observaciones = observaciones,
                id_usuario = self.id_usuario,
                id_insumo = composicion.id_medicamento_id,
                id_inventarioprincipal = self.nombreInventario,
                id_lote = lote, #no es el id como tal sino el numero del lote
                tipoacta = 'medicamentos'
            )
            
            

            return {
                "recepcion": objeto,       # instancia de Recepciontecnica
                "lote": lote,              # instancia de Lote
                "presentacion": composicion # instancia de Presentacion o Clasificaciondm
            }
            
        elif isinstance(composicion, Clasificaciondm):
            objeto = Recepciontecnica.objects.create(
                fecha = fecha,
                hora = hora,
                numerofactura = factura,
                proveedor = proveedor,
                estadoembalaje = estadoEmbalaje,
                condiciontransporte = condicionTransporte,
                quienrealiza = quienRealiza,
                observaciones = observaciones,
                id_usuario = self.id_usuario,
                id_insumo = self.id_insumo,
                id_inventarioprincipal = self.nombreInventario,
                id_lote = self.lote, #no es el id como tal sino el numero del lote
                tipoacta = 'dispositivos medicos'
            )
       
            
            return {
                "recepcion": objeto,       # instancia de Recepciontecnica
                "lote": lote,            # instancia de Lote
                "clasificacion": composicion # instancia de Presentacion o Clasificaciondm
            }