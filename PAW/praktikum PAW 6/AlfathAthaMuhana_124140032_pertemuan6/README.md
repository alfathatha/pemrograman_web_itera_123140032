# Manajemen Mahasiswa & Matakuliah RESTful API

**Nama Lengkap:** Alfath Atha Muhana  
**NIM:** 124140032  
**Kelas Praktikum:** RB

## Deskripsi

Aplikasi RESTful API berbasis Pyramid untuk mengelola data mahasiswa dan matakuliah. API menyediakan operasi CRUD (Create, Read, Update, Delete), menggunakan SQLAlchemy sebagai ORM, SQLite sebagai database bawaan, dan Alembic untuk migrasi skema.

## Struktur direktori

```text
AlfathAthaMuhana_124140032_pertemuan6/
├── alembic.ini
├── development.ini
├── production.ini
├── setup.py
├── README.md
├── .gitignore
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    │       ├── 20261112_create_mahasiswa_table.py
    │       └── 20261112_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```

## Endpoint API

| Resource | Method | Endpoint | Fungsi |
|---|---|---|---|
| Mahasiswa | GET | `/api/mahasiswa` | Daftar seluruh mahasiswa |
| Mahasiswa | GET | `/api/mahasiswa/{id}` | Detail mahasiswa |
| Mahasiswa | POST | `/api/mahasiswa` | Tambah mahasiswa (`nim`, `nama`, `jurusan`) |
| Mahasiswa | PUT | `/api/mahasiswa/{id}` | Ubah data mahasiswa |
| Mahasiswa | DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa |
| Matakuliah | GET | `/api/matakuliah` | Daftar seluruh matakuliah |
| Matakuliah | GET | `/api/matakuliah/{id}` | Detail matakuliah |
| Matakuliah | POST | `/api/matakuliah` | Tambah matakuliah (`kode_mk`, `nama_mk`, `sks`, `semester`) |
| Matakuliah | PUT | `/api/matakuliah/{id}` | Ubah data matakuliah |
| Matakuliah | DELETE | `/api/matakuliah/{id}` | Hapus matakuliah |

Contoh body POST mahasiswa:

```json
{"nim":"124140032","nama":"Alfath Atha Muhana","jurusan":"Teknik Informatika"}
```

Contoh body POST matakuliah:

```json
{"kode_mk":"IF2110","nama_mk":"Pemrograman Web","sks":3,"semester":3}
```

## Instalasi dan menjalankan server

Jalankan perintah dari folder praktikum ini. Contoh berikut memakai PowerShell Windows.

1. Buat dan aktifkan virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install aplikasi beserta dependensi:

   ```powershell
   python -m pip install --upgrade pip
   pip install -e .
   ```

3. Jalankan migrasi database SQLite:

   ```powershell
   alembic upgrade head
   ```

4. Isi data contoh mahasiswa dan matakuliah:

   ```powershell
   initialize_db development.ini
   ```

5. Jalankan server Pyramid:

   ```powershell
   pserve development.ini
   ```

   Server tersedia di `http://localhost:6543`. Gunakan `production.ini` untuk menjalankan konfigurasi production.

## Menjalankan pengujian

Dengan server masih berjalan, jalankan skrip pengujian cURL lengkap di PowerShell lain:

```powershell
.\test_all_curl.ps1
```

Skrip menguji operasi GET, GET detail, POST, PUT, DELETE, dan pemeriksaan data akhir untuk kedua resource.

![Hasil pengujian CRUD API Mahasiswa](screenshot_curl_mahasiswa.png)

![Hasil pengujian cURL API Matakuliah](screenshot_curl_test.png)

## Isi `.gitignore`

Virtual environment (`venv/`), file database lokal (`*.sqlite`), cache Python (`__pycache__/`, `*.pyc`), dan metadata build Python (`*.egg-info/`) dikecualikan dari repositori.
