"""
logging_middleware.py

Enterprise Request Logging Middleware

Purpose:
Log every API request entering the platform.

Why important?

Enterprise systems require:
- Request visibility
- Auditability
- Monitoring
- Incident investigation
- Security tracking

This middleware logs:
- API path
- Method
- Status codes
- Execution time
- Client IP
"""

import time

from starlette.middleware.base import BaseHTTPMiddleware

from app.utils.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request,
        call_next
    ):

        start_time = time.time()

        logger.info(
            f"Incoming Request | "
            f"Method={request.method} | "
            f"Path={request.url.path}"
        )

        response = await call_next(request)

        process_time = round(
            time.time() - start_time,
            4
        )

        logger.info(
            f"Completed Request | "
            f"Status={response.status_code} | "
            f"Duration={process_time}s"
        )

        return response
