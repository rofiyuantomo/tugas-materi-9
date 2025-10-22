class Dosen:
    def __init__(self, nidn, nama):
        if not (nidn.isdigit() and len(nidn) == 10):
            raise ValueError("❌ NIDN harus berupa 10 digit angka!")
        self.nidn = nidn
        self.nama = nama

    def info(self):
        print(f"Dosen {self.nama} - {self.nidn}")

try:
    d1 = Dosen("12345678910", "Pak Triyono")
    d2 = Dosen("abc123", "Pak Tri")  # Invalid
except ValueError as e:
    print(e)
