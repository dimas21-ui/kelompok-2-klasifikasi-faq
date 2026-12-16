
import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types


# ==========================================
# 1. KONFIGURASI
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY tidak ditemukan. "
        "Periksa file .env"
    )

MODEL = "gemini-4-hydrogen"

client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(
        timeout=120000
    )
)


# ==========================================
# 2. SYSTEM PROMPT
# ==========================================

SYSTEM_PROMPT = """
Kamu adalah asisten klasifikasi FAQ dan pengarahan
layanan akademik untuk mahasiswa.

Tugas kamu:
1. Membaca pertanyaan atau keluhan mahasiswa.
2. Mengidentifikasi topik layanan akademik.
3. Menentukan kebutuhan utama mahasiswa.
4. Menilai kelengkapan informasi yang diberikan.
5. Menentukan unit tujuan berdasarkan informasi yang tersedia.

KETENTUAN:
- Gunakan bahasa Indonesia yang jelas dan singkat.
- Jangan mengarang aturan akademik kampus.
- Jangan membuat keputusan resmi atas nama kampus.
- Jangan mengarang nama unit atau bagian kampus.
- Jika informasi belum cukup, jelaskan informasi yang
  perlu ditanyakan kembali kepada mahasiswa.
- Jika unit tujuan tidak diketahui, tulis
  "Belum dapat ditentukan".
- Petugas administrasi tetap harus memverifikasi
  dokumen dan keputusan resmi.
- Berikan jawaban sesuai empat kolom keluaran yang diminta.
"""


# ==========================================
# 3. STRUKTUR JSON
# ==========================================

RESPONSE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "topik_layanan": {
            "type": "STRING"
        },
        "kebutuhan_utama": {
            "type": "STRING"
        },
        "kelengkapan_informasi": {
            "type": "STRING"
        },
        "unit_tujuan": {
            "type": "STRING"
        }
    },
    "required": [
        "topik_layanan",
        "kebutuhan_utama",
        "kelengkapan_informasi",
        "unit_tujuan"
    ],
    "propertyOrdering": [
        "topik_layanan",
        "kebutuhan_utama",
        "kelengkapan_informasi",
        "unit_tujuan"
    ]
}


# ==========================================
# 4. VALIDASI HASIL
# ==========================================

KUNCI_WAJIB = [
    "topik_layanan",
    "kebutuhan_utama",
    "kelengkapan_informasi",
    "unit_tujuan"
]


def validasi_hasil(hasil):

    if not isinstance(hasil, dict):
        raise ValueError(
            "Hasil AI bukan objek JSON."
        )

    for kunci in KUNCI_WAJIB:

        if kunci not in hasil:
            raise ValueError(
                f"Key JSON tidak ditemukan: {kunci}"
            )

        if not isinstance(hasil[kunci], str):
            raise ValueError(
                f"Nilai {kunci} harus berupa teks."
            )

        if not hasil[kunci].strip():
            raise ValueError(
                f"Nilai {kunci} tidak boleh kosong."
            )

    return hasil


# ==========================================
# 5. PARSING JSON
# ==========================================

def parsing_json(teks):

    if not teks:
        raise ValueError(
            "AI tidak memberikan jawaban."
        )

    try:
        hasil = json.loads(teks.strip())

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Format JSON dari AI tidak valid: {error}"
        ) from error

    return validasi_hasil(hasil)


# ==========================================
# 6. ANALISIS TIKET
# ==========================================

def analisis_tiket(keluhan: str) -> dict:

    if not isinstance(keluhan, str) or not keluhan.strip():
        raise ValueError(
            "Pertanyaan mahasiswa tidak boleh kosong."
        )

    jumlah_percobaan = 3

    for percobaan in range(jumlah_percobaan):

        try:

            print("\nSedang menganalisis pertanyaan...")

            response = client.models.generate_content(

                model=MODEL,

                contents=(
                    "Analisis pertanyaan mahasiswa berikut "
                    "berdasarkan instruksi sistem.\n\n"
                    "PERTANYAAN MAHASISWA:\n"
                    + keluhan
                ),

                config=types.GenerateContentConfig(

                    system_instruction=SYSTEM_PROMPT,

                    temperature=0.1,

                    max_output_tokens=1024,

                    response_mime_type="application/json",

                    response_json_schema=RESPONSE_SCHEMA
                )
            )

            hasil = parsing_json(response.text)

            return hasil

        except Exception as error:

            pesan_error = (
                f"{type(error).__name__}: {error}"
            ).lower()

            error_sementara = any(
                kode in pesan_error
                for kode in [
                    "429",
                    "500",
                    "502",
                    "503",
                    "504",
                    "deadline_exceeded",
                    "resource_exhausted",
                    "unavailable",
                    "internal"
                ]
            )

            print(
                f"\nJenis error: {type(error).__name__}"
            )

            print(
                f"Detail error: {error}"
            )

            if error_sementara and percobaan < jumlah_percobaan - 1:

                waktu_tunggu = 2 ** (percobaan + 1)

                print(
                    f"\nPercobaan {percobaan + 1} gagal."
                )

                print(
                    f"Mencoba kembali dalam "
                    f"{waktu_tunggu} detik..."
                )

                time.sleep(waktu_tunggu)

                continue

            if error_sementara:
                raise RuntimeError(
                    "Gemini gagal setelah 3 percobaan. "
                    f"Detail: {error}"
                ) from error

            raise RuntimeError(
                f"Gagal menganalisis tiket: {error}"
            ) from error

    raise RuntimeError(
        "Analisis tiket gagal."
    )
