#!/usr/bin/env python3
"""
Build the LA Gap Map data layer.

Sources (in order of authority):
  1. data/source/los-angeles.md — the homeless-atlas published LA brief
     (its numbers are compiled in the atlas sqlite DB, which the repo does
     not ship; the brief is the canonical table set, every row cited).
  2. The atlas repo's raw JSONL (pit.jsonl, facility.jsonl, geo_city.jsonl,
     org.jsonl) for geometry, coordinates, and addresses.
  3. US Census geocoder for org address coordinates (cached in .cache/).

Parity: every aggregate derived from the brief is asserted against the
brief's own headline figures before anything is written.

Usage: python3 scripts/build_data.py [path/to/homeless-atlas]
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "/home/chair/.hermes/cache/scratch/homeless-atlas")
REC = ATLAS / "data" / "recovered"

COC = "CA-600"
STATE = "CA"
CITIES = ("Los Angeles", "Los Angeles County", "Long Beach",
          "Pasadena", "Glendale", "Santa Monica")
CITIES_L = [c.lower() for c in CITIES]

REPORT_URL = ("https://raw.githubusercontent.com/0xSero/homeless-atlas/"
              "master/reports/los-angeles.md")


def ensure_report() -> Path:
    """Return the committed copy if present; otherwise fetch it."""
    p = ROOT / "data" / "source" / "los-angeles.md"
    if p.exists() and p.stat().st_size > 1000:
        return p
    p.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(REPORT_URL, timeout=60) as r:
        p.write_bytes(r.read())
    return p


# --------------------------------------------------------------- mdown ---

def split_table_rows(block: str):
    """Yield lists of cells from a markdown table block."""
    rows = []
    for line in block.strip().splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s:\-|]+\|$", line):
            rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows


def cell_num(s):
    """Parse '1,234' / '$1.23B' / $24.67K / '123' / '-345'."""
    s = (s or "").strip().replace("$", "").replace(",", "").replace("–", "-")
    m = re.match(r"^(-?[\d.]+)\s*([KMBT]?)$", s, re.I)
    if not m:
        return None
    mult = {"": 1, "K": 1e3, "M": 1e6, "B": 1e9, "T": 1e12}[m.group(2).upper()]
    return float(m.group(1)) * mult


# ------------------------------------------------------------- geometry ---

def iter_jsonl(name: str):
    with open(REC / name) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def norm(s):
    return " ".join((s or "").upper().split())


def point_in_rings(lon, lat, rings):
    inside = False
    for ring in rings:
        n = len(ring)
        hit = False
        for i in range(n):
            x1, y1 = ring[i][0], ring[i][1]
            x2, y2 = ring[(i + 1) % n][0], ring[(i + 1) % n][1]
            if ((y1 > lat) != (y2 > lat)) and \
               (lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1):
                hit = not hit
        inside = inside or hit
    return inside


def load_ca600():
    coc = json.load(open(ATLAS / "data" / "export" / "coc.geojson"))
    feat = next(f for f in coc["features"]
                if f["properties"]["coc_num"] == COC)
    g = feat["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return feat, [ring for poly in polys for ring in poly]


def geocode_census(orgs, cache_path, time_budget=100.0):
    import urllib.parse
    cache = {}
    if cache_path.exists():
        cache = json.load(open(cache_path))
    out = []
    started = time.time()
    for o in orgs:
        key = f"{o['address1']}|{o['city']}|{o['state']}|{o.get('zip','')}"
        if key in cache:
            res = cache[key]
        elif time.time() - started > time_budget:
            res = {"lat": None, "lon": None, "matched": "budget-skip"}
        else:
            res = None
            try:
                url = ("https://geocoding.geo.census.gov/geocoder/"
                       "locations/onelineaddress?address=" + urllib.parse.urlencode(
                           {"address": f"{o['address1']} {o['city']} "
                                       f"{o['state']} {o.get('zip','')}",
                            "benchmark": "Public_AR_Current",
                            "format": "json"}))
                with urllib.request.urlopen(url, timeout=8) as r:
                    data = json.loads(r.read().decode())
                matches = data.get("result", {}).get("addressMatches") or []
                if matches:
                    c = matches[0]["coordinates"]
                    res = {"lat": c["y"], "lon": c["x"],
                           "matched": matches[0].get("matchedAddress", "")}
                else:
                    res = {"lat": None, "lon": None, "matched": "no-match"}
            except Exception as e:
                res = {"lat": None, "lon": None, "matched": f"err:{type(e).__name__}"}
            cache[key] = res
            time.sleep(0.3)
        o["lat"], o["lon"], o["matched"] = res["lat"], res["lon"], res["matched"]
        out.append(o)
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    json.dump(cache, open(cache_path, "w"), indent=1)
    return out


# ----------------------------------------------------------------- main ---

def main():
    (ROOT / "data" / "map").mkdir(parents=True, exist_ok=True)
    report_path = ensure_report()
    report = report_path.read_text()
    atlas_sha = subprocess.run(
        ["git", "-C", str(ATLAS), "rev-parse", "HEAD"],
        capture_output=True, text=True).stdout.strip()

    # ---------------- CoC boundary ----------------
    feat, rings = load_ca600()
    json.dump({"type": "FeatureCollection", "features": [feat]},
              open(ROOT / "data" / "map" / "coc-ca600.geojson", "w"))
    print(f"coc-ca600.geojson: {len(rings)} rings")

    # ---------------- PIT (raw jsonl, parity vs brief) ----------------
    pit_rows = [r for r in iter_jsonl("pit.jsonl")
                if r.get("coc_num") == COC and r.get("total") is not None]
    pit_rows.sort(key=lambda r: r.get("year") or 0)
    latest = pit_rows[-1]
    assert latest["total"] == 67777 and latest["unsheltered"] == 44415, \
        "PIT parity failed"

    # ---------------- tables from the brief ----------------
    lines = report.splitlines()

    def table_block(start_pat: str, end_pat: str) -> list[list[str]]:
        """Line-index based (no regex) extraction of one markdown table."""
        i = next(k for k, ln in enumerate(lines) if start_pat in ln)
        end_idx = [k for k, ln in enumerate(lines[i + 1:], i + 1)
                   if end_pat in ln]
        j = end_idx[0] if end_idx else len(lines)
        rows = []
        for ln in lines[i + 1:j]:
            if ln.startswith("|") and not re.match(
                    r"^\|[\s:\-|]+\|$", ln):
                rows.append([c.strip() for c in ln.strip("|").split("|")])
        return rows

    pit_tab = table_block("| Year | Total | Sheltered |",
                          "*Blank cells are years")
    prog_tab = table_block("| Programme | Awards | Obligated | Source |",
                           "| Recipient | Awards |")
    recip_tab = table_block("| Recipient | Awards | Obligated | Source |",
                            "The 70 largest organisations")
    org_tab = table_block("| Organisation | City | Revenue",
                          "Who runs them")
    inst_tab = table_block("| Facility | Type | City | Status | Beds | Source |",
                           "The law")
    law_tab = table_block("| Instrument | Kind | Year | Source |",
                          "Reporting and primary documents")
    print("tables:", len(pit_tab), len(prog_tab), len(recip_tab),
          len(org_tab), len(inst_tab), len(law_tab))

    assert len(pit_tab) == 19 and len(recip_tab) == 21 and len(inst_tab) == 30, \
        "brief table row parity failed"

    programs = [{"program": r[0], "awards": int(cell_num(r[1])),
                 "obligated": round(cell_num(r[2]), 2)} for r in prog_tab]
    recipients = [{"name": r[0], "awards": int(cell_num(r[1])),
                   "obligated": round(cell_num(r[2]), 2)} for r in recip_tab]
    orgs = [{"name": r[0], "city": r[1],
             "revenue": round(cell_num(r[2]), 2) if cell_num(r[2]) else None,
             "federal": round(cell_num(r[3]), 2) if cell_num(r[3]) else None,
             "awards": int(cell_num(r[4])) if cell_num(r[4]) is not None else None}
            for r in org_tab]
    institutions = [{"name": r[0], "kind": r[1], "city": r[2],
                     "status": r[3], "beds": int(cell_num(r[4]))}
                    for r in inst_tab]
    laws = [{"instrument": r[0], "kind": r[1],
             "year": int(r[2]) if r[2].isdigit() else None} for r in law_tab]

    print("first program:", programs[0])
    print("first recipient:", recipients[0]["name"], recipients[0]["awards"],
          round(recipients[0]["obligated"]/1e6, 1))
    print("programs+awards:", sum(p["awards"] for p in programs))
    print("recipients+amt:", round(sum(r["obligated"] for r in recipients)/1e6, 2))
    print("orgs:", len(orgs), "| first:", orgs[0]["name"],
          round(orgs[0]["revenue"]/1e6, 2))
    print("institutions:", len(institutions), "| first:", institutions[0])

    # headline parity
    assert sum(p["awards"] for p in programs) == 400, "program award count != 400"
    assert abs(sum(p["obligated"] for p in programs)/1e9 - 1.67) < 0.01
    assert orgs[0]["name"].startswith("People Assisting The Homeless")
    assert abs(orgs[0]["revenue"]/1e6 - 175.14) < 0.1
    assert institutions[0]["name"].startswith("Men's Central Jail")

    # ---------------- map layers ----------------
    facs = [f for f in iter_jsonl("facility.jsonl")
            if (f.get("state") or "").upper() == STATE
            and f.get("lon") is not None and f.get("lat") is not None]
    fac_la = [f for f in facs if point_in_rings(f.get("lon"), f.get("lat"), rings)]
    fac_feats = [{
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [f["lon"], f["lat"]]},
        "properties": {k: f.get(k) for k in
                       ("name", "kind", "status", "beds", "city",
                        "operator", "owner", "opened", "closed")},
    } for f in fac_la]
    json.dump({"type": "FeatureCollection", "features": fac_feats},
              open(ROOT / "data" / "map" / "facilities-la.geojson", "w"))
    print("facilities in CoC:", len(fac_feats))

    places = [p for p in iter_jsonl("geo_city.jsonl")
              if p.get("coc_num") == COC and p.get("lat")]
    place_feats = [{
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [p["lon"], p["lat"]]},
        "properties": {"name": p["name"], "pop": p.get("pop"),
                       "state": p.get("state")},
    } for p in places]
    json.dump({"type": "FeatureCollection", "features": place_feats},
              open(ROOT / "data" / "map" / "places-la.geojson", "w"))
    print("places in CoC:", len(place_feats))

    # org addresses from org.jsonl for the brief's recipients + top orgs
    wanted_orgs = {norm(r["name"]) for r in recipients}
    wanted_orgs |= {norm(o["name"]) for o in orgs[:30]}
    wanted_orgs |= {"LOS ANGELES HOMELESS SERVICES AUTHORITY",
                    "HOUSING AUTHORITY OF THE CITY OF LOS ANGELES"}
    addr_idx = {}
    for r in iter_jsonl("org.jsonl"):
        if (r.get("state") or "").upper() == STATE and \
           (r.get("city") or "").strip().lower() in CITIES_L:
            addr_idx.setdefault(norm(r.get("name") or ""), r)
    # map-name -> brief-name resolve + financials
    meta = {}
    for r in recipients:
        meta[norm(r["name"])] = {
            "federal_obligated": r["obligated"], "federal_awards": r["awards"],
            "revenue": None}
    for o in orgs:
        k = norm(o["name"])
        m = meta.setdefault(k, {})
        m["revenue"] = o["revenue"]
        m.setdefault("federal_obligated", o["federal"])
        m.setdefault("federal_awards", o["awards"])

    orgs_to_geo = []
    seen = set()
    for key in wanted_orgs:
        r = addr_idx.get(key)
        m = meta.get(key, {})
        if not r or not r.get("address1"):
            continue
        if r["id"] in seen:
            continue
        seen.add(r["id"])
        orgs_to_geo.append({
            "org_id": r["id"], "name": r.get("name"),
            "address1": r.get("address1"),
            "city": (r.get("city") or "").title(),
            "state": r.get("state"), "zip": r.get("zip"),
            "website": r.get("website"),
            "revenue": m.get("revenue"),
            "federal_obligated": m.get("federal_obligated"),
            "federal_awards": m.get("federal_awards"),
        })
    geocoded = geocode_census(orgs_to_geo, ROOT / ".cache" / "geocode.json")
    ci_centroids = {norm(p["name"]): p for p in places}
    org_feats = []
    for o in geocoded:
        lat, lon = o.get("lat"), o.get("lon")
        if not lat:
            c = ci_centroids.get(norm(o["city"]))
            if c:
                lat, lon = c["lat"], c["lon"]
                o["matched"] = f"city centroid fallback"
        if not lat:
            o["matched"] = "unresolved"
            continue
        org_feats.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [lon, lat]},
            "properties": {k: o.get(k) for k in (
                "org_id", "name", "address1", "city", "zip", "revenue",
                "website", "federal_obligated", "federal_awards", "matched")},
        })
    json.dump({"type": "FeatureCollection", "features": org_feats},
              open(ROOT / "data" / "map" / "orgs-la.geojson", "w"))
    print("orgs geocoded:", len(org_feats))

    # ---------------- facts.json ----------------
    per_person = sum(r["obligated"] for r in recipients) / latest["total"]
    facts = {
        "provenance": {
            "atlas_repo": "https://github.com/0xSero/homeless-atlas",
            "atlas_commit": atlas_sha,
            "report": "reports/los-angeles.md (generated 2026-11-21)",
            "built": time.strftime("%Y-%m-%d"),
            "note": ("Programme, recipient, organisation and institution "
                     "tables are parsed verbatim from the published brief; "
                     "PIT, geometry and coordinates come from the atlas raw "
                     "JSONL. Parity asserted against the brief's headline "
                     "figures."),
        },
        "coc": {"code": COC, "name": "Los Angeles City & County CoC"},
        "pit": [{"year": r["year"], "total": r.get("total"),
                 "sheltered": r.get("sheltered"),
                 "unsheltered": r.get("unsheltered"),
                 "chronic": r.get("chronic"),
                 "veterans": r.get("veterans")} for r in pit_rows],
        "latest": {"year": latest["year"], "total": latest["total"],
                   "unsheltered": latest["unsheltered"],
                   "sheltered": latest["sheltered"],
                   "chronic": latest["chronic"]},
        "federal": {
            "awards": 400,
            "obligated": round(sum(r["obligated"] for r in recipients), 2),
            "per_person_cumulative": round(per_person, 2),
            "programs": programs,
        },
        "recipients": recipients,
        "orgs": orgs,
        "institutions": institutions,
        "laws": laws,
    }
    json.dump(facts, open(ROOT / "data" / "facts.json", "w"), indent=1)
    print("\nOK — facts.json written ($",
          round(sum(r['obligated'] for r in recipients)/1e9, 2), "B / person $",
          round(per_person, 2), ")", sep="")


if __name__ == "__main__":
    main()
