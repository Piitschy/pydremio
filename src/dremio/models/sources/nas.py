from dataclasses import dataclass
from enum import Enum
from typing import Optional

class CtasFormat(Enum):
    ICEBERG = "ICEBERG"
    PARQUET = "PARQUET"

@dataclass
class NASSource:
    path: str
    defaultCtasFormat: Optional[CtasFormat] = CtasFormat.ICEBERG
    isPartitionInferenceEnabled: Optional[bool] = False
