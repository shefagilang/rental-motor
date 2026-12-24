"""Aturan bisnis rental motor beserta class error-nya."""
from typing import List, Optional

from models import Motor, MotorInput, StatusMotor
from repository import MotorRepository


class MotorError(Exception):
    """Induk semua error aturan bisnis."""

    status_code = 400


class MotorTidakDitemukan(MotorError):
    status_code = 404


class PlatSudahTerdaftar(MotorError):
    status_code = 409


class MotorSedangDisewa(MotorError):
    status_code = 409


class MotorService:
    def __init__(self, repository: MotorRepository):
        self._repository = repository

    def tambah(self, data: MotorInput) -> Motor:
        self._cek_plat(data.plat)
        return self._repository.create(data)

    def daftar(self) -> List[Motor]:
        return self._repository.find_all()

    def detail(self, motor_id: int) -> Motor:
        motor = self._repository.find_by_id(motor_id)
        if motor is None:
            raise MotorTidakDitemukan(f"Motor dengan id {motor_id} tidak ditemukan")
        return motor

    def ubah(self, motor_id: int, data: MotorInput) -> Motor:
        self.detail(motor_id)  # pastikan motornya ada
        self._cek_plat(data.plat, kecuali_id=motor_id)
        return self._repository.update(motor_id, data)

    def hapus(self, motor_id: int) -> None:
        if self.detail(motor_id).status == StatusMotor.DISEWA:
            raise MotorSedangDisewa("Motor sedang disewa, tidak bisa dihapus")
        self._repository.delete(motor_id)

    def _cek_plat(self, plat: str, kecuali_id: Optional[int] = None) -> None:
        motor = self._repository.find_by_plat(plat)
        if motor and motor.id != kecuali_id:
            raise PlatSudahTerdaftar(f"Plat {plat} sudah terdaftar")
