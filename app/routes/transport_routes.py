import logging

from fastapi import APIRouter, HTTPException, status

from app.dependencies.transports import TransportServiceDep
from app.routes.query_params import (
    NearestSettlementQuery,
    NearestStationsQuery,
    ThreadQuery,
    TransportSearchQuery,
    TransportUid,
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
    service: TransportServiceDep,
    params: TransportSearchQuery,
):
    """Поиск доступных вариантов транспорта по маршруту и дате.

    Передать обязательную дату поездки в `date`.
    Маршрут можно задать либо двумя идентификаторами `from_location_id`
    и `to_location_id`, либо двумя кодами станций `from_code` и `to_code`.
    Параметр `transport_types` необязателен и позволяет отфильтровать
    результаты по типам транспорта.
    Параметры `limit` и `offset` управляют постраничной выдачей.

    Возвращает список подходящих вариантов транспорта.
    Если результат не найден, возвращается пустой список.
    """
    return service.search(params)


# DEPRECATED: Удалена из документации. Спринт 09-14.12.2026
# @router.get("/schedule")
# async def get_schedule(
#     transports: MockTransports,
#     params: Annotated[ScheduleParams, Query()]):
#     return filter_mock_schedule(transports, params)


@router.get("/thread/{uid}")
async def get_thread(
    uid: TransportUid,
    service: TransportServiceDep,
    params: ThreadQuery,
):
    """Получение подробной информации о рейсе или маршруте по `uid`.

    Передать идентификатор рейса `uid` в параметр пути.
    Необязательный параметр `date` ограничивает поиск рейса указанной датой отправления.

    При совпадении возвращает найденный вариант транспорта.
    Если рейс не найден, возвращает ответ `404`.
    """
    return service.get_thread(uid, params) or raise_not_found()


@router.get("/nearest-stations")
async def get_nearest_stations(
    service: TransportServiceDep,
    params: NearestStationsQuery,
):
    """Поиск ближайших транспортных станций по координатам.

    Передать обязательные координаты точки поиска `lat` и `lng`,
    а также радиус поиска `distance` в метрах.
    Необязательный параметр `transport_types` позволяет фильтровать станции
    по типам транспорта.

    Возвращает список ближайших транспортных станций.
    """
    return service.get_nearest_stations(params)


@router.get("/nearest-settlement")
async def get_nearest_settlement(
    service: TransportServiceDep,
    params: NearestSettlementQuery,
):
    """Поиск ближайшего населённого пункта по координатам.

    Передать обязательные широту `lat`, долготу `lng` и радиус поиска
    `distance` в метрах.

    Возвращает ближайший населённый пункт.
    Если подходящий пункт не найден, возвращает ответ `404`.
    """
    return service.get_nearest_settlement(params) or raise_not_found()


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
    """Получение информации об авторских правах и атрибуции данных."""
    return {}


@router.get("/all")
async def get_all_transports(
    service: TransportServiceDep,
):
    """Получение всех сгенерированных моковых транспортов.

    Временный endpoint для отладки.
    """
    return service.get_all()


@router.get("/stations")
async def get_all_stations(
    service: TransportServiceDep,
):
    """Получение списка всех транспортных станций.

    Временный endpoint для отладки.
    """
    return service.get_all_stations()


@router.get("/settlements")
async def get_all_settlements(
    service: TransportServiceDep,
):
    """Получение списка всех населённых пунктов.

    Временный endpoint для отладки.
    """
    return service.get_all_settlements()
