import sys
from cart.api.cart import router as cart_router
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from loguru import logger

logger.remove()
logger.add(sys.stderr, backtrace=True, enqueue=True, diagnose=False)
app = FastAPI()
app.include_router(router=cart_router)

@app.exception_handler(IntegrityError)
async def handler_integrity_error(request: Request, exc: IntegrityError):
    logger.opt(exception=exc).error("CART_DB_Integrity_Error method: {method}", method=request.method)
    return JSONResponse(status_code=500, content={"status": "error", "code":"DB_CONFLICT", "message": "conflict"})

@app.exception_handler(SQLAlchemyError)
async def handler_database_error(request: Request, exc: SQLAlchemyError):
    logger.opt(exception=exc).error("CART_DB_SQLAlchemy_Error method: {method}", method=request.method)
    return JSONResponse(status_code=500, content={"status": "error", "code":"DB_ERROR", "message": "internal_error"})

