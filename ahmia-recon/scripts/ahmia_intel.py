#!/usr/bin/env python3
"""Non-interactive pyahmia wrapper: search Ahmia, triage, emit JSON.

Uses the Ahmia class directly (the `ahmia` CLI opens a pager and prints a
banner, which breaks in agent shells). Only queries the Ahmia index; it
never fetches the .onion pages themselves.

Usage:
  ahmia_intel.py "query" ["query2" ...] [--period day|week|month|all]
                 [--tor] [--limit N] [--out FILE.json] [--no-cache]
"""
import argparse, json, re, sys, time
from collections import defaultdict

try:
    from pyahmia.src.api import Ahmia
except ImportError:
    sys.exit("pyahmia not installed: pip install pyahmia")

ONION = re.compile(r"\b([a-z2-7]{16}|[a-z2-7]{56})\.onion\b", re.I)
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
BTC = re.compile(r"\b(?:bc1[a-z0-9]{25,60}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})\b")
XMR = re.compile(r"\b4[0-9AB][1-9A-HJ-NP-Za-km-z]{93}\b")
PGP = re.compile(r"BEGIN PGP|\b[0-9A-F]{40}\b")

# Coarse category heuristics: leads, not verdicts.
CATS = {
    "marketplace": r"market|shop|vendor|escrow|store",
    "leaks/dumps": r"leak|dump|breach|database|combo|stealer|logs\b",
    "forum": r"forum|board|community|discussion|thread",
    "ransomware/extortion": r"ransom|extort|victim|data leak site|\bDLS\b",
    "hosting/service": r"hosting|vps|mirror|proxy|mail|email|vpn",
    "wiki/directory": r"wiki|directory|link list|index|onion list",
    "crypto/mixing": r"mixer|tumbler|bitcoin|monero|exchange|wallet",
    "news/whistleblower": r"news|journal|whistle|securedrop|leaks? platform",
}
# Hard drop: never surface these, even as metadata.
BLOCK = re.compile(r"child (porn|sexual)|underage|pedo|\bcsam\b", re.I)

def host(u):
    m = ONION.search(u or "")
    return (m.group(0).lower() if m else (u or "").lower().replace("http://", "").split("/")[0])

def triage(r):
    blob = f"{r['title']} {r['about']}"
    cats = [c for c, p in CATS.items() if re.search(p, blob, re.I)]
    r["categories"] = cats or ["uncategorised"]
    r["pivots"] = {
        "emails": sorted(set(EMAIL.findall(blob))),
        "btc": sorted(set(BTC.findall(blob))),
        "xmr": sorted(set(XMR.findall(blob))),
        "pgp_hint": bool(PGP.search(blob)),
        "linked_onions": sorted({m.group(0).lower() for m in ONION.finditer(blob)} - {host(r["url"])}),
    }
    return r

def merge_pivots(hits):
    m = {"emails": set(), "btc": set(), "xmr": set(), "linked_onions": set(), "pgp_hint": False}
    for h in hits:
        p = h["pivots"]
        for k in ("emails", "btc", "xmr", "linked_onions"):
            m[k].update(p[k])
        m["pgp_hint"] |= p["pgp_hint"]
    return {k: (sorted(v) if isinstance(v, set) else v) for k, v in m.items()}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("queries", nargs="+")
    ap.add_argument("--period", default="all", choices=["day", "week", "month", "all"])
    ap.add_argument("--tor", action="store_true")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--timeout", type=int, default=20)
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()

    ahmia = Ahmia(user_agent="pyahmia-skill/1.0", timeout=a.timeout,
                  use_tor=a.tor, no_cache=a.no_cache)
    hosts, errors, dropped = defaultdict(lambda: {"queries": set(), "hits": []}), [], 0

    for i, q in enumerate(a.queries):
        if i: time.sleep(3)  # be polite to Ahmia
        try:
            res = ahmia.search(query=q, time_period=a.period)
        except Exception as e:
            errors.append({"query": q, "error": f"{type(e).__name__}: {e}"}); continue
        if not res.get("success"):
            errors.append({"query": q, "error": res.get("message")}); continue
        for r in res["results"][: a.limit]:
            if BLOCK.search(f"{r['title']} {r['about']}"):
                dropped += 1; continue
            h = host(r["url"])
            hosts[h]["queries"].add(q)
            hosts[h]["hits"].append(triage(r))

    out = []
    for h, d in hosts.items():
        first = d["hits"][0]
        cats = sorted({c for x in d["hits"] for c in x["categories"]})
        out.append({
            "host": h, "title": first["title"], "about": first["about"],
            "last_seen": first["last_seen_rel"], "last_seen_ts": first["last_seen_ts"],
            "categories": cats, "matched_queries": sorted(d["queries"]),
            "score": len(d["queries"]) * 2 + len(d["hits"]),  # multi-query hits rank higher
            "pivots": merge_pivots(d["hits"]), "paths": sorted({x["url"] for x in d["hits"]}),
        })
    out.sort(key=lambda x: -x["score"])
    doc = {"queries": a.queries, "period": a.period, "via_tor": a.tor,
           "unique_hosts": len(out), "dropped_for_policy": dropped,
           "errors": errors, "results": out}
    s = json.dumps(doc, indent=2, ensure_ascii=False)
    if a.out: open(a.out, "w", encoding="utf-8").write(s)
    print(s)

if __name__ == "__main__":
    main()
