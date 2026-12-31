# Z0 Miner — Jalankan di PC (CMD)

## Struktur
```
Z0-xyz\
  .env                    <- isi Z0_ADDRESS kamu di sini
  z2_setup.py             <- tulis mine.bat otomatis dari .env
  z1_monitor.py           <- cek saldo worker + pool stats
  z3_hitung.py            <- hitung estimasi Z0/hari dari hashrate
  miner\z0-miner-1.0.0-windows-x86_64-cuda\
    mine.bat              <- generated, double-click ini
    z0-miner.exe
  log-miner.txt           <- log miner
```

## 1. Buat wallet (sekali saja)
1. Download wallet: https://github.com/z0-Network/z0-Wallet/releases/latest
   - File Windows: `z0-wallet-3.0.1-x86_64-pc-windows-gnu.zip` (128 MB)
   - SHA256: `ab088f69fcbf893a2971801d1c1dc6f9379cc391f94066680e3a9248b787ea82`
2. Extract → jalankan `z0 Wallet.exe`
3. Create new wallet → simpan mnemonic OFFLINE (12-24 kata, tulis tangan)
4. Copy address `z01...` (panjang, 100+ char)
5. Buka `Z0-xyz\.env` → paste ke baris `Z0_ADDRESS=z01...`

## 2. Register worker (dapat ID pendek)
1. Buka https://pool.z0.network/start
2. Paste address `z01...` → klik **Get worker ID**
3. Dapat `z0wXXXXXXXXXXXXXXX` (15 char) → ini username miner
4. (Opsional) paste ke `.env` menggantikan Z0_ADDRESS kalau mau pakai worker ID

## 3. Generate mine.bat + jalan
```
cd C:\Users\risat\Desktop\ATHO-xyz\Z0-xyz
python z2_setup.py
miner\z0-miner-1.0.0-windows-x86_64-cuda\mine.bat
```

## 4. Monitor (CMD lain)
```
cd C:\Users\risat\Desktop\ATHO-xyz\Z0-xyz
python z1_monitor.py --once     # sekali cek
python z1_monitor.py            # loop tiap 60s
python z3_hitung.py 0.29 "laptop"   # estimasi Z0/hari dari hashrate kamu
```

## 5. Logika perolehan (cara hitung)
```
Z0/hari = (hashrate_GHs / net_GHs) x emisi_lane_Z0/hari

net_GHs       = hashrate QPoW lane live (cek z1_monitor, sekarang ~20 GH/s)
emisi_lane    = 960 blok/hari x reward Z0 x 20% (share QPoW)
reward        = 13.38 x 0.98^(height/87600) -2% tiap bulan
fee pool      = 0% (gratis)
maturity      = 20160 blok = 7 hari (token baru bisa dipakai)
payout        = live tiap 120s langsung ke address
```

## 6. Worker detail (yang muncul di pool)
- Rig name: dari `Z0_WORKER` di `.env` (default `rig1`)
- Worker username: `<z0w-ID>.<rig>` → misal `z0wABC123def456.rig1`
- Status page: https://pool.z0.network/miner?id=<worker-id>
- Pool memakai PPLNS per algorithm, window 1 jam

## 7. Benchmark CPU/GPU sendiri
```
cd miner\z0-miner-1.0.0-windows-x86_64-cuda
z0-miner devices                    # lihat GPU/CPU tersedia
z0-miner benchmark --engine cpu --duration 30
z0-miner benchmark --engine wgpu --devices 0 --duration 30
z0-miner benchmark --engine cuda --duration 30   # kalau ada NVIDIA
```

## 8. Masalah yang sudah ditemukan
- **GPU AMD iGPU laptop ini GAGAL** (Vulkan wgpu device lost). Hanya CPU jalan.
- **QUIC/UDP port 7777 DIBLOK ISP/network** → miner connect tapi langsung drop.
  Test dengan hotspot HP; kalau tetap blok, coba VPN/other network.
- CPU 4 thread = 0.24-0.29 MH/s → 0.036 Z0/hari → 1 Z0 per ~27 hari (demo saja)

## 9. Cloud GPU (RTX 3090, Rp 51.700/hari)
Estimasi RTX 3090 (~50 MH/s QPoW):
- share ~0.25% jaringan → **~5.7 Z0/hari**
- $50 = 16 hari → ~91 Z0 → breakeven **$0.55/Z0**
- Z0 belum listing, harga sekarang = 0. Mining = taruhan listing.

## 10. Link
- Pool: https://pool.z0.network · API: https://pool.z0.network/api/stats
- Explorer: https://explorer.z0.network
- Docs: https://z0.network/docs
- Miner: https://github.com/z0-Network/z0-Miner
- Wallet: https://github.com/z0-Network/z0-Wallet
- Discord: https://discord.gg/3CmJRzxSU4
