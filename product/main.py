import sys
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from product.api.product import router as product_router
from product.error.error import ProductNotFound
from loguru import logger

logger.remove()
logger.add(sys.stderr, backtrace=True, enqueue=True, diagnose=False)
app = FastAPI()
app.include_router(router=product_router)

INTEGRITY_POSTGRES_CODE = "23505"

@app.exception_handler(ProductNotFound)
async def handler_product_error(request: Request, exc: ProductNotFound):
    logger.info("Product Not Found, method: {method}", method=request.method)
    return JSONResponse(status_code=404, content={"status": "error", "code": exc.code, "message": exc.message})

@app.exception_handler(IntegrityError)
async def handler_integrity_error(request: Request, exc: IntegrityError):
    if exc.orig.sqlstate == INTEGRITY_POSTGRES_CODE:
        logger.info("DB_PRODUCT_Integrity_Error, method: {method}", method=request.method)
        return JSONResponse(status_code=409, content={"status": "error", "code": "PRODUCT_ALREADY_TAKEN", "message": "conflict"})
    logger.opt(exception=exc).error("DB_PRODUCT_Conflict,  method: {method}", method=request.method)
    return JSONResponse(status_code=500, content={"status": "error", "code": "DB_CONFLICT", "message": "integrity_error"})

@app.exception_handler(SQLAlchemyError)
async def handler_database_error(request: Request, exc: SQLAlchemyError):
    logger.opt(exception=exc).error("PRODUCT_DB_SQLAlchemy_Error method: {method}", method=request.method)
    return JSONResponse(status_code=500, content={"status": "error", "code": "DB_ERROR", "message": "internal_error"})
