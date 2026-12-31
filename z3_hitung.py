"""Hitung estimasi perolehan Z0/hari berdasarkan hashrate live. Stdlib only."""
import json, sys, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())

def main():
    mhs = float(sys.argv[1]) if len(sys.argv) > 1 else 0.29  # default laptop CPU
    kurs_usd = 16500  # IDR per USD
    harga_cny = {"RTX 3060": 0.58, "RTX 3090": 0.78, "RTX 4090": 0.98, "RTX 5090": 2.72}
    hashrate_est = {"RTX 3060": 15, "RTX 3090": 50, "RTX 4090": 60, "RTX 5090": 100}
    cny_idr = 2762

    s = get("https://pool.z0.network/api/stats")
    q = next(l for l in s["lanes"] if l["algo"] == "qpow")
    net_ghs = q["hashrate"] / 1e9
    height = s["z0"]["height"]
    reward = 13.38 * (0.98 ** (height // 87600 + 1))
    emisi_lane = 86400 / 90 * reward * 0.20  # 960 blok/hari, 20% utk QPoW

    print(f"=== Z0 QPoW live ({sys.argv[2] if len(sys.argv)>2 else 'estimasi'}) ===")
    print(f"network  : height {height}, reward {reward:.4f} Z0/blok")
    print(f"QPoW lane: {net_ghs:.2f} GH/s dari {q['miners']} miner")
    print(f"emisi QPoW: {emisi_lane:.1f} Z0/hari (20% lane x 960 blok)")
    print()
    ghs = mhs / 1000
    share = ghs / net_ghs
    z0_day = share * emisi_lane
    print(f">>> HASHRATE ANDA: {mhs} MH/s = {ghs:.4f} GH/s")
    print(f"    share jaringan : {share*100:.6f} %")
    print(f"    Z0/hari        : {z0_day:.6f} Z0")
    print(f"    Z0/jam         : {z0_day/24:.6f} Z0")
    print(f"    Z0/menit       : {z0_day/1440:.7f} Z0")
    print(f"    1 Z0 butuh     : {1440/(z0_day/1440*1440)/1440:.0f} hari" if z0_day > 0 else "")
    print()
    print("=== Perbandingan sewa GPU Cina (modal $50) ===")
    print(f"{'GPU':12} {'CNY/j':>6} {'hari':>6} {'Z0 total':>10} {'BEP $/Z0':>9}")
    for nama, cny in harga_cny.items():
        usd_h = cny * cny_idr / kurs_usd
        days = 50 / usd_h / 24
        z0_total = (hashrate_est[nama] / 1000 / net_ghs) * emisi_lane * days
        bep = 50 / z0_total if z0_total > 0 else 0
        print(f"{nama:12} {cny:6.2f} {days:6.1f} {z0_total:10.2f} {bep:9.2f}")

if __name__ == "__main__":
    main()
