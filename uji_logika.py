from logika import (
    Latihan,
    LatihanDada,
    LatihanKaki,
    LatihanPunggung,
    buat_latihan,
    filter_riwayat,
    hitung_volume,
    saran_naik_beban,
    validasi_input,
)


def uji_logika():
    # 1. Uji input benar (class dan inheritance)
    dada, err1 = buat_latihan("Dada", "2026-11-21", "Bench Press", 40, 10, 3, True)
    punggung, err2 = buat_latihan("Punggung", "2026-11-21", "Lat Pulldown", 35, 12, 3, False)
    kaki, err3 = buat_latihan("Kaki", "2026-11-22", "Squat", 60, 8, 4, True)

    assert err1 is None and err2 is None and err3 is None
    assert isinstance(dada, LatihanDada) and isinstance(dada, Latihan)
    assert isinstance(punggung, LatihanPunggung) and isinstance(punggung, Latihan)
    assert isinstance(kaki, LatihanKaki) and isinstance(kaki, Latihan)
    assert "fokus dorong" in dada.info_latihan()
    assert "fokus tarik" in punggung.info_latihan()
    assert "fokus kaki" in kaki.info_latihan()

    # 2. Uji hitung volume per sesi dan rekursif
    assert dada.hitung_volume_sesi() == 1200.0
    assert punggung.hitung_volume_sesi() == 1260.0
    assert kaki.hitung_volume_sesi() == 1920.0

    assert hitung_volume([]) == 0.0
    riwayat = [dada.to_dict(), punggung.to_dict(), kaki.to_dict()]
    assert hitung_volume(riwayat) == 4380.0

    # 3. Uji filter riwayat
    hasil_bench = filter_riwayat(riwayat, gerakan="bench")
    assert len(hasil_bench) == 1
    assert hasil_bench[0]["gerakan"] == "Bench Press"

    hasil_tgl = filter_riwayat(riwayat, tanggal="2026-11-21")
    assert len(hasil_tgl) == 2

    hasil_kosong = filter_riwayat(riwayat, gerakan="Deadlift")
    assert hasil_kosong == []

    # 4. Uji saran naik beban
    saran1 = saran_naik_beban(dada.to_dict())
    assert "2,5 kg" in saran1
    assert "42.5 kg" in saran1

    saran2 = saran_naik_beban(punggung.to_dict())
    assert "Pertahankan beban" in saran2

    # 5. Uji input salah
    valid, pesan = validasi_input("2026-11-21", "", 40, 10, 3)
    assert not valid

    valid, pesan = validasi_input("21-11-2026", "Bench Press", 40, 10, 3)
    assert not valid

    valid, pesan = validasi_input("2026-11-21", "Bench Press", -10, 10, 3)
    assert not valid

    valid, pesan = validasi_input("2026-11-21", "Bench Press", 40, 0, 3)
    assert not valid

    valid, pesan = validasi_input("2026-11-21", "Bench Press", "abc", 10, 3)
    assert not valid

    objek_gagal, pesan_gagal = buat_latihan("Dada", "2026-11-21", "", -5, 10, 3)
    assert objek_gagal is None and pesan_gagal is not None

    print("Semua tes uji_logika() berhasil!")


if __name__ == "__main__":
    uji_logika()
