from dataclasses import dataclass
from datetime import date, datetime, time, timedelta

from app.fakers.fakers import faker
from app.fakers.station import MockStation
from app.schemas.transport import (
    TransportSearchParams,
)
from app.utils.enums import TransportType


@dataclass
class MockTransport:
    uid: str
    transport_type: TransportType
    from_station: MockStation
    to_station: MockStation
    departure_time: time
    duration: timedelta


@dataclass
class MockTransportResponse:
    uid: str
    transport_type: TransportType
    from_station: MockStation
    to_station: MockStation
    departure: datetime
    arrival: datetime


def generate_mock_transport(
    stations: list[MockStation],
    index: int,
) -> MockTransport:
    transport_type = TransportType(
        faker.random_element(elements=[item.value for item in TransportType])
    )

    available_stations = [
        station for station in stations if station.transport_type == transport_type
    ]

    from_station, to_station = faker.random_elements(
        elements=available_stations,
        length=2,
        unique=True,
    )

    departure_time = faker.time_object()
    duration = timedelta(minutes=faker.random_int(min=30, max=600))

    uid = f"{transport_type.value}_{from_station.code}_{to_station.code}_{index}"

    return MockTransport(
        uid=uid,
        transport_type=transport_type,
        from_station=from_station,
        to_station=to_station,
        departure_time=departure_time,
        duration=duration,
    )


def generate_mock_transports(
    stations: list[MockStation],
    count: int = 500,
) -> list[MockTransport]:
    return [generate_mock_transport(stations, index) for index in range(1, count + 1)]


def build_mock_transport(
    transport: MockTransport,
    date: date,
) -> MockTransportResponse:
    departure = datetime.combine(date, transport.departure_time)
    return MockTransportResponse(
        uid=transport.uid,
        transport_type=transport.transport_type,
        from_station=transport.from_station,
        to_station=transport.to_station,
        departure=departure,
        arrival=departure + transport.duration,
    )


def filter_mock_transports(
    transports: list[MockTransport],
    params: TransportSearchParams,
) -> list[MockTransportResponse]:
    return [
        build_mock_transport(transport, date=params.date)
        for transport in transports
        if (
            (
                params.from_location_id is not None
                and transport.from_station.location_id == params.from_location_id
                and transport.to_station.location_id == params.to_location_id
            )
            or (
                params.from_code is not None
                and params.to_code is not None
                and transport.from_station.code == params.from_code.upper()
                and transport.to_station.code == params.to_code.upper()
            )
        )
        and (
            params.transport_types is None
            or transport.transport_type in params.transport_types
        )
    ][params.offset : params.offset + params.limit]


def get_mock_transport(
    transports: list[MockTransport],
    uid: str,
) -> list[MockTransport]:
    return [transport for transport in transports if transport.uid == uid]
