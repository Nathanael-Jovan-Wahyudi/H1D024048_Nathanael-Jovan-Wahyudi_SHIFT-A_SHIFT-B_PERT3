#  Tugas Praktikum 3 - Logika Fuzzy 2 (Studi Kasus 1: Toko Hewan)
#  Nama         : Nathanael Jovan Wahyudi
#  NIM          : H1D024048
#  Shift baru   : B



import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Variabel Input
barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
barang_terjual['rendah'] = fuzz.trimf(barang_terjual.universe, [0, 0, 50])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [25, 50, 75])
barang_terjual['tinggi'] = fuzz.trimf(barang_terjual.universe, [50, 100, 100])

permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 150])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [150, 300, 300])

harga = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga')
harga['murah'] = fuzz.trimf(harga.universe, [0, 0, 50000])
harga['sedang'] = fuzz.trimf(harga.universe, [30000, 50000, 80000])
harga['mahal'] = fuzz.trimf(harga.universe, [50000, 100000, 100000])

profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')
profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 1500000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 3000000])
profit['tinggi'] = fuzz.trimf(profit.universe, [2500000, 4000000, 4000000])

# Variabel Output
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')
stok['sedang'] = fuzz.trimf(stok.universe, [100, 500, 900])
stok['banyak'] = fuzz.trimf(stok.universe, [500, 1000, 1000])

# Aturan Fuzzy (6 aturan)
rule1 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(barang_terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# Sistem Kontrol
stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
stok_sim = ctrl.ControlSystemSimulation(stok_ctrl)

# Fungsi untuk mendapatkan status linguistik
def get_status_barang(nilai):
    if nilai <= 25:
        return "Rendah"
    elif nilai >= 75:
        return "Tinggi"
    return "Sedang"

def get_status_permintaan(nilai):
    if nilai <= 75:
        return "Rendah"
    elif nilai >= 225:
        return "Tinggi"
    return "Sedang"

def get_status_harga(nilai):
    if nilai <= 25000:
        return "Murah"
    elif nilai >= 75000:
        return "Mahal"
    return "Sedang"

def get_status_profit(nilai):
    if nilai <= 1000000:
        return "Rendah"
    elif nilai >= 3000000:
        return "Tinggi"
    return "Sedang"

def get_status_stok(nilai):
    if nilai <= 400:
        return "Sedang"
    elif nilai >= 700:
        return "Banyak"
    return "Sedang-Banyak"

# Main Program
print("=" * 55)
print("  SISTEM FUZZY MAMDANI - STOK MAKANAN TOKO HEWAN")
print("  (Udin Pet Shop)")
print("=" * 55)

input_barang = float(input("Masukkan jumlah barang terjual (0-100)    : "))
input_permintaan = float(input("Masukkan jumlah permintaan (0-300)        : "))
input_harga = float(input("Masukkan harga per item (0-100000 Rp)     : "))
input_profit = float(input("Masukkan profit (0-4000000 Rp)            : "))

stok_sim.input['barang_terjual'] = input_barang
stok_sim.input['permintaan'] = input_permintaan
stok_sim.input['harga'] = input_harga
stok_sim.input['profit'] = input_profit

try:
    stok_sim.compute()
    output_stok = stok_sim.output['stok']

    print("\n" + "-" * 55)
    print(f"  Barang Terjual  : {input_barang:.0f} unit ({get_status_barang(input_barang)})")
    print(f"  Permintaan      : {input_permintaan:.0f} unit ({get_status_permintaan(input_permintaan)})")
    print(f"  Harga per Item  : Rp {input_harga:,.0f} ({get_status_harga(input_harga)})")
    print(f"  Profit          : Rp {input_profit:,.0f} ({get_status_profit(input_profit)})")
    print("-" * 55)
    print(f"  >> Stok Makanan : {output_stok:.2f} unit ({get_status_stok(output_stok)})")
    print("-" * 55)
except Exception as e:
    print(f"\n[ERROR] Tidak dapat menghitung: {e}")
    print("Kemungkinan tidak ada aturan fuzzy yang cocok dengan input.")
