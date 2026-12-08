# GymLog — Proyek Akhir Dasar-Dasar Pemrograman

**GymLog** adalah aplikasi web berbasis **Python** dan **Streamlit** untuk membantu mahasiswa pemula di gym mencatat latihan, menghitung total volume secara otomatis, menyaring riwayat latihan, serta mendapatkan saran kenaikan beban (*progressive overload*).

## Identitas Kelompok
- **Nama Kelompok:** Kelompok 22
- **Program Studi:** Teknik Informatika — STT Terpadu Nurul Fikri
- **Kelas:** TI 02
- **Mata Kuliah:** Dasar-Dasar Pemrograman (KMIE11002TI)
- **Dosen Pengampu:** Pudy Prima, S.T., M.Kom.
- **Tautan Aplikasi (Deploy):** `https://gymlog-kelompok22-ti02.streamlit.app`

## Pembagian Peran Anggota
| No | Nama Anggota | NIM | Peran | Bagian yang Dikerjakan |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Dhezan Shakti Al Hajj | 0110226114 | Analis dan Perancang | `class Latihan`, `LatihanDada`, `LatihanPunggung`, `LatihanKaki`, validasi & rancangan alur data |
| 2 | Gays Gazalba | 0110226136 | Pengembang Logika | `hitung_volume()` rekursif, `saran_naik_beban()`, `filter_riwayat()` |
| 3 | Asyifa Fauziah | 0110226132 | Pengembang Antarmuka dan Deploy | `tampilan_form()`, `tampilan_riwayat()` di `app.py`, manajemen repo & deploy Streamlit |
| 4 | Razzan Rizqi Suwondo | 0110226120 | Penguji dan Dokumentasi | `uji_logika()` (input benar & salah) di `uji_logika.py`, `README.md`, slide presentasi |

## Fitur Utama & Penerapan Konsep DDP
1. **Catat Latihan** — Input tanggal, kelompok otot, gerakan, beban (kg), repetisi, set, dan status tuntas; disimpan ke *list of dictionary* pada `st.session_state` (*variabel, tipe data, operator, list, dictionary*).
2. **Validasi Input & Saran Naik Beban** — Validasi input kosong, format tanggal, angka negatif, dan input non-angka; serta keputusan bisnis saran naik beban `2,5 kg` bila semua set tuntas (*percabangan, operator perbandingan*).
3. **Hitung Volume (Rekursif)** — Menghitung volume per sesi (`beban × repetisi × set`) serta total volume kumulatif secara rekursif (*fungsi, perulangan, rekursif*).
4. **Riwayat dan Filter** — Menyaring riwayat latihan berdasarkan nama gerakan dan/atau tanggal (*percabangan, perulangan, modul*).
5. **Jenis Latihan (OOP & Inheritance)** — Class induk `Latihan` dan class turunan `LatihanDada`, `LatihanPunggung`, serta `LatihanKaki` yang memakai ulang atribut/method induk (*class, objek, inheritance*).

## Struktur Repositori
```text
gymlog-kelompok22/
├── app.py              # Antarmuka web Streamlit (komponen dasar)
├── logika.py           # Class Latihan (+ turunan), validasi, dan fungsi logika
├── uji_logika.py       # Pengujian otomatis untuk input benar dan input salah
├── requirements.txt    # Daftar dependensi (streamlit)
└── README.md           # Dokumentasi proyek, referensi, dan catatan penggunaan AI
```

## Cara Menjalankan Secara Lokal
1. Pastikan Python 3 sudah terpasang.
2. Instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan pengujian logika:
   ```bash
   python uji_logika.py
   ```
4. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run app.py
   ```

## Referensi & Catatan Penggunaan AI
- **Referensi:**
  - Dokumentasi Python 3: https://docs.python.org/3/
  - Dokumentasi Streamlit: https://docs.streamlit.io/
  - RPS Dasar-Dasar Pemrograman (KMIE11002TI), STT Terpadu Nurul Fikri.
- **Penggunaan Asisten AI:**
  - Asisten AI digunakan sebagai alat bantu untuk memahami konsep pemrograman (OOP, rekursi, dan `st.session_state` Streamlit), menyusun struktur validasi dan kasus uji, serta membantu menelusuri penyebab error saat pengembangan. Seluruh anggota kelompok meninjau dan memahami kode yang digunakan.
