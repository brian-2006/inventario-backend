from math import e
from decimal import Decimal
from django.utils.encoding import NoneType
from .models import Recepciontecnica
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Common.models import Lote, Inventarioprincipal, Tipoinventario, Loteinsumo
from . import selectors
from . import utils as tools

class RecepcionTecnicaService:

    def __init__(self,  lote, fechaVencimiento, registroInvima, fechaVencimietnoInvima, cantidad, precioUnitario, fabricante,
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
        
        instace =''
        if selectors.product_exists(self.id_insumo) == 'medicamento':
            instace = 'medicamento'

        elif selectors.product_exists(self.id_insumo) == 'dm':
            instace = 'dm'

        else:
            instace = False

        
        #2. si existe, validar si la presentacion o clasificacion existe y crearla en caso contrario
        presentacion = ''
        clasificacion = ''

        if instace == 'medicamento':
            if selectors.exists_presentation(self.id_insumo, presentacionComercial,concentracion, formulaFarmaceutica) == True:

                #se tiene que buscar presentacion y agregar al lote 
                presentacion = selectors.get_presentation(concentracion, formulaFarmaceutica, presentacionComercial, self.id_insumo)

                if selectors.lote_exists(self.lote): #se valida si el lote de entrada existe
                    #se busca el lote
                    lote = selectors.get_lote(self.lote) #si ya existia el lote, solo se actualizan cantidades y totales

                    lote.cantidadtotal += self.cantidad
                    lote.preciototal += (self.cantidad * self.precioUnitario)
                    lote.save()

                    if selectors.assigned_lote_exists(presentacion.id, lote.id):
                        return

                    else: 
                        Loteinsumo.objects.create(
                            idlote = lote.id,
                            id_presentacion = presentacion.id
                        )
                else:
                    lote = tools.create_lote(self.lote, self.cantidad, self.fechaVencimiento, self.precioUnitario, self.fabricante, self.registroInvima, self.fechaVencimientoInvima)  #se crea el lote en caso que no exista

                    #ahora creamos la relacion entre lote y el insumo
                    lote_insumo = tools.crear_insumo_lote(lote, presentacion)
            # else:
            #     presentacion = tools.crear_presentacion()

            
        elif instace == 'dm':
                if selectors.exists_clasificacion(self.id_insumo, vidaUtil, clasificacionRiesgo) == True:

                    clasificacion = selectors.get_clasificacion(clasificacionRiesgo,vidaUtil, self.id_insumo)

                    if selectors.lote_exists(self.lote): #se valida si el lote de entrada existe 
                        #se busca el lote
                        lote = selectors.get_lote(self.lote) #si ya existia el lote, solo se actualizan cantidades y totales

                        lote.cantidadtotal += self.cantidad
                        lote.preciototal += (self.cantidad * self.precioUnitario)
                        lote.save()

                        if selectors.assigned_lote_exists(clasificacion.id, lote.id):
                            return

                        else: 
                            Loteinsumo.objects.create(
                                idlote = lote.id,
                                id_clasificaciondm = clasificacion.id
                            )
                    else:
                        lote = tools.create_lote(self.lote, self.cantidad, self.fechaVencimiento, self.precioUnitario, self.fabricante, self.registroInvima, self.fechaVencimientoInvima)  #se crea el lote en caso que no exista

                        #ahora creamos la relacion entre lote y el insumo
                        lote_insumo = tools.crear_insumo_lote(lote, clasificacion)
                # else:
                #     clasificacion = tools.create_clasificacion(clasificacionRiesgo, vidaUtil)
            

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
        idinventory = selectors.get_id_tipo_inventario_principal(self.nombreInventario)

        #5 validar si el insumo existe en ese inventario
        in_inventory = ''
        full_name = '' #variable para obtener el nombre completo
        inventory = ''

        if insumo.idinsumo.tipoinsumo == 'medicamento':
            in_inventory = selectors.medicine_exists_inventory(self.id_insumo, idinventory.id, presentacionComercial, formulaFarmaceutica, concentracion)
            full_name = tools.get_full_name(presentacion) #*obtener el nombre con el que se guardaria en el inventario

        elif insumo.idinsumo.tipoinsumo == 'dm':
            in_inventory = selectors.dm_exists_inventory(self.id_insumo, idinventory.id, vidaUtil, clasificacionRiesgo)
            full_name = tools.get_full_name(clasificacion) #*obtener el nombre con el que se guardaria en el inventario

        
        #6 si existe, se actualizan cantidades y precios totales
        if in_inventory and insumo.idinsumo.tipoinsumo == 'medicamento': #se aunmenta la cantidad al inventario Principal

            inventory = selectors.get_inventory(full_name, idinventory)

            lotes = selectors.lotes_por_insumo(presentacion)
            #se reasignan valor de campos en db

            nuevo_total = tools.sumar_precios_lotes(lotes)
            
            inventory.preciototal += nuevo_total
            inventory.cantidadtotal += tools.sumar_cantidad_lotes(lotes)
            inventory.save()

            return
            
        elif in_inventory and insumo.idinsumo.tipoinsumo == 'dm':

            inventory = selectors.get_inventory(full_name, idinventory)

            lotes = selectors.lotes_por_insumo(clasificacion)
            #se reasignan valor de campos en db

            nuevo_total = tools.sumar_precios_lotes(lotes)
            
            inventory.preciototal += nuevo_total
            inventory.cantidadtotal += tools.sumar_cantidad_lotes(lotes)
            inventory.save()

            return

            #7 si no existe, se crea un nuevo registro en inventario principal
        else: #se crea en el inventario y se agregan las cantidades
            
            if insumo.idinsumo.tipoinsumo == 'medicamento':
                lotes = selectors.lotes_por_insumo(presentacion)
                cantidad = tools.sumar_cantidad_lotes(lotes)
                precioTotal = tools.sumar_precios_lotes(lotes) 
                
                inventory = tools.create_in_inventory(idinventory, insumo, full_name, cantidad, precioTotal)
                return

            elif insumo.idinsumo.tipoinsumo == 'dm': 
                lotes = selectors.lotes_por_insumo(clasificacion)
                cantidad = tools.sumar_cantidad_lotes(lotes)
                precioTotal = tools.sumar_precios_lotes(lotes) 

                inventory = tools.create_in_inventory(idinventory, insumo, full_name, cantidad, precioTotal)
                return


        #*. El primer paso para crear una nueva instancia del inventario principal es crear una nueva instancia de lote 

           

        #*. Se crea la instnacia del inventario principal
            #calculamos atributos derivados iterando sobre las presentaciones


        # if in_inventory['existencia'] == False:

        #     new_row =  Inventarioprincipal.objects.create(
        #         nombrecompleto = in_inventory['nombre'],
        #         cantidadtotal = self.cantidad,
        #         preciototalporinsumo = self.precioUnitario
        #     )








    def registrar_recepcion_tecnica(self,fecha, hora, factura, proveedor,estadoEmbalaje,
                condicionTransporte, quienRealiza, observaciones=None):
       
        
        
        # 3. traer el id de inventario al que se dirige
        # 4. vlaidar si el insumo existe en ese inventario
        # 5. si existe, se suma la nueva cantidad al inventario princiapal
        # 6. si no existe, se crea un nuevo registro en inventario principal y se agrega la cantidad
        # 7. se valida si el lote existe
        # 8. si existe, se suma la nueva cantidad al lote 
        # 9. si no existe, se crea un nuevo lote con la cantidad y precio
        # 10. se asigna el precio a la tabla lote
        # 11. calcular resto de atributos como precio total, cantidad total, etc
        



        pass