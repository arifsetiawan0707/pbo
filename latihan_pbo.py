class Karakter : 
    def __init__(self, nama, usia, berat_badan, tinggi_badan):
        self.nama = nama
        self.usia = usia
        self.tinggi = tinggi_badan
        self.berat = berat_badan

    def info_karakter(self):
        print(f"{self.nama} berumur {self.usia} tahun, memiliki tinggi badan {self.tinggi} dan {self.berat} adalah berat badannya.")

K = Karakter("Arif Setiawan", 19, 56, 169)

K.info_karakter()
