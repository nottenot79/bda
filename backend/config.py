import yaml
from pathlib import Path
from pydantic import BaseModel
from typing import Optional


class PostgresConfig(BaseModel):
    host: str
    port: int
    username: str
    password: str
    name: str

    @property
    def url(self) -> str:
        return f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/{self.name}"


class MongoDBConfig(BaseModel):
    host: str
    port: int
    database: str
    username: Optional[str] = ""
    password: Optional[str] = ""

    @property
    def url(self) -> str:
        if self.username and self.password:
            return f"mongodb://{self.username}:{self.password}@{self.host}:{self.port}"
        return f"mongodb://{self.host}:{self.port}"


class DatabaseConfig(BaseModel):
    postgres: PostgresConfig


class AppConfig(BaseModel):
    host: str
    port: int


class ThreadingConfig(BaseModel):
    max_workers: int


class Config(BaseModel):
    database: DatabaseConfig
    mongodb: MongoDBConfig
    app: AppConfig
    threading: ThreadingConfig


def load_config(config_path: str = "config.yaml") -> Config:
    path = Path(config_path)
    if not path.exists():
        path = Path(__file__).parent.parent / "config.yaml"
    
    with open(path, "r") as f:
        data = yaml.safe_load(f)
    
    return Config(**data)


config = load_config()
