from datetime import date
import streamlit as st

from logika import (
    LatihanDada,
    LatihanKaki,
    LatihanPunggung,
    buat_latihan,
    data_awal_contoh,
    filter_riwayat,
    hitung_volume,
    saran_naik_beban,
)


def ambil_daftar_gerakan(kelompok):
    if kelompok == "Dada":
        return LatihanDada.daftar_gerakan
    elif kelompok == "Punggung":
        return LatihanPunggung.daftar_gerakan
    else:
        return LatihanKaki.daftar_gerakan


def tampilan_form():
    st.subheader("Catat Latihan Baru")

    kelompok = st.selectbox("Kelompok Otot", ["Dada", "Punggung", "Kaki"])
    daftar_gerakan = ambil_daftar_gerakan(kelompok) + ["Lainnya (tulis manual)"]

    with st.form("form_latihan"):
        tanggal = st.text_input("Tanggal (YYYY-MM-DD)", value=str(date.today()))
        pilihan = st.selectbox("Gerakan", daftar_gerakan)
        gerakan_manual = st.text_input("Nama Gerakan Manual (kalau pilih Lainnya)")

        beban = st.number_input("Beban (kg)", min_value=0.0, step=2.5, value=20.0)
        repetisi = st.number_input("Repetisi", min_value=1, step=1, value=10)
        jumlah_set = st.number_input("Jumlah Set", min_value=1, step=1, value=3)
        status = st.selectbox("Semua set tuntas?", ["Ya", "Belum"])

        tombol_simpan = st.form_submit_button("Simpan Latihan")

    if tombol_simpan:
        if pilihan == "Lainnya (tulis manual)":
            nama_gerakan = gerakan_manual
        else:
            nama_gerakan = pilihan

        tuntas = status == "Ya"

        latihan, error = buat_latihan(
            kelompok, tanggal, nama_gerakan, beban, repetisi, jumlah_set, tuntas
        )

        if error is not None:
            st.write("Error:", error)
            return

        data_baru = latihan.to_dict()
        st.session_state["riwayat_latihan"].append(data_baru)

        st.write("Latihan tersimpan:", latihan.info_latihan())
        st.write("Volume sesi:", data_baru["volume"], "kg")
        st.write("Saran:", saran_naik_beban(data_baru))


def tampilan_riwayat():
    st.subheader("Riwayat Latihan")
    riwayat = st.session_state["riwayat_latihan"]

    cari_gerakan = st.text_input("Filter Gerakan", placeholder="contoh: Bench Press")
    cari_tanggal = st.text_input("Filter Tanggal (YYYY-MM-DD)", placeholder="kosongkan untuk semua")

    hasil = filter_riwayat(riwayat, cari_gerakan, cari_tanggal)
    total_volume = hitung_volume(hasil)

    st.metric("Total Volume Kumulatif (kg)", total_volume)

    if len(hasil) > 0:
        st.dataframe(hasil)
    else:
        st.write("Belum ada data latihan yang cocok.")

    if st.button("Reset Riwayat Latihan"):
        st.session_state["riwayat_latihan"] = []
        st.rerun()


def main():
    st.set_page_config(page_title="GymLog - Kelompok 22")
    st.title("GymLog")
    st.write("Catatan latihan gym sederhana - Kelompok 22")

    if "riwayat_latihan" not in st.session_state:
        st.session_state["riwayat_latihan"] = data_awal_contoh()

    tampilan_form()
    tampilan_riwayat()


if __name__ == "__main__":
    main()
