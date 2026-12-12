import logging
from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query, status

from app.fakers.dependencies import (
    MockSettlements,
    MockStations,
    MockTransports,
)
from app.fakers.settlement import get_mock_nearest_settlement
from app.fakers.station import filter_mock_nearest_stations
from app.fakers.transport import filter_mock_transports, get_mock_transport
from app.schemas.constants import MIN_LEN_UID
from app.schemas.transport import (
    NearestSettlementParams,
    NearestStationsParams,
    ThreadParams,
    TransportSearchParams,
)

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/api/transport", tags=["Transport"])


def raise_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Значение не найдено.",
    )


@router.get("/search")
async def search_transport(
    transports: MockTransports, params: Annotated[TransportSearchParams, Query()]
):
    """Поиск доступных вариантов транспорта по маршруту и дате.

    Передать обязательную дату поездки в `date`.
    Маршрут можно задать либо двумя идентификаторами `from_location_id` и `to_location_id`,
    либо двумя кодами станций `from_code` и `to_code`.
    Параметр `transport_types` необязателен и позволяет отфильтровать результаты по типам транспорта.
    Параметры `limit` и `offset` управляют постраничной выдачей.

    Возвращает список подходящих мок-вариантов транспорта. Если результат не
    найден, возвращается пустой список.
    """
    return filter_mock_transports(transports, params)


# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.get("/schedule")
# async def get_schedule(
#     transports: MockTransports,
#     params: Annotated[ScheduleParams, Query()]):
#     return filter_mock_schedule(transports, params)


@router.get("/thread/{uid}")
async def get_thread(
    transports: MockTransports,
    uid: Annotated[str, Path(min_length=MIN_LEN_UID)],
    params: Annotated[ThreadParams, Query()],
):
    """Получение подробной информации о рейсе или маршруте по `uid`.

    Передать идентификатор рейса `uid` в параметр пути.
    Необязательный параметр `date` ограничивает поиск рейса указанной датой отправления.

    При совпадении возвращает найденный вариант транспорта. Если рейс не
    найден, возвращает ответ `404` с сообщением «Значение не найдено».
    """
    return get_mock_transport(transports, uid, params) or raise_not_found()


@router.get("/nearest-stations")
async def get_nearest_stations(
    stations: MockStations,
    params: Annotated[NearestStationsParams, Query()],
):
    """Поиск ближайших транспортных станций по координатам.

    Передать обязательные координаты точки поиска `lat` и `lng`, а также
    радиус поиска `distance` в метрах.
    Необязательный параметр `transport_types` позволяет оставить станции только нужных типов.

    Возвращает список ближайших мок-станций внутри указанного радиуса.
    """
    return filter_mock_nearest_stations(stations, params)


@router.get("/nearest-settlement")
async def get_nearest_settlement(
    settlements: MockSettlements,
    params: Annotated[NearestSettlementParams, Query()],
):
    """Поиск ближайшего населенного пункта по координатам.

    Передайте обязательные широту `lat`, долготу `lng` и радиус поиска
    `distance` в метрах.

    Возвращает ближайший мок-населенный пункт внутри указанного радиуса.
    Если подходящий пункт не найден, возвращает ответ `404` с сообщением
    «Значение не найдено».
    """
    return get_mock_nearest_settlement(settlements, params) or raise_not_found()


# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.get("/carrier/{code}")
# async def get_carrier(
#     code: Annotated[str, Path(min_length=1)],
#     params: Annotated[CarrierParams, Query()],
# ):
#     raise_not_found()


# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.get("/stations")
# async def get_stations(
#     params: Annotated[StationsParams, Query()],
# ):
#     raise_not_found()

# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.get("/filters")
# async def get_transport_filters():
#     raise_not_found()


@router.get("/copyright")
async def get_copyright():
    """Получение информации об авторских правах и атрибуции данных.

    Параметры запроса не требуются.
    Возвращает пустой объект `{}`, поскольку структура пока не описана в документаци.
    """
    return {}
