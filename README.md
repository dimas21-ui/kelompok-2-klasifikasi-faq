
# Klasifikasi FAQ dan Pengarahan Layanan Akademik

Aplikasi berbasis AI untuk membantu mengklasifikasikan pertanyaan dan keluhan mahasiswa serta memberikan rekomendasi awal unit layanan akademik yang sesuai.

Proyek ini dikembangkan oleh Kelompok 2 sebagai bagian dari tugas Sprint pengembangan sistem.

## Tujuan Proyek

Membantu proses identifikasi kebutuhan mahasiswa berdasarkan pertanyaan atau keluhan yang disampaikan, sehingga informasi dapat diarahkan ke layanan akademik yang relevan.

## Fitur Aplikasi

### Sprint 1 – Modul Inti
- Analisis pertanyaan dan keluhan mahasiswa menggunakan Gemini AI.
- Identifikasi topik layanan.
- Identifikasi kebutuhan utama mahasiswa.
- Pemeriksaan kelengkapan informasi.
- Rekomendasi unit tujuan layanan.
- Keluaran analisis dalam format JSON.
- Pengujian melalui Command Line Interface (CLI).

### Sprint 2 – Antarmuka Pengguna
- Antarmuka berbasis Streamlit.
- Kolom input pertanyaan atau keluhan mahasiswa.
- Tombol Arahkan Layanan untuk memulai analisis.
- Tombol contoh pertanyaan.
- Tampilan hasil analisis dalam format yang mudah dibaca.
- Tampilan hasil JSON untuk kebutuhan pemeriksaan.
- Indikator proses analisis.
- Penanganan input kosong dan kegagalan analisis.

## Teknologi yang Digunakan

- Python
- Google Gemini API
- Streamlit
- python-dotenv
- Git dan GitHub

## Struktur Proyek

```text
kelompok-2-klasifikasi-faq/
├── core.py
├── main.py
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── .env
```

Keterangan:
- `core.py` : Modul inti untuk analisis pertanyaan mahasiswa.
- `main.py` : File utama pendukung sistem.
- `app.py` : Antarmuka pengguna berbasis Streamlit.
- `requirements.txt` : Daftar dependensi Python.
- `.env.example` : Contoh konfigurasi API Key.
- `.env` : Konfigurasi API Key pribadi yang disimpan secara lokal dan tidak diunggah ke GitHub.

## Persyaratan

- Python 3.10 atau versi yang sesuai dengan dependensi proyek.
- API Key Google Gemini.
- Koneksi internet.
- Git.
- Visual Studio Code (disarankan).

## Instalasi

Clone repository:

```bash
git clone https://github.com/dimas21-ui/kelompok-2-klasifikasi-faq.git
cd kelompok-2-klasifikasi-faq
```

Buat virtual environment:

```bash
py -m venv .venv
```

Aktifkan virtual environment pada Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instal dependensi:

```bash
pip install -r requirements.txt
```

## Konfigurasi API Key

Buat file `.env` pada direktori utama proyek dengan isi:

```env
GEMINI_API_KEY=API_KEY_GEMINI_KAMU
```

Ganti nilai tersebut dengan API Key pribadi yang valid.

Jangan mengunggah file `.env` ke repository GitHub atau membagikan API Key kepada pihak lain.

## Cara Menjalankan Aplikasi

Jalankan antarmuka Streamlit:

```bash
streamlit run app.py
```

Aplikasi dapat diakses melalui browser pada alamat:

```text
http://localhost:8501
```

## Cara Penggunaan

1. Buka aplikasi melalui browser.
2. Masukkan pertanyaan atau keluhan mahasiswa.
3. Klik tombol Arahkan Layanan.
4. Tunggu proses analisis AI.
5. Periksa topik layanan, kebutuhan utama, kelengkapan informasi, dan unit tujuan.
6. Gunakan hasil analisis sebagai rekomendasi awal untuk proses verifikasi layanan.

## Format Hasil Analisis

Sistem menghasilkan informasi dengan struktur berikut:

```json
{
  "topik_layanan": "",
  "kebutuhan_utama": "",
  "kelengkapan_informasi": "",
  "unit_tujuan": ""
}
```

Hasil analisis merupakan rekomendasi awal dan tetap memerlukan verifikasi staf akademik.

## Pengujian

Pengujian Sprint 1 dilakukan melalui CLI menggunakan skenario:
- U1 – Normal
- U2 – Parsial
- U3 – Ekstrem

Pengujian Sprint 2 dilakukan melalui antarmuka Streamlit, termasuk pengujian input kosong, proses analisis, dan tampilan hasil.

## Repository

GitHub:
https://github.com/dimas21-ui/kelompok-2-klasifikasi-faq

## Tim Pengembang

Kelompok 2 – Proyek Klasifikasi FAQ dan Pengarahan Layanan Akademik
