class Hewan:
    def __init__(self, nama, jenis, umur):
        self.nama = nama
        self.jenis = jenis
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama} | Jenis: {self.jenis} | Umur: {self.umur} th"

    def suara(self):
        print(f"{self.nama} mengeluarkan suara.")

    def hitung_biaya(self, hari):
        return 50000 * hari


class Kucing(Hewan):
    def __init__(self, nama, jenis, umur, warna_bulu):
        super().__init__(nama, jenis, umur)
        self.warna_bulu = warna_bulu

    def info(self):
        return f"{super().info()} | Warna Bulu: {self.warna_bulu}"

    def suara(self):
        print(f"{self.nama}: Meow!")

    def hitung_biaya(self, hari):
        return 60000 * hari


# Lanjutkan class Anjing, Burung, dan menu CLI menggunakan while loop di sini