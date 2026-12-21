# Sistem Penitipan & Shelter Hewan (Happy Paws Shelter)

Mini project aplikasi CLI berbasis Python untuk menerapkan konsep **Object-Oriented Programming (OOP)**, khususnya *Inheritance*, *Method Overriding*, `super()`, *Polymorphism*, dan *Composition* sebagai pengembangan langsung dari file latihan pewarisan kelas `Hewan`.

Aplikasi ini berjalan menggunakan *standard library* Python tanpa dependensi eksternal.

## Struktur Repositori

```text
tugas_inheritance/
├── inheritance.py   # File materi latihan dasar OOP (Hewan, kucing, anjing)
├── tugas.py         # Mini project utama: Happy Paws Shelter (CLI)
└── README.md        # Dokumentasi proyek
```

## Konsep OOP yang Diterapkan

| Konsep | Implementasi di `tugas.py` |
| :--- | :--- |
| **Inheritance** | `Kucing`, `Anjing`, dan `Burung` mewarisi atribut dan method dasar dari parent class `Hewan`. |
| **Constructor Chaining (`super().__init__()`)** | Setiap *subclass* meneruskan `id_hewan`, `nama`, `jenis`, dan `umur_tahun` ke `Hewan`, lalu menambahkan atribut khusus masing-masing. |
| **Method Overriding & Ekstensi (`super()`)** | `info()`, `bergerak()`, dan `hitung_biaya_harian()` di-*override* dengan memanggil implementasi induk via `super()`, sedangkan `suara()` di-*override* penuh di tiap *subclass*. |
| **Polymorphism** | Method `suara()`, `info()`, `bergerak()`, dan `hitung_biaya_harian()` dipanggil secara seragam pada objek bertipe `Hewan` (baik di `daftar_hewan` maupun hasil pencarian ID). |
| **Method Spesifik Subclass** | `Anjing.latih()` hanya tersedia untuk objek bertipe `Anjing` (divalidasi menggunakan `isinstance(hewan, Anjing)`). |
| **Composition (*has-a*)** | Class `ShelterHewan` mengelola koleksi `list[Hewan]`, pembuatan ID otomatis, pencarian, adopsi, dan rekap pendapatan harian. |

## Hierarki & Arsitektur Class

```text
Hewan (Parent Class)
│   Atribut: id_hewan, nama, jenis, umur_tahun, energi, sudah_makan
│   Method : jenis_hewan(), info(), suara(), _kurangi_energi(), bergerak(), makan(), hitung_biaya_harian()
│
├── Kucing
│   ├── Atribut tambahan: warna_bulu, indoor
│   └── Override        : info(), suara(), bergerak(), hitung_biaya_harian()
│
├── Anjing
│   ├── Konstanta class : TAMBAHAN_UKURAN
│   ├── Atribut tambahan: ukuran ("Kecil" | "Sedang" | "Besar"), terlatih
│   ├── Override        : info(), suara(), bergerak(), hitung_biaya_harian()
│   └── Method khusus   : latih()
│
└── Burung
    ├── Atribut tambahan: bisa_bicara
    └── Override        : info(), suara(), bergerak(), hitung_biaya_harian()

ShelterHewan (Manager Class / Composition)
├── Atribut: nama_shelter, daftar_hewan (list[Hewan]), _counter_id
└── Method : generate_id(), tambah_hewan(), cari_hewan(), adopsi_hewan(), hitung_total_pendapatan_harian()
```

## Fitur Aplikasi

- **1. Lihat semua hewan** — menampilkan informasi detail, suara, tarif harian, total hewan terdaftar, dan estimasi pendapatan harian shelter.
- **2. Tambah hewan baru** — registrasi `Kucing`, `Anjing`, atau `Burung` dengan ID otomatis berurutan secara global (`KCG-xxx`, `AJG-xxx`, `BRG-xxx`), validasi ketat untuk tiap pilihan (termasuk ukuran anjing), contoh ras/jenis per kategori, dan opsi ketik `batal` di setiap langkah.
- **3. Interaksi dengan hewan** — menampilkan daftar ID aktif, pencarian ID *case-insensitive*, opsi `batal`, serta aksi memberi makan, mengajak bergerak/bermain, mendengarkan suara, dan melatih perintah dasar (khusus `Anjing`).
- **4. Hitung estimasi biaya penitipan** — menampilkan daftar ID aktif, opsi `batal`, rincian tarif dasar, biaya tambahan, total tarif harian, dan estimasi total biaya berdasarkan durasi hari penitipan.
- **5. Adopsi / Checkout hewan** — menampilkan daftar ID aktif, opsi `batal`, dan meminta konfirmasi `(y/n)` sebelum menghapus hewan dari shelter.
- **0. Keluar** — mengakhiri sesi program.

**Mekanisme Energi & Validasi:**
- Validasi di konstruktor (`__init__()`): `id_hewan`, `nama`, dan `jenis` tidak boleh kosong, `umur_tahun >= 0`, serta `ukuran` pada `Anjing` wajib bernilai `Kecil`, `Sedang`, atau `Besar`.
- Setiap hewan baru dimulai dengan `energi = 100` dan `sudah_makan = False`.
- `makan()` mengubah status menjadi sudah makan dan menambah energi `+30%` (maksimal `100%`).
- `bergerak()` mengurangi energi `15%` (ditolak jika energi `< 15%`).
- `Anjing.latih()` mengurangi energi `20%` (ditolak jika anjing sudah berstatus terlatih atau energi `< 20%`) dan mengubah status menjadi `terlatih = True`.
- Status `sudah_makan` otomatis kembali menjadi `False` ketika energi turun di bawah `20%` setelah beraktivitas.

> Catatan penyimpanan: data hewan disimpan di memori selama program berjalan dan akan kembali ke data awal setiap kali program dijalankan ulang.

## Skema Tarif Penitipan Harian

Tarif dasar semua hewan adalah **Rp30.000/hari** ditambah biaya spesifik per *subclass*:

| Kategori | Kondisi | Biaya Tambahan | Total Tarif/Hari |
| :--- | :--- | :--- | :--- |
| **Kucing** | Indoor | Rp10.000 | Rp40.000 |
| **Kucing** | Outdoor | Rp15.000 | Rp45.000 |
| **Anjing** | Ukuran Kecil | Rp15.000 | Rp45.000 |
| **Anjing** | Ukuran Sedang | Rp25.000 | Rp55.000 |
| **Anjing** | Ukuran Besar | Rp35.000 | Rp65.000 |
| **Burung** | Berkicau biasa | Rp5.000 | Rp35.000 |
| **Burung** | Bisa meniru kata | Rp12.000 | Rp42.000 |

## Data Awal (Seed Data)

Saat dijalankan, fungsi `seed_data()` otomatis memuat tiga data awal lengkap dengan atributnya masing-masing (termasuk objek `Tiko` dan `Raka` dari materi `inheritance.py`), sehingga perhitungan biaya dapat langsung ditampilkan tanpa meminta input ulang:

| ID | Nama | Kategori | Jenis / Ras | Umur | Detail Khusus | Tarif/Hari |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `KCG-001` | Tiko | Kucing | Kucing Persia | 2 thn | Warna Putih, Indoor | Rp40.000 |
| `AJG-002` | Raka | Anjing | Anjing Golden Retriever | 3 thn | Ukuran Besar, Belum terlatih | Rp65.000 |
| `BRG-003` | Milo | Burung | Parkit | 1 thn | Bisa meniru kata | Rp42.000 |

Total estimasi pendapatan harian awal: **Rp147.000**.

## Cara Menjalankan

### Prasyarat
- Python 3.10 atau lebih baru (tidak memerlukan instalasi library tambahan).

### Langkah Eksekusi

```bash
git clone [https://github.com/valen32matcha/tugas_inheritance.git](https://github.com/valen32matcha/tugas_inheritance.git)
cd tugas_inheritance
python tugas.py
```

> Catatan: file `inheritance.py` sengaja dibiarkan sesuai materi asli sebagai pembanding (baris `raka.suara()` akan memunculkan `AttributeError` karena `super().self.nama`). Pada `tugas.py`, bug tersebut diperbaiki menjadi `self.nama`, penamaan class diseragamkan ke *PascalCase*, method mengembalikan string (`return`) alih-alih langsung `print()`, dan `loncat()` disesuaikan menjadi `bergerak()` agar relevan untuk *subclass* `Burung`.

## Contoh Output

**Melihat daftar hewan (Menu 1):**

```text
=== Happy Paws Shelter ===
1. Lihat semua hewan
2. Tambah hewan baru
3. Interaksi dengan hewan
4. Hitung estimasi biaya penitipan
5. Adopsi / Checkout hewan
0. Keluar
Pilih menu: 1

--- Daftar Hewan di Happy Paws Shelter ---
[KCG-001] Tiko | Ras/Jenis: Kucing Persia | Umur: 2 thn | Energi: 100% | Belum makan | Warna Bulu: Putih | Tipe: Indoor
   Suara : Tiko bersuara: Meow!
   Biaya : Rp40.000/hari
[AJG-002] Raka | Ras/Jenis: Anjing Golden Retriever | Umur: 3 thn | Energi: 100% | Belum makan | Ukuran: Besar | Belum terlatih
   Suara : Raka bersuara: Guk Guk!
   Biaya : Rp65.000/hari
[BRG-003] Milo | Ras/Jenis: Parkit | Umur: 1 thn | Energi: 100% | Belum makan | Kemampuan: Bisa meniru kata
   Suara : Milo berkicau: Halo! Selamat datang!
   Biaya : Rp42.000/hari

Total hewan: 3
Estimasi pendapatan harian: Rp147.000
```

**Menghitung estimasi biaya penitipan (Menu 4):**

```text
Pilih menu: 4

Daftar ID hewan aktif:
 - KCG-001 | Tiko (Kucing)
 - AJG-002 | Raka (Anjing)
 - BRG-003 | Milo (Burung)
Masukkan ID hewan (atau ketik 'batal'): KCG-001
Jumlah hari penitipan (atau ketik 'batal'): 5

Rincian tarif harian Tiko (Kucing Persia):
   Tarif dasar    : Rp30.000/hari
   Biaya tambahan : Rp10.000/hari
   Total per hari : Rp40.000/hari
Estimasi selama 5 hari: Rp40.000 x 5 = Rp200.000
```

## Developer

- **Krisna Valencia Hidayat** — Ilmu Komputer (Kelas 3A-KOM), Semester 3, Fakultas Ilmu Komputer, UNIBA
- GitHub: [@valen32matcha](https://github.com/valen32matcha)