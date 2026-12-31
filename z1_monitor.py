"""Cek wallet Z0 di pool + stats pool. Stdlib only. --once untuk sekali cek."""
import json, sys, time, urllib.request

def load_env(path=".env"):
    env = {}
    for ln in open(path, encoding="utf-8"):
        ln = ln.strip()
        if not ln or ln.startswith("#") or "=" not in ln:
            continue
        k, v = ln.split("=", 1)
        env[k.strip()] = v.strip()
    return env

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())

def show(env):
    api = env.get("Z0_POOL_API", "https://pool.z0.network/api").rstrip("/")
    s = get(f"{api}/stats")
    addr = env.get("Z0_ADDRESS", "")
    if addr:
        try:
            req = urllib.request.Request(
                f"{api}/miner", method="POST",
                data=json.dumps({"address": addr}).encode(),
                headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                m = json.loads(r.read())
            wid = m.get("worker_id", "?")
            print(f"worker id : {wid}")
            info = get(f"{api}/miner/{wid}")
            print(json.dumps(info, indent=2)[:1500])
        except Exception as e:
            print(f"wallet lookup: belum terdaftar / error ({e})")
    for lane in s["lanes"]:
        if lane["algo"] == "qpow":
            print(f"QPoW pool : {lane['miners']} miners, {lane['workers']} workers, "
                  f"{lane['hashrate']/1e9:.2f} GH/s, port {lane['port']} ({lane['protocol']})")
            print(f"blocks    : confirmed {lane['blocks']['confirmed']}, "
                  f"matured {lane['blocks']['matured']}, orphaned {lane['blocks']['orphaned']}")
    print(f"network   : height {s['z0']['height']}, blok {s['z0']['block_target_seconds']}s, "
          f"payout mode {s['payouts']['mode']} (interval {s['payouts']['interval_secs']}s)")
    print(f"fee pool  : {s['pool']['fee_ppm']/10000:.2f}%")

def main():
    env = load_env()
    if "--once" in sys.argv:
        show(env)
        return
    while True:
        try:
            show(env)
        except Exception as e:
            print("ERR", e)
        time.sleep(60)

if __name__ == "__main__":
    main()
