# Sistem Penitipan & Shelter Hewan (Happy Paws Shelter)

Mini project aplikasi CLI berbasis Python untuk menerapkan konsep **Object-Oriented Programming (OOP)**—khususnya *Inheritance*, *Method Overriding*, `super()`, *Polymorphism*, dan *Composition*—sebagai pengembangan langsung dari file latihan pewarisan kelas `Hewan`.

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
| **Method Overriding & Ekstensi (`super()`)** | `info()`, `bergerak()`, dan `hitung_biaya_harian()` di-*override* di tiap *subclass* dengan tetap memanggil implementasi induknya. |
| **Polymorphism** | Method `suara()`, `info()`, `bergerak()`, dan `hitung_biaya_harian()` dipanggil secara seragam pada elemen bertipe `Hewan` di dalam `daftar_hewan`. |
| **Method Spesifik Subclass** | `Anjing.latih()` hanya tersedia untuk objek bertipe `Anjing` (divalidasi menggunakan `isinstance(hewan, Anjing)`). |
| **Composition (*has-a*)** | Class `ShelterHewan` mengelola koleksi `list[Hewan]`, pembuatan ID otomatis, pencarian, adopsi, dan rekap pendapatan harian. |

## Perbaikan dari File Materi (`inheritance.py`)

| Aspek | File Materi (`inheritance.py`) | Mini Project (`tugas.py`) |
| :--- | :--- | :--- |
| **Bug `super().self.nama`** | `anjing.suara()` memicu `AttributeError` karena `super()` tidak memiliki atribut `self`. | Diperbaiki menjadi `self.nama` yang diwarisi langsung dari `Hewan`. |
| **Duplikasi output `loncat()`** | `kucing.loncat()` memanggil `super().loncat()` lalu mencetak kalimat yang sama persis. | Diganti menjadi `bergerak()` dengan perilaku tambahan yang berbeda di tiap *subclass*. |
| **Konvensi penamaan (PEP 8)** | Subclass ditulis huruf kecil (`kucing`, `anjing`). | Diseragamkan menjadi *PascalCase* (`Kucing`, `Anjing`, `Burung`). |
| **Pola output method** | Langsung menggunakan `print()` di dalam method. | Mengembalikan nilai (`return`) agar lebih fleksibel dan mudah diolah kembali. |
| **Cakupan *subclass*** | Terdiri dari 2 *subclass* (`kucing`, `anjing`). | Diperluas menjadi 3 *subclass* (`Kucing`, `Anjing`, `Burung`) dengan manager class `ShelterHewan`. |

## Hierarki & Arsitektur Class

```text
Hewan (Parent Class)
│   Atribut: id_hewan, nama, jenis, umur_tahun, energi, sudah_makan
│   Method : jenis_hewan(), info(), suara(), bergerak(), makan(), hitung_biaya_harian()
│
├── Kucing
│   ├── Atribut tambahan: warna_bulu, indoor
│   └── Override        : info(), suara(), bergerak(), hitung_biaya_harian()
│
├── Anjing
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

1. **Lihat semua hewan** — menampilkan informasi detail, suara, tarif harian, total hewan terdaftar, dan estimasi pendapatan harian shelter.
2. **Tambah hewan baru** — registrasi `Kucing`, `Anjing`, atau `Burung` dengan ID otomatis berurutan (`KCG-xxx`, `AJG-xxx`, `BRG-xxx`) dan validasi input.
3. **Interaksi dengan hewan** — pencarian ID *case-insensitive* untuk memberi makan, mengajak bergerak/bermain, mendengarkan suara, dan melatih perintah dasar (khusus `Anjing`).
4. **Hitung estimasi biaya penitipan** — menghitung total tarif berdasarkan durasi hari penitipan.
5. **Adopsi / Checkout hewan** — menghapus hewan dari daftar aktif shelter berdasarkan ID.
0. **Keluar** — mengakhiri sesi program.

**Mekanisme Energi:**
- Setiap hewan baru dimulai dengan `energi = 100` dan `sudah_makan = False`.
- `makan()` mengubah status menjadi sudah makan dan menambah energi `+30%` (maksimal `100%`).
- `bergerak()` mengurangi energi `15%` (ditolak jika energi `< 15%`).
- `Anjing.latih()` mengurangi energi `20%` (ditolak jika energi `< 20%`) dan mengubah status menjadi `terlatih = True`.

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

Saat dijalankan, sistem otomatis memuat tiga data awal (termasuk objek `Tiko` dan `Raka` dari materi `inheritance.py`):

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

> Catatan: file `inheritance.py` sengaja dibiarkan sesuai materi asli sebagai pembanding (baris `raka.suara()` akan memunculkan `AttributeError` karena `super().self.nama`).

## Contoh Output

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

## Ide Pengembangan Lanjutan

- **Abstract Base Class (`abc`)**: menjadikan `Hewan` sebagai `ABC` dengan `@abstractmethod` pada `suara()` agar setiap *subclass* baru wajib mengimplementasikannya.
- **Multilevel Inheritance**: menambahkan lapisan perantara seperti `Mamalia(Hewan)` dan `Unggas(Hewan)`.
- **Persistensi JSON**: menyimpan dan memuat `daftar_hewan` dari file `.json` agar data tetap tersimpan setelah program ditutup.

## Pengembang

- **Krisna Valencia Hidayat** — Ilmu Komputer (Kelas 3A-KOM), Semester 3, Fakultas Ilmu Komputer, UNIBA
- GitHub: [@valen32matcha](https://github.com/valen32matcha)