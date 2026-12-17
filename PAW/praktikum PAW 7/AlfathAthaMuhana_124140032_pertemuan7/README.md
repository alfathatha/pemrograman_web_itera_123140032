# REST API Category & Product — Praktikum PAW Pertemuan 7

## Identitas

| Keterangan | Nilai |
| --- | --- |
| Praktikan | Alfath Atha Muhana |
| NIM | 124140032 |
| Mata kuliah | Pemrograman Web (ITERA) |
| Pertemuan | 7 |
| Topik | REST API dengan Pyramid, SQLAlchemy, Marshmallow, dan Alembic |
| Folder | `AlfathAthaMuhana_124140032_pertemuan7` |

Aplikasi adalah REST API sederhana untuk mengelola **Category** dan **Product**, lengkap dengan CRUD, validasi, service layer, migrasi database, dan unit test.

## Deskripsi Relasi Model

```
Category (1) ──── (N) Product
```

- **Category**: `id`, `name` (unique, wajib), `description` (opsional), `created_at`.
- **Product**: `id`, `name` (wajib), `description` (opsional), `price` (> 0, wajib), `stock` (>= 0, default 0), `category_id` (foreign key wajib), `created_at`.

Satu **Category** dapat memiliki banyak **Product**, sedangkan setiap **Product** hanya dapat memiliki satu **Category**. Relasi ini diimplementasikan dengan `ForeignKey("categories.id")` di model `Product` serta `relationship` dua arah di model `Category` dan `Product`.

Sifat relasi:

- Menghapus **Product** tidak memengaruhi **Category**-nya.
- Menghapus **Category** yang masih memiliki **Product** ditolak dengan pesan `Category tidak dapat dihapus karena masih memiliki product` (aturan bisnis pada service layer).
- Membuat atau mengubah **Product** dengan `category_id` yang tidak akan ditemukan server mengembalikan `404`.

## Struktur Proyek

```
.
├── pyramid_catalog/
│   ├── models/          # SQLAlchemy Category, Product, dan Base
│   ├── schemas/         # Validasi & serialisasi Marshmallow
│   ├── services/        # Service layer / logika bisnis
│   ├── views/           # Views Pyramid dan routing REST
│   └── scripts/         # Script inisialisasi & seed database
├── migrations/          # Setup dan versi migrasi Alembic
├── tests/               # Unit test pytest + WebTest
├── products-frontend/   # Aplikasi React (bonus)
├── alembic.ini
├── development.ini
├── .env.example
└── .gitignore
```

## Instalasi

Prasyarat: Python 3.10+ dan Node.js 20+ (untuk frontend bonus).

```bat
cd AlfathAthaMuhana_124140032_pertemuan7
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[test]"
```

Instalasi frontend:

```bat
cd products-frontend
npm install
cd ..
```

## Konfigurasi `.env`

Salin contoh lalu sesuaikan:

```bat
copy .env.example .env
```

Default memakai **SQLite** sehingga file database dibuat otomatis di folder project:

```env
DATABASE_URL=sqlite:///app.sqlite
```

Jika memakai **PostgreSQL**, buat database terlebih dahulu, lalu ubah `.env` menjadi:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/praktikum_paw
```

`DATABASE_URL` dibaca oleh aplikasi dan Alembic. File `.env` sengaja tidak di-commit karena ada di `.gitignore`.

## Migrasi Database Alembic

```bat
alembic upgrade head
```

Perintah lain yang sering dipakai:

```bat
alembic current
alembic history --verbose
alembic downgrade -1
alembic downgrade base
```

Membuat migrasi baru setelah ada perubahan model:

```bat
alembic revision --autogenerate -m "deskripsi perubahan"
alembic upgrade head
```

Setelah migrasi berhasil, bisa mengisi data contoh:

```bat
python -m pyramid_catalog.scripts.initialize_db development.ini --seed
```

Catatan: `initialize_db` hanya menyisipkan data bila tabel `categories` masih kosong.

## Menjalankan Server API

```bat
pserve development.ini
```

Server berjalan di `http://localhost:6543` (prediksi port 6543 pada `development.ini`). Untuk mode reload otomatis:

```bat
pserve development.ini --reload
```

Uji cepat:

```bat
curl http://localhost:6543/health
```

### Daftar Endpoint

| Metode | Endpoint | Fungsi |
| --- | --- | --- |
| GET | `/api/v1/categories` | Semua category |
| POST | `/api/v1/categories` | Buat category |
| GET | `/api/v1/categories/{id}` | Detail category |
| PUT | `/api/v1/categories/{id}` | Update category (partial) |
| DELETE | `/api/v1/categories/{id}` | Hapus category (400 jika masih punya product) |
| GET | `/api/v1/products` | Semua product (opsional `?category_id={id}`) |
| POST | `/api/v1/products` | Buat product |
| GET | `/api/v1/products/{id}` | Detail product |
| PUT | `/api/v1/products/{id}` | Update product (partial) |
| DELETE | `/api/v1/products/{id}` | Hapus product |
| GET | `/health` | Status aplikasi |

Contoh membuat category:

```bat
curl -X POST http://localhost:6543/api/v1/categories ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Elektronik\",\"description\":\"Perangkat elektronik\"}"
```

Contoh membuat product:

```bat
curl -X POST http://localhost:6543/api/v1/products ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Laptop\",\"price\":12500000,\"stock\":3,\"category_id\":1}"
```

Kesalahan validasi mengembalikan `400` dengan field `details`, sedangkan resource yang tidak ada mengembalikan `404`.

## Menjalankan Test

```bat
python -m pytest -q
```

Test memakai WebTest dan SQLite temporary, sehingga tidak menyentuh database dev. Saat ini ada 7 test yang mencakup CRUD category, CRUD product, filter berdasarkan category, validasi data, filter `category_id` yang tidak valid, category tetap ada bila masih punya product, dan endpoint health.

## Menjalankan Frontend React

```bat
cd products-frontend
npm run dev
```

Frontend berjalan di `http://localhost:5173` dan terhubung ke API backend pada `http://localhost:6543/api/v1`. Base URL dapat diubah lewat file `.env` di folder `products-frontend`:

```env
VITE_API_BASE_URL=http://localhost:6543/api/v1
```

Untuk build produksi:

```bat
npm run build
npm run preview
```

## Dokumentasi Tampilan Aplikasi

### Halaman Daftar Product

![Halaman daftar product](image1.png)

### Halaman Tambah Product

![Halaman tambah product](image.png)

## Catatan Git

File berikut sengaja diabaikan oleh Git dan tidak diunggah:

- `venv/`, `.venv/`
- `.env`
- `__pycache__/`
- `node_modules/`
- `dist/`, `.vite/`
- `*.sqlite`, `*.sqlite3`, `*.db`
- `.pytest_cache/`

Folder pengumpulan adalah `AlfathAthaMuhana_124140032_pertemuan7` di dalam repositori praktikum `pemrograman_web_itera_124140032`.