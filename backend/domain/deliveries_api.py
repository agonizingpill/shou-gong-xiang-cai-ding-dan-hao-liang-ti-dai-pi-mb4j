from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.records import scan
from domain import deliveries_service as service
from domain.deliveries_model import deliveries
from domain.deliveries_schemas import Deliver

router = APIRouter()


@router.get('/deliveries')
def list_deliveries(user=Depends(actor)):
    with transaction() as conn:
        return scan(conn, deliveries)


@router.post('/deliveries/deliver')
def deliver(data: Deliver, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.deliver(conn, user, data)
        record(conn, user, 'deliveries.deliver')
        return output
