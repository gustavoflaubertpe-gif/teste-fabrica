from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Lida do ambiente ou do arquivo .env. Valor faltando impede a partida."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    banco_url: str = Field(default=...)
    jwt_segredo: str = Field(default=..., min_length=32)


# teste
