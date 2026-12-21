class Hewan:
    def __init__(self, nama, jenis):
        self.nama = nama
        self.jenis = jenis
    def jenis_hewan(self):
        print(f"{self.nama} berjenis {self.jenis}")
    def info(self):
        print(f"Nama: {self.nama}, Jenis: {self.jenis}")
    def loncat(self):
        print(f"{self.nama} melompat!")

class kucing(Hewan):
    def __init__(self, nama, jenis, warna_bulu):
        super().__init__(nama, jenis)
        self.warna_bulu = warna_bulu

    def suara(self):
        print(f"{self.nama} bersuara Meow!")

    def loncat(self):
        super().loncat()
        print(f"{self.nama} melompat!")

class anjing(Hewan):
    def suara(self):
        print(f"{super().self.nama} bersuara Guk Guk!")

tiko = kucing("Tiko", "Kucing Persia", "Putih")
raka = anjing("Raka", "Anjing Golden Retriever")

tiko.jenis_hewan()
tiko.suara()
tiko.loncat()
raka.jenis_hewan()
raka.suara()
print(tiko.warna_bulu)