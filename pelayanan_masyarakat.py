import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Variabel Input
kej_informasi = ctrl.Antecedent(np.arange(0, 101, 1), 'kej_informasi')
kej_informasi['tidak_memuaskan'] = fuzz.trapmf(kej_informasi.universe, [0, 0, 60, 75])
kej_informasi['cukup_memuaskan'] = fuzz.trimf(kej_informasi.universe, [60, 75, 90])
kej_informasi['memuaskan'] = fuzz.trapmf(kej_informasi.universe, [75, 90, 100, 100])

kej_persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'kej_persyaratan')
kej_persyaratan['tidak_memuaskan'] = fuzz.trapmf(kej_persyaratan.universe, [0, 0, 60, 75])
kej_persyaratan['cukup_memuaskan'] = fuzz.trimf(kej_persyaratan.universe, [60, 75, 90])
kej_persyaratan['memuaskan'] = fuzz.trapmf(kej_persyaratan.universe, [75, 90, 100, 100])

kem_petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kem_petugas')
kem_petugas['tidak_memuaskan'] = fuzz.trapmf(kem_petugas.universe, [0, 0, 60, 75])
kem_petugas['cukup_memuaskan'] = fuzz.trimf(kem_petugas.universe, [60, 75, 90])
kem_petugas['memuaskan'] = fuzz.trapmf(kem_petugas.universe, [75, 90, 100, 100])

ket_sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'ket_sarpras')
ket_sarpras['tidak_memuaskan'] = fuzz.trapmf(ket_sarpras.universe, [0, 0, 60, 75])
ket_sarpras['cukup_memuaskan'] = fuzz.trimf(ket_sarpras.universe, [60, 75, 90])
ket_sarpras['memuaskan'] = fuzz.trapmf(ket_sarpras.universe, [75, 90, 100, 100])

# Variabel Output
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')
kepuasan['tidak_memuaskan'] = fuzz.trimf(kepuasan.universe, [0, 50, 100])
kepuasan['kurang_memuaskan'] = fuzz.trimf(kepuasan.universe, [50, 100, 175])
kepuasan['cukup_memuaskan'] = fuzz.trimf(kepuasan.universe, [100, 175, 275])
kepuasan['memuaskan'] = fuzz.trimf(kepuasan.universe, [175, 275, 350])
kepuasan['sangat_memuaskan'] = fuzz.trimf(kepuasan.universe, [275, 350, 400])

# Aturan Fuzzy (81 aturan)
rule1 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['kurang_memuaskan'])
rule2 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule3 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['cukup_memuaskan'])
rule4 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule5 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule6 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['cukup_memuaskan'])
rule7 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule8 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule9 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule10 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule11 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule12 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['cukup_memuaskan'])
rule13 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule14 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule15 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule16 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule17 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule18 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule19 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule20 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule21 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule22 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule23 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule24 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule25 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule26 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule27 = ctrl.Rule(kej_informasi['tidak_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule28 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule29 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule30 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['cukup_memuaskan'])
rule31 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule32 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule33 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule34 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule35 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule36 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule37 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule38 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule39 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule40 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule41 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule42 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule43 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule44 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule45 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule46 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule47 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule48 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule49 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule50 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule51 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule52 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule53 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule54 = ctrl.Rule(kej_informasi['cukup_memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule55 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule56 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule57 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule58 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule59 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule60 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule61 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule62 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule63 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['tidak_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule64 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule65 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule66 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['memuaskan'])
rule67 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule68 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule69 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule70 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule71 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule72 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['cukup_memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule73 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule74 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule75 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['tidak_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule76 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule77 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule78 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['cukup_memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])
rule79 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['tidak_memuaskan'], kepuasan['sangat_memuaskan'])
rule80 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule81 = ctrl.Rule(kej_informasi['memuaskan'] & kej_persyaratan['memuaskan'] & kem_petugas['memuaskan'] & ket_sarpras['memuaskan'], kepuasan['sangat_memuaskan'])

# Sistem Kontrol
kepuasan_ctrl = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9,
    rule10, rule11, rule12, rule13, rule14, rule15, rule16, rule17, rule18,
    rule19, rule20, rule21, rule22, rule23, rule24, rule25, rule26, rule27,
    rule28, rule29, rule30, rule31, rule32, rule33, rule34, rule35, rule36,
    rule37, rule38, rule39, rule40, rule41, rule42, rule43, rule44, rule45,
    rule46, rule47, rule48, rule49, rule50, rule51, rule52, rule53, rule54,
    rule55, rule56, rule57, rule58, rule59, rule60, rule61, rule62, rule63,
    rule64, rule65, rule66, rule67, rule68, rule69, rule70, rule71, rule72,
    rule73, rule74, rule75, rule76, rule77, rule78, rule79, rule80, rule81
])
kepuasan_sim = ctrl.ControlSystemSimulation(kepuasan_ctrl)

# Fungsi untuk mendapatkan status linguistik
def get_status_input(nilai):
    if nilai <= 60:
        return "Tidak Memuaskan"
    elif nilai >= 90:
        return "Memuaskan"
    return "Cukup Memuaskan"

def get_status_kepuasan(nilai):
    if nilai <= 75:
        return "Tidak Memuaskan"
    elif nilai <= 137:
        return "Kurang Memuaskan"
    elif nilai <= 225:
        return "Cukup Memuaskan"
    elif nilai <= 312:
        return "Memuaskan"
    return "Sangat Memuaskan"

# Main Program
print("=" * 60)
print("  SISTEM FUZZY MAMDANI - KEPUASAN PELAYANAN MASYARAKAT")
print("  (Kantor Pelayanan Masyarakat Kota Sejahtera)")
print("=" * 60)

input_ki = float(input("Masukkan Kejelasan Informasi (0-100)    : "))
input_kp = float(input("Masukkan Kejelasan Persyaratan (0-100)  : "))
input_kmp = float(input("Masukkan Kemampuan Petugas (0-100)      : "))
input_ks = float(input("Masukkan Ketersediaan Sarpras (0-100)   : "))

kepuasan_sim.input['kej_informasi'] = input_ki
kepuasan_sim.input['kej_persyaratan'] = input_kp
kepuasan_sim.input['kem_petugas'] = input_kmp
kepuasan_sim.input['ket_sarpras'] = input_ks

try:
    kepuasan_sim.compute()
    output_kepuasan = kepuasan_sim.output['kepuasan']

    print("\n" + "-" * 60)
    print(f"  Kejelasan Informasi    : {input_ki:.0f} ({get_status_input(input_ki)})")
    print(f"  Kejelasan Persyaratan  : {input_kp:.0f} ({get_status_input(input_kp)})")
    print(f"  Kemampuan Petugas      : {input_kmp:.0f} ({get_status_input(input_kmp)})")
    print(f"  Ketersediaan Sarpras   : {input_ks:.0f} ({get_status_input(input_ks)})")
    print("-" * 60)
    print(f"  >> Kepuasan Pelayanan  : {output_kepuasan:.2f} ({get_status_kepuasan(output_kepuasan)})")
    print("-" * 60)
except Exception as e:
    print(f"\n[ERROR] Tidak dapat menghitung: {e}")
    print("Kemungkinan tidak ada aturan fuzzy yang cocok dengan input.")
