from dataclasses import dataclass
from datetime import datetime, timedelta

from app.fakers.faker import faker
from app.fakers.station import MockStation
from app.schemas.transport import (
    ThreadParams,
    TransportSearchParams,
)
from app.utils.enums import TransportType


@dataclass
class MockTransport:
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

    departure = faker.date_time_between(
        start_date="-30d",
        end_date="+30d",
    )

    arrival = departure + timedelta(minutes=faker.random_int(min=30, max=600))

    uid = f"{transport_type.value}_{from_station.code}_{to_station.code}_{index}"

    return MockTransport(
        uid=uid,
        transport_type=transport_type,
        from_station=from_station,
        to_station=to_station,
        departure=departure,
        arrival=arrival,
    )


def generate_mock_transports(
    stations: list[MockStation],
    count: int = 500,
) -> list[MockTransport]:
    return [generate_mock_transport(stations, index) for index in range(1, count + 1)]


def filter_mock_transports(
    transports: list[MockTransport],
    params: TransportSearchParams,
) -> list[MockTransport]:
    return [
        transport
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
        and (params.date is None or transport.departure.date() == params.date)
        and (
            params.transport_types is None
            or transport.transport_type in params.transport_types
        )
    ][params.offset : params.offset + params.limit]


def get_mock_transport(
    transports: list[MockTransport],
    uid: str,
    params: ThreadParams,
) -> MockTransport | None:
    return next(
        (
            transport
            for transport in transports
            if transport.uid == uid
            and (params.date is None or transport.departure.date() == params.date)
        ),
        None,
    )
