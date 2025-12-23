from Request.domain import RequestDomain
from Request.selectors import RequestRepository
from typing import Literal, Iterable
from .models import Request

class RequestService:
    def __init__(self, repository: RequestRepository):
        self.repository = repository
        
    def create_new_request(self, datos_peticion: RequestDomain) -> RequestDomain:
        print(f'se estan procesando los datos: {datos_peticion}')

        saved_request = self.repository.save(datos_peticion)

        print('peticion guardada')
        return saved_request

    def update_request(self):
        pass    

    def request_by_status_list(self, status: Literal["PENDIENTE", "VALIDADO", "NEGADO"]) -> Iterable[RequestDomain]:
        repository = RequestRepository()
        print(status)
        print(repository )

        request_list = repository.get_request_by_status(status)
        return request_list
    
    def logical_delete(self, id_request: int, reviewed_by: str, admin_response: str = "") -> dict:
        # Usa el repo ya inyectado
        peticion_model = self.repository.logical_delete_by_id(id_request, reviewed_by, admin_response)
        
        # Cnvierte modelo Django a domain y luego a dict usando métodos del repo
        peticion_domain = self.repository._to_domain(peticion_model)
        return self.repository._to_dict(peticion_domain)

    def deny_request(self, id_request: int, admin_user: str, note: str = ""):
        peticion = self.repository.get_by_id(id_request)
        domain = self.repository._to_domain(peticion)

        domain.negar(admin_user, note)

        peticion.status = domain.status
        peticion.reviewedby = domain.reviewedby
        peticion.adminresponse = domain.adminresponse
        peticion.save()

        return self.repository._to_dict(domain)

    def discount_request(self, id_request: int, reviewed_by: str, admin_response: str = "", cantidad: int = 0):
        request = self.repository.get_by_id(id_request)
        domain = self.repository._to_domain(request)

        lote = request.target_id
        tabla = request.targettable

        guardado = self.repository.discount_lote(lote, cantidad, tabla)
        print(f'se ha descontado existosamente: {guardado}')

        # Validamos y actualizamos la petición como en una validación normal
        domain.validar(reviewed_by, admin_response)

        request.status = domain.status
        request.reviewedby = domain.reviewedby
        request.adminresponse = domain.adminresponse
        request.save()

        return self.repository._to_dict(domain)
        

    def requests_by_user_and_status(self, user_id: str, status: str):
        domain_list = self.repository.get_requests_by_user_and_status(user_id, status)

        return [self.repository._to_dict(domain) for domain in domain_list]


