class mesin:
    def __init__ (self,tipe):
        self.tipe =tipe

    def info_mesin(self):
        return f"mesin {self.tipe}"

class mobil:
    def __init__(self,merek,mesin):
        self.merek = merek
        self.mesin = mesin

    def info_mobil (self):
        return f"{self.merek} dengan {self.mesin.info_mesin()}"

m = mesin("v8")
mobil =mobil("toyota",m)
print(mobil.info_mobil())
