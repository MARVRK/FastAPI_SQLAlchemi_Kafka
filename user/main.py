import sys

import jwt
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from loguru import logger
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from user.api.user import router as user_router
from user.error.error import AuthError, NoFieldsToUpdate, UserNotFound, UserIsNotActive

logger.remove()
# diagnose=False: otherwise loguru prints variable values in tracebacks, passwords and tokens included
logger.add(sys.stderr, backtrace=True, diagnose=False, enqueue=True)

app = FastAPI()
app.include_router(router=user_router)

POSTGRES_UNIQUE_VIOLATION = "23505"


@app.exception_handler(UserNotFound)
async def handler_user_not_found(request: Request, exc: UserNotFound):
    logger.info("User_not_found method: {method}, path: {path}", method=request.method, path=request.url.path)
    return JSONResponse(status_code=404, content={"status": "error", "code": exc.code, "message": exc.message})


@app.exception_handler(NoFieldsToUpdate)
async def handler_no_fields_to_update(request: Request, exc: NoFieldsToUpdate):
    logger.info("No_fields_to_update method: {method}, path: {path}", method=request.method, path=request.url.path)
    return JSONResponse(status_code=422, content={"status": "error", "code": exc.code, "message": exc.message})


@app.exception_handler(AuthError)
async def handler_auth_error(request: Request, exc: AuthError):
    logger.info("Auth_error code: {code}, method: {method}, path: {path}",
                code=exc.code, method=request.method, path=request.url.path)
    return JSONResponse(status_code=401, content={"status": "error", "code": exc.code, "message": exc.message})

@app.exception_handler(UserIsNotActive)
async def handler_is_valid_error(request: Request, exc: UserIsNotActive):
    logger.info("Auth_error code: {code}, method: {method}, path: {path}",
                code=exc.code, method=request.method, path=request.url.path)
    return JSONResponse(status_code=403, content={"status": "error", "code": exc.code, "message": exc.message})


@app.exception_handler(jwt.ExpiredSignatureError)
async def handler_token_expired(request: Request, exc: jwt.ExpiredSignatureError):
    logger.info("Access_token_expired method: {method}, path: {path}", method=request.method, path=request.url.path)
    return JSONResponse(status_code=401, content={"status": "error", "code": "ACCESS_TOKEN_EXPIRED",
                                                  "message": "Access token expired"})


@app.exception_handler(jwt.InvalidTokenError)
async def handler_invalid_token(request: Request, exc: jwt.InvalidTokenError):
    logger.info("Invalid_access_token method: {method}, path: {path}", method=request.method, path=request.url.path)
    return JSONResponse(status_code=401, content={"status": "error", "code": "INVALID_ACCESS_TOKEN",
                                                  "message": "Invalid access token"})


@app.exception_handler(IntegrityError)
async def handler_integrity_error(request: Request, exc: IntegrityError):
    # email is the only unique value that comes from the client
    if exc.orig.sqlstate == POSTGRES_UNIQUE_VIOLATION:
        logger.info("Email_already_taken method: {method}, path: {path}", method=request.method, path=request.url.path)
        return JSONResponse(status_code=409, content={"status": "error", "code": "EMAIL_ALREADY_TAKEN",
                                                      "message": "User with this email already exists"})
    logger.opt(exception=exc).error("USER_DB_Integrity_Error method: {method}, path: {path}",
                                    method=request.method, path=request.url.path)
    return JSONResponse(status_code=500, content={"status": "error", "code": "DB_CONFLICT",
                                                  "message": "Internal error, try again later"})


@app.exception_handler(SQLAlchemyError)
async def handler_database_error(request: Request, exc: SQLAlchemyError):
    logger.opt(exception=exc).error("USER_DB_SQLAlchemy_Error method: {method}, path: {path}",
                                    method=request.method, path=request.url.path)
    return JSONResponse(status_code=500, content={"status": "error", "code": "DB_ERROR",
                                                  "message": "Internal error, try again later"})
