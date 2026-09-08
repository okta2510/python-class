def hello(text):
    print(text)


hello("Hello Python1")
hello("welcome back")


def salam(nama):
    print("Halo selamat datang maba 2026, ", nama)


salam("Andi")
salam("Budi")

def tambah(a, b):
    if(b<0):
        b=0
    hasil = a + b
    print(hasil)


tambah(5,-1)


def biodata(nama, umur, kota):
    print("Nama:", nama)
    if(umur <= 12):
        print("umur adek:", umur)
    elif(umur <= 18):
        print("umur Kakak:", umur)
    elif(umur <= 27):
        print("umur Mas/Mba:", umur)
    else:
        print("umur:", umur)
    print("Kota:", kota)


biodata("Rina", 10, "Bandung")


def luas_persegi(sisi):
    return sisi * sisi

print("diberikan sisi = 5 berapa luas persegi?")
luas = luas_persegi(5)
print(f"luas persegi = {luas}")


def luas_persegi_panjang(pj,lb):
    print(f"parameter panjang {pj}, lebar {lb}")
    return pj * lb

print("diberikan sisi = 5 berapa luas persegi panjang?")
# luas = luas_persegi_panjang(lb=4,pj=2)
luas = luas_persegi_panjang(2, 4)
print(f"luas persegi panjang = {luas}")



def cek_ganjil_genap(x):
    status = 'genap'
    if(x%2 == 1):
        status ="ganjil"
    return status

print(cek_ganjil_genap(2))


tambah = lambda a,b: a+b
print(f"tambah(3,5) : {tambah(3,5)}")

def kalkulator(a, b, o):
    if o == '+': return a + b
    elif o == '-': return a - b
    elif o == '*': return a * b
    elif o == '/': return a / b if b != 0 else "Error: Division by zero"
    else: return "Unknown operator"

# Example usage:
print(kalkulator(10, 5, '*'))  # Output: 50


    