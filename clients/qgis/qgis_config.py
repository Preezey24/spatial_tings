from pathlib import Path

from pydantic import DirectoryPath, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class QgisConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().with_name(".env"),
        env_prefix="QGIS_",
        extra="ignore",
        frozen=True,
    )

    prefix_path: DirectoryPath

    @field_validator("prefix_path")
    @classmethod
    def require_absolute_path(cls, path: Path) -> Path:
        if not path.is_absolute():
            raise ValueError("QGIS_PREFIX_PATH must be absolute")
        return path
