"""FastAPI应用主入口"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config.settings import settings
from src.api import routes
from src.utils.logger import get_logger

logger = get_logger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=settings.ALLOWED_CREDENTIALS,
    allow_methods=settings.ALLOWED_METHODS,
    allow_headers=settings.ALLOWED_HEADERS,
)


# 健康检查端点
@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "version": settings.APP_VERSION}


# 注册路由
app.include_router(routes.consultation_router, prefix=settings.API_PREFIX)
app.include_router(routes.patient_router, prefix=settings.API_PREFIX)
app.include_router(routes.device_router, prefix=settings.API_PREFIX)
app.include_router(routes.analytics_router, prefix=settings.API_PREFIX)


if __name__ == "__main__":
    import uvicorn

    logger.info(f"Starting {settings.APP_NAME}...")
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        log_level=settings.LOG_LEVEL.lower(),
    )
