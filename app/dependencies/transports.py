from functools import lru_cache
from typing import Annotated

from fastapi import Depends

from app.fakers.settlement import generate_mock_settlements
from app.fakers.station import generate_mock_stations
from app.fakers.transport import generate_mock_transports

from app.services.transport_service import TransportService
from app.clients.client import GatewayClient


def get_gateway_client() -> GatewayClient:
    return GatewayClient()


@lru_cache
def get_transport_service() -> TransportService:
    settlements = generate_mock_settlements()
    stations = generate_mock_stations(settlements)
    return TransportService(
        transports=generate_mock_transports(stations),
        stations=stations,
        settlements=settlements,
    )


TransportServiceDep = Annotated[
    TransportService,
    Depends(get_transport_service),
]
