import logging

from fastapi import APIRouter

from app.utils.enums import CodingSystem, TransportType

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/api/references", tags=["References"])


@router.get("/references/transport-types")
async def get_transport_types():
    """Возвращает список доступных типов транспорта."""
    return [{"value": transport_type.value} for transport_type in TransportType]


@router.get("/references/station-types")
async def get_station_types():
    """Возвращает список доступных типов станций. (Совпадает с типами транспорта)"""
    return [{"value": transport_type.value} for transport_type in TransportType]


@router.get("/references/systems")
async def get_coding_systems():
    """Возвращает список доступных систем кодирования."""
    return [{"value": system.value} for system in CodingSystem]
