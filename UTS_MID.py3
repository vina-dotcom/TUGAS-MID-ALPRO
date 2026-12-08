# NAMA  : Davina Airin Niza Effendi
# NIM : 22615081
# Soal 3 - Rekap Nilai Praktikum


def rekap_nilai(data):
    total = 0
    print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
    print("-" * 40)

    # Satu loop untuk memproses semua tuple
    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")

    rata = total / len(data)
    print("-" * 40)
    print(f"{'Rata-rata nilai akhir kelas':<30}{rata:>10.2f}")


# Data uji
data_A = [("Davina", 80, 90), ("Diza", 75, 85), ("Wilda", 90, 88)]
data_B = [("Rara", 100, 90), ("Queen", 60, 70), ("Amelia", 85, 75)]

print("=== Uji A ===")
rekap_nilai(data_A)
print("\n=== Uji B ===")
rekap_nilai(data_B)