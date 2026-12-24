"""Endpoint REST: menerima request lalu meneruskannya ke service."""
from typing import List

from fastapi import APIRouter

from models import Motor, MotorInput
from service import MotorService


class MotorController:
    def __init__(self, service: MotorService):
        self._service = service
        self.router = APIRouter(prefix="/motors", tags=["Motor"])
        self._daftarkan_route()

    def _daftarkan_route(self) -> None:
        route = self.router.add_api_route
        route("", self.tambah, methods=["POST"], status_code=201)
        route("", self.daftar, methods=["GET"])
        route("/{motor_id}", self.detail, methods=["GET"])
        route("/{motor_id}", self.ubah, methods=["PUT"])
        route("/{motor_id}", self.hapus, methods=["DELETE"], status_code=204)

    def tambah(self, data: MotorInput) -> Motor:
        return self._service.tambah(data)

    def daftar(self) -> List[Motor]:
        return self._service.daftar()

    def detail(self, motor_id: int) -> Motor:
        return self._service.detail(motor_id)

    def ubah(self, motor_id: int, data: MotorInput) -> Motor:
        return self._service.ubah(motor_id, data)

    def hapus(self, motor_id: int) -> None:
        self._service.hapus(motor_id)
