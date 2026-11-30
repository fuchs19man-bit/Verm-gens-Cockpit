"""Holt Aktienkurse (verzögert) für die App und schreibt sie nach stocks.json.

Läuft in GitHub Actions. Quelle: öffentliche Chart-Daten von Yahoo Finance,
Ersatz für Tageskurse: Stooq. Kein Schlüssel nötig.
Symbole: Ticker aus data.json (watch) plus optional data.json["extraSymbols"].
"""
import csv
import io
import json
import re
import time
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; verm-cockpit/1.0)"}
RANGES = {"1": ("1d", "5m"), "7": ("5d", "30m"), "30": ("1mo", "1d"), "365": ("1y", "1d")}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8")


def yahoo(sym, rng, iv):
    for host in ("query1", "query2"):
        try:
            j = json.loads(get(f"https://{host}.finance.yahoo.com/v8/finance/chart/{sym}?range={rng}&interval={iv}&includePrePost=false"))
            res = j["chart"]["result"][0]
            ts = res.get("timestamp") or []
            closes = res["indicators"]["quote"][0].get("close") or []
            pts = [[t * 1000, round(c, 4)] for t, c in zip(ts, closes) if c is not None]
            meta = res.get("meta", {})
            if len(pts) > 1:
                return pts, meta
        except Exception as e:  # noqa: BLE001
            print(f"  {host} {sym} {rng}: {e}")
    return None, {}


def stooq_daily(sym):
    try:
        text = get(f"https://stooq.com/q/d/l/?s={sym.lower()}.us&i=d")
        rows = list(csv.DictReader(io.StringIO(text)))
        pts = [[int(time.mktime(time.strptime(r["Date"] + " 21", "%Y-%m-%d %H"))) * 1000, float(r["Close"])] for r in rows if r.get("Close")]
        return pts[-253:] if len(pts) > 1 else None
    except Exception as e:  # noqa: BLE001
        print(f"  stooq {sym}: {e}")
        return None


def main():
    data = json.load(open("data.json", encoding="utf-8"))
    syms = [w.get("ticker", "").strip() for w in data.get("watch", [])]
    syms += [s.strip().upper() for s in data.get("extraSymbols", [])]
    syms = [s for s in dict.fromkeys(syms) if s and s != "BTC" and re.fullmatch(r"[A-Z0-9.\-]{1,10}", s)]
    try:
        old = json.load(open("stocks.json", encoding="utf-8")).get("symbols", {})
    except Exception:  # noqa: BLE001
        old = {}
    out = {}
    for s in syms:
        print("Hole", s)
        entry = {"ranges": {}, "currency": "USD"}
        for key, (rng, iv) in RANGES.items():
            pts, meta = yahoo(s, rng, iv)
            if pts is None and key in ("30", "365"):
                daily = stooq_daily(s)
                if daily:
                    pts = daily[-23:] if key == "30" else daily
            if pts:
                entry["ranges"][key] = pts
                if meta.get("currency"):
                    entry["currency"] = meta["currency"]
                if key == "1" and meta:
                    entry["price"] = meta.get("regularMarketPrice")
                    entry["prevClose"] = meta.get("chartPreviousClose") or meta.get("previousClose")
            elif key in old.get(s, {}).get("ranges", {}):
                entry["ranges"][key] = old[s]["ranges"][key]  # alte Daten behalten
        if entry["ranges"]:
            out[s] = entry
        time.sleep(1)
    json.dump({"updated": int(time.time() * 1000), "source": "Yahoo Finance / Stooq, verzögert", "symbols": out},
              open("stocks.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("Fertig:", ", ".join(f"{k} ({len(v['ranges'])} Zeiträume)" for k, v in out.items()))


if __name__ == "__main__":
    main()
