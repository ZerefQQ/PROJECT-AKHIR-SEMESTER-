from datetime import datetime


class Latihan:
    # Class induk untuk satu sesi latihan gym
    kelompok_otot = "Umum"

    def __init__(self, tanggal, gerakan, beban, repetisi, jumlah_set, tuntas=True):
        self.tanggal = str(tanggal).strip()
        self.gerakan = str(gerakan).strip()
        self.beban = float(beban)
        self.repetisi = int(repetisi)
        self.jumlah_set = int(jumlah_set)
        self.tuntas = bool(tuntas)

    def hitung_volume_sesi(self):
        return self.beban * self.repetisi * self.jumlah_set

    def info_latihan(self):
        return f"[{self.kelompok_otot}] {self.gerakan} - {self.beban} kg x {self.repetisi} reps x {self.jumlah_set} set"

    def to_dict(self):
        return {
            "tanggal": self.tanggal,
            "kelompok_otot": self.kelompok_otot,
            "gerakan": self.gerakan,
            "beban": self.beban,
            "repetisi": self.repetisi,
            "set": self.jumlah_set,
            "tuntas": self.tuntas,
            "volume": self.hitung_volume_sesi(),
        }


class LatihanDada(Latihan):
    kelompok_otot = "Dada"
    daftar_gerakan = ["Bench Press", "Incline Dumbbell Press", "Chest Fly", "Push Up"]

    def info_latihan(self):
        return super().info_latihan() + " (fokus dorong)"


class LatihanPunggung(Latihan):
    kelompok_otot = "Punggung"
    daftar_gerakan = ["Lat Pulldown", "Barbell Row", "Pull Up", "Seated Cable Row"]

    def info_latihan(self):
        return super().info_latihan() + " (fokus tarik)"


class LatihanKaki(Latihan):
    kelompok_otot = "Kaki"
    daftar_gerakan = ["Squat", "Leg Press", "Romanian Deadlift", "Lunges"]

    def info_latihan(self):
        return super().info_latihan() + " (fokus kaki)"


def validasi_input(tanggal, gerakan, beban, repetisi, jumlah_set):
    # Cek input kosong dan format tanggal
    tanggal = str(tanggal).strip()
    gerakan = str(gerakan).strip()

    if tanggal == "":
        return False, "Tanggal latihan tidak boleh kosong."

    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
    except ValueError:
        return False, "Format tanggal harus YYYY-MM-DD, contoh: 2026-11-21."

    if gerakan == "":
        return False, "Nama gerakan tidak boleh kosong."

    # Cek tipe angka untuk beban, repetisi, dan set
    try:
        beban = float(beban)
        repetisi = int(repetisi)
        jumlah_set = int(jumlah_set)
    except (TypeError, ValueError):
        return False, "Beban, repetisi, dan jumlah set harus berupa angka."

    if beban < 0:
        return False, "Beban tidak boleh negatif."
    if repetisi <= 0:
        return False, "Repetisi harus lebih dari 0."
    if jumlah_set <= 0:
        return False, "Jumlah set harus lebih dari 0."

    return True, "OK"


def buat_latihan(kelompok_otot, tanggal, gerakan, beban, repetisi, jumlah_set, tuntas=True):
    # Validasi dulu sebelum bikin objek
    valid, pesan = validasi_input(tanggal, gerakan, beban, repetisi, jumlah_set)
    if not valid:
        return None, pesan

    if kelompok_otot == "Dada":
        latihan = LatihanDada(tanggal, gerakan, beban, repetisi, jumlah_set, tuntas)
    elif kelompok_otot == "Punggung":
        latihan = LatihanPunggung(tanggal, gerakan, beban, repetisi, jumlah_set, tuntas)
    elif kelompok_otot == "Kaki":
        latihan = LatihanKaki(tanggal, gerakan, beban, repetisi, jumlah_set, tuntas)
    else:
        latihan = Latihan(tanggal, gerakan, beban, repetisi, jumlah_set, tuntas)

    return latihan, None


def hitung_volume(data_latihan):
    # Fungsi rekursif untuk menjumlahkan total volume dari list riwayat
    if len(data_latihan) == 0:
        return 0.0

    item = data_latihan[0]
    volume_pertama = item["beban"] * item["repetisi"] * item["set"]
    return volume_pertama + hitung_volume(data_latihan[1:])


def saran_naik_beban(data_terakhir):
    # Kalau semua set tuntas, sarankan naik beban 2.5 kg
    if data_terakhir["tuntas"]:
        beban_baru = data_terakhir["beban"] + 2.5
        return f"Semua set tuntas! Coba naikkan beban 2,5 kg jadi {beban_baru} kg di sesi berikutnya."
    else:
        return "Pertahankan beban sekarang dulu sampai semua set tuntas."


def filter_riwayat(riwayat, gerakan="", tanggal=""):
    # Saring riwayat berdasarkan gerakan dan/atau tanggal
    hasil = []
    cari_gerakan = gerakan.strip().lower()
    cari_tanggal = tanggal.strip()

    for data in riwayat:
        cocok_gerakan = True
        cocok_tanggal = True

        if cari_gerakan != "":
            if cari_gerakan not in data["gerakan"].lower():
                cocok_gerakan = False

        if cari_tanggal != "":
            if data["tanggal"] != cari_tanggal:
                cocok_tanggal = False

        if cocok_gerakan and cocok_tanggal:
            hasil.append(data)

    return hasil


def data_awal_contoh():
    # Data contoh awal saat aplikasi pertama kali dibuka
    daftar_awal = [
        LatihanDada("2026-11-18", "Bench Press", 40, 10, 3, True),
        LatihanPunggung("2026-11-19", "Lat Pulldown", 35, 12, 3, False),
        LatihanKaki("2026-11-20", "Squat", 60, 8, 4, True),
    ]

    hasil = []
    for item in daftar_awal:
        hasil.append(item.to_dict())
    return hasil
