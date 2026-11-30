class Karakter:
    def __init__(self,nama,tinggi,beratbadan):
        self.nama = nama
        self.tinggi = tinggi
        self.berat = beratbadan

    def info_karakter(self):
        print(f"{self.nama} memiliki ketinggian {self.tinggi} dan berat badan {self.berat}")

    def akt(self):
        print(f"{self.nama} sedang mengerjakan tugas")

K = Karakter("Arif Setiawan", 168, 55)

K.info_karakter()
K.akt()