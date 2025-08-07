from dataclasses import dataclass
from typing import Optional, List


@dataclass
class PropertyList:
    name: str
    value: str


@dataclass
class PostgreSQLSource:
    hostname: str
    port: int
    databaseName: str
    username: str
    password: str
    authenticationType: str
    fetchSize: Optional[int] = 200
    useSsl: Optional[bool] = False
    encryptionValidationMode: Optional[bool] = False
    maxIdleConns: Optional[int] = 8
    idleTimeSec: Optional[int] = 60
    queryTimeoutSec: Optional[int] = 0
    propertyList: Optional[List[PropertyList]] = None
