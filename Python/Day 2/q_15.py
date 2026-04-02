import time
from fastapi import Request

async def logging_middleware(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = int((time.time() - start) * 1000)

    with open("api_logs.txt", "a") as f:
        f.write(
            f"{time.strftime('%Y-%m-%d %H:%M:%S')} | "
            f"{request.method} {request.url.path} | "
            f"Status: {response.status_code} | "
            f"Time: {duration}ms\n"
        )

    return response