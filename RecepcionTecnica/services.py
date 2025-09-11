from .models import Recepciontecnica
from Insumo.models import Insumo, Medicamento, Dm, Presentacion, Clasificaciondm
from Common.models import Lote, Inventarioprincipal, Tipoinventario, Loteinsumo
from . import selectors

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
        pass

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
        
        if instace == 'medicamento':
            if selectors.exists_presentation(self.id_insumo, presentacionComercial,concentracion, formulaFarmaceutica) == True:

                #se tiene que buscar presentacion y agregar al lote 
                presentacion = Presentacion.objects.get(
                    concentracion = concentracion,
                    formulafarmaceutica = formulaFarmaceutica,
                    presentacioncomercial = presentacionComercial,
                    id_medicamento = insumo
                )

                lote = selectors.lote_exists_by_number(self.lote)

                if selectors.assigned_lote_exists(presentacion.id, lote.id):
                    #si ya existia el lote, solo se actualizan cantidades y totales

                    nueva_cantidad = lote.cantidadtotal =+ self.cantidad 
                    nueva_cantidad.save
                    nuevo_precio_total = lote.preciototal + (nueva_cantidad * self.precioUnitario)
                    nuevo_precio_total.save
                else: 
                    Loteinsumo.objects.create(
                        idlote = lote.id,
                        id_presentacion = presentacion.id
                    )
                    

                if selectors.lote_exists(presentacion.id):
                    instancia_lote = Lote.objects.get(pk = )
                return #sale  de la condicion en caso que exista la presentacion 
            
            else: #si no existe, se crea la presentacion para ese  medicamento
                presentacion = Presentacion.objects.create(
                    concentracion = concentracion,
                    formulafarmaceutica = formulaFarmaceutica,
                    presentacioncomercial = presentacionComercial,
                    id_medicamento = self.id_insumo
                )


                lote = Lote.objects.create(
                    numerolote =  self.lote,
                    fechavencimiento = self.fechaVencimiento,
                    cantidadtotal = self.cantidad,
                    preciounitario = self.precioUnitario,
                    preciototal = self.precioUnitario * self.cantidad,
                    fabricante = self.fabricante,
                    registroinvima = self.registroInvima,
                    fechavencimietnoinvima= self.fechaVencimientoInvima
                )

                #creamos su relacion de tabla intermedia
                lote_insumo = Loteinsumo.objects.create(
                    idlote = lote.id,
                    id_presentacion = presentacion.id
                )
            
        elif instace == 'dm':
            if selectors.exists_clasificacion(self.id_insumo, vidaUtil, clasificacionRiesgo) == True:

                return #sale  de la condicion en caso que exista la presentacion
            
            else: #si no existe, se crea la presentacion para ese  dispositivo medico
                Clasificaciondm.objects.create(
                    clasificacionriesgo = clasificacionRiesgo,
                    vidautil = vidaUtil,
                    id_dm = self.id_insumo
                )
                return


        # 3. sino existe el insumo, se crea 

        if instace == False:
            
            if self.tiopoIsumo == 'medicamento':
                insumo = Medicamento.objects.create(
                    idinsumo = 1,
                    nombregenerico = nombreGenerico,
                    estadoregistroinvima = estadoRegistroInvima
                )
                presentacion_insumo = Presentacion.objects.create(
                    concentracion = concentracion,
                    formulaFarmaceutica = formulaFarmaceutica,
                    presentacionComercial = presentacionComercial,
                    id_medicamento = insumo.id
                )

            elif self.tiopoIsumo == 'dm':
                insumo = Dm.objects.create(
                    idinsumo = 2,
                    nombredm = nombreGenerico
                )

                nueva_clasificacion = Clasificaciondm.objects.create(
                    clasificacionriesgo = clasificacionRiesgo,
                    vidautil = vidaUtil,
                    id_dm = insumo.id
                )

        #4 buscar id de inventario al que pertenece
        
        id_inventory = selectors.get_id_inventario_principal(self.nombreInventario)

        #5 validar si el insumo existe en ese inventario
        
        in_inventory = ''
        if instace == 'medicamento':
             in_inventory = selectors.medicine_exists_inventory(self.id_insumo, id_inventory, presentacionComercial, formulaFarmaceutica, concentracion)

        elif instace == 'dm':
            in_inventory = selectors.dm_exists_inventory(self.id_insumo, id_inventory, vidaUtil, clasificacionRiesgo)

            
        #6 si no existe, se crea un nuevo registro en inventario principal
        if in_inventory['existencia'] == False:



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