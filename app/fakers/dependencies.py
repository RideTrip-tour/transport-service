from typing import Annotated

from fastapi import Depends, Request

from app.fakers.settlement import MockSettlement
from app.fakers.station import MockStation
from app.fakers.transport import MockTransport


def get_mock_settlements(request: Request) -> list[MockSettlement]:
    return request.app.state.mock_settlements


def get_mock_stations(request: Request) -> list[MockStation]:
    return request.app.state.mock_stations


def get_mock_transports(request: Request) -> list[MockTransport]:
    return request.app.state.mock_transports


MockSettlements = Annotated[
    list[MockSettlement],
    Depends(get_mock_settlements),
]

MockStations = Annotated[
    list[MockStation],
    Depends(get_mock_stations),
]

MockTransports = Annotated[
    list[MockTransport],
    Depends(get_mock_transports),
]
