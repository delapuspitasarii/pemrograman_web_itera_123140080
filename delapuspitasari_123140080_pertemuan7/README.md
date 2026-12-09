# Library Management REST API — Pertemuan 7

RESTful API manajemen perpustakaan (Kategori & Buku) yang dibangun menggunakan framework **Pyramid**, **SQLAlchemy**, **Alembic**, **PostgreSQL**, dan validasi skema **Marshmallow**.

- **Nama:** Dela Puspita Sari
- **NIM:** 123140080
- **Mata Kuliah:** Pemrograman Web — Pertemuan 7 (Backend REST API dengan Python Pyramid)

---

## Fitur Utama

- **Arsitektur Modular:** Pemisahan layer antara `models`, `schemas`, `services`, `views`, dan `routes`.
- **Relasi Database One-to-Many:** Setiap buku (`books`) terhubung ke satu kategori (`categories`) dengan integritas referensial.
- **Validasi Input & Error Handling:** Validasi tipe data, panjang karakter, keunikan nama/ISBN, dan keberadaan `category_id` menggunakan Marshmallow dengan respons JSON terstruktur (`200`, `201`, `204`, `400`, `404`).
- **CORS Support:** Middleware CORS aktif untuk integrasi dengan aplikasi frontend.
- **Database Migration & Seeding:** Manajemen skema menggunakan Alembic serta script `initialize_library_api_db` untuk data awal.
- **Automated Testing:** Unit dan integration testing menggunakan `pytest` dan `WebTest`.

---

## Relasi Database (SQLAlchemy Models)

Aplikasi ini menggunakan relasi **One-to-Many** antara dua entitas utama:

- **`Category` (`categories`)**: Menyimpan data kategori buku (`id`, `name`, `description`, `created_at`, `updated_at`). Satu kategori dapat memiliki banyak buku melalui `relationship("Book", back_populates="category")`.
- **`Book` (`books`)**: Menyimpan data koleksi buku (`id`, `title`, `author`, `isbn`, `stock`, `summary`, `category_id`, `is_active`, `created_at`, `updated_at`). Kolom `category_id` berperan sebagai `ForeignKey("categories.id")` yang terhubung ke model `Category` melalui `relationship("Category", back_populates="books")`.

---

## Struktur Proyek

```text
delapuspitasari_123140080_pertemuan7/
├── library_api/
│   ├── library_api/
│   │   ├── alembic/            # Migrasi database Alembic
│   │   ├── models/             # Model SQLAlchemy (BaseModel, Category, Book)
│   │   ├── schemas/            # Skema validasi & serialisasi Marshmallow
│   │   ├── scripts/            # Script seeding database awal
│   │   ├── services/           # Business logic & query database
│   │   ├── views/              # Endpoint REST API, CORS, & 404 JSON handler
│   │   ├── __init__.py         # Konfigurasi aplikasi Pyramid
│   │   └── routes.py           # Definisi URL routing API
│   ├── tests/
│   │   └── test_library_api.py # Unit & integration test (pytest + WebTest)
│   ├── development.ini         # Konfigurasi server lokal
│   ├── pyproject.toml          # Dependensi & metadata paket
│   └── .env.example            # Contoh variabel environment database
├── screenshots/                # Dokumentasi hasil migrasi, testing, & endpoint
└── README.md
```

---

## Instalasi & Cara Menjalankan

1. **Aktifkan Virtual Environment & Install Dependensi**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   cd library_api
   pip install -e ".[testing]"
   ```

2. **Konfigurasi Environment**
   Salin `.env.example` menjadi `.env` dan sesuaikan koneksi PostgreSQL:
   ```env
   DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/library_api_db
   ```

3. **Jalankan Migrasi Database & Seeding Data Awal**
   ```powershell
   alembic -c development.ini upgrade head
   initialize_library_api_db development.ini
   ```

4. **Jalankan Server Lokal**
   ```powershell
   pserve development.ini --reload
   ```
   Server berjalan pada `http://localhost:6543`.

5. **Jalankan Unit Test**
   ```powershell
   pytest -v
   ```

---

## Daftar Endpoint API (`/api/v1`)

### Health Check
| Method | Endpoint | Deskripsi | Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Mengecek status service API | `200 OK` |

### Categories (`/api/v1/categories`)
| Method | Endpoint | Deskripsi | Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/categories` | Mengambil seluruh daftar kategori | `200 OK` |
| `GET` | `/api/v1/categories/{id}` | Mengambil detail kategori berdasarkan ID | `200 OK` / `404` |
| `POST` | `/api/v1/categories` | Menambahkan kategori baru | `201 Created` / `400` |
| `PUT` | `/api/v1/categories/{id}` | Memperbarui data kategori | `200 OK` / `400` / `404` |
| `DELETE` | `/api/v1/categories/{id}` | Menghapus kategori | `204 No Content` / `404` |

### Books (`/api/v1/books`)
| Method | Endpoint | Deskripsi | Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/books` | Mengambil seluruh daftar buku beserta kategori | `200 OK` |
| `GET` | `/api/v1/books/{id}` | Mengambil detail buku berdasarkan ID | `200 OK` / `404` |
| `POST` | `/api/v1/books` | Menambahkan buku baru | `201 Created` / `400` |
| `PUT` | `/api/v1/books/{id}` | Memperbarui data buku | `200 OK` / `400` / `404` |
| `DELETE` | `/api/v1/books/{id}` | Menghapus buku | `204 No Content` / `404` |

---

## Dokumentasi Pengujian (Screenshots)

### 1. Migrasi Alembic & Seeding Database
![Alembic Migration & Seeding](screenshots/1_alembic_migration_seeding.png)

### 2. Hasil Pytest Passed
![Pytest Passed](screenshots/2_pytest_passed.png)

### 3. GET All Books (`200 OK`)
![GET All Books](screenshots/3_get_all_books.png)

### 4. GET Detail Book (`200 OK`)
![GET Detail Book](screenshots/4_get_detail_book.png)

### 5. POST Create Book (`201 Created`)
![POST Create Book](screenshots/5_post_create_book.png)

### 6. POST Validation Error (`400 Bad Request`)
![POST Validation Error](screenshots/6_post_validation_error.png)

### 7. PUT Update Book (`200 OK`)
![PUT Update Book](screenshots/7_put_update_book.png)

### 8. DELETE Book (`204 No Content`)
![DELETE Book](screenshots/8_delete_book.png)