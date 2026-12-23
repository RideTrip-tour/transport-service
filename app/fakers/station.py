from dataclasses import dataclass

from app.fakers.fakers import faker
from app.fakers.settlement import MockSettlement
from app.fakers.utils import get_nearest_objects
from app.schemas.transport import NearestStationsParams
from app.utils.enums import TransportType


@dataclass
class MockStation:
    id: int
    title: str
    code: str
    location_id: int
    transport_type: TransportType
    latitude: float
    longitude: float


def generate_mock_stations(
    settlements: list[MockSettlement],
) -> list[MockStation]:
    return [
        MockStation(
            id=station_id,
            title=f"{settlement.title} {faker.random_element(elements=['Центральная', 'Главная', 'Северная'])}",
            code=faker.unique.lexify(text="???").upper(),
            location_id=settlement.id,
            transport_type=transport_type,
            latitude=settlement.latitude,
            longitude=settlement.longitude,
        )
        for station_id, (settlement, transport_type) in enumerate(
            (
                (settlement, transport_type)
                for settlement in settlements
                for transport_type in TransportType
            ),
            start=1,
        )
    ]


def filter_mock_nearest_stations(
    stations: list[MockStation],
    params: NearestStationsParams,
) -> list[MockStation]:
    filtered_stations = [
        station
        for station in stations
        if (
            params.transport_types is None
            or station.transport_type in params.transport_types
        )
    ]

    return get_nearest_objects(
        filtered_stations,
        params.lat,
        params.lng,
        params.distance,
        lambda station: (station.latitude, station.longitude),
    )
