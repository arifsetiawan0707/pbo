class restoran:
    def __init__(self,nama,jenis,open,close):
        self.nama = nama
        self.jenis = jenis
        self.open = open
        self.close = close

    def describe_restaurant(self):
        print(f"nama restoran : {self.nama},")
        print(f"jenis makanan : {self.jenis}")
        print(f"buka jam : {self.open}")
        print(f"tutup jam : {self.close}")
        
    def buka(self):
        print(f"sekarang buka!!!")


restaurant=restoran("ampera","ikan bakar", "08.00", "24.00")
restaurant1=restoran("rumah makan","ayam bakar", "08.00", "24.00")
restaurant2=restoran("ramen tokyo","iciraku ramen", "08.00", "24.00")
restaurant3=restoran("sushi food","cumi bakar", "08.00", "24.00")

restaurant.describe_restaurant()
restaurant.buka()

restaurant1.describe_restaurant()
restaurant1.buka()

restaurant2.describe_restaurant()
restaurant2.buka()

restaurant3.describe_restaurant()
restaurant3.buka()

