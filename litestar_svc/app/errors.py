from litestar import Response
from litestar.exceptions import HTTPException


def drf_error(detail: str, status_code: int = 400) -> Response:
    return Response(
        media_type="application/json", content={"detail": detail}, status_code=status_code
    )


class NotFound(HTTPException):
    def __init__(self, detail: str = "Not found."):
        super().__init__(status_code=404, detail=detail)


def drf_error(detail: str, status_code: int = 400) -> Response:
    return Response(
        media_type="application/json", content={"detail": detail}, status_code=status_code
    )


class NotFound(HTTPException):
    def __init__(self, detail: str = "Not found."):
        super().__init__(status_code=404, detail=detail)
