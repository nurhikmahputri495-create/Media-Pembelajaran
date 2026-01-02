import streamlit as st
import math

# Konfigurasi halaman
st.set_page_config(
    page_title="Media Pembelajaran Fisika",
    page_icon="⚡",
    layout="centered"
)

# Judul utama
st.title("⚡ Media Pembelajaran Fisika")
st.write("Aplikasi pembelajaran fisika berbasis **Streamlit**")

# Sidebar navigasi
menu = st.sidebar.selectbox(
    "📚 Pilih Menu",
    [
        "Beranda",
        "Materi",
        "Rumus",
        "Contoh Soal",
        "Kalkulator Fisika"
    ]
)

# =========================
# HALAMAN BERANDA
# =========================
if menu == "Beranda":
    st.header("👋 Selamat Datang")
    st.write("""
    Aplikasi ini berisi **materi fisika**, **rumus penting**,  
    **contoh soal**, serta **kalkulator fisika sederhana**.

    Cocok untuk:
    - Siswa SMA
    - Mahasiswa
    - Media ajar digital
    """)

# =========================
# HALAMAN MATERI
# =========================
elif menu == "Materi":
    st.header("📘 Materi Fisika")
    st.subheader("Gerak Lurus Beraturan (GLB)")
    st.write("""
    **Gerak Lurus Beraturan (GLB)** adalah gerak suatu benda
    pada lintasan lurus dengan **kecepatan tetap**.

    Ciri-ciri:
    - Kecepatan konstan
    - Percepatan = 0
    - Grafik posisi terhadap waktu berupa garis lurus
    """)

# =========================
# HALAMAN RUMUS
# =========================
elif menu == "Rumus":
    st.header("📐 Rumus Fisika")

    st.latex(r"v = \frac{s}{t}")
    st.write("Keterangan:")
    st.write("- v = kecepatan (m/s)")
    st.write("- s = jarak (m)")
    st.write("- t = waktu (s)")

# =========================
# HALAMAN CONTOH SOAL
# =========================
elif menu == "Contoh Soal":
    st.header("📝 Contoh Soal")

    st.write("""
    Sebuah mobil bergerak lurus dengan jarak tempuh 100 m
    dalam waktu 20 s.  
    Tentukan kecepatan mobil tersebut!
    """)

    if st.button("Lihat Jawaban"):
        st.success("Kecepatan = 100 / 20 = **5 m/s**")

# =========================
# HALAMAN KALKULATOR
# =========================
elif menu == "Kalkulator Fisika":
    st.header("🧮 Kalkulator Kecepatan")

    jarak = st.number_input("Masukkan jarak (meter)", min_value=0.0)
    waktu = st.number_input("Masukkan waktu (detik)", min_value=0.1)

    if st.button("Hitung Kecepatan"):
        kecepatan = jarak / waktu
        st.success(f"Kecepatan = **{kecepatan:.2f} m/s**")
