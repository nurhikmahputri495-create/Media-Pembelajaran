import streamlit as st

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Media Pembelajaran Fisika - GLB",
    page_icon="📘",
    layout="wide"
)

st.title("📘 Media Pembelajaran Fisika")
st.subheader("Topik: Gerak Lurus Beraturan (GLB)")

# =========================
# SIDEBAR NAVIGASI
# =========================
menu = st.sidebar.radio(
    "📚 Navigasi Materi",
    (
        "Beranda",
        "Pengertian GLB",
        "Ciri-ciri GLB",
        "Besaran Fisika GLB",
        "Rumus-rumus GLB",
        "Contoh Soal & Pembahasan",
        "Kalkulator GLB"
    )
)

# =========================
# BERANDA
# =========================
if menu == "Beranda":
    st.header("👋 Selamat Datang")
    st.write("""
    Aplikasi ini merupakan **media pembelajaran fisika digital**
    yang membahas **Gerak Lurus Beraturan (GLB)** secara lengkap.

    Di dalam aplikasi ini terdapat:
    - Penjelasan konsep GLB
    - Ciri-ciri dan karakteristik GLB
    - Besaran fisika yang terlibat
    - Rumus-rumus GLB
    - Contoh soal dan pembahasan
    - Kalkulator GLB interaktif
    """)

# =========================
# PENGERTIAN GLB
# =========================
elif menu == "Pengertian GLB":
    st.header("📌 Pengertian Gerak Lurus Beraturan (GLB)")
    st.write("""
    **Gerak Lurus Beraturan (GLB)** adalah gerak suatu benda
    yang bergerak pada **lintasan lurus** dengan **kecepatan tetap**
    dalam selang waktu tertentu.

    Pada GLB, besar kecepatan benda **tidak berubah** dari waktu ke waktu,
    sehingga percepatan benda adalah **nol (a = 0)**.

    Contoh peristiwa GLB dalam kehidupan sehari-hari:
    - Mobil yang melaju lurus di jalan tol dengan kecepatan tetap
    - Kereta api yang bergerak lurus pada lintasan rel tanpa percepatan
    - Orang berjalan lurus dengan kecepatan konstan
    """)

# =========================
# CIRI-CIRI GLB
# =========================
elif menu == "Ciri-ciri GLB":
    st.header("📌 Ciri-ciri Gerak Lurus Beraturan")
    st.write("""
    Gerak Lurus Beraturan memiliki beberapa ciri utama, yaitu:
    """)

    st.markdown("""
    - Benda bergerak pada lintasan lurus
    - Kecepatan benda bernilai tetap (konstan)
    - Percepatan benda sama dengan nol
    - Jarak yang ditempuh berbanding lurus dengan waktu
    - Grafik posisi terhadap waktu berbentuk garis lurus
    """)

# =========================
# BESARAN FISIKA
# =========================
elif menu == "Besaran Fisika GLB":
    st.header("📌 Besaran Fisika pada GLB")
    st.write("""
    Dalam Gerak Lurus Beraturan terdapat beberapa besaran fisika penting:
    """)

    st.subheader("1. Jarak (s)")
    st.write("""
    Jarak adalah panjang lintasan yang ditempuh oleh suatu benda
    tanpa memperhatikan arah geraknya.
    Satuan jarak dalam SI adalah **meter (m)**.
    """)

    st.subheader("2. Waktu (t)")
    st.write("""
    Waktu adalah lamanya suatu benda bergerak.
    Satuan waktu dalam SI adalah **sekon (s)**.
    """)

    st.subheader("3. Kecepatan (v)")
    st.write("""
    Kecepatan adalah perbandingan antara jarak yang ditempuh
    dengan waktu tempuh.
    Satuan kecepatan dalam SI adalah **m/s**.
    """)

# =========================
# RUMUS-RUMUS GLB
# =========================
elif menu == "Rumus-rumus GLB":
    st.header("📐 Rumus-rumus Gerak Lurus Beraturan")

    st.write("Rumus utama dalam GLB adalah:")
    st.latex(r"v = \frac{s}{t}")

    st.write("Dari rumus tersebut dapat diturunkan:")
    st.latex(r"s = v \times t")
    st.latex(r"t = \frac{s}{v}")

    st.write("""
    Keterangan:
    - v = kecepatan (m/s)
    - s = jarak (m)
    - t = waktu (s)
    """)

# =========================
# CONTOH SOAL
# =========================
elif menu == "Contoh Soal & Pembahasan":
    st.header("📝 Contoh Soal Gerak Lurus Beraturan")

    st.subheader("Contoh Soal 1")
    st.write("""
    Sebuah mobil bergerak lurus dengan kecepatan tetap 20 m/s.
    Tentukan jarak yang ditempuh mobil tersebut selama 15 sekon!
    """)

    if st.button("Tampilkan Pembahasan"):
        st.write("""
        Diketahui:
        - v = 20 m/s
        - t = 15 s

        Ditanya:
        - s = ?

        Jawab:
        s = v × t  
        s = 20 × 15  
        s = **300 meter**
        """)

# =========================
# KALKULATOR GLB
# =========================
elif menu == "Kalkulator GLB":
    st.header("🧮 Kalkulator Gerak Lurus Beraturan")

    pilihan = st.selectbox(
        "Pilih yang ingin dihitung:",
        ("Kecepatan (v)", "Jarak (s)", "Waktu (t)")
    )

    if pilihan == "Kecepatan (v)":
        s = st.number_input("Masukkan jarak (m)", min_value=0.0)
        t = st.number_input("Masukkan waktu (s)", min_value=0.1)
        if st.button("Hitung Kecepatan"):
            st.success(f"Kecepatan = {s/t:.2f} m/s")

    elif pilihan == "Jarak (s)":
        v = st.number_input("Masukkan kecepatan (m/s)", min_value=0.0)
        t = st.number_input("Masukkan waktu (s)", min_value=0.0)
        if st.button("Hitung Jarak"):
            st.success(f"Jarak = {v*t:.2f} meter")

    elif pilihan == "Waktu (t)":
        s = st.number_input("Masukkan jarak (m)", min_value=0.0)
        v = st.number_input("Masukkan kecepatan (m/s)", min_value=0.1)
        if st.button("Hitung Waktu"):
            st.success(f"Waktu = {s/v:.2f} sekon")
