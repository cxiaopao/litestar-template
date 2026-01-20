"""Health check controller."""

from litestar import Controller, get


class HealthController(Controller):
    """健康检查控制器."""

    path = "/health"
    tags = ["health"]

    @get()
    async def health_check(self) -> dict[str, str]:
        """健康检查接口."""
        return {"status": "ok"}
