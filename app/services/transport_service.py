from datetime import date as Date

from app.fakers.settlement import (
    MockSettlement,
    get_mock_nearest_settlement,
)
from app.fakers.station import MockStation, filter_mock_nearest_stations
from app.fakers.transport import (
    MockTransport,
    MockTransportResponse,
    build_mock_transport,
    filter_mock_transports,
    get_mock_transport,
)
from app.schemas.transport import (
    NearestSettlementParams,
    NearestStationsParams,
    ThreadParams,
    TransportSearchParams,
)


class FakeTransportService:
    def __init__(
        self,
        transports: list[MockTransport],
        stations: list[MockStation],
        settlements: list[MockSettlement],
    ):
        self.transports = transports
        self.stations = stations
        self.settlements = settlements

    def search(self, params: TransportSearchParams) -> list[MockTransportResponse]:
        return filter_mock_transports(self.transports, params)

    def get_thread(
        self,
        uid: str,
        params: ThreadParams,
    ) -> MockTransportResponse | None:
        transport = get_mock_transport(self.transports, uid)

        if not transport:
            return None

        date = params.date or Date.today()
        return build_mock_transport(transport[0], date)

    def get_nearest_stations(self, params: NearestStationsParams) -> list[MockStation]:
        return filter_mock_nearest_stations(self.stations, params)

    def get_nearest_settlement(
        self, params: NearestSettlementParams
    ) -> MockSettlement | None:
        return get_mock_nearest_settlement(self.settlements, params)

    def get_all(self) -> list[MockTransport]:
        return self.transports

    def get_all_stations(self):
        return self.stations

    def get_all_settlements(self):
        return self.settlements
