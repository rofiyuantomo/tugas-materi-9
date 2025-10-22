class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama

# Simpan beberapa mahasiswa
daftar_mhs = [
    Mahasiswa("230103171", "Rofi"),
    Mahasiswa("230103172", "Natan"),
    Mahasiswa("230103173", "Rakha"),
    Mahasiswa("230103174", "Nabil"),
]

# Cetak yang namanya huruf awal R atau N
print("Mahasiswa dengan huruf awal R atau N:")
for m in daftar_mhs:
    if m.nama.startswith(("R", "N")):
        print(f"{m.nim} - {m.nama}")
