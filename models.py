"""Class data (model) motor."""
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class StatusMotor(str, Enum):
    TERSEDIA = "tersedia"
    DISEWA = "disewa"


class MotorInput(BaseModel):
    """Data yang dikirim client saat menambah atau mengubah motor."""

    model_config = ConfigDict(str_strip_whitespace=True)

    plat: str = Field(min_length=3, max_length=15, examples=["AB 1234 XY"])
    merek: str = Field(min_length=1, max_length=50, examples=["Honda Vario 160"])
    harga_sewa: int = Field(gt=0, le=10_000_000, examples=[75000])  # per hari (Rp)
    status: StatusMotor = StatusMotor.TERSEDIA

    @field_validator("plat")
    @classmethod
    def seragamkan_plat(cls, nilai: str) -> str:
        return nilai.upper()


class Motor(MotorInput):
    """Motor yang sudah tersimpan (punya id). Turunan dari MotorInput."""

    id: int
