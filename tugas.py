from __future__ import annotations


class Hewan:
    def __init__(self, id_hewan: str, nama: str, jenis: str, umur_tahun: int):
        id_hewan = id_hewan.strip()
        nama = nama.strip()
        jenis = jenis.strip()

        if not id_hewan or not nama or not jenis:
            raise ValueError("ID hewan, nama, dan jenis tidak boleh kosong.")
        if umur_tahun < 0:
            raise ValueError("Umur hewan tidak boleh negatif.")

        self.id_hewan = id_hewan
        self.nama = nama
        self.jenis = jenis
        self.umur_tahun = umur_tahun
        self.energi = 100
        self.sudah_makan = False

    def jenis_hewan(self) -> str:
        return f"{self.nama} berjenis {self.jenis}"

    def info(self) -> str:
        status_makan = "Sudah makan" if self.sudah_makan else "Belum makan"
        return (
            f"[{self.id_hewan}] {self.nama} | Ras/Jenis: {self.jenis} | "
            f"Umur: {self.umur_tahun} thn | Energi: {self.energi}% | {status_makan}"
        )

    def suara(self) -> str:
        return f"{self.nama} mengeluarkan suara."

    def _kurangi_energi(self, jumlah: int) -> None:
        self.energi = max(0, self.energi - jumlah)
        if self.energi < 20:
            self.sudah_makan = False

    def bergerak(self) -> str:
        if self.energi < 15:
            return f"{self.nama} terlalu lelah ({self.energi}%). Beri makan dulu!"
        self._kurangi_energi(15)
        return f"{self.nama} aktif bergerak!"

    def makan(self) -> str:
        self.sudah_makan = True
        self.energi = min(100, self.energi + 30)
        return f"{self.nama} sudah makan. Energi sekarang {self.energi}%."

    def hitung_biaya_harian(self) -> int:
        return 30000


class Kucing(Hewan):
    def __init__(
        self,
        id_hewan: str,
        nama: str,
        jenis: str,
        umur_tahun: int,
        warna_bulu: str,
        indoor: bool = True,
    ):
        super().__init__(id_hewan, nama, jenis, umur_tahun)
        self.warna_bulu = warna_bulu.strip() or "Tidak disebutkan"
        self.indoor = indoor

    def info(self) -> str:
        lokasi = "Indoor" if self.indoor else "Outdoor"
        return f"{super().info()} | Warna Bulu: {self.warna_bulu} | Tipe: {lokasi}"

    def suara(self) -> str:
        return f"{self.nama} bersuara: Meow!"

    def bergerak(self) -> str:
        energi_awal = self.energi
        hasil = super().bergerak()
        if self.energi < energi_awal:
            return f"{hasil} Ia melompat lincah ke rak tinggi."
        return hasil

    def hitung_biaya_harian(self) -> int:
        tambahan = 10000 if self.indoor else 15000
        return super().hitung_biaya_harian() + tambahan


class Anjing(Hewan):
    TAMBAHAN_UKURAN = {"Kecil": 15000, "Sedang": 25000, "Besar": 35000}

    def __init__(
        self,
        id_hewan: str,
        nama: str,
        jenis: str,
        umur_tahun: int,
        ukuran: str,
        terlatih: bool = False,
    ):
        super().__init__(id_hewan, nama, jenis, umur_tahun)
        ukuran_bersih = ukuran.strip().capitalize()
        if ukuran_bersih not in self.TAMBAHAN_UKURAN:
            pilihan_valid = ", ".join(self.TAMBAHAN_UKURAN.keys())
            raise ValueError(f"Ukuran anjing tidak valid. Pilih: {pilihan_valid}.")
        self.ukuran = ukuran_bersih
        self.terlatih = terlatih

    def info(self) -> str:
        status_latih = "Terlatih" if self.terlatih else "Belum terlatih"
        return f"{super().info()} | Ukuran: {self.ukuran} | {status_latih}"

    def suara(self) -> str:
        return f"{self.nama} bersuara: Guk Guk!"

    def bergerak(self) -> str:
        energi_awal = self.energi
        hasil = super().bergerak()
        if self.energi < energi_awal:
            return f"{hasil} Ia berlari mengejar bola."
        return hasil

    def latih(self) -> str:
        if self.terlatih:
            return f"{self.nama} sudah terlatih perintah dasar."
        if self.energi < 20:
            return f"{self.nama} terlalu lelah untuk latihan ({self.energi}%)."
        self._kurangi_energi(20)
        self.terlatih = True
        return f"{self.nama} berhasil dilatih perintah dasar! Energi: {self.energi}%."

    def hitung_biaya_harian(self) -> int:
        return super().hitung_biaya_harian() + self.TAMBAHAN_UKURAN[self.ukuran]


class Burung(Hewan):
    def __init__(
        self,
        id_hewan: str,
        nama: str,
        jenis: str,
        umur_tahun: int,
        bisa_bicara: bool = False,
    ):
        super().__init__(id_hewan, nama, jenis, umur_tahun)
        self.bisa_bicara = bisa_bicara

    def info(self) -> str:
        kemampuan = "Bisa meniru kata" if self.bisa_bicara else "Berkicau biasa"
        return f"{super().info()} | Kemampuan: {kemampuan}"

    def suara(self) -> str:
        if self.bisa_bicara:
            return f"{self.nama} berkicau: Halo! Selamat datang!"
        return f"{self.nama} berkicau: Cuit cuit!"

    def bergerak(self) -> str:
        energi_awal = self.energi
        hasil = super().bergerak()
        if self.energi < energi_awal:
            return f"{hasil} Ia terbang memutari sangkar besar."
        return hasil

    def hitung_biaya_harian(self) -> int:
        tambahan = 12000 if self.bisa_bicara else 5000
        return super().hitung_biaya_harian() + tambahan


class ShelterHewan:
    def __init__(self, nama_shelter: str):
        self.nama_shelter = nama_shelter
        self.daftar_hewan: list[Hewan] = []
        self._counter_id = 1

    def generate_id(self, prefix: str) -> str:
        id_baru = f"{prefix}-{self._counter_id:03d}"
        self._counter_id += 1
        return id_baru

    def tambah_hewan(self, hewan: Hewan) -> None:
        self.daftar_hewan.append(hewan)

    def cari_hewan(self, id_hewan: str) -> Hewan | None:
        target = id_hewan.strip().upper()
        for hewan in self.daftar_hewan:
            if hewan.id_hewan.upper() == target:
                return hewan
        return None

    def adopsi_hewan(self, id_hewan: str) -> Hewan | None:
        hewan = self.cari_hewan(id_hewan)
        if hewan is not None:
            self.daftar_hewan.remove(hewan)
        return hewan

    def hitung_total_pendapatan_harian(self) -> int:
        return sum(hewan.hitung_biaya_harian() for hewan in self.daftar_hewan)


def input_teks_wajib(prompt: str, bisa_batal: bool = True) -> str | None:
    while True:
        nilai = input(prompt).strip()
        if bisa_batal and nilai.lower() == "batal":
            return None
        if nilai:
            return nilai
        print("Input tidak boleh kosong.")


def input_int(prompt: str, minimum: int = 0, bisa_batal: bool = False) -> int | None:
    while True:
        mentah = input(prompt).strip()
        if bisa_batal and mentah.lower() == "batal":
            return None
        try:
            nilai = int(mentah)
            if nilai >= minimum:
                return nilai
            print(f"Input minimal {minimum}.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")


def input_ya_tidak(prompt: str, bisa_batal: bool = False) -> bool | None:
    opsi = "y/n/batal" if bisa_batal else "y/n"
    while True:
        jawaban = input(f"{prompt} ({opsi}): ").strip().lower()
        if bisa_batal and jawaban == "batal":
            return None
        if jawaban in ("y", "ya"):
            return True
        if jawaban in ("n", "tidak"):
            return False
        pesan = (
            "Masukkan 'y', 'n', atau 'batal'."
            if bisa_batal
            else "Masukkan 'y' atau 'n'."
        )
        print(pesan)


def input_pilihan(
    prompt: str, opsi_valid: tuple[str, ...], bisa_batal: bool = True
) -> str | None:
    while True:
        pilihan = input(prompt).strip()
        if bisa_batal and pilihan.lower() == "batal":
            return None
        if pilihan in opsi_valid:
            return pilihan
        print(f"Pilihan tidak valid. Pilih salah satu: {', '.join(opsi_valid)}.")


def format_rupiah(nominal: int) -> str:
    return f"Rp{nominal:,.0f}".replace(",", ".")


def seed_data(shelter: ShelterHewan) -> None:
    shelter.tambah_hewan(
        Kucing(
            shelter.generate_id("KCG"), "Tiko", "Kucing Persia", 2, "Putih", indoor=True
        )
    )
    shelter.tambah_hewan(
        Anjing(
            shelter.generate_id("AJG"),
            "Raka",
            "Anjing Golden Retriever",
            3,
            "Besar",
            terlatih=False,
        )
    )
    shelter.tambah_hewan(
        Burung(shelter.generate_id("BRG"), "Milo", "Parkit", 1, bisa_bicara=True)
    )


def tampilkan_daftar_ringkas(shelter: ShelterHewan) -> bool:
    if not shelter.daftar_hewan:
        print("\nBelum ada hewan terdaftar.")
        return False

    print("\nDaftar ID hewan aktif:")
    for hewan in shelter.daftar_hewan:
        print(f" - {hewan.id_hewan} | {hewan.nama} ({type(hewan).__name__})")
    return True


def pilih_hewan_interaktif(shelter: ShelterHewan, prompt: str) -> Hewan | None:
    if not tampilkan_daftar_ringkas(shelter):
        return None
    id_target = input(f"{prompt} (atau ketik 'batal'): ").strip()
    if id_target.lower() == "batal":
        print("Aksi dibatalkan.")
        return None
    hewan = shelter.cari_hewan(id_target)
    if hewan is None:
        print("Hewan dengan ID tersebut tidak ditemukan.")
        return None
    return hewan


def menu_tampilkan_hewan(shelter: ShelterHewan) -> None:
    print(f"\n--- Daftar Hewan di {shelter.nama_shelter} ---")
    if not shelter.daftar_hewan:
        print("Belum ada hewan terdaftar.")
        return

    for hewan in shelter.daftar_hewan:
        print(hewan.info())
        print(f"   Suara : {hewan.suara()}")
        print(f"   Biaya : {format_rupiah(hewan.hitung_biaya_harian())}/hari")

    print(f"\nTotal hewan: {len(shelter.daftar_hewan)}")
    print(
        f"Estimasi pendapatan harian: "
        f"{format_rupiah(shelter.hitung_total_pendapatan_harian())}"
    )


def menu_tambah_hewan(shelter: ShelterHewan) -> None:
    print("\n--- Tambah Hewan Baru ---")
    print("(Ketik 'batal' kapan saja untuk kembali ke menu utama)")
    print("1. Kucing\n2. Anjing\n3. Burung")
    pilihan = input_pilihan("Pilih kategori (1-3): ", ("1", "2", "3"))
    if pilihan is None:
        print("Penambahan hewan dibatalkan.")
        return

    contoh_jenis = {
        "1": "Kucing Persia",
        "2": "Anjing Golden Retriever",
        "3": "Parkit",
    }[pilihan]

    nama = input_teks_wajib("Nama hewan: ")
    if nama is None:
        print("Penambahan hewan dibatalkan.")
        return

    jenis = input_teks_wajib(f"Ras / Jenis (mis. {contoh_jenis}): ")
    if jenis is None:
        print("Penambahan hewan dibatalkan.")
        return

    umur = input_int("Umur (tahun): ", minimum=0, bisa_batal=True)
    if umur is None:
        print("Penambahan hewan dibatalkan.")
        return

    if pilihan == "1":
        warna_input = input("Warna bulu (Enter jika tidak disebutkan): ").strip()
        if warna_input.lower() == "batal":
            print("Penambahan hewan dibatalkan.")
            return
        warna = warna_input or "Tidak disebutkan"
        indoor = input_ya_tidak("Apakah kucing indoor?", bisa_batal=True)
        if indoor is None:
            print("Penambahan hewan dibatalkan.")
            return
        hewan = Kucing(shelter.generate_id("KCG"), nama, jenis, umur, warna, indoor)
    elif pilihan == "2":
        print("Ukuran: 1. Kecil | 2. Sedang | 3. Besar")
        peta_ukuran = {"1": "Kecil", "2": "Sedang", "3": "Besar"}
        kode_ukuran = input_pilihan("Pilih ukuran (1-3): ", ("1", "2", "3"))
        if kode_ukuran is None:
            print("Penambahan hewan dibatalkan.")
            return
        ukuran = peta_ukuran[kode_ukuran]
        terlatih = input_ya_tidak("Apakah sudah terlatih?", bisa_batal=True)
        if terlatih is None:
            print("Penambahan hewan dibatalkan.")
            return
        hewan = Anjing(shelter.generate_id("AJG"), nama, jenis, umur, ukuran, terlatih)
    else:
        bisa_bicara = input_ya_tidak("Apakah bisa meniru kata?", bisa_batal=True)
        if bisa_bicara is None:
            print("Penambahan hewan dibatalkan.")
            return
        hewan = Burung(shelter.generate_id("BRG"), nama, jenis, umur, bisa_bicara)

    shelter.tambah_hewan(hewan)
    print(f"Berhasil menambahkan {hewan.nama} dengan ID {hewan.id_hewan}!")


def menu_interaksi_hewan(shelter: ShelterHewan) -> None:
    hewan = pilih_hewan_interaktif(shelter, "Masukkan ID hewan")
    if hewan is None:
        return

    print(f"\nDipilih: {hewan.jenis_hewan()}")
    print("1. Beri makan")
    print("2. Ajak bergerak / bermain")
    print("3. Dengarkan suara")
    opsi_aksi = ("1", "2", "3")
    if isinstance(hewan, Anjing):
        print("4. Latih perintah dasar (khusus Anjing)")
        opsi_aksi = ("1", "2", "3", "4")

    aksi = input_pilihan("Pilih aksi (atau ketik 'batal'): ", opsi_aksi)
    if aksi is None:
        print("Interaksi dibatalkan.")
        return

    if aksi == "1":
        print(hewan.makan())
    elif aksi == "2":
        print(hewan.bergerak())
    elif aksi == "3":
        print(hewan.suara())
    elif aksi == "4" and isinstance(hewan, Anjing):
        print(hewan.latih())


def menu_estimasi_biaya(shelter: ShelterHewan) -> None:
    hewan = pilih_hewan_interaktif(shelter, "Masukkan ID hewan")
    if hewan is None:
        return

    hari = input_int(
        "Jumlah hari penitipan (atau ketik 'batal'): ", minimum=1, bisa_batal=True
    )
    if hari is None:
        print("Perhitungan dibatalkan.")
        return

    biaya_dasar = Hewan.hitung_biaya_harian(hewan)
    tarif = hewan.hitung_biaya_harian()
    biaya_tambahan = tarif - biaya_dasar
    total = tarif * hari

    print(f"\nRincian tarif harian {hewan.nama} ({hewan.jenis}):")
    print(f"   Tarif dasar    : {format_rupiah(biaya_dasar)}/hari")
    print(f"   Biaya tambahan : {format_rupiah(biaya_tambahan)}/hari")
    print(f"   Total per hari : {format_rupiah(tarif)}/hari")
    print(
        f"Estimasi selama {hari} hari: "
        f"{format_rupiah(tarif)} x {hari} = {format_rupiah(total)}"
    )


def menu_adopsi_hewan(shelter: ShelterHewan) -> None:
    hewan = pilih_hewan_interaktif(
        shelter, "Masukkan ID hewan yang diadopsi/checkout"
    )
    if hewan is None:
        return

    if not input_ya_tidak(
        f"Yakin ingin mengadopsi/checkout {hewan.nama} ({hewan.id_hewan})?"
    ):
        print("Proses adopsi/checkout dibatalkan.")
        return

    shelter.adopsi_hewan(hewan.id_hewan)
    print(f"{hewan.nama} ({hewan.id_hewan}) telah diadopsi/keluar dari shelter.")


def main() -> None:
    shelter = ShelterHewan("Happy Paws Shelter")
    seed_data(shelter)

    while True:
        print(f"\n=== {shelter.nama_shelter} ===")
        print("1. Lihat semua hewan")
        print("2. Tambah hewan baru")
        print("3. Interaksi dengan hewan")
        print("4. Hitung estimasi biaya penitipan")
        print("5. Adopsi / Checkout hewan")
        print("0. Keluar")

        menu = input("Pilih menu: ").strip()
        if menu == "1":
            menu_tampilkan_hewan(shelter)
        elif menu == "2":
            menu_tambah_hewan(shelter)
        elif menu == "3":
            menu_interaksi_hewan(shelter)
        elif menu == "4":
            menu_estimasi_biaya(shelter)
        elif menu == "5":
            menu_adopsi_hewan(shelter)
        elif menu == "0":
            print("Terima kasih telah menggunakan sistem shelter.")
            break
        else:
            print("Menu tidak tersedia.")


if __name__ == "__main__":
    main()