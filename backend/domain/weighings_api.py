from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.roles import WRITE
from domain import weighings_service as service
from domain.weighings_schemas import RecordWeighing

router = APIRouter()


@router.get('/weighings')
def list_weighings(user=Depends(actor)):
    with transaction() as conn:
        return service.scan_weighings(conn)


@router.post('/weighings/record')
def record_weighing(data: RecordWeighing, user=Depends(actor)):
    allow(user, WRITE)
    with transaction() as conn:
        output = service.record_weighing(conn, user, data)
        record(conn, user, 'weighings.record')
        return output
