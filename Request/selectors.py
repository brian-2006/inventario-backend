from .models import Request
from .domain import RequestDomain
from typing import Literal, Iterable

from django.apps import apps

#importamos funcionalidades de otros modulos
from RecepcionTecnica.selectors import get_instance
from Lote import utils as lotetool




class RequestRepository:

    def _to_domain(self, model: Request):
        request = RequestDomain(
                id = model.id,
                requesteruser = model.requesteruser,
                justification = model.justification,
                targettable = model.targettable,
                target_id = model.target_id,
                actiontype = model.actiontype,
                requestpayload = model.requestpayload,
                status = model.status,
                reviewedby = model.reviewedby,
                adminresponse = model.adminresponse,
                created_at = model.created_at.strftime('%Y-%m-%d %H:%M:%S') if model.created_at else None,
                updated_at = model.updated_at.strftime('%Y-%m-%d %H:%M:%S') if model.updated_at else None,
                username = model.username,
                rol = model.rol,
                module = model.module
        )
        return request.create_new_request()

    def _to_dict(self, domain: RequestDomain):
        return {
            "id": domain.id,
            "requesteruser": domain.requesteruser,
            "justification": domain.justification,
            "targettable": domain.targettable,
            "target_id": domain.target_id,
            "actiontype": domain.actiontype,
            "requestpayload": domain.requestpayload,
            "status": domain.status,
            "reviewedby": domain.reviewedby,
            "adminresponse": domain.adminresponse,
            "created_at": domain.created_at,
            "updated_at": domain.updated_at,
            "username": domain.username,
            "rol": domain.rol,
            "module": domain.module
        }
    
    def save(self, request: RequestDomain):
        instancia =  Request.objects.create(

            requesteruser = request.requesteruser,
            justification= request.justification,
            targettable = request.targettable,
            target_id = request.target_id,
            actiontype = request.actiontype,
            requestpayload = request.requestpayload,
            status = request.status,
            reviewedby = request.reviewedby,
            adminresponse = request.adminresponse,
            username = request.username,
            rol = request.rol,
            module = request.module
        )
        return self._to_dict(instancia)
    
    def get_model_by_name(self, model_name: str):
        model_name = model_name.lower()

        for model in apps.get_models():
            if model.__name__.lower() == model_name:
                return model
        
        raise LookupError(f"Modelo '{model_name}' no encontrado")
    
    def get_by_id(self, id: int) -> Request:
        request = Request.objects.get(pk = id)
        return request

    def get_requests_by_user_and_status(self, user_id: int, status: str):
        qs = Request.objects.filter(requesteruser = user_id, status = status).order_by('-created_at')
        
        domain_list = [self._to_domain(model) for model in qs]
        return domain_list


    
    def get_request_by_status(self, status: Literal["PENDIENTE", "VALIDADO", "NEGADO"])-> Iterable[RequestDomain]:

        qs = Request.objects.filter(status = status).order_by('created_at')
        print(qs)
        request_list = [self._to_domain(request) for request in qs]
        return request_list

    def logical_delete_by_id(self, id: int, reviewedBy: str, adminResponse: str = ""):
        peticion = Request.objects.get(pk = id)
        print(f'id: {peticion.target_id}')
        model_string = peticion.targettable
        modelo = self.get_model_by_name(model_string)
        print(f'modelo obtenido: {modelo}')
        instancia = modelo.objects.get(pk = peticion.target_id)
        print(f'instancia de modelo: {modelo} es = {instancia}')
        instancia.activate = 0
        if hasattr(instancia, 'cantidadtotal'):
            print(f'cantidad total antes {instancia.cantidadtotal}')
            instancia.cantidadtotal = 0
            print(f'cantidad total despues {instancia.cantidadtotal}')
            print(f'precio total antes: {instancia.preciototal}')
            instancia.preciototal = 0
            print(f'precio total despues: {instancia.preciototal}')
            instancia.save()
            lotetool.deactivate_assing_lote(instancia.id)
        instancia.save()
        peticion.status = "VALIDADO"
        peticion.reviewedby = reviewedBy
        peticion.adminresponse = adminResponse
        peticion.save()
        print(f'peticion actualizada: {peticion.status}')
        return peticion
    
    def discount_lote(self, idLote: int, cantidad: int, table: str = "Lote  "):
        """Descuenta una cantidad específica de un lote.

        Se busca la última Request asociada a ese lote/tabla y se toma
        la cantidad a descontar desde el requestpayload (clave "cantidad").
        """
        try:
            cantidad_descontar = int(cantidad)
        except (TypeError, ValueError):
            raise ValueError("El valor de 'cantidad' no es un entero válido.")

        if cantidad_descontar <= 0:
            raise ValueError("La cantidad a descontar debe ser mayor que cero.")

        # Obtener el modelo de destino (por ejemplo, Lote) y la instancia
        modelo_destino = self.get_model_by_name(table)
        instancia = modelo_destino.objects.get(pk=idLote)

        # Validar que la instancia tenga el atributo cantidadtotal
        if not hasattr(instancia, "cantidadtotal"):
            raise ValueError(f"El modelo {modelo_destino.__name__} no tiene el campo 'cantidadtotal'.")

        cantidad_actual = instancia.cantidadtotal or 0

        if cantidad_descontar > cantidad_actual:
            raise ValueError(
                f"No se puede descontar {cantidad_descontar} unidades del lote {idLote}: "
                f"solo hay {cantidad_actual} disponibles."
            )

        # Aplicar el descuento
        instancia.cantidadtotal = cantidad_actual - cantidad_descontar
        #se guarda nuevas cantidades antes de calcular nuevo precio total
        instancia.save()
        # Recalcular precio total si el modelo lo soporta
        instancia.preciototal = instancia.precio_total_calculado
        instancia.save()

        return instancia