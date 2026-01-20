"""Base exceptions."""

from litestar.exceptions import HTTPException
from litestar.status_codes import (
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED,
    HTTP_404_NOT_FOUND,
    HTTP_500_INTERNAL_SERVER_ERROR,
)


class AppException(HTTPException):
    """应用基础异常."""

    status_code = HTTP_500_INTERNAL_SERVER_ERROR
    detail = "内部服务器错误"


class NotFoundException(HTTPException):
    """资源未找到异常."""

    status_code = HTTP_404_NOT_FOUND
    detail = "资源未找到"


class ValidationException(HTTPException):
    """数据验证异常."""

    status_code = HTTP_400_BAD_REQUEST
    detail = "数据验证失败"


class UnauthorizedException(HTTPException):
    """未授权异常."""

    status_code = HTTP_401_UNAUTHORIZED
    detail = "未授权访问"
