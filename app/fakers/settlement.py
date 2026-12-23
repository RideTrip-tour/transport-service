from dataclasses import dataclass

from app.fakers.fakers import faker
from app.fakers.utils import get_nearest_objects
from app.schemas.transport import NearestSettlementParams


@dataclass
class MockSettlement:
    id: int
    title: str
    latitude: float
    longitude: float


def generate_random_location() -> tuple[str, str, str]:
    for _ in range(10):
        location = faker.local_latlng(
            country_code="RU",
            coords_only=False,
        )
        if location is not None:
            latitude, longitude, city, *_ = location
            return latitude, longitude, city
    raise ValueError("Failed to generate random settlement after 10 attempts")


def generate_mock_settlements(
    count: int = 30,
) -> list[MockSettlement]:
    settlements = []

    for settlement_id in range(1, count + 1):
        latitude, longitude, city, *_ = generate_random_location()

        settlements.append(
            MockSettlement(
                id=settlement_id,
                title=city,
                latitude=float(latitude),
                longitude=float(longitude),
            )
        )

    return settlements


def get_mock_nearest_settlement(
    settlements: list[MockSettlement],
    params: NearestSettlementParams,
) -> MockSettlement | None:
    nearest_settlements = get_nearest_objects(
        settlements,
        params.lat,
        params.lng,
        params.distance,
        lambda settlement: (
            settlement.latitude,
            settlement.longitude,
        ),
    )

    return nearest_settlements[0] if nearest_settlements else None
