
gaji = [5000000, 6500000, 9500000]   # A, B, C


persen_lembur = [30, 32, 34, 36, 38] # 1,2,3,4,>=5 jam


gol = input("Masukkan Golongan (A/B/C): ").upper()

if gol == "A":
    idx = 0
elif gol == "B":
    idx = 1
elif gol == "C":
    idx = 2
else:
    print("Golongan tidak valid!")
    exit()

gaji_pokok = gaji[idx]


jam = int(input("Masukkan jumlah jam lembur: "))


if jam == 1:
    persen = persen_lembur[0]
elif jam == 2:
    persen = persen_lembur[1]
elif jam == 3:
    persen = persen_lembur[2]
elif jam == 4:
    persen = persen_lembur[3]
elif jam >= 5:
    persen = persen_lembur[4]
else:
    persen = 0


gaji_lembur = gaji_pokok * persen / 100


total = gaji_pokok + gaji_lembur


print("\n=== HASIL PERHITUNGAN ===")
print("Golongan            :", gol)
print("Gaji Pokok          : Rp", gaji_pokok)
print("Jam Lembur          :", jam)
print("Persen Lembur       :", persen, "%")
print("Gaji Lembur         : Rp", int(gaji_lembur))
print("Total Gaji          : Rp", int(total))
