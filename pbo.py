class Mobil:
    def __init__(self,merk,mesin):
        self.merk = merk
        self.mesin = mesin
    def info1(self):
        print(f"{self.merk}")

    def info2(self):
        print(f"{self.merk} dengan mesin {self.mesin}")

m = Mobil("toyota", "V8")

m.info2()