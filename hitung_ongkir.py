# Nama : Matius Febrian Christo
# Kelas : IF104
# NIM : 250401010421

#Define fungsi hitung ongkir
def hitung_ongkir(berat: int, anggota: str):
    #validasi rentang berat paket 1 sampai 10 
    if berat < 1 or berat > 10:
        return "Paket ditolak!"
    
    #hitung biaya ongkir 
    if berat <= 2:
        biaya_ongkir = 10000
    else:
        biaya_ongkir = 10000 + (berat - 2) * 3000

    #diskon untuk anggota
    if anggota == "anggota":
        biaya_ongkir = int(biaya_ongkir * 0.9)

    return biaya_ongkir

#fungsi format rupiah
def format_rupiah(angka, pakai_desimal=False):
  if pakai_desimal:
    # Format dengan titik sebagai pemisah ribuan dan koma untuk desimal
    teks = f"{angka:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
  else:
    teks = f"{round(angka):,}".replace(",", ".")
  return f"Rp {teks}"

#Data hari ini
data_paket = [(2, "anggota"), (5, "umum"), (0, "anggota"), (3, "anggota")]

total_pendapatan = 0
jumlah_paket_ditolak = 0

print("====================================")
print("=== Rekap Ongkir Harian Koperasi ===")
print("====================================")

#Perulangan untuk menghitung ongkir setiap paket
for i, (berat, anggota) in enumerate(data_paket, start=1):
    hasil = hitung_ongkir(berat, anggota)
    if hasil == "Paket ditolak!":
        jumlah_paket_ditolak += 1
        print(f"Paket {i}: Berat {berat} kg => \u274c {hasil} Berat paket diluar rentang. (1-10 kg)")
    else:
        total_pendapatan += hasil
        print(f"Paket {i}: Berat {berat} kg => \u2705 Paket diterima! Biaya Ongkir: {format_rupiah(hasil)}")

print("====================================")
print(f"Total Pendapatan Hari Ini: {format_rupiah(total_pendapatan)}")
print(f"Jumlah Paket Ditolak: {jumlah_paket_ditolak}")