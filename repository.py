"""Akses database MariaDB. Hanya file ini yang berisi SQL."""
from abc import ABC, abstractmethod
from contextlib import contextmanager
from typing import Iterator, List, Optional

import pymysql
from pymysql.cursors import DictCursor

from models import Motor, MotorInput


class BaseRepository(ABC):
    """Kerangka CRUD: semua repository wajib punya method-method ini."""

    def __init__(self, host: str, user: str, password: str, database: str):
        self._config = {
            "host": host,
            "user": user,
            "password": password,
            "database": database,
            "charset": "utf8mb4",
            "cursorclass": DictCursor,  # baris hasil query berupa dict
        }
        self._buat_tabel()

    @contextmanager
    def _cursor(self) -> Iterator[DictCursor]:
        conn = pymysql.connect(**self._config)
        try:
            with conn.cursor() as cursor:
                yield cursor
            conn.commit()  # dilewati kalau ada error, jadi perubahan batal
        finally:
            conn.close()

    @abstractmethod
    def _buat_tabel(self) -> None: ...

    @abstractmethod
    def create(self, data): ...

    @abstractmethod
    def find_all(self): ...

    @abstractmethod
    def find_by_id(self, item_id: int): ...

    @abstractmethod
    def update(self, item_id: int, data): ...

    @abstractmethod
    def delete(self, item_id: int) -> None: ...


class MotorRepository(BaseRepository):
    """CRUD tabel motor di MariaDB."""

    def _buat_tabel(self) -> None:
        with self._cursor() as cursor:
            cursor.execute(
                """CREATE TABLE IF NOT EXISTS motor (
                    id         INT AUTO_INCREMENT PRIMARY KEY,
                    plat       VARCHAR(15) NOT NULL UNIQUE,
                    merek      VARCHAR(50) NOT NULL,
                    harga_sewa INT         NOT NULL,
                    status     ENUM('tersedia', 'disewa') NOT NULL
                )"""
            )

    def create(self, data: MotorInput) -> Motor:
        with self._cursor() as cursor:
            cursor.execute(
                "INSERT INTO motor (plat, merek, harga_sewa, status) VALUES (%s, %s, %s, %s)",
                (data.plat, data.merek, data.harga_sewa, data.status.value),
            )
            id_baru = cursor.lastrowid
        return Motor(id=id_baru, **data.model_dump())

    def find_all(self) -> List[Motor]:
        with self._cursor() as cursor:
            cursor.execute("SELECT * FROM motor ORDER BY id")
            rows = cursor.fetchall()
        return [Motor(**row) for row in rows]

    def find_by_id(self, item_id: int) -> Optional[Motor]:
        return self._cari_satu("SELECT * FROM motor WHERE id = %s", item_id)

    def find_by_plat(self, plat: str) -> Optional[Motor]:
        return self._cari_satu("SELECT * FROM motor WHERE plat = %s", plat)

    def update(self, item_id: int, data: MotorInput) -> Motor:
        with self._cursor() as cursor:
            cursor.execute(
                "UPDATE motor SET plat = %s, merek = %s, harga_sewa = %s, status = %s WHERE id = %s",
                (data.plat, data.merek, data.harga_sewa, data.status.value, item_id),
            )
        return Motor(id=item_id, **data.model_dump())

    def delete(self, item_id: int) -> None:
        with self._cursor() as cursor:
            cursor.execute("DELETE FROM motor WHERE id = %s", (item_id,))

    def _cari_satu(self, query: str, nilai) -> Optional[Motor]:
        with self._cursor() as cursor:
            cursor.execute(query, (nilai,))
            row = cursor.fetchone()
        return Motor(**row) if row else None
