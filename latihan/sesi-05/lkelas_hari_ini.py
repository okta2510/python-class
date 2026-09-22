# class Mahasiswa:
    # pass
print("________class_Mahasiswa________")
class Mahasiswa:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur


mhs1 = Mahasiswa("anto", 20)
mhs2 = Mahasiswa("budi", 21)

print(mhs1.nama)
print(mhs1.umur)
print(mhs2.nama)
print(mhs2.umur)

print("________class_Laptop________")

class Laptop:
    def __init__(self, merk):
       self.merk=merk

laptop1 = Laptop("Lenovo")

print(laptop1.merk)


print("________class_User________")

class User:
    pass


user1 = User
user1.username = "Kinan"

print(user1.username)

print("________class_Hewan________")

class Hewan:

    def __init__(self, nama, tipe):
        self.nama = nama
        self.tipe = tipe

    def suara(self):
        print(self.nama, "mengeluarkan suara")


kucing = Hewan("Milo")

kucing.suara()