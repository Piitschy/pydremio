from dataclasses import dataclass
from typing import Optional, Any, Literal, Union
from uuid import UUID


@dataclass
class DatasetAccelerationRefreshPolicy:
    refreshPeriodMs: int
    gracePeriodMs: int
    method: Literal["FULL", "INCREMENTAL"]
    accelerationNeverExpire: bool
    accelerationNeverRefresh: bool
    refreshField: Optional[str] = None


@dataclass
class StatusMessage:
    level = Literal["INFO", "WARN", "ERROR"]
    message: str


@dataclass
class State:
    status: Literal["good", "bad", "warn"]
    suggestedUserAction: str
    messages: Optional[list[StatusMessage]] = None


@dataclass
class MetadataPolicy:
    authTTLMs: int
    namesRefreshMs: int
    datasetRefreshAfterMs: int
    datasetExpireAfterMs: int
    datasetUpdateMode: Literal["PREFETCH", "PREFETCH_QUERIED", "INLINE"]
    deleteUnavailableDatasets: bool
    autoPromoteDatasets: bool

default_metadata_policy = MetadataPolicy(
    authTTLMs=86400000,
    namesRefreshMs=3600000,
    datasetRefreshAfterMs=3600000,
    datasetExpireAfterMs=3600000,
    datasetUpdateMode="PREFETCH_QUERIED",
    deleteUnavailableDatasets=True,
    autoPromoteDatasets=False
)

@dataclass
class File:
    entityType: Literal["file"]
    id: UUID
    path: list[str]


@dataclass
class Tags:
    tags: list[str]
    version: Union[str, int]


@dataclass
class Wiki:
    text: str
    version: int = 0
    _dataset_id: Union[UUID, None] = None
    _dremio: Any = None

    def __str__(self) -> str:
        return self.text

    def __repr__(self) -> str:
        return self.text

    def commit(self) -> "Wiki":
        return self._dremio.set_wiki(self._dataset_id, self, True)


@dataclass
class JobId:
    id: UUID
