"""Titik masuk aplikasi: merakit repository -> service -> controller."""
import os

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from controller import MotorController
from repository import MotorRepository
from service import MotorError, MotorService

app = FastAPI(title="API Rental Motor")

# Nilai default sama dengan setup.sql, bisa diganti lewat environment variable
repository = MotorRepository(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "rental"),
    password=os.getenv("DB_PASSWORD", "rental123"),
    database=os.getenv("DB_NAME", "rental_motor"),
)
service = MotorService(repository)
app.include_router(MotorController(service).router)


@app.exception_handler(MotorError)
def tangani_error(request: Request, error: MotorError) -> JSONResponse:
    # Satu handler untuk semua turunan MotorError
    return JSONResponse(status_code=error.status_code, content={"detail": str(error)})
