# Z0 Mining Setup — 31 Des 2026

## Status
- Miner `z0-miner v1.0.0` (Windows CUDA build) SUDAH diunduh + SHA256 verified
  - folder: `Z0-xyz\miner\z0-miner-1.0.0-windows-x86_64-cuda\`
- Benchmark laptop (31 Des):
  - CPU 4 thread: **0.29 MH/s** (prefix mode)
  - GPU AMD iGPU (Vulkan wgpu): **GAGAL** — device lost, buffer mapping error
  - CUDA: tidak ada NVIDIA driver → unavailable
- Address `z01...` BELUM ADA — harus buat dulu via z0 Wallet desktop

## 1. Buat wallet
1. Download `z0-wallet-3.0.1-x86_64-pc-windows-gnu.zip` (128 MB)
   https://github.com/z0-Network/z0-Wallet/releases/download/v3.0.1/z0-wallet-3.0.1-x86_64-pc-windows-gnu.zip
   sha256: `ab088f69fcbf893a2971801d1c1dc6f9379cc391f94066680e3a9248b787ea82`
2. Extract → jalankan `z0 Wallet.exe`
3. Create new wallet → catat mnemonic OFFLINE
4. Copy address `z01...` → isi di `Z0-xyz\.env` → `Z0_ADDRESS=`

## 2. Register worker (opsional, tapi recommended)
- Buka https://pool.z0.network/start
- Paste address `z01...` → klik "Get worker ID" → dapat `z0w...` (pendek)
- Worker ID ini dipakai sebagai username miner

## 3. Isi address di miner
Edit `Z0-xyz\miner\z0-miner-1.0.0-windows-x86_64-cuda\mine.bat`:
```
set ADDRESS=z01...alamat...kamu
```
atau pakai worker ID:
```
set ADDRESS=z0wXXXXXXXX.rig1
```

## 4. Jalankan mining
- Double-click `mine.bat`
- Atau via PowerShell:
  ```
  cd Z0-xyz\miner\z0-miner-1.0.0-windows-x86_64-cuda
  .\z0-miner.exe --address z01... --rig rig1
  ```
- Default pool: `pool.z0.network` (QUIC UDP :7777), fee 0%

## 5. Monitor
- Pool stats: https://pool.z0.network/api/stats
- Miner page: https://pool.z0.network/miner?id=<worker-id>
- Cek balance: https://pool.z0.network/miner

## 6. Cloud GPU (kalau mau serius)
- Miner support NVIDIA CUDA (driver 580+) + AMD/Intel Vulkan + CPU
- Sewa RTX 4090 di Cina (gpuprice.cn, 30 Des): ¥0.98/jam (~Rp 64.984/hari)
- QPoW net hashrate: 376 GH/s, 39 miner, 51 worker — masih kecil, bagus utk newcomer
- Fee pool: **0%** (lebih murah dari ATHO 1%+2%)
- Reward maturity: 20.160 blok = **7 hari** (lambat, tapi payout live tiap 120s)

## 7. Ekonomi (estimasi kasar)
- Laptop CPU 0.29 MH/s → 0.0019 Z0/hari (~1 Z0 per 1,4 tahun) — demo saja
- RTX 4090 di sewa: perlu benchmark dulu setelah jalan
- Z0 belum listing → belum ada harga → belum bisa profit diukur

## Link
- Pool: https://pool.z0.network
- Explorer: https://explorer.z0.network
- Docs: https://z0.network/docs
- Miner: https://github.com/z0-Network/z0-Miner
- Wallet: https://github.com/z0-Network/z0-Wallet
- Discord: https://discord.gg/3CmJRzxSU4
