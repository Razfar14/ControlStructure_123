a = float (input("Masukkan anggka pertama : "))
b = float (input("Masukkan angka kedua : "))
c = float (input("Masukkan angka ketiga : "))

if a >= b and a >= c:
    terbesar = a
elif b >= a and b >= c:
    terbesar = b
elif c >= a and c >= b:
    terbesar = c
else:
    print("Tidak ada nilai terbesar")

print("Nilai terbesar adalah : ", terbesar)