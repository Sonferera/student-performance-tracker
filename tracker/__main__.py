"""Memungkinkan menjalankan package dengan: python -m tracker"""

from . import RekapKelas  
try:
    from tracker import RekapKelas  # when installed as package
except Exception:
    from .rekap_kelas import RekapKelas

from .report import build_markdown_report, save_text, build_html_report
import sys
import os

def main():
    rk = RekapKelas()
    # contoh singkat demo
    rk.tambah_mahasiswa("230101001", "Ana", 92)
    rk.set_penilaian("230101001", quiz=90, tugas=85, uts=88, uas=91)
    records = rk.rekap()
    md = build_markdown_report(records)
    outp = os.path.join(os.getcwd(), "out", "report.md")
    save_text(outp, md)
    print("Report terbentuk:", outp)

if __name__ == "__main__":
    main()
