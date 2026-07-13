from typing import Annotated, List
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode


class Settings(BaseSettings):
    """We are going to specify all the variables in .env file and what their corresponding types are here.
    This will help us to validate the variables and their types when we load them from the .env file.

    we have to mention all the variables used in the .env file here otherwise config will tell us that the variable
    is not specified in the configuration.
    """

    API_PREFIX: str = "/api"
    DEBUG: bool = False

    DATABASE_URL: str

    ALLOWED_ORIGINS: Annotated[List[str], NoDecode] = Field(default_factory=list)

    OPENAI_API_KEY: str
    OPENAI_MODEL_NAME: str = "gpt-4.1-mini"
    OPENAI_TEMPERATURE: float = 0.8
    OPENAI_MAX_TOKENS: int = 1800

    @field_validator("ALLOWED_ORIGINS", mode="before")
    @classmethod
    def parse_allowed_origins(cls, v: str | List[str]) -> List[str]:
        """Parse the ALLOWED_ORIGINS variable from a comma-separated string to a list of strings,
        because the .env file does not support list of strings, we have to specify the list of strings as a comma-separated string.
        """
        if isinstance(v, list):
            return v
        return [origin.strip() for origin in v.split(",") if origin.strip()]

    # this tells python how to correctly load the .env file and what encoding to use when reading the file.
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# when we instantiate the Settings class, it will automatically read the .env file and validate the variables and their types.
settings = Settings()
