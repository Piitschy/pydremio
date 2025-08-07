from dataclasses import dataclass
from typing import Literal, Optional, List

@dataclass
class PropertyList:
    name: str
    value: str

@dataclass
class MySQLSource:
    """ Represents a MySQL source configuration for Dremio. [Source: Dremio Documentation](https://docs.dremio.com/current/reference/api/catalog/source/container-source-config#mysql)

    Attributes:
        hostname (str): Name of the host to use to connect to the mySQL source. Example: rdbms-linux-20221031.c.dremio-4321.internal
        port (int): Port to use with the specified hostname to connect to the mySQL source. Default is 3306.
        username (str): Username for authentication. Required for authenticationType MASTER.
        password (str): The password in plaintext or as the reference for the password in Azure Key Vault, AWS Secrets Manager, or HashiCorp Vault. Required for authenticationType MASTER.
        authenticationType (str): Type of authentication for Dremio to use to connect to the source. Options are ANONYMOUS or MASTER. 
        fetchSize (Optional[int]): Number of records to fetch at one time. Default is 200. If set to 0, Dremio automatically decides how many records to fetch.
        netWriteTimeout (Optional[int]): Length of time, in seconds, before an idle connection is eligible to be closed. Default is 60.
        maxIdleConns (Optional[int]): Maximum number of connections that can be idle at any given time. Default is 8.
        idleTimeSec (Optional[int]): Maximum time that a connection can remain idle before Dremio terminates it, in seconds. Default is 60.
        propertyList (Optional[list[PropertyList]]): Connection properties for the source. Each object in the propertyList includes the name of the property and the corresponding value to use for the property.
        queryTimeoutSec (Optional[int]): Maximum time to allow for query execution, in seconds. When the query timeout expires, the connection returns to an idle state. Default is 0.
    """
    hostname: str
    username: str
    password: str
    authenticationType: Literal["MASTER","ANONYMOUS"] = "MASTER"
    port: Optional[int] = 3306
    fetchSize: Optional[int] = 60
    netWriteTimeout: Optional[int] = 60
    maxIdleConns: Optional[int] = 8
    idleTimeSec: Optional[int] = 60
    propertyList: Optional[List[PropertyList]] = None
    queryTimeoutSec: Optional[int] = 0

