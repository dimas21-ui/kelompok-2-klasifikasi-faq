<<<<<<< HEAD
# Sistem Klasifikasi FAQ dan Pengarahan Layanan Akademik

**Kelompok 2**

## 1. Deskripsi Proyek

Sistem Klasifikasi FAQ dan Pengarahan Layanan Akademik merupakan aplikasi berbasis Python yang digunakan untuk membantu mengklasifikasikan pertanyaan atau keluhan mahasiswa terkait layanan akademik.

Sistem memanfaatkan teknologi AI Gemini API untuk menganalisis pertanyaan mahasiswa dan menghasilkan informasi berupa topik layanan, kebutuhan utama, kelengkapan informasi, serta unit tujuan.

Hasil klasifikasi diharapkan dapat membantu proses identifikasi kebutuhan mahasiswa agar lebih terarah.

## 2. Tujuan Proyek

Tujuan pengembangan sistem ini adalah:

- Mengidentifikasi topik pertanyaan atau keluhan mahasiswa.
- Menentukan kebutuhan utama mahasiswa.
- Menilai kelengkapan informasi yang diberikan.
- Membantu menentukan unit layanan akademik yang sesuai.
- Menghasilkan keluaran dalam format JSON agar mudah digunakan oleh modul lain.

## 3. Teknologi yang Digunakan

- **Python** – Bahasa pemrograman utama.
- **Google Gemini API** – Membantu proses analisis dan klasifikasi pertanyaan.
- **Google Gen AI SDK** – Menghubungkan program dengan layanan Gemini.
- **Python Dotenv** – Mengelola konfigurasi API Key melalui file `.env`.
- **JSON** – Format keluaran hasil klasifikasi.

## 4. Struktur Proyek

```text
kelompok-2-klasifikasi-faq/
│
├── .env
├── .env.example
├── .gitignore
├── README.md
├── core.py
├── main.py
├── requirements.txt
│
├── tests/
│   ├── U1_Normal.json
│   ├── U2_Parsial.json
│   └── U3_Ekstrem.json
│
└── .venv/
```

**Keterangan:**

- `core.py` : Modul inti untuk melakukan analisis dan klasifikasi tiket.
- `main.py` : File utama aplikasi.
- `.env` : Menyimpan API Key Gemini secara lokal.
- `.env.example` : Contoh konfigurasi API Key.
- `.gitignore` : Mengatur file yang tidak boleh masuk ke Git.
- `requirements.txt` : Daftar pustaka Python yang dibutuhkan.
- `tests/` : Menyimpan data pengujian U1, U2, dan U3.
- `.venv/` : Lingkungan virtual Python.

## 5. Persiapan dan Instalasi

Pastikan Python sudah terinstal pada komputer.

### Langkah 1 – Clone Repository

git clone https://github.com/dimas21-ui/kelompok-2-klasifikasi-faq.git
Masuk ke folder proyek:
cd kelompok-2-klasifikasi-faq

### Langkah 2 – Membuat Virtual Environment

```bash
py -m venv .venv
```

Aktifkan virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika aktivasi diblokir oleh PowerShell, jalankan:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Kemudian aktifkan kembali virtual environment.

### Langkah 3 – Instalasi Dependencies

```bash
pip install -r requirements.txt
```

### Langkah 4 – Konfigurasi API Key

Buat file bernama `.env` di folder utama proyek.

Isi file `.env` dengan konfigurasi berikut:

```env
GEMINI_API_KEY=masukkan_api_key_milik_anda
```

Ganti nilai tersebut dengan API Key Gemini milik masing-masing anggota.

**Penting:** Jangan membagikan API Key dan jangan mengunggah file `.env` ke GitHub.

## 6. Menjalankan Program

Pastikan virtual environment sudah aktif dan API Key sudah dikonfigurasi.

Jalankan perintah:

```bash
python core.py
```

Program akan meminta pengguna memasukkan pertanyaan atau keluhan mahasiswa melalui terminal.

Setelah pertanyaan dimasukkan, sistem akan melakukan analisis dan menampilkan hasil klasifikasi dalam format JSON.

## 7. Format Hasil Klasifikasi

Sistem menghasilkan empat informasi utama:

| Field | Keterangan |
|---|---|
| `topik_layanan` | Topik layanan akademik yang dibahas. |
| `kebutuhan_utama` | Kebutuhan atau tujuan utama mahasiswa. |
| `kelengkapan_informasi` | Keterangan mengenai kelengkapan informasi. |
| `unit_tujuan` | Unit layanan yang menjadi tujuan pengarahan. |

Contoh struktur keluaran:

```json
{
    "topik_layanan": "Kendala Sistem KRS",
    "kebutuhan_utama": "Mengetahui penyebab mata kuliah tidak muncul pada KRS",
    "kelengkapan_informasi": "Informasi belum lengkap",
    "unit_tujuan": "Belum dapat ditentukan"
}
```

*Contoh di atas merupakan ilustrasi format keluaran.*

## 8. Pengujian Sistem

Pengujian dilakukan menggunakan tiga skenario:

| Kode | Jenis Pengujian | Input |
|---|---|---|
| U1 | Normal | Mata kuliah tidak muncul pada sistem KRS. |
| U2 | Parsial | Saya ingin mengajukan cuti kuliah semester depan karena keperluan keluarga. |
| U3 | Ekstrem | KRS. |

Pengujian dilakukan melalui terminal dengan menjalankan `python core.py`.

Hasil pengujian digunakan untuk memastikan sistem dapat menerima berbagai bentuk pertanyaan dan menghasilkan keluaran JSON sesuai kontrak fungsi.

## 9. Keamanan dan Pengelolaan Git

Untuk menjaga keamanan konfigurasi, file berikut tidak boleh diunggah ke repository:

- `.env`
- `.venv/`
- `__pycache__/`
- File Python hasil kompilasi `*.pyc`

File `.env.example` tetap disediakan sebagai contoh konfigurasi bagi anggota kelompok.

Setiap anggota kelompok menggunakan API Key masing-masing dan melakukan `git pull` untuk mendapatkan pembaruan repository.

## 10. Tim Pengembang

**Kelompok 2**

Proyek ini dikembangkan sebagai bagian dari tugas proyek Sprint 1 dengan fokus pada pembangunan modul inti klasifikasi FAQ dan pengarahan layanan akademik.

---

**Repository GitHub:**  
https://github.com/dimas21-ui/kelompok-2-klasifikasi-faq
=======
>>>>>>> bd89d791f3579fa5c8149127e639be8915c4bda8
