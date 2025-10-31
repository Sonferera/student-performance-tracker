"""Mahasiswa class: menyimpan info mahasiswa dan validasi presensi."""

class Mahasiswa:
    """
    Representasi mahasiswa.
    Atribut: nim, nama, _hadir_persen (disimpan privat)
    Gunakan property hadir_persen untuk validasi 0-100.
    """

    def __init__(self, nim, nama, hadir_persen=0):
        self.nim = str(nim)
        self.nama = str(nama)
        self._hadir_persen = 0.0
        self.hadir_persen = hadir_persen

    @property
    def hadir_persen(self):
        return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, value):
        try:
            v = float(value)
        except Exception:
            raise ValueError("hadir_persen harus angka antara 0 dan 100")
        if v < 0 or v > 100:
            raise ValueError("hadir_persen harus di antara 0 dan 100")
        self._hadir_persen = round(v, 2)

    def info(self):
        """Kembalikan string profil singkat."""
        return f"{self.nim} - {self.nama} (Hadir: {self._hadir_persen}%)"

    def to_dict(self):
        return {"nim": self.nim, "nama": self.nama, "hadir_persen": self._hadir_persen}
