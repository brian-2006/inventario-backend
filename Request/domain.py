# apps/Request/domain/request_domain.py
from dataclasses import dataclass, field
from typing import Optional, Literal, Dict, Any


Status = Literal["PENDIENTE", "VALIDADO", "NEGADO"]
Action = Literal["CREATE", "UPDATE", "DELETE", "DISCOUNT"]


@dataclass
class RequestDomain:
    requesteruser: str
    justification: str
    targettable: str
    target_id: int
    actiontype: Action
    requestpayload: Dict[Any, Any]
    status: Status = "PENDIENTE"
    id: Optional[int] = field(default=None)
    reviewedby: Optional[str] = None
    adminresponse: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    username: str = None
    rol: str = None
    module: str = None


    def create_new_request(self):
        return RequestDomain(
            id = self.id,
            requesteruser = self.requesteruser,
            justification = self.justification,
            targettable = self.targettable,
            target_id = self.target_id,
            actiontype = self.actiontype,
            requestpayload = self.requestpayload,
            status = self.status,
            reviewedby = self.reviewedby,
            adminresponse = self.adminresponse,
            created_at = self.created_at,
            updated_at = self.updated_at,
            username = self.username,
            rol = self.rol,
            module = self.module,
        )

    # Reglas de negocio
    def validar(self, admin_user: str, note: Optional[str]):
        if self.status != "PENDIENTE":
            raise ValueError("Solo solicitudes pendientes pueden ser validadas.")
        self.status = "VALIDADO"
        self.reviewedby = admin_user
        self.adminresponse = note

    def negar(self, admin_user: str, note: Optional[str] = None):
        if self.status != "PENDIENTE":
            raise ValueError("Solo solicitudes pendientes pueden ser negadas.")

        self.status = "NEGADO"
        self.reviewedby = admin_user
        self.adminresponse = note

