import logging
import time
import uuid

from fastapi import Request

logger = logging.getLogger("api")


async def request_middleware(
    request: Request,
    call_next
):

    # =========================
    # 1. Tạo request ID
    # =========================
    request_id = str(uuid.uuid4())

    # =========================
    # 2. Lấy thời gian bắt đầu
    # =========================
    start_time = time.perf_counter()

    # =========================
    # 3. Cho request đi tiếp
    # =========================
    response = await call_next(request)

    # =========================
    # 4. Tính thời gian xử lý
    # =========================
    process_time = time.perf_counter() - start_time

    # =========================
    # 5. Thêm header
    # =========================
    response.headers["X-Request-ID"] = request_id

    response.headers["X-Process-Time"] = str(
        process_time
    )

    # =========================
    # 6. Ghi log
    # =========================
    logger.info(
        f"request_id={request_id} "
        f"method={request.method} "
        f"path={request.url.path} "
        f"status_code={response.status_code} "
        f"process_time={process_time:.6f}"
    )

    return response