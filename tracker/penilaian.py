"""Penilaian class: menyimpan nilai dan perhitungan nilai akhir."""

class Penilaian:
    """
    Atribut: quiz, tugas, uts, uas
    Method: nilai_akhir() menggunakan bobot 15%,25%,25%,35%.
    Semua nilai divalidasi 0-100 via property internal.
    """

    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        self.quiz = 0
        self.tugas = 0
        self.uts = 0
        self.uas = 0
        self.set_nilai(quiz, tugas, uts, uas)

    def _validate(self, name, value):
        try:
            v = float(value)
        except Exception:
            raise ValueError(f"{name} harus angka antara 0 dan 100")
        if v < 0 or v > 100:
            raise ValueError(f"{name} harus di antara 0 dan 100")
        return round(v, 2)

    def set_nilai(self, quiz=None, tugas=None, uts=None, uas=None):
        if quiz is not None:
            self.quiz = self._validate("quiz", quiz)
        if tugas is not None:
            self.tugas = self._validate("tugas", tugas)
        if uts is not None:
            self.uts = self._validate("uts", uts)
        if uas is not None:
            self.uas = self._validate("uas", uas)

    def nilai_akhir(self):
        """Hitung nilai akhir berdasarkan bobot."""
        return round(
            0.15 * self.quiz + 0.25 * self.tugas + 0.25 * self.uts + 0.35 * self.uas, 2
        )

    def to_dict(self):
        return {"quiz": self.quiz, "tugas": self.tugas, "uts": self.uts, "uas": self.uas}
