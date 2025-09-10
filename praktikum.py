a=3
print(type(a))
print("hallo python")

#data float
b=4,5
print(type(b))
#data str
nama="sinta"
print(type(nama))
#data list
angka=[1,2,3,4,5]
print(type(angka))
angka.append(6)
print(angka)

# 1. Variabel dan Tipe Data
a = 10               # int
b = 3.14             # float
c = "Hello Python"   # string
d = [1, 2, 3]        # list

print("1. Variabel dan Tipe Data")
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print("-" * 40)

# 2. List dan Manipulasi
belanja = ["beras", "minyak", "telur"]

# tambahkan gula dan kopi
belanja.append("gula")
belanja.append("kopi")

print("2. List Belanja:")
for item in belanja:
    print(item)
print("-" * 40)

# 3. Dictionary
harga_belanja = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

print("3. Harga Belanja:")
total = 0
for barang, harga in harga_belanja.items():
    print(f"{barang} : Rp{harga}")
    total += harga
print(f"Total belanja: Rp{total}")
print("-" * 40)

# 4. Fungsi menghitung luas dan keliling lingkaran
import math
def hitung_lingkaran(r):
    luas = math.pi * (r ** 2)
    keliling = 2 * math.pi * r
    return luas, keliling

print("4. Hitung Lingkaran:")
r = 7
luas, keliling = hitung_lingkaran(r)
print(f"Jari-jari = {r}")
print(f"Luas = {luas:.2f}")
print(f"Keliling = {keliling:.2f}")
print("-" * 40)

# 5. Percabangan (input usia)
usia = int(input("Masukkan usia: "))
if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")
