# nama: Yogi Saputra
# NIM: 26241004
# Program Studi: Pendidikan Teknologi Informasi
# Mata Kuliah: Pemrograman Dasar
# Tugas Pertemuan 12 - Percabangan Lanjutan: elif

# ===== INPUT =====
nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai akhir: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

# ===== TUGAS 1: Menentukan nilai huruf (if-elif-else) =====
if nilai >= 85:
    nilai_huruf = "A"
elif nilai >= 70:
    nilai_huruf = "B"
elif nilai >= 55:
    nilai_huruf = "C"
else:
    nilai_huruf = "D"

# ===== TUGAS 2: Menentukan status kelulusan (if-else dengan and) =====
if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

# ===== TUGAS 3: Menampilkan laporan hasil =====
print("========== HASIL AKADEMIK ==========")
print("Nama        :", nama)
print("NIM         :", nim)
print("Nilai Akhir :", nilai)
print("Kehadiran   : " + str(kehadiran) + "%")
print("Nilai Huruf :", nilai_huruf)
print("Status      :", status)
print("====================================")