from Request.domain import RequestDomain
from Request.selectors import RequestRepository
from typing import Literal, Iterable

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