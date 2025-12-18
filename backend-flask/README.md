# Backend Flask RESTful API - CRUD Mahasiswa

Proyek ini adalah backend RESTful API menggunakan Flask dengan database SQLite untuk operasi CRUD pada data mahasiswa.

## Struktur Proyek

- `app.py`: Aplikasi utama Flask dengan routes API
- `models.py`: Model database untuk Mahasiswa
- `requirements.txt`: Dependensi Python
- `mahasiswa.db`: Database SQLite (dibuat otomatis saat pertama run)

## Instalasi

1. Buat virtual environment:

   ```bash
   python -m venv venv
   ```

2. Aktivasi virtual environment:

   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

3. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```

## Menjalankan Aplikasi

```bash
python app.py
```

Aplikasi akan berjalan di `http://127.0.0.1:5000`

## API Endpoints

### GET /mahasiswa

Mengambil semua data mahasiswa.

**Response:**

```json
[
  {
    "id": 1,
    "nama": "John Doe",
    "nim": "12345678",
    "jurusan": "Teknik Informatika",
    "email": "john@example.com"
  }
]
```

### GET /mahasiswa/<id>

Mengambil data mahasiswa berdasarkan ID.

### POST /mahasiswa

Membuat mahasiswa baru.

**Request Body:**

```json
{
  "nama": "Jane Doe",
  "nim": "87654321",
  "jurusan": "Sistem Informasi",
  "email": "jane@example.com"
}
```

### PUT /mahasiswa/<id>

Mengupdate data mahasiswa.

**Request Body:** (field yang ingin diupdate)

```json
{
  "nama": "Jane Smith"
}
```

### DELETE /mahasiswa/<id>

Menghapus mahasiswa berdasarkan ID.

## Testing API

Gunakan tools seperti Postman, curl, atau browser untuk test endpoints.

Contoh menggunakan curl:

```bash
# GET semua mahasiswa
curl http://127.0.0.1:5000/mahasiswa

# POST mahasiswa baru
curl -X POST http://127.0.0.1:5000/mahasiswa \
  -H "Content-Type: application/json" \
  -d '{"nama":"Test","nim":"123","jurusan":"Test","email":"test@test.com"}'
```
