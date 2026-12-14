
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Stok BBM SPBU",
    page_icon="⛽",
    layout="wide"
)

st.title("⛽ SISTEM STOK MINYAK SPBU")
st.write("Aplikasi Monitoring Persediaan Bahan Bakar Minyak")

# Data stok awal
if "stok" not in st.session_state:
    st.session_state.stok = {
        "Pertalite": 5000,
        "Pertamax": 3000,
        "Pertamax Turbo": 2000,
        "Solar": 4000
    }

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

st.divider()

# Total stok
total = sum(st.session_state.stok.values())

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Seluruh Stok", f"{total:,} Liter")

with col2:
    st.metric("Jenis BBM", len(st.session_state.stok))

st.subheader("📊 Daftar Stok BBM")

# Menampilkan stok
for nama, jumlah in st.session_state.stok.items():
    st.write(f"**{nama}**")
    st.progress(min(jumlah / 5000, 1.0))
    st.write(f"{jumlah:,} Liter")

    if jumlah <= 500:
        st.warning(f"Stok {nama} hampir habis!")
    else:
        st.success("Stok tersedia")

st.divider()

st.subheader("📝 Kelola Stok BBM")

jenis = st.selectbox(
    "Pilih Jenis BBM",
    list(st.session_state.stok.keys())
)

jumlah = st.number_input(
    "Masukkan Jumlah Liter",
    min_value=1,
    step=100
)

col3, col4 = st.columns(2)

with col3:
    if st.button("➕ Tambah Stok", use_container_width=True):
        st.session_state.stok[jenis] += jumlah
        st.session_state.riwayat.append({
            "Jenis BBM": jenis,
            "Aktivitas": "Penambahan",
            "Jumlah": jumlah
        })
        st.success("Stok berhasil ditambahkan!")
        st.rerun()

with col4:
    if st.button("➖ Kurangi Stok", use_container_width=True):
        if jumlah <= st.session_state.stok[jenis]:
            st.session_state.stok[jenis] -= jumlah
            st.session_state.riwayat.append({
                "Jenis BBM": jenis,
                "Aktivitas": "Pengurangan",
                "Jumlah": jumlah
            })
            st.success("Stok berhasil dikurangi!")
            st.rerun()
        else:
            st.error("Stok tidak mencukupi!")

st.divider()

st.subheader("📋 Riwayat Stok BBM")

if st.session_state.riwayat:
    df = pd.DataFrame(st.session_state.riwayat)
    st.dataframe(df, use_container_width=True)
else:
    st.info("Belum ada aktivitas stok.")

st.caption("© 2026 Sistem Informasi Stok BBM SPBU")
