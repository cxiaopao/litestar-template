"""Common utilities."""

from datetime import datetime, timezone


def utc_now() -> datetime:
    """获取当前 UTC 时间."""
    return datetime.now(timezone.utc)


def to_camel_case(string: str) -> str:
    """将 snake_case 转换为 camelCase."""
    components = string.split("_")
    return components[0] + "".join(x.title() for x in components[1:])
