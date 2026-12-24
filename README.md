# API Rental Motor

CRUD data motor rental berbasis REST API, dibuat dengan Python (OOP), FastAPI, dan MariaDB. Diuji lewat Postman.

## Cara menjalankan (Debian)

```bash
sudo apt install mariadb-server python3-venv
sudo mariadb < setup.sql
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Tabel `motor` dibuat otomatis saat aplikasi pertama kali jalan.

## Pengujian dengan Postman

1. Masuk ke akun Postman (gratis), lalu klik **Import**.
2. Pilih file `rental-motor.postman_collection.json`.
3. Jalankan request 1 sampai 5 secara berurutan.

Dokumentasi otomatis juga tersedia di http://127.0.0.1:8000/docs.

## Endpoint

| Method | URL | Fungsi | Status |
|---|---|---|---|
| POST | /motors | Tambah motor | 201 / 409 / 422 |
| GET | /motors | Lihat semua motor | 200 |
| GET | /motors/{motor_id} | Lihat satu motor | 200 / 404 |
| PUT | /motors/{motor_id} | Ubah motor | 200 / 404 / 409 / 422 |
| DELETE | /motors/{motor_id} | Hapus motor | 204 / 404 / 409 |

## Aturan

- Plat motor tidak boleh dobel.
- Motor berstatus `disewa` tidak bisa dihapus.
- Harga sewa harus lebih dari 0.

## Struktur

| File | Isi |
|---|---|
| `models.py` | Class data `MotorInput` dan `Motor` |
| `repository.py` | `BaseRepository` dan `MotorRepository` (query SQL) |
| `service.py` | `MotorService` (aturan bisnis) dan class error |
| `controller.py` | `MotorController` (endpoint REST) |
| `main.py` | Merakit semua class menjadi aplikasi |
| `setup.sql` | Membuat database dan user MariaDB |

## Penerapan OOP

- **Abstraction**: `BaseRepository` (ABC) menetapkan method CRUD yang wajib ada.
- **Inheritance**: `MotorRepository` turunan `BaseRepository`, `Motor` turunan `MotorInput`, dan class error turunan `MotorError`.
- **Encapsulation**: atribut seperti `_repository` dan `_config` diawali `_`, tanda hanya dipakai di dalam class.
- **Polymorphism**: satu handler `MotorError` menangani semua turunannya, masing-masing dengan `status_code` sendiri.
