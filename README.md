# The LA Gap Map

A public audit of what the **Los Angeles homelessness system** is missing.
12 sourced dossiers across 6 domains — absent datasets, ledgers, registers,
protocols and accountable owners. Each entry names what is missing, why it
matters, what would fill it, and who could start.

**Model:** the [UK Gap Map](https://www.gapmap.uk) (itself modelled on
[Convergent Research's gap map](https://www.gap-map.org)).
**Evidence base:** the [homeless-atlas](https://github.com/0xSero/homeless-atlas)
[Los Angeles brief](https://github.com/0xSero/homeless-atlas/blob/master/reports/los-angeles.md)
(generated 2026-11-21) — every number on this site traces to it.

**A [Logos Los Angeles Circle](https://logos.co/activist-leader-steward) initiative.**
Start where you live.

## structure

```
index.html        home — stats, tiers, domains, facts strip
gaps.html         the index — urgency matrix, filters, search, cards
gap.html?id=N     a dossier — claims, sources, ask, first step
map.html          the geography — CoC boundary, institutions, cities, recipients
outcomes.html     three end-states; work backwards to a gap
domains.html      six domains with landscape notes
about.html        method, parity checks, review cadence
manifesto.html    why this exists
suggest.html      file a new gap (github issue)

data/gaps.json     the dossiers (schema-faithful to gapmap.uk)
data/domains.json  domains
data/outcomes.json end-states
data/graph.json    typed node/edge graph (Discourse-Graphs shape)
data/facts.json    the brief's tables, parity-asserted
data/map/          geojson layers (coc boundary, facilities, places, orgs)
data/source/       the source brief, committed for provenance

scripts/build_data.py   rebuild facts + map layers from the atlas repo
scripts/build_gaps.py    author the dossiers (reproducible content)
scripts/build_graph.py   rebuild domains/outcomes/graph from gaps.json
```

No build step. Any static file server works:
`python3 -m http.server 8080`.

## rules

- a gap earns its place by naming something **checkable**
- a claim earns its place by carrying its **source** and its as-of date
- an attempt earns its place by posting **milestones** (github issue)
- a ship gets **verified** before it counts
- past its review-by date an entry is badged **stale**, never silently trusted
- corrections are public, in the git history
- the map is an inventory, not advocacy — non-partisan by design

## contributing

- **take a gap** — open an issue named `take №NNN` and post milestones
- **suggest a gap** — issue with the four-section template; verified against
  primary sources before curation
- **challenge a claim** — weak source or wrong figure is a bug; file it
- **ship a fill** — the pipeline is open → in build → shipped, verified

## data licence

Free to use, free to copy, free to improve. Citation appreciated.
Underlying figures belong to their cited sources (HUD, USAspending,
ProPublica, the homeless-atlas project, and the primary documents linked
in each dossier).
