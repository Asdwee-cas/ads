"""配置管理模块"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置"""

    # 应用基本配置
    APP_NAME: str = "Medical Consultation System"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # API配置
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_PREFIX: str = "/api/v1"

    # 数据库配置
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/medical_db"
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "medical_consultation"

    # Redis配置
    REDIS_URL: str = "redis://localhost:6379/0"

    # 模型配置
    MODEL_PATH: str = "./models"
    PRETRAINED_MODEL: str = "bert-base-chinese"
    KNOWLEDGE_GRAPH_DB: str = "medical_kg.db"

    # 数据配置
    DATA_DIR: str = "./data"
    DATASET_PATH: str = "./datasets"

    # 安全配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ENCRYPT_KEY: str = "your-encryption-key"

    # 医疗设备配置
    DEVICE_SYNC_INTERVAL: int = 300  # 秒
    SUPPORTED_DEVICES: list = [
        "smart_watch",
        "blood_pressure_monitor",
        "glucose_meter",
        "thermometer",
        "pulse_oximeter",
    ]

    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./logs/app.log"

    # CORS配置
    ALLOWED_ORIGINS: list = ["*"]
    ALLOWED_CREDENTIALS: bool = True
    ALLOWED_METHODS: list = ["*"]
    ALLOWED_HEADERS: list = ["*"]

    # AI模型参数
    MAX_TOKENS: int = 512
    TEMPERATURE: float = 0.7
    TOP_P: float = 0.9
    TOP_K: int = 50

    class Config:
        env_file = ".env"
        case_sensitive = True


# 全局配置实例
settings = Settings()
