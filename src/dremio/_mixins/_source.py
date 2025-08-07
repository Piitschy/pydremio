__all__ = ["_MixinSource"]

from typing import Literal, overload

from dremio.exceptions import DremioError
from dremio.models.dremio_utils import MetadataPolicy, default_metadata_policy

from ..models.sources.mysql import MySQLSource
from ..models.sources.nas import NASSource
from ..models.sources.postgres import PostgreSQLSource

from ..models.dremio_objects import Source
from ..models.inputs import NewSource
from ..models.sources import SourceConfig
from ..models.sources.general import SourceType
from . import BaseClass
from ._catalog import _MixinCatalog
from ..models.utils import cast

class _MixinSource(_MixinCatalog, BaseClass):
    """
    A mixin class for Dremio source objects.
    """

    @overload 
    def create_source(self, name:str, type: Literal[SourceType.MYSQL], config: MySQLSource) -> Source:
        """Create a MySQL source in Dremio."""
        return self.create_source(name, type, config)

    @overload 
    def create_source(self, name:str, type: Literal[SourceType.POSTGRES], config: PostgreSQLSource) -> Source:
        """Create a PostgreSQL source in Dremio."""
        return self.create_source(name, type, config)

    @overload 
    def create_source(self, name: str, type: Literal[SourceType.NAS], config: NASSource) -> Source:
        """Create a NAS source in Dremio."""
        return self.create_source(name, type, config)

    def create_source(self, name: str, type: SourceType, config: SourceConfig, metadata_policy:MetadataPolicy=default_metadata_policy) -> Source:
        """
        Create a new source in Dremio.

        Parameters:
            type (SourceType): The type of the source.
            name (str): The name of the source.
            config (SourceConfig): The configuration for the source.

        Returns:
            Source: The created source object.
        """
        source = NewSource(
            tag="",
            type=type.value,
            name=name,
            config=config, 
            metadataPolicy=metadata_policy,
        )
        try:
            new_source = self.create_catalog_item(source)
            return cast(Source, new_source)
        except DremioError as e:
            if e.status_code == 500:
                e.errorMessage = e.errorMessage + " - Please check the source configuration and ensure that all required fields are provided."
                raise e

