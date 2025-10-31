"""RekapKelas: manajemen koleksi Mahasiswa + Penilaian"""

from .mahasiswa import Mahasiswa
from .penilaian import Penilaian

class RekapKelas:
    """
    Menyimpan data dalam struktur:
    {nim: {'mhs': Mahasiswa, 'nilai': Penilaian}}
    """

    def __init__(self):
        self._data = {}

    def tambah_mahasiswa(self, nim, nama, hadir_persen=0):
        if str(nim) in self._data:
            raise KeyError("Mahasiswa dengan NIM tersebut sudah ada.")
        m = Mahasiswa(nim, nama, hadir_persen)
        p = Penilaian()
        self._data[str(nim)] = {"mhs": m, "nilai": p}
        return m

    def set_hadir(self, nim, hadir_persen):
        n = str(nim)
        if n not in self._data:
            raise KeyError("NIM tidak ditemukan.")
        self._data[n]["mhs"].hadir_persen = hadir_persen
        return self._data[n]["mhs"]

    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        n = str(nim)
        if n not in self._data:
            raise KeyError("NIM tidak ditemukan.")
        self._data[n]["nilai"].set_nilai(quiz, tugas, uts, uas)
        return self._data[n]["nilai"]

    def rekap(self, filter_bawah=None):
        """
        Kembalikan list of dict record:
        [{nim, nama, hadir_persen, nilai_akhir, predikat}, ...]
        Jika filter_bawah diberikan (mis: 70), tampilkan hanya nilai < filter_bawah.
        """
        records = []
        for nim, obj in sorted(self._data.items()):
            m = obj["mhs"]
            p = obj["nilai"]
            akhir = p.nilai_akhir()
            pred = self.predikat(akhir)
            rec = {
                "nim": m.nim,
                "nama": m.nama,
                "hadir_persen": m.hadir_persen,
                "nilai_akhir": akhir,
                "predikat": pred,
            }
            records.append(rec)
        if filter_bawah is not None:
            records = [r for r in records if r["nilai_akhir"] < filter_bawah]
        return records

    def predikat(self, nilai):
        """Konversi nilai angka ke huruf A-E."""
        try:
            n = float(nilai)
        except Exception:
            return "E"
        if n >= 85:
            return "A"
        if n >= 70:
            return "B"
        if n >= 60:
            return "C"
        if n >= 50:
            return "D"
        return "E"

    # util untuk load minimal dari CSV (simple)
    def load_from_csvs(self, attendance_path=None, grades_path=None):
        """
        Attendance CSV format: nim,nama,hadir_persen
        Grades CSV format: nim,quiz,tugas,uts,uas
        Baris tanpa nim diabaikan.
        """
        import csv
        if attendance_path:
            try:
                with open(attendance_path, newline="", encoding="utf-8") as f:
                    reader = csv.reader(f)
                    for row in reader:
                        if not row: 
                            continue
                        if row[0].strip().lower().startswith("nim"):
                            continue
                        nim = row[0].strip()
                        nama = row[1].strip() if len(row) > 1 else nim
                        hadir = float(row[2]) if len(row) > 2 and row[2] != "" else 0
                        if nim not in self._data:
                            self.tambah_mahasiswa(nim, nama, hadir)
                        else:
                            self.set_hadir(nim, hadir)
            except FileNotFoundError:
                pass

        if grades_path:
            try:
                with open(grades_path, newline="", encoding="utf-8") as f:
                    reader = csv.reader(f)
                    for row in reader:
                        if not row:
                            continue
                        if row[0].strip().lower().startswith("nim"):
                            continue
                        nim = row[0].strip()
                        vals = [row[i].strip() if i < len(row) else "" for i in range(1,5)]
                        # ensure mahasiswa exists
                        if nim not in self._data:
                            self.tambah_mahasiswa(nim, nim, 0)
                        quiz, tugas, uts, uas = [float(v) if v != "" else 0 for v in vals]
                        self.set_penilaian(nim, quiz=quiz, tugas=tugas, uts=uts, uas=uas)
            except FileNotFoundError:
                pass
