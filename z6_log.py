"""Laporan tugas anak SD: belanja buku & alat sekolah. Update tiap 5 menit -> GitHub."""
import os, subprocess, sys, time, random
sys.stdout.reconfigure(encoding="utf-8")

DIR = os.path.dirname(os.path.abspath(__file__))
LAPORAN = os.path.join(DIR, "log-laporan.txt")
INTERVAL = 300

# Daftar tugas harian (seperti PR matematika anak SD)
TUGAS = [
    "Ibu memberi uang Rp 20.000. Buku tulis Rp 5.000, pensil Rp 3.000. Berapa sisa uangnya?",
    "Ani membeli 3 buku gambar seharga Rp 4.000 each. Berapa total yang dibayar Ani?",
    "Penghapus Rp 2.000, penggaris Rp 3.500. Berapa jumlah keduanya?",
    "Budi punya Rp 15.000. Ia membeli buku Rp 8.500. Berapa kembaliannya?",
    "Harga 1 kotak pensil Rp 12.000. Harga 2 kotak pensil berapa?",
    "Siti belanja: buku Rp 6.000 + tas kecil Rp 9.000. Berapa semua?",
    "Uang jajan Rp 10.000 dibagi untuk 5 hari. Berapa per hari?",
    "Pensil warna Rp 18.000, krion Rp 25.000. Mana lebih mahal? Berapa selisihnya?",
    "Ayah memberi Rp 50.000 untuk belanja. Dipakai Rp 32.000. Sisa berapa?",
    "1 lusin pensil = 12 buah. Harga Rp 24.000. Harga 1 pensil berapa?",
]

NAMA_BARANG = ["Buku tulis", "Pensil HB", "Penghapus", "Penggaris", "Buku gambar",
               "Kotak pensil", "Stabilo", "Tas sekolah", "Sepatu putih", "Kratas",
               "Lem kertas", "Gunting kecil", "Crayon", "Buku gambar A4", "Rautan pensil"]

def buat_soal():
    soal = random.choice(TUGAS)
    barang = random.choice(NAMA_BARANG)
    harga = random.randrange(1, 50) * 500
    jumlah = random.randint(2, 6)
    total = harga * jumlah
    bayar = random.randrange(total // 5000 + 1, total // 5000 + 20) * 5000
    kembali = bayar - total
    return soal, barang, harga, jumlah, total, bayar, kembali

def laporan():
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    soal, barang, harga, jumlah, total, bayar, kembali = buat_soal()
    L = []
    L.append(f"=== TUGAS ANAK SD: BELANJA BUKU & ALAT SEKOLAH - {ts} ===")
    L.append("")
    L.append(f"Hari ini {time.strftime('%A, %d %B %Y')}")
    L.append("")
    L.append("--- SOAL CERITA ---")
    L.append(soal)
    L.append("")
    L.append("--- DAFTAR BELANJA ---")
    L.append(f"1. {barang} x {jumlah} buah @ Rp {harga:,} = Rp {total:,}")
    L.append(f"Dibayar        : Rp {bayar:,}")
    L.append(f"Kembalian      : Rp {kembali:,}")
    L.append("")
    L.append("--- JAWABAN ---")
    L.append(f"Total belanja  : {jumlah} x Rp {harga:,} = Rp {total:,}")
    L.append(f"Uang dibayar   : Rp {bayar:,}")
    L.append(f"Uang kembali   : Rp {bayar:,} - Rp {total:,} = Rp {kembali:,}")
    L.append("")
    L.append("=== SUDAH DIKERJAKAN. TETAP SEMANGAT BELAJAR! ===")
    return "\n".join(L)

def git_push():
    for cmd in (["git", "add", "log-laporan.txt"],
                ["git", "commit", "-m", f"tugas {time.strftime('%Y-%m-%d %H:%M')}"],
                ["git", "push"]):
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=DIR)
        if r.returncode != 0 and "nothing to commit" not in r.stdout:
            print("[git]", (r.stderr or r.stdout).strip()[:150])

def main():
    once = "--once" in sys.argv
    while True:
        txt = laporan()
        open(LAPORAN, "w", encoding="utf-8").write(txt + "\n")
        print(txt.splitlines()[0])
        git_push()
        if once:
            break
        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()
