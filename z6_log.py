"""Laporan mining Z0 tiap 5 menit: log + pool balance -> log-laporan.txt -> push GitHub."""
import os, subprocess, sys, time, json, urllib.request
sys.stdout.reconfigure(encoding="utf-8")

DIR = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(DIR, "log-live.txt")
LAPORAN = os.path.join(DIR, "log-laporan.txt")
WORKER = "z0wcevqb1f58jm1"
INTERVAL = 300  # 5 menit

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=20))

def baca_miner():
    """Ambil baris hashrate terakhir dari log miner."""
    if not os.path.exists(LOG):
        return "miner belum jalan / log kosong", 0, 0
    tail = ""
    with open(LOG, encoding="utf-8", errors="replace") as f:
        lines = f.readlines()[-40:]
    for ln in reversed(lines):
        if "H/s" in ln and "avg" in ln:
            tail = ln.strip()
            # parse: 123.45 KH/s (avg 100.00 KH/s, up 600s) | shares sent 5 ok 5 bad 0
            try:
                hs = tail.split("] ")[1].split(" (avg")[0]
                avg = tail.split("avg ")[1].split(",")[0]
                up = tail.split("up ")[1].split("s)")[0]
                sh = tail.split("shares sent ")[1].split(" |")[0]
                return tail, hs, (avg, up, sh)
            except Exception:
                return tail, 0, 0
    return "belum ada data H/s", 0, 0

def laporan():
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    tail, hs, det = baca_miner()
    avg, up, sh = det if det else ("?", "?", "?")
    try:
        w = get(f"https://pool.z0.network/api/miner/{WORKER}")
        b = w["balance"]
        atoms = b["paid"] + b["payable"] + b["immature"] + (b["immature_next"] or 0)
        saldo = atoms / 1e8
        paid = b["paid"] / 1e8
        imm = (b["immature"] + (b["immature_next"] or 0)) / 1e8
        lane = w["lanes"][0]["hashrate"] if w.get("lanes") else 0
    except Exception as e:
        saldo, paid, imm, lane = 0, 0, 0, 0
        print("pool err:", e)
    try:
        st = get("https://pool.z0.network/api/stats")
        q = next(l for l in st["lanes"] if l["algo"] == "qpow")
        net = q["hashrate"] / 1e9
    except Exception:
        net = 21.0
    kh = 0.0
    try:
        if "KH/s" in str(avg):
            kh = float(str(avg).split(" ")[0])
        elif "MH/s" in str(avg):
            kh = float(str(avg).split(" ")[0]) * 1000
    except Exception:
        pass
    z0_day = kh / 1e6 / net * 2522.8 if kh else 0

    L = []
    L.append(f"=== LAPORAN MINING Z0 - {ts} ===")
    L.append("")
    L.append(f"Worker   : {WORKER}.rig1")
    L.append(f"Hashrate : {avg} (avg) | jalan {up}s")
    L.append(f"Shares   : {sh}")
    L.append(f"Saldo    : {saldo:.8f} Z0  (paid {paid:.8f}, maturing {imm:.8f})")
    L.append(f"Network  : QPoW {net:.2f} GH/s")
    L.append(f"Estimasi : {z0_day:.5f} Z0/hari (1 Z0 butuh {1/z0_day if z0_day>0 else 0:.0f} hari)")
    L.append("")
    L.append(f"BARIS MENTAH : {tail}")
    L.append("")
    L.append("=== BERHITUNG ANAK SD ===")
    if kh > 0:
        share_persen = kh / 1e6 / net * 100
        L.append(f"1) Hashrate saya {kh:.2f} KH/s = {kh/1000:.3f} MH/s")
        L.append(f"2) Jaringan {net:.2f} GH/s = {net*1e6:.0f} KH/s")
        L.append(f"3) Bagian saya = {kh:.2f} / {net*1e6:.0f} = {share_persen:.8f}%")
        L.append(f"4) Hadiah QPoW per hari = 2,522.8 Z0")
        L.append(f"5) Bagian saya = {share_persen:.8f}% x 2,522.8 = {z0_day:.5f} Z0/hari")
        L.append(f"6) 1 Z0 butuh {1/z0_day:.0f} hari. Semangat!")
    else:
        L.append("Miner belum menghasilkan hashrate. Cek JALAN.bat")
    L.append("=" * 40)
    return "\n".join(L)

def git_push():
    for cmd in (
        ["git", "add", "log-laporan.txt"],
        ["git", "commit", "-m", f"log {time.strftime('%Y-%m-%d %H:%M')}"],
        ["git", "push", "-u", "origin", "main"],
    ):
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=DIR)
        if r.returncode != 0 and "nothing to commit" not in r.stdout:
            print("[git]", (r.stderr or r.stdout).strip()[:150])

def main():
    once = "--once" in sys.argv
    while True:
        txt = laporan()
        open(LAPORAN, "w", encoding="utf-8").write(txt + "\n")
        print(txt.splitlines()[0])
        print(txt.splitlines()[3] if len(txt.splitlines()) > 3 else "")
        git_push()
        if once:
            break
        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()
