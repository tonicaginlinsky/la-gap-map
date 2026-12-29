#!/usr/bin/env python3
"""Build domains.json, outcomes.json and graph.json from gaps.json.

Graph mirrors gapmap.uk's typed model: nodes {outcome, domain, gap},
edges {in-domain, also-in, see-also, blocks}. Discourse-Graphs shape.
"""

import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
gaps = json.load(open(ROOT / "data" / "gaps.json"))

DOMAINS = [
    {
        "num": 1, "slug": "data-accountability",
        "name": "Data and accountability",
        "shortName": "Data & accountability",
        "hue": 150,
        "landscape": (
            "The CoC's public record is a one-night count, CoC-level "
            "performance measures, confidential HMIS records, and a "
            "federal award map keyed to recipient headquarters. The 2021 "
            "PIT row in the atlas (unsheltered: 0) shows what the method "
            "costs when a count simply doesn't happen."
        ),
    },
    {
        "num": 2, "slug": "money-funding",
        "name": "Money and funding",
        "shortName": "Money & funding",
        "hue": 42,
        "landscape": (
            "The atlas tracks 400 federal awards worth $1.67B across eight "
            "programmes — and states plainly that state, city and county "
            "money is absent from its accounting. The public ledger for "
            "roughly the largest share of the system's money does not "
            "exist in one place."
        ),
    },
    {
        "num": 3, "slug": "shelter-housing",
        "name": "Shelter and housing",
        "shortName": "Shelter & housing",
        "hue": 205,
        "landscape": (
            "23,362 people were sheltered on the 2025 count night and "
            "44,415 were unsheltered; bed status, waitlists and the cost "
            "of a placement live inside a confidential system. The gap "
            "between the two numbers is the daily operating surface of "
            "the crisis — and it is the least visible one."
        ),
    },
    {
        "num": 4, "slug": "health-institutions",
        "name": "Health and institutions",
        "shortName": "Health & institutions",
        "hue": 280,
        "landscape": (
            "The atlas's largest institutions in California are jails and "
            "prisons; the county's own biggest entries in that table are "
            "jail facilities. Psychiatric capacity inside the CoC has no "
            "public register, and jail discharges to housing have no "
            "published pipeline."
        ),
    },
    {
        "num": 5, "slug": "law-criminalization",
        "name": "Law and criminalization",
        "shortName": "Law & criminalization",
        "hue": 4,
        "landscape": (
            "The atlas catalogues state-level instruments: the Housing "
            "First mandate, the 2025 repeal attempt, statewide camping "
            "and panhandling restrictions, civil-commitment statutes. "
            "The municipal codes of the county's 88 cities — where "
            "enforcement meets the street — have no standing inventory."
        ),
    },
    {
        "num": 6, "slug": "coordination",
        "name": "Coordination and governance",
        "shortName": "Coordination",
        "hue": 235,
        "landscape": (
            "The brief's own description names the split: a city-side "
            "CoC lead and a county that runs health and jails. October "
            "2026 reporting records the two jurisdictions still at odds "
            "over who runs key homeless systems."
        ),
    },
]

OUTCOMES = [
    {
        "slug": "auditable-path",
        "title": "An auditable path from street to housing",
        "desc": (
            "For any person counted in the CoC, the public record shows "
            "the offers made, the placements achieved or missed, and the "
            "cost of each — provider by provider, clearance by clearance."
        ),
        "blocks": [
            "no-provider-outcomes", "no-public-shelter-bed-status",
            "no-continuous-by-name-registry", "no-cost-per-placement-metric",
            "no-clearance-outcome-chain", "no-jail-discharge-pipeline",
            "no-county-psychiatric-bed-register",
        ],
    },
    {
        "slug": "every-dollar",
        "title": "Every public dollar in one ledger",
        "desc": (
            "Federal, state, county and city spending on homelessness in "
            "one source-linked ledger, attributed to the places the "
            "money actually reaches, auditable by any resident."
        ),
        "blocks": [
            "no-total-spending-ledger", "no-place-of-performance-map",
            "no-cost-per-placement-metric", "no-provider-financial-register",
        ],
    },
    {
        "slug": "single-owner",
        "title": "One accountable owner of the system",
        "desc": (
            "A binding settlement between the city and the county that "
            "names one owner of the end-to-end system, with one data "
            "standard and published performance framework."
        ),
        "blocks": [
            "no-single-accountable-owner", "no-jail-discharge-pipeline",
            "no-municipal-criminalization-inventory",
        ],
    },
]

# ensure outcomes mentioned in gaps are a subset of OUTCOMES
for g in gaps:
    for o in g.get("outcomes", []):
        assert o in {x["slug"] for x in OUTCOMES}

json.dump(DOMAINS, open(ROOT / "data" / "domains.json", "w"),
          indent=1, ensure_ascii=False)
json.dump(OUTCOMES, open(ROOT / "data" / "outcomes.json", "w"),
          indent=1, ensure_ascii=False)

# ─────────────────────────────────────────── graph
nodes = []
nodes += [{"id": f"outcome:{o['slug']}", "type": "outcome",
           "title": o["title"], "desc": o["desc"]} for o in OUTCOMES]
nodes += [{"id": f"domain:{d['slug']}", "type": "domain",
           "title": d["name"], "hue": d["hue"]} for d in DOMAINS]
for g in gaps:
    nodes.append({"id": f"gap:{g['slug']}", "type": "gap",
                  "number": g["number"], "title": g["title"],
                  "rank": g["rank"], "permission": g["permission"],
                  "status": g["status"]})

edges = []
for g in gaps:
    gid = f"gap:{g['slug']}"
    edges.append({"from": gid, "to": f"domain:{g['domain']}",
                  "type": "in-domain"})
    for o in g.get("outcomes", []):
        edges.append({"from": gid, "to": f"outcome:{o}", "type": "blocks"})
    for s in g.get("seeAlso", []):
        edges.append({"from": gid, "to": f"gap:{s}", "type": "see-also"})
    for a in g.get("alsoDomains", []):
        edges.append({"from": gid, "to": f"domain:{a}", "type": "also-in"})

meta = {
    "title": "LA Gap Map graph export",
    "source": "https://github.com/tonicaginlinsky/la-gap-map",
    "repo": "https://github.com/tonicaginlinsky/la-gap-map",
    "generatedAt": time.strftime("%Y-%m-%d"),
    "note": ("Model kin: the UK Gap Map graph model "
             "(gapmap.uk/data/graph.json), which is itself kin to "
             "Discourse Graphs and DSV's Outcomes Graph."),
    "counts": {"nodes": len(nodes), "edges": len(edges)},
}

graph = {"meta": meta, "nodes": nodes, "edges": edges}
json.dump(graph, open(ROOT / "data" / "graph.json", "w"), indent=1)
print(f"domains: {len(DOMAINS)}, outcomes: {len(OUTCOMES)}, "
      f"graph: {len(nodes)} nodes / {len(edges)} edges")
