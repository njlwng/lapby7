class DaftarNilaiMahasiswa:
    def __init__(self):
        self.data = []

    def tambah(self, nama, nilai):
        """Menambah data mahasiswa"""
        self.data.append({
            "nama": nama,
            "nilai": nilai
        })
        print(f"Data '{nama}' berhasil ditambahkan!")

    def tampilkan(self):
        """Menampilkan seluruh data"""
        if not self.data:
            print("Belum ada data.")
            return
        print("\n=== DAFTAR NILAI MAHASISWA ===")
        for mhs in self.data:
            print(f"Nama: {mhs['nama']}, Nilai: {mhs['nilai']}")

    def hapus(self, nama):
        """Menghapus data berdasar nama"""
        for mhs in self.data:
            if mhs['nama'].lower() == nama.lower():
                self.data.remove(mhs)
                print(f"Data '{nama}' berhasil dihapus!")
                return
        print(f"Data dengan nama '{nama}' tidak ditemukan!")

    def ubah(self, nama, nilai_baru):
        """Mengubah nilai berdasar nama"""
        for mhs in self.data:
            if mhs['nama'].lower() == nama.lower():
                mhs['nilai'] = nilai_baru
                print(f"Data '{nama}' berhasil diubah!")
                return
        print(f"Data dengan nama '{nama}' tidak ditemukan!")

# --- Contoh penggunaan ---
if __name__ == "__main__":
    daftar = DaftarNilaiMahasiswa()

    daftar.tambah("Najla", 90)
    daftar.tambah("Suci", 85)
    daftar.tampilkan()

    daftar.ubah("Najla", 92)
    daftar.hapus("Suci")

    daftar.tampilkan()
