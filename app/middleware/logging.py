"""Logging configuration using structlog."""

from litestar.plugins.structlog import StructlogConfig, StructlogPlugin
from litestar.middleware.logging import LoggingMiddlewareConfig

structlog_config = StructlogConfig(
    enable_middleware_logging=True,
    middleware_logging_config=LoggingMiddlewareConfig(
        request_log_fields=["method", "path", "query"],
        response_log_fields=["status_code"],
    ),
)

structlog_plugin = StructlogPlugin(config=structlog_config)
