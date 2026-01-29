from loguru import logger

logger.add(
    "backend.log",
    rotation="1 MB",
    level="INFO",
    format="{time} | {level} | {message}"
)
