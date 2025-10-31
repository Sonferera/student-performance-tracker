"""CLI app untuk student_performance_tracker"""

from tracker.rekap_kelas import RekapKelas
from tracker.report import build_markdown_report, save_text, build_html_report
import os

def print_menu():
    print("\n=== Student Performance Tracker ===")
    print("1) Muat data dari CSV (data/attendance.csv & data/grades.csv)")
    print("2) Tambah mahasiswa")
    print("3) Ubah presensi")
    print("4) Ubah nilai")
    print("5) Lihat rekap (semua)")
    print("6) Lihat filter: nilai < 70 (bonus)")
    print("7) Simpan laporan Markdown (out/report.md)")
    print("8) Ekspor HTML (out/report.html) [bonus]")
    print("9) Keluar\n")

def input_nonempty(prompt):
    v = input(prompt).strip()
    while v == "":
        v = input(prompt).strip()
    return v

def main():
    rk = RekapKelas()
    # create out folder
    if not os.path.exists("out"):
        os.makedirs("out", exist_ok=True)

    while True:
        print_menu()
        choice = input("Pilih nomor: ").strip()
        if choice == "1":
            rk.load_from_csvs("data/attendance.csv", "data/grades.csv")
            print("Data dimuat (jika file ada).")
        elif choice == "2":
            nim = input_nonempty("NIM: ")
            nama = input_nonempty("Nama: ")
            hadir = input("Hadir (%) [default 0]: ").strip() or "0"
            try:
                rk.tambah_mahasiswa(nim, nama, float(hadir))
                print("Mahasiswa ditambahkan.")
            except Exception as e:
                print("Gagal:", e)
        elif choice == "3":
            nim = input_nonempty("NIM: ")
            hadir = input_nonempty("Hadir (%) baru: ")
            try:
                rk.set_hadir(nim, float(hadir))
                print("Presensi diperbarui.")
            except Exception as e:
                print("Gagal:", e)
        elif choice == "4":
            nim = input_nonempty("NIM: ")
            print("Kosongkan untuk tidak mengubah nilai tertentu.")
            quiz = input("Quiz: ").strip()
            tugas = input("Tugas: ").strip()
            uts = input("UTS: ").strip()
            uas = input("UAS: ").strip()
            kwargs = {}
            for k, v in [("quiz", quiz), ("tugas", tugas), ("uts", uts), ("uas", uas)]:
                if v != "":
                    kwargs[k] = float(v)
            try:
                rk.set_penilaian(nim, **kwargs)
                print("Nilai diperbarui.")
            except Exception as e:
                print("Gagal:", e)
        elif choice == "5":
            rec = rk.rekap()
            if not rec:
                print("Belum ada data.")
            else:
                print("\nRekap:")
                print("| NIM | Nama | Hadir (%) | Nilai Akhir | Predikat |")
                for r in rec:
                    print(f"| {r['nim']} | {r['nama']} | {r['hadir_persen']:.2f} | {r['nilai_akhir']:.2f} | {r['predikat']} |")
        elif choice == "6":
            rec = rk.rekap(filter_bawah=70)
            if not rec:
                print("Tidak ada mahasiswa dengan nilai < 70.")
            else:
                print("\nMahasiswa dengan nilai < 70:")
                for r in rec:
                    print(f"{r['nim']} - {r['nama']} : {r['nilai_akhir']:.2f}")
        elif choice == "7":
            rec = rk.rekap()
            md = build_markdown_report(rec)
            path = save_text("out/report.md", md)
            print("Markdown disimpan:", path)
        elif choice == "8":
            rec = rk.rekap()
            html = build_html_report(rec)
            path = save_text("out/report.html", html)
            print("HTML disimpan:", path)
        elif choice == "9":
            print("Selesai. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak dikenal. Coba lagi.")

if __name__ == "__main__":
    main()
