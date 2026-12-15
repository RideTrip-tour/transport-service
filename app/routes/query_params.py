from typing import Annotated

from fastapi import Path, Query

from app.schemas.constants import MIN_LEN_UID
from app.schemas.transport import (
    NearestSettlementParams,
    NearestStationsParams,
    ThreadParams,
    TransportSearchParams,
)


TransportSearchQuery = Annotated[TransportSearchParams, Query()]
ThreadQuery = Annotated[ThreadParams, Query()]
NearestStationsQuery = Annotated[NearestStationsParams, Query()]
NearestSettlementQuery = Annotated[NearestSettlementParams, Query()]
TransportUid = Annotated[str, Path(min_length=MIN_LEN_UID)]
