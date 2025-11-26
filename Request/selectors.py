from .models import Request
from .domain import RequestDomain
from typing import Literal, Iterable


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
                created_at = model.created_at,
                updated_at = model.updated_at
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
            "updated_at": domain.updated_at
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
            adminresponse = request.adminresponse
        )
        return self._to_dict(instancia)

    
    def get_request_by_status(self, status: Literal["PENDIENTE", "VALIDADO", "NEGADO"])-> Iterable[RequestDomain]:

        qs = Request.objects.filter(status = status)
        print(qs)
        request_list = [self._to_domain(request) for request in qs]
        return request_list