"""日志工具"""

import logging
from loguru import logger
from src.config.settings import settings


def get_logger(name: str) -> logger:
    """获取日志记录器

    Args:
        name: 日志记录器名称

    Returns:
        logger: 配置好的日志记录器
    """
    logger.add(
        settings.LOG_FILE,
        level=settings.LOG_LEVEL,
        format="{time} | {level} | {name}:{function}:{line} | {message}",
        rotation="500 MB",
        retention="10 days",
    )
    return logger
