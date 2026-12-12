from dataclasses import dataclass

from app.fakers.faker import faker
from app.fakers.utils import get_nearest_objects
from app.schemas.transport import NearestSettlementParams


@dataclass
class MockSettlement:
    id: int
    title: str
    latitude: float
    longitude: float


def generate_mock_settlements(
    count: int = 30,
) -> list[MockSettlement]:

    return [
        MockSettlement(
            id=settlement_id,
            title=faker.unique.city(),
            latitude=float(faker.latitude()),
            longitude=float(faker.longitude()),
        )
        for settlement_id in range(1, count + 1)
    ]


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
