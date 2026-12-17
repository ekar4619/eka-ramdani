# TOKO BERKAH PANCOR - Kasir & Pemecah Kembalian Cerdas
# Oleh : [NAMA KAMU] - PI 1A

print("=====================================")
print("      TOKO BERKAH PANCOR")
print("=====================================")
print("Barang 1 : Buku Tulis Sidu - Rp 7500")
print("Barang 2 : Pulpen Gel Hitam - Rp 3500")
print("=====================================")

# DEKLARASI HARGA (Unik milik sendiri)
harga1 = 7500
harga2 = 3500
nama_barang1 = "Buku Tulis Sidu"
nama_barang2 = "Pulpen Gel Hitam"

# INPUT
qty1 = int(input("Jumlah Buku Tulis Sidu : "))
qty2 = int(input("Jumlah Pulpen Gel Hitam : "))
uang_bayar = int(input("Uang yang dibayarkan : Rp "))

# PROSES
total1 = qty1 * harga1
total2 = qty2 * harga2
total_belanja = total1 + total2
kembalian = uang_bayar - total_belanja
uang_cukup = uang_bayar >= total_belanja

# PEMECAH KEMBALIAN pakai // dan %
lembar_10000 = kembalian // 10000
sisa = kembalian % 10000
lembar_5000 = sisa // 5000
sisa = sisa % 5000
lembar_2000 = sisa // 2000
sisa = sisa % 2000
lembar_1000 = sisa // 1000
sisa = sisa % 1000
koin_500 = sisa // 500
sisa = sisa % 500
koin_200 = sisa // 200
sisa = sisa % 200
koin_100 = sisa // 100

# OUTPUT
print("\n=========== STRUK BELANJA ===========")
print(f"{nama_barang1} x {qty1} = Rp {total1}")

print(f"{nama_barang2} x {qty2} = Rp {total2}")
print(f"Total Belanja : Rp {total_belanja}")
print(f"Uang Bayar    : Rp {uang_bayar}")
print(f"Kembalian     : Rp {kembalian}")
print(f"Uang Cukup?   : {uang_cukup}")
print("----- Rincian Kembalian -----")
print(f"Rp 10000 : {lembar_10000} lembar")
print(f"Rp 5000  : {lembar_5000} lembar")
print(f"Rp 2000  : {lembar_2000} lembar")
print(f"Rp 1000  : {lembar_1000} lembar")
print(f"Rp 500   : {koin_500} koin")
print(f"Rp 200   : {koin_200} koin")
print(f"Rp 100   : {koin_100} koin")
print("Terima kasih sudah belanja!")