
import streamlit as st
from core import analisis_tiket

st.set_page_config(
    page_title="Klasifikasi FAQ Akademik",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Klasifikasi FAQ dan Layanan Akademik")
st.write(
    "Aplikasi ini membantu mengidentifikasi pertanyaan "
    "dan keluhan mahasiswa terkait layanan akademik."
)

st.info(
    "Hasil analisis AI merupakan rekomendasi awal. "
    "Keputusan dan verifikasi berkas tetap dilakukan "
    "oleh staf akademik."
)

with st.sidebar:
    st.header("Petunjuk Penggunaan")
    st.write("1. Masukkan pertanyaan atau keluhan.")
    st.write("2. Klik tombol Arahkan Layanan.")
    st.write("3. Tunggu hasil analisis.")
    st.write("4. Periksa hasil yang ditampilkan.")

    if st.button("Gunakan Contoh Pertanyaan"):
        st.session_state["pertanyaan"] = (
            "Mata kuliah tidak muncul pada sistem KRS."
        )

if "pertanyaan" not in st.session_state:
    st.session_state["pertanyaan"] = ""

pertanyaan = st.text_area(
    "Pertanyaan atau Keluhan Mahasiswa",
    placeholder="Contoh: Mata kuliah tidak muncul pada sistem KRS.",
    height=150,
    key="pertanyaan"
)

if st.button("Arahkan Layanan", type="primary"):
    if not pertanyaan.strip():
        st.warning("Silakan masukkan pertanyaan terlebih dahulu.")
    else:
        try:
            with st.spinner("Sedang menganalisis pertanyaan..."):
                hasil = analisis_tiket(pertanyaan)

            st.subheader("Hasil Analisis Layanan")

            st.markdown("### Topik Layanan")
            st.info(hasil.get("topik_layanan", "-"))

            st.markdown("### Kebutuhan Utama")
            st.write(hasil.get("kebutuhan_utama", "-"))

            st.markdown("### Kelengkapan Informasi")
            st.write(hasil.get("kelengkapan_informasi", "-"))

            st.markdown("### Unit Tujuan")
            st.write(hasil.get("unit_tujuan", "-"))

            st.warning(
                "Hasil ini perlu diverifikasi oleh staf akademik "
                "sebelum menjadi keputusan layanan."
            )

            with st.expander("Lihat Data JSON"):
                st.json(hasil)

        except Exception:
            st.error(
                "Analisis gagal dilakukan. Periksa koneksi internet "
                "atau coba kembali beberapa saat lagi."
            )
