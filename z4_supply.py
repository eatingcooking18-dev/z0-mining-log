import json, sys, urllib.request
sys.stdout.reconfigure(encoding="utf-8")

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=20))

d = get("https://pool.z0.network/api/stats")
e = get("https://explorer.z0.network/api/summary")
q = next(l for l in d["lanes"] if l["algo"] == "qpow")

circ = e["supply"]["circulating"] / 1e8
max_s = e["supply"]["max_supply"] / 1e8
prem = e["supply"]["premine"] / 1e8
remaining = e["supply"]["remaining"] / 1e8
burned = e["supply"]["supply_burned"] / 1e8
issued = e["supply"]["issued"] / 1e8

print("=== Z0 LIVE ===")
print("Height        :", d["z0"]["height"])
print("QPoW hashrate : %.2f GH/s" % (q["hashrate"] / 1e9))
print("QPoW miners   : %d (pool total %d)" % (q["miners"], d["totals"]["miners"]))
print("QPoW blocks   : conf %d / matured %d / orphan %d" % (
    q["blocks"]["confirmed"], q["blocks"]["matured"], q["blocks"]["orphaned"]))
print("Pool fee      : %.2f%%" % (d["pool"]["fee_ppm"] / 10000))
print()
print("=== SUPPLY ===")
print("Max supply    : {:,.0f} Z0".format(max_s))
print("Issued        : {:,.2f} Z0".format(issued))
print("Circulating   : {:,.2f} Z0 ({:.2f}% of max)".format(circ, circ / max_s * 100))
print("Premine       : {:,.0f} Z0 ({:.1f}% of max)".format(prem, prem / max_s * 100))
print("Remaining     : {:,.0f} Z0 ({:.1f}% of max)".format(remaining, remaining / max_s * 100))
print("Burned        : {:,.2f} Z0".format(burned))
print()
print("=== HARGA SKENARIO ===")
for price in (0.7, 1.0):
    print("1 Z0 = ${:.2f} -> circulating mcap ${:,.0f}".format(price, circ * price))
print()
print("Naik $0.7 -> $1 = {:.0f}% / {:.2f}x".format((1.0 / 0.7 - 1) * 100, 1.0 / 0.7))
print()
print("Rasio premine/circulating: {:.1f}% (premine 1.89M vs circ 2.62M)".format(prem / circ * 100))
