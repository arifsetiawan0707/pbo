class laptop:
    def __init__(self,merk):
        self.merk = merk

    def info_laptop(self):
        print(f"{self.merk}")

class spesifikasi:
    def __init__(self, laptop, tipe, RAM, penyimpanan,):
        self.tipe = tipe
        self.RAM = RAM
        self.penyimpanan = penyimpanan
        self.laptop = laptop
       

    def info_spesifikasi(self):
        print(f"{self.laptop.info_laptop()} spesifikasi {self.tipe} dengan RAM {self.RAM} dan penyimpanan {self.penyimpanan}")

L = laptop("asus TUF")
S = spesifikasi(L, "intel core i7", 16, "1TB")

print(S.info_spesifikasi())