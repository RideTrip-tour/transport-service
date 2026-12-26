import logging

from fastapi import APIRouter, HTTPException, status

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/api/admin/transport", tags=["Admin Transport"])


def raise_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Путь не найден.",
    )


# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.post("/stations/sync")
# async def sync_stations():
#     raise_not_found()


# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.get("/stations/sync/status")
# async def get_stations_sync_status():
#     raise_not_found()
