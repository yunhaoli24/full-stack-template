# pragma: exclude file
"""Module containing FastAPI instance related functions and classes."""

import json
import inspect
import logging
import traceback
from datetime import datetime
from contextlib import asynccontextmanager
import shutil
import ray
import tempfile
import pytz
from loguru import logger
from fastapi import FastAPI
from starlette import status
from fastapi.exceptions import RequestValidationError
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.exceptions import HTTPException
from starlette.concurrency import iterate_in_threadpool
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.cors import CORSMiddleware
from app import __version__
from app.core import context, settings
from app.routers import router


class InterceptHandler(logging.Handler):
    def emit(self, record: logging.LogRecord) -> None:
        # Get corresponding Loguru level if it exists.
        level: str | int
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        # Find caller from where originated the logged message.
        frame, depth = inspect.currentframe(), 0
        while frame and (depth == 0 or frame.f_code.co_filename == logging.__file__):
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )


logging.basicConfig(
    level=logging.DEBUG if settings.DEBUG else logging.INFO,
    handlers=[InterceptHandler()],
    force=True,
)
logging.getLogger().handlers = [InterceptHandler()]


def create_application() -> FastAPI:
    """
    Create a FastAPI instance.

    Returns
    -------
        object of FastAPI: the fastapi application instance.

    """

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        logger.info("Starting up ...")
        settings.WORK_DIR = tempfile.mkdtemp()
        context.init_context()
        ray.init(
            log_to_driver=True,
            logging_format='"%(asctime)s - %(levelname)s - %(name)s:%(lineno)d - %(message)s"',
            # logging_config=ray.LoggingConfig(encoding="TEXT", log_level="INFO")
        )

        yield

        logger.info("Shutting down ...")
        ray.shutdown()
        shutil.rmtree(settings.WORK_DIR)

    application = FastAPI(
        title=settings.PROJECT_NAME,
        debug=settings.DEBUG,
        version=__version__,
        openapi_url=f"{settings.API_STR}/openapi.json",
        lifespan=lifespan,
    )

    @application.exception_handler(HTTPException)
    async def http_exception_handler(request, exc):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "status": exc.status_code,
                "message": exc.detail,
                "is_middleware_error": True,
            },
        )

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc):
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": 500,
                "message": f"RequestValidationError: {exc}",
                "is_middleware_error": True,
            },
        )

    async def log_response(request: Request, call_next):
        try:
            response = await call_next(request)
        except Exception as exc:
            traceback.print_exc()
            return JSONResponse(  # pragma: no cover
                status_code=status.HTTP_200_OK,
                content={
                    "status": 500,
                    "message": f"{type(exc).__name__!s}: {exc}",
                    "timestamp": pytz.timezone("Asia/Shanghai")
                    .localize(datetime.now())
                    .strftime("%Y-%m-%d %H:%M:%S"),
                },
            )

        content_type = response.headers.get("content-type", "").lower()
        binary_content_types = [
            "application/octet-stream",
            "application/pdf",
            "image/png",
            "image/jpeg",
            "text/plain",
        ]
        if any(ct in content_type for ct in binary_content_types):
            return response

        if (
            not request.url.path.startswith("/api")
            or request.url.path.endswith("access-token")
            or request.url.path in settings.BACKEND_NO_UNIFORM_RETURN
            or b"text/event-stream; charset=utf-8" in response.raw_headers[0]
            or b"text/html; charset=utf-8" in response.raw_headers[1]
        ):
            return response

        response_body = [chunk async for chunk in response.body_iterator]
        response.body_iterator = iterate_in_threadpool(iter(response_body))
        response_body = json.loads(response_body[0].decode())
        if isinstance(response_body, dict) and response_body.get(
            "is_middleware_error", False
        ):
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={
                    "status": response_body["status"],
                    "message": response_body["message"],
                    "timestamp": pytz.timezone("Asia/Shanghai")
                    .localize(datetime.now())
                    .strftime("%Y-%m-%d %H:%M:%S"),
                },
            )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": response.status_code,
                "message": "Success",
                "timestamp": pytz.timezone("Asia/Shanghai")
                .localize(datetime.now())
                .strftime("%Y-%m-%d %H:%M:%S"),
                "data": response_body,
            },
        )

    application.include_router(router, prefix=settings.API_STR)

    application.add_middleware(BaseHTTPMiddleware, dispatch=log_response)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return application
