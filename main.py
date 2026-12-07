
import json
from core import analisis_tiket


def main():

    print("=" * 45)
    print("SISTEM KLASIFIKASI FAQ AKADEMIK")
    print("KELOMPOK 2")
    print("=" * 45)

    print("\nMasukkan pertanyaan atau keluhan mahasiswa.")
    keluhan = input("\nPertanyaan mahasiswa: ").strip()

    try:
        hasil = analisis_tiket(keluhan)

        print("\n" + "=" * 45)
        print("HASIL KLASIFIKASI")
        print("=" * 45)

        print(
            json.dumps(
                hasil,
                indent=4,
                ensure_ascii=False
            )
        )

        print("\nAnalisis berhasil.")

    except Exception as error:
        print("\nANALISIS GAGAL")
        print(error)


if __name__ == "__main__":
    main()
