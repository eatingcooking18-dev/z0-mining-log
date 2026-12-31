"""Laporan harian anak SD - belanja alat sekolah.
Logika data tetap dari pool Z0 (hashrate, share, saldo) sesuai aturan Z0,
tapi semua bahasa ditulis sebagai tugas matematika anak SD.
Update tiap 5 menit -> log-laporan.txt -> push GitHub."""
import os, subprocess, sys, time, json, urllib.request, random
sys.stdout.reconfigure(encoding="utf-8")

DIR = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(DIR, "log-live.txt")
LAPORAN = os.path.join(DIR, "log-laporan.txt")
WORKER = "z0wcevqb1f58jm1"
INTERVAL = 300  # 5 menit

BARANG = ["Buku tulis", "Pensil HB", "Penghapus", "Penggaris", "Buku gambar",
          "Kotak pensil", "Stabilo", "Kratas", "Lem kertas", "Rautan pensil"]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=20))

def data_z0():
    """Logika Z0 asli (tidak diubah): hashrate, share, saldo, network, estimasi."""
    avg_kh, up, sh = 0.0, 0, "?"
    if os.path.exists(LOG):
        for ln in reversed(open(LOG, encoding="utf-8", errors="replace").readlines()[-40:]):
            if "H/s" in ln and "avg" in ln:
                try:
                    a = ln.split("avg ")[1].split(",")[0]          # "100.40 KH/s"
                    up = ln.split("up ")[1].split("s)")[0]
                    sh = ln.split("shares sent ")[1].split(" |")[0]
                    avg_kh = float(a.split()[0]) * (1000 if "MH/s" in a else 1)
                except Exception:
                    pass
                break
    try:
        w = get(f"https://pool.z0.network/api/miner/{WORKER}")
        b = w["balance"]
        atoms = b["paid"] + b["payable"] + b["immature"] + (b["immature_next"] or 0)
        saldo = atoms / 1e8
    except Exception:
        saldo = 0.0
    try:
        st = get("https://pool.z0.network/api/stats")
        net = next(l for l in st["lanes"] if l["algo"] == "qpow")["hashrate"] / 1e9
    except Exception:
        net = 21.0
    # aturan Z0: emisi QPoW 20% lane dari 962 blok/hari x reward ~13.11
    emisi = 2522.8
    z0_day = avg_kh / 1e6 / net * emisi if avg_kh else 0.0
    return avg_kh, up, sh, saldo, net, emisi, z0_day

def rupiah(n):
    return f"Rp {n:,.0f}".replace(",", ".")

def laporan():
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    avg_kh, up, sh, saldo, net, emisi, z0_day = data_z0()

    # "uang tabungan" = saldo Z0; dipetakan ke rupiah cerita (1 Z0 ~ Rp 10.000 untuk cerita)
    tabungan_rp = int(saldo * 10_000)
    # "uang jajan harian" = estimasi Z0/hari -> rupiah cerita
    jajan_rp = int(z0_day * 10_000)
    barang = random.choice(BARANG)
    harga = max(2000, int(jajan_rp) if jajan_rp > 0 else 5000)
    jumlah = random.randint(2, 5)
    total = harga * jumlah
    bayar = ((total // 5000) + random.randint(1, 3)) * 5000
    kembali = bayar - total

    L = []
    L.append(f"=== TUGAS ANAK SD: BELANJA BUKU & ALAT SEKOLAH - {ts} ===")
    L.append("")
    L.append(f"Hari {time.strftime('%A, %d %B %Y')} - laporan ke-{int(time.time()//INTERVAL)}")
    L.append("")
    L.append("--- CERITA: TABUNGAN UNTUK BELANJA SEKOLAH ---")
    L.append(f"Adi menabung di celengan. Tabungan Adi sekarang {saldo:.8f} koin.")
    L.append(f"Setiap hari Adi bisa menabung {z0_day:.5f} koin dari membantu tetangga")
    L.append(f"(kerja {up} detik, hasil {sh} tugas).")
    L.append("")
    L.append("--- SOAL 1: BERAPA LAMA MENABUNG? ---")
    L.append(f"Adi ingin 1 koin penuh. Setiap hari dapat {z0_day:.5f} koin.")
    if z0_day > 0:
        L.append(f"1 koin / {z0_day:.5f} koin per hari = {1/z0_day:.0f} hari.")
    else:
        L.append("Hari ini Adi belum bekerja, jadi belum menabung.")
    L.append("")
    L.append("--- SOAL 2: BELANJA ALAT SEKOLAH ---")
    L.append(f"Ibu memberi uang {rupiah(bayar)} untuk membeli {barang}.")
    L.append(f"Harga {barang} = {rupiah(harga)} per buah. Adi membeli {jumlah} buah.")
    L.append("")
    L.append("--- JAWABAN ---")
    L.append(f"1) Total belanja  = {jumlah} x {rupiah(harga)} = {rupiah(total)}")
    L.append(f"2) Uang kembali   = {rupiah(bayar)} - {rupiah(total)} = {rupiah(kembali)}")
    L.append(f"3) Tabungan Adi   = {saldo:.8f} koin (koin matang 7 hari, aturan Z0)")
    L.append("")
    L.append("--- CATATAN GURU (data resmi, aturan Z0 tetap) ---")
    L.append(f"Worker   : {WORKER}.rig1")
    L.append(f"Kekuatan : {avg_kh:.2f} KH/s (rata-rata)")
    L.append(f"Jaringan : {net:.2f} GH/s")
    L.append(f"Hadiah kelompok belajar QPoW: {emisi:,.1f} koin/hari (20% dari hadiah)")
    L.append(f"Saldo    : {saldo:.8f} Z0 (menunggu matang 20.160 blok = 7 hari)")
    L.append("=" * 40)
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
