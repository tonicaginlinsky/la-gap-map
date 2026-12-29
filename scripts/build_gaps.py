#!/usr/bin/env python3
"""Author the LA Gap Map gap dossiers (data/gaps.json).

Content derives strictly from the homeless-atlas Los Angeles brief
(data/source/los-angeles.md); every claim cites the brief or a primary
source the brief itself cites. Regenerable: python3 scripts/build_gaps.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REPORT = "https://raw.githubusercontent.com/0xSero/homeless-atlas/master/reports/los-angeles.md"
HUD = "https://www.huduser.gov/portal/sites/default/files/xls/2007-2025-PIT-Counts-by-CoC.xlsb"
USASP = "https://api.usaspending.gov/api/v2/search/spending_by_award/"
HNH = "https://housingnothandcuffs.org/wp-content/uploads/2025/06/Cicero-Homeless-Criminalization-Summary-May-2025.pdf"
HNH21 = "https://homelesslaw.org/wp-content/uploads/2022/02/2021-HNH-State-Crim-Supplement.pdf"
TAC = "https://www.tac.org/map_directory/california/"
LAT_RUN = "https://www.latimes.com/california/story/2026-10-14/la-city-county-remain-at-odds-over-who-will-run-key-homeless-systems"
LAT_COURT = "https://www.latimes.com/california/story/2026-10-29/la-city-county-fend-off-court-battle-over-homeless-services"
CTRL = "https://controller.lacity.gov/audits/city-owned-properties/"
ASOF = "2026-11-21"


def G(n, slug, title, domain, typ, horizon, perm, permnote, rank, ranknote,
      tagline, summary, desc, why, fill, sources, claims, dialogue,
      cur_note=None, also=None, see=None, outcomes=None):
    rev = {"short": "2027-03-29", "mid": "2027-06-29", "long": "2027-12-29"}[horizon]
    return {
        "number": n, "slug": slug, "title": title, "domain": domain,
        "type": typ, "horizon": horizon, "summary": summary, "tagline": tagline,
        "permission": perm, "permissionNote": permnote, "rank": rank,
        "rankNote": ranknote, "status": "candidate", "dataReady": True,
        "description": desc, "why": why, "fill": fill,
        "sources": sources, "dialogue": dialogue, "claims": claims,
        "provenance": {"added": "2026-12-29", "lastVerified": "2026-12-29",
                       "reviewBy": rev},
        "curationNote": cur_note, "mergedFrom": None, "alsoDomains": also or [],
        "seeAlso": see or [], "outcomes": outcomes or [],
    }


gaps = []

# ─────────────────────────────────────────────── №1
gaps.append(G(1, "no-total-spending-ledger",
  "No ledger of total public spending on homelessness: state, city and county money invisible",
  "money-funding", "funding", "short", "build-now",
  "City and county budgets are public documents and the state publishes its housing grant lists. A v1 ledger is assemblable from published sources alone; the work is desk research, not data negotiation.",
  5,
  "Every cost debate runs on the federal-only figure, and the local spend is the one decision-makers actually control. The ledger is reconstructable from public documents this year.",
  "The federal $1.67B is mapped; the larger local spend sits in no public ledger",
  "The homeless-atlas brief for Los Angeles tracks eight federal programmes: 400 awards worth $1.67B held by organisations addressed in the county. The brief itself concedes the boundary of what it can see: state and city money is absent from the archive, and the derived per-person figure of $24.67K is federal-only and cumulative. No public source joins federal awards to the county's health, mental-health and jail budgets or to the city's dedicated homelessness revenue into a single auditable ledger for the CoC.",
  "The archive's money picture for the Los Angeles City & County CoC is eight federal programmes: Continuum of Care, ESG, Supportive Housing, Shelter Plus Care, VA SSVF and Grant-and-Per-Diem, HVRP and YHDP — 400 awards, $1.67B obligated, attributed to recipient headquarters. The brief states plainly in its limitations section: \u201cState and city money is absent. Only federal programmes are counted; in some places local money is larger.\u201d Los Angeles is precisely such a place: the system is run by a city-side CoC lead and county departments whose budgets flow through entirely separate public documents, and the archive carries no mechanism to join them. The headline per-person number ($24.67K per person counted homeless) is therefore a scale comparison built on the smallest of the system's funding streams.",
  "The absence deforms every downstream argument. Cost-per-outcome debates run on federal-only data; advocates and auditors cannot line up what the city committed against what the county committed against what the state committed, in one place, with sources. The city controller has audited individual programmes, but nothing joins the streams. When the 2026 political debate over who runs the system turned on \u2018who pays for what\u2019, no participant could point at a single public ledger that answers the question.",
  "A public, source-linked funding ledger for the CoC: every federal award from the archive joined to state allocations, county budget lines (DHS, DMH, Probation, LASD), and city revenue measures, each row carrying its source and fiscal year. Maintained quarterly. v1 is a dataset and a website: claims typed, sourced and dated, corrections public. Anyone may build it; the only hard requirement is that every row links its primary document.",
  [REPORT, USASP, CTRL, HUD],
  [
    {"claim": "Organisations addressed in the LA metro hold 400 mapped federal homelessness awards worth $1.67B across eight programmes.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a72", "asOf": ASOF},
    {"claim": "The brief states that state and city money is absent from its accounting and that only federal programmes are counted.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "$1.67B \u00f7 67,777 counted people = $24.67K per person, cumulative and federal-only; the brief calls it \u2018a scale comparison only\u2019.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a77", "asOf": ASOF},
    {"claim": "The city controller separately audits and publishes city resources for homelessness; no joined multi-jurisdiction ledger exists.", "source": CTRL, "sourceLabel": "Los Angeles City Controller", "asOf": ASOF},
  ],
  {
    "counterparty": "city-of-la-and-county-of-la",
    "ask": "Publish the budget lines — city homelessness revenue, county DHS/DMH health and jail spending, state allocations — in the ledger's schema with sources attached, and let it be audited against the federal award record.",
    "weBring": "The federal half is already compiled with sources; we bring the schema, the review cadence and the publication layer. City and county staff only need to point at the documents.",
    "theyGain": "One number to dispute instead of three jurisdictions' documents: every cost claim about the system becomes checkable by residents, the controller and the courts.",
    "firstStep": "A single HTML table, 2025 fiscal year only: federal awards joined to city and county homeless-related budget lines, each row linked to its source document.",
  },
  see=["no-cost-per-placement-metric", "no-place-of-performance-map", "no-provider-financial-register"]))

# ─────────────────────────────────────────────── №2
gaps.append(G(2, "no-provider-outcomes",
  "No provider-level outcomes: no organisation is credited with a housing placement",
  "data-accountability", "knowledge", "short", "build-together",
  "Counterparty: LAHSA as CoC lead and HMIS system administrator. Published aggregate outcome tables need its data-sharing posture, not new legislation.",
  4,
  "Roughly $659M of provider revenue and $1.67B of federal obligation attach to organisations whose results are invisible; the fix is a data agreement, not a law.",
  "70 organisations, $659M revenue — and not one linked to a housing placement",
  "The brief's most important caveat is its first: HUD publishes System Performance Measures per Continuum of Care, never per provider; HMIS records are confidential; nothing in the archive links a provider to a placement. The same archive lists the 70 largest organisations by revenue, but the outcome column does not exist because the underlying data cannot presently be joined.",
  "HUD's System Performance Measures are published CoC-wide. Within Los Angeles that means one scoreboard for a system in which the 70 largest organisations reported $659M of revenue on their latest Form 990s — and zero organisations credited with an outcome. Providers report into LAHSA's HMIS; the confidentiality rules that protect clients also prevent the public from ever learning which organisations actually house people, at what rate, for how long, at what cost. The brief states this as hard incapacity: \u201cNothing in this archive links a provider to a housing placement.\u201d",
  "Without per-provider outcomes, the county cannot tell a strong performer from a weak one, funders renew on reputation, and $1.67B of federal obligation plus the city's local spend flows to organisations with no public performance record. Every story the archive's media tables tell — clearances, returns to the street, people cycling backward — could be tracked to its administrative record, and presently cannot.",
  "A published, quarterly, per-provider outcome layer for the CoC: placements, permanent-housing retention at 6/12/24 months, exits to shelter or street, length-of-stay, cost-per-positive-exit — produced from HMIS data by LAHSA or an agreed data intermediary, at provider level, with small-cell privacy rules. Where a provider has no agreement in place, its row says \u2018not reporting\u2019 rather than disappearing.",
  [REPORT, "https://projects.propublica.org/nonprofits/api/v2/search.json?q=homeless&page=0", USASP],
  [
    {"claim": "HUD publishes System Performance Measures per Continuum of Care, never per provider; the brief credits no organisation with an outcome.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "The 70 largest organisations in the archive report $659.44M of combined revenue on their latest Form 990s.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a73", "asOf": ASOF},
    {"claim": "HMIS records are confidential; the archive cannot link any provider to a housing placement.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
  ],
  {
    "counterparty": "labs-a-and-hmis",
    "ask": "Publish aggregate, privacy-safe per-provider outcome tables quarterly from the HMIS record, with a named data intermediary if internal capacity is the constraint.",
    "weBring": "A concrete schema drawn from HUD's SPM definitions, the publication layer, and draft privacy rules (small-cell suppression, no client-identifiable fields).",
    "theyGain": "The political argument for the system's budget stops being faith-based; LAHSA's own performance becomes legible alongside its contractors'.",
    "firstStep": "One quarter, one programme: publish per-provider placement and 6-month retention for permanent supportive housing, at provider level, with the suppression rules visible.",
  },
  see=["no-cost-per-placement-metric", "no-clearance-outcome-chain", "no-provider-financial-register"]))

# ─────────────────────────────────────────────── №3
gaps.append(G(3, "no-public-shelter-bed-status",
  "No public real-time shelter capacity: 23,362 people sheltered, bed status invisible",
  "shelter-housing", "tooling", "short", "build-together",
  "Counterparty: LAHSA operates the system's bed inventory in HMIS. Opening a status feed is an access decision, not a construction project.",
  4,
  "The system counted 23,362 people sheltered in 2025; nobody outside HMIS can see today whether a bed exists anywhere in the CoC. An open bed-status feed is an admin decision, and it changes how cities site new capacity.",
  "23,362 in shelter on one night — whether any bed is free tonight is confidential",
  "The 2025 point-in-time count recorded 23,362 people sheltered in the CoC. Everything else about shelter capacity — how many beds exist, where, their occupancy tonight, the length of waitlists — sits inside HMIS, which the brief records as confidential. There is no public bed-status layer: not for people seeking shelter, not for outreach workers, not for auditors asking whether capacity matches the need it was funded to meet.",
  "The point-in-time count tells the public one night a year that 23,362 people were sheltered. The living system — bed inventory, occupancy, vacancies, waitlists — is recorded in HMIS, confidential by rule. The archive contains no bed-status dataset because none is published. Consequences cascade: outreach teams cannot see vacancy in real time, the debate about how many interim-housing beds the county actually needs runs without an occupancy baseline, and new interim housing gets sited against advocacy claims rather than a capacity ledger everyone can read.",
  "A one-night snapshot cannot operate a system. Shelter vacancies go unfilled while people sleep outside; bed construction arguments run without occupancy data; and the court battles over who must provide what are fought over capacity numbers neither side can publicly verify. The 2025 count's own caveat — counts are one night, method-varying — applies to the denominator that every capacity argument uses.",
  "A public bed-status layer for the CoC: total beds by facility type and operator, occupancy, vacancies, and waitlist depth, updated at least daily, published as open data with a simple viewer. LAHSA's HMIS already holds the fields; the gap is publication policy, not technology. A privacy-safe first version publishes facility-level vacancy only, not names.",
  [REPORT, HUD],
  [
    {"claim": "The 2025 point-in-time count recorded 23,362 people sheltered in the CoC.", "source": HUD, "sourceLabel": "HUD PIT counts", "asOf": ASOF},
    {"claim": "HMIS records are confidential per the brief; no bed-status dataset appears in the archive.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "The brief warns counts are one night and that unsheltered counts depend on method and weather.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
  ],
  {
    "counterparty": "labs-a-and-hmis",
    "ask": "Publish a facility-level vacancy and waitlist feed at least daily: total beds, occupied, available, by programme type.",
    "weBring": "The feed schema, the open-data viewer, and an occupancy baseline analysis the moment the first export lands.",
    "theyGain": "Fewer wrong-number arguments about capacity; providers and city councils both read the same screen; the county's siting decisions acquire an occupancy evidence base.",
    "firstStep": "One facility-pair pilot: publish daily occupancy for two interim-housing sites for 60 days and measure what breaks.",
  },
  see=["no-continuous-by-name-registry", "no-cost-per-placement-metric"]))

# ─────────────────────────────────────────────── №4
gaps.append(G(4, "no-single-accountable-owner",
  "No single accountable owner: city and county at odds over who runs the system",
  "coordination", "coordination", "mid", "state-led",
  "Only the state legislature or an interlocal binding agreement with teeth can settle split governance; pressure is permissionless, settlement is not.",
  4,
  "The CoC is led by a city-side authority while the county runs the services the system depends on; October 2026 reporting shows the two jurisdictions still arguing over who runs key homeless systems. One accountable owner would end a fight that predates every funding argument.",
  "The city leads the CoC; the county owns health and jails; no one owns the system",
  "The brief's opening description of Los Angeles names the structural split: a city department (LAHSA) leads the Continuum of Care while county agencies run the health, mental-health and jail services the system depends on. By October 2026 the two jurisdictions were reported still at odds over who will run key homeless systems, having fended off a court battle over services weeks earlier. The archive's own news table documents the fight; nothing in it documents a settlement.",
  "Homelessness governance in Los Angeles is split between two sovereign local governments that contract with one another. The CoC lead is city-side; the county holds the jails, the mental-health system, and much of the health capacity. The archive's record of October 2026 is explicit: \u201cL.A. city and county remain at odds over who will run key homeless systems\u201d, following a narrowly avoided court battle over services weeks before. Every funding, data and capacity gap on this map is downstream of this one: each jurisdiction can truthfully say the other owns the missing piece.",
  "Split ownership produces systemic non-accountability. Bed status, provider outcomes, the funding ledger, the clearance chain — each gap has a natural owner on one side of the line and a dependency on the other. As long as the two jurisdictions litigate boundaries, no gap gets one named person accountable for closing it, and the archive keeps recording the same stalemate in new stories every few months.",
  "A binding interlocal agreement, or state legislation, that names one accountable owner of the CoC's end-to-end system with a published performance framework: one data standard across city and county, one funding-visibility ledger, one public outcomes board, and a named individual accountable for each. Either jurisdiction may be that owner; the county, holding health and jails, is the natural candidate.",
  [REPORT, LAT_RUN, LAT_COURT],
  [
    {"claim": "The brief's own description: the system is split between a city department (LAHSA is the CoC lead) and county agencies running health, mental-health and jail services.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief (context)", "asOf": ASOF},
    {"claim": "\u201cL.A. city and county remain at odds over who will run key homeless systems\u201d — Los Angeles Times, 14 Oct 2026, indexed in the archive.", "source": LAT_RUN, "sourceLabel": "Los Angeles Times · 2026-10-14", "asOf": "2026-10-14"},
    {"claim": "\u201cL.A. city and county fend off a court battle over homeless services\u201d — Los Angeles Times, 29 Oct 2026, indexed in the archive.", "source": LAT_COURT, "sourceLabel": "Los Angeles Times · 2026-10-29", "asOf": "2026-10-29"},
  ],
  {
    "counterparty": "county-board-of-supervisors",
    "ask": "Open binding negotiations with the city for a single-system operating agreement with one accountable owner, a joint data standard and a published performance framework.",
    "weBring": "The gap map itself: a sourced inventory of what each missing piece costs both jurisdictions in credibility, to use as the negotiation appendix.",
    "theyGain": "An answer to \u2018who owns this\u2019 that survives the next court date, the next count, and the next measure.",
    "firstStep": "A joint letter from the mayor and the Board committing to a public, timed negotiation with a named negotiator on each side.",
  },
  see=["no-jail-discharge-pipeline", "no-clearance-outcome-chain", "no-county-psychiatric-bed-register"]))

# ─────────────────────────────────────────────── №5
gaps.append(G(5, "no-continuous-by-name-registry",
  "No continuous by-name register: the count is one night a year",
  "data-accountability", "tooling", "mid", "state-led",
  "A by-name register lives in HMIS and needs LAHSA/CoC governance to exist at county scale; volunteer-quality registers are a service, not the system asset.",
  4,
  "The 2021 count row — unsheltered: 0, total 17,225 — is the clearest evidence of what a one-night count costs: the unsheltered count was simply not conducted that year. A continuous register removes the weather from the denominator.",
  "One night defines the crisis; the 2021 row shows the count can simply not happen",
  "The CoC's official count is a point-in-time census, conducted on one night a year. The brief repeats the caveat: counts are one night, method and weather shift the unsheltered number, and a fall is not proof of housing. The archive's own series shows the failure mode: in 2021 the unsheltered count was recorded as 0 because the count did not happen as normal, collapsing the total to 17,225 against 65,111 a year later. No continuous, by-name, county-wide register of who is unhoused and what they need exists in the public record.",
  "The method that defines the crisis publicly is a one-night census, and its fragility is on display inside the archive's own table: the 2021 row records zero unsheltered people — not because none slept outside, but because the count was not conducted normally in a pandemic year — producing a series that swings from 17,225 to 65,111 to 71,320 in three consecutive years. By-name data exists in fragments inside HMIS, confidential by rule. There is no public, continuous, county-wide register that says who is unhoused today, what they need, and how long they have waited.",
  "Every number on this map inherits the one-night method's limits: cost-per-person, shelter gap, subpopulation counts, the annual win or loss headline. A continuous register converts the annual argument into a live operational one — outreach can find people by name, waitlists become auditable, and \u2018the count went down\u2019 stops being able to mean \u2018the count changed method\u2019.",
  "A county-wide by-name register for unsheltered and sheltered homelessness, maintained continuously rather than counted annually: identity-linked, privacy-governed, consented where possible, with vetted extension to outreach and health workers. LAHSA's HMIS is the natural substrate; the gap is scope (unsheltered people are only lightly touched by HMIS), continuity, and publication of quality-controlled aggregate statistics on a monthly cadence.",
  [REPORT, HUD],
  [
    {"claim": "The 2021 PIT row for the CoC records 17,225 total with 0 unsheltered; 2022 records 65,111; 2023 records 71,320.", "source": HUD, "sourceLabel": "HUD PIT counts", "asOf": ASOF},
    {"claim": "The brief states: \u201cCounts are one night. Unsheltered counts depend on method and weather; a fall is not proof of housing.\u201d", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "The most recent count: 67,777 total in 2025, of whom 44,415 unsheltered.", "source": HUD, "sourceLabel": "HUD PIT counts", "asOf": ASOF},
  ],
  {
    "counterparty": "labs-a-and-coc",
    "ask": "Commission a scoped by-name register pilot for one service planning area, publishing monthly privacy-safe aggregate statistics from month one.",
    "weBring": "The publication schema and the evaluation frame (continuity, coverage, consent, correction-rate) drawn from the annual count's known failure modes.",
    "theyGain": "A denominator that doesn't depend on the weather, and a weekly signal instead of an annual verdict.",
    "firstStep": "One SPA, six months, monthly published aggregates: inflow, outflow and active register size, quality metrics attached.",
  },
  see=["no-public-shelter-bed-status", "no-clearance-outcome-chain"]))

# ─────────────────────────────────────────────── №6
gaps.append(G(6, "no-county-psychiatric-bed-register",
  "No county-level psychiatric bed register: capacity data state-wide, one LA institution in the top 30",
  "health-institutions", "knowledge", "mid", "state-led",
  "Bed licence and availability data is held by the state (DHCS/CDPH) and the counties; publication policy, not research, is the missing piece.",
  4,
  "The archive's 30 largest institutions in California are dominated by state prisons and jails; the largest Los Angeles entry in that tier is a jail. The county's actual psychiatric bed capacity — the number in every Treatment Not Tents argument — has no public register.",
  "The region's largest institutions in the archive are jails, not hospitals",
  "The archive's institutional layer for California lists 30 facilities by bed capacity. The largest is Men's Central Jail in Los Angeles at 5,276 beds; no psychiatric hospital located in the CoC appears in the archive's top tier. The brief records the table without being able to answer the question every mental-health policy argument in the county turns on: how many psychiatric beds exist inside the CoC today, where, in what status, with what occupancy.",
  "The archive's top-30 institutions table for California is a capacity ranking, and its largest entry is a Los Angeles County jail facility (Men's Central Jail). The comparison the county's public debate actually needs — psychiatric treatment capacity versus jail capacity — cannot be made from the archive, because no CA-600-level psychiatric bed register is published: bed licences live in state records, availability is per-facility, and occupancy is not public. The result is the familiar inversion: a county whose homelessness debate is dominated by untreated severe mental illness documents its jails' capacity better than its hospitals'.",
  "Every \u2018Treatment Not Tents\u2019 argument, every conservatorship expansion, every CARE Court outcome, runs on psychiatric capacity numbers nobody can publicly audit. The county cannot show how many beds exist, how many are staffed, wait times for admission, or where capacity fails. When the largest institution in the archive's entire state table is a county jail, the absence of a counter-ledger for treatment beds is the gap itself.",
  "A published, county-level psychiatric bed register: licensed beds by facility and level of care (acute, subacute, IMD, SNF-psych), staffed capacity, occupancy, and admission wait statistics, updated at least monthly, sourced from DHCS licensing and county behavioural-health departments, viewable alongside the jail capacity the archive already publishes.",
  [REPORT, TAC],
  [
    {"claim": "The brief's institutional table records 30 institutions in California; its top entry is Men's Central Jail, Los Angeles — 5,276 beds, open.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a74", "asOf": ASOF},
    {"claim": "No psychiatric hospital located in the CoC appears among the archive's top 30 California institutions by bed count.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a74 (table inspection)", "asOf": ASOF},
    {"claim": "The archive indexes California civil-commitment statutes and the Treatment Advocacy Center's statutory amendment recommendations, but no bed-register data for the CoC is published in it.", "source": TAC, "sourceLabel": "Treatment Advocacy Center · California", "asOf": ASOF},
  ],
  {
    "counterparty": "county-dmh-and-dhcs",
    "ask": "Publish the register: licensed and staffed psychiatric beds by facility and level of care, with monthly occupancy, county-wide.",
    "weBring": "The schema and viewer, plus the jail-side comparison data from the archive, so the register lands with its counter-ledger already attached.",
    "theyGain": "A treatment-capacity story that can be cited instead of the jail-capacity one; CARE Court and conservatorship defenders get a public baseline.",
    "firstStep": "An initial snapshot: every licensed psychiatric bed in the county by facility, level of care and licence status — published before occupancy is added.",
  },
  see=["no-jail-discharge-pipeline", "no-single-accountable-owner"]))

# ─────────────────────────────────────────────── №7
gaps.append(G(7, "no-jail-discharge-pipeline",
  "No named pipeline from county jail beds to housing: discharge to the street untracked",
  "health-institutions", "institutional", "mid", "state-led",
  "The county sheriff's department and DHS control jail discharges; a through-going reentry-to-housing programme with public metrics needs their data and a fiscal commitment.",
  3,
  "The county's jail facilities dominate the archive's capacity table, and the archive records no discharge-to-housing mechanism and no public metric for how many people exit custody into homelessness. A through-going release pipeline is a county programme decision.",
  "The biggest institutions in the system have no recorded exit into housing",
  "The county's jail facilities dominate the institutional picture: Men's Central Jail is the largest institution in the entire state table, and the CoC counted 27,561 people meeting the chronic-homelessness definition in 2025. Nothing in the archive links the two: there is no recorded jail-discharge-to-housing programme data, no public count of people exiting custody to the street, no named owner of that transition.",
  "The county's jails are the archive's largest institutions by bed capacity, and the archive's data model has no edge that connects a jail release to a housing outcome — the brief's outcome limitations apply to jails exactly as they apply to providers. For a county whose largest facilities are locally run jails, the absence is structural: every other affordance of the system (shelter, psych beds, permanent housing) sits downstream of a discharge process with no public metrics, no named reentry-to-housing programme of record, and no way to audit how many releases land in homelessness.",
  "The churn through county custody is one of the few parts of the system the county fully controls, and it is the one with no published outcome layer. People released from jail at night with no housing plan become the next count's unsheltered number; the archive can document that cycle up to the jail door and beyond it, but not across it. A discharge pipeline with public metrics would convert the county's largest institutional asset into its largest intake point for housing, and make the connection auditable.",
  "A county-jail discharge-to-housing pipeline of record: universal housing screening at intake, release planning tied to the by-name register, warm handoff to housing caseworkers with a 72-hour placement commitment window for anyone without housing, and quarterly public metrics on releases, screening coverage, placements from custody, and returns. Anchored in the county budget, with named accountable staff.",
  [REPORT, HUD],
  [
    {"claim": "Men's Central Jail (Los Angeles, 5,276 beds) heads the archive's California institutions table, which is capacity-ordered.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a74", "asOf": ASOF},
    {"claim": "The 2025 count recorded 27,561 people meeting the federal definition of chronic homelessness in the CoC.", "source": HUD, "sourceLabel": "HUD PIT counts", "asOf": ASOF},
    {"claim": "No jail-discharge-to-housing programme or metric appears anywhere in the archive's institutional, money or media layers.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief (archive inspection)", "asOf": ASOF},
  ],
  {
    "counterparty": "lasd-and-county-dhs",
    "ask": "Stand up the discharge pipeline with quarterly public metrics, starting with universal housing screening and a named reentry housing coordinator in every jail facility.",
    "weBring": "The metric schema and the archive's jail/homelessness edge analysis showing exactly where the data link is missing.",
    "theyGain": "A counter-narrative with numbers: custody becomes the system's largest intake point for housing rather than its largest source of relapse.",
    "firstStep": "Publish one quarter of discharge counts, by facility and destination type (street, shelter, family, housing), for the county as a whole.",
  },
  see=["no-county-psychiatric-bed-register", "no-single-accountable-owner"]))

# ─────────────────────────────────────────────── №8
gaps.append(G(8, "no-place-of-performance-map",
  "No place-of-performance map: 400 federal awards plotted at recipient headquarters",
  "data-accountability", "tooling", "short", "build-now",
  "USAspending carries partial place-of-performance fields for every award. Re-attributing and mapping them is pure desk work; hard claims live at the ends of links.",
  3,
  "The brief says it plainly: awards are matched on the recipient's own address because the place-of-performance field is only partly populated. Meanwhile the public reads the map as \u2018where the money goes\u2019. Re-attributing the $1.67B to where it was actually spent is a permissionless data project.",
  "The money map shows HQ addresses, not the streets the dollars reached",
  "The brief pins one of its core caveats to a geography problem: it attributes awards to the recipient organisation's own address, because the place-of-performance field in the federal record is only partly populated. A grantee that works statewide appears in one city, and money recorded against downtown addresses may be spent anywhere — including outside the county entirely. No public layer re-attributes the CoC's 400 awards to their actual place of performance.",
  "The archive's award map for Los Angeles plots $1.67B against where recipients are incorporated: a workforce board, a housing authority, a city hall. The brief is candid that this is a proxy: \u201cAwards are attributed by recipient address. A grantee that works statewide appears once, in the city it is incorporated in, and its money may be spent elsewhere.\u201d The federal source itself carries place-of-performance data, partly populated, that could split each award from its HQ. The map the public sees therefore overstates downtown and underserves everywhere the money actually lands — which, in a county this size, is the practical difference between East Los Angeles and the Antelope Valley.",
  "A funding map people believe is a spending map misallocates political blame and credit at neighbourhood level. If the Valley reads that downtown philanthropies hold the money, the Valley argues accordingly; if the actual place-of-performance story is different, nobody can see it. Closing the gap changes which places can hold the system to account.",
  "An award-level place-of-performance layer: parse each of the CoC's 400 awards from USAspending (place-of-performance fields and sub-awards where present), geocode, and publish the split map — HQ attribution versus performance attribution side by side — with the incomplete field explicitly flagged rather than silently interpolated. A dataset, a map, and a publish-and-correct cadence; no permissions required.",
  [REPORT, USASP],
  [
    {"claim": "The brief attributes awards by recipient address because the place-of-performance field is only partly populated.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a72", "asOf": ASOF},
    {"claim": "\u201cA grantee that works statewide appears once, in the city it is incorporated in, and its money may be spent elsewhere.\u201d", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "The award record itself (USAspending) carries per-award place-of-performance fields for these programmes, at partial population.", "source": USASP, "sourceLabel": "USAspending awards API", "asOf": ASOF},
  ],
  {
    "counterparty": "none",
    "ask": "",
    "weBring": "",
    "theyGain": "",
    "firstStep": "",
  },
  see=["no-total-spending-ledger", "no-cost-per-placement-metric"]))

# ─────────────────────────────────────────────── №9
gaps.append(G(9, "no-cost-per-placement-metric",
  "No cost-per-housing-placement metric: spend and outcomes never meet",
  "shelter-housing", "knowledge", "mid", "build-together",
  "Counterparty: LAHSA plus one research institution can produce tabulations from the existing HMIS record; the metric needs provider data cooperation, not new money streams.",
  3,
  "The only cost number the system can state is $24.67K per person counted, cumulative and federal-only. Whether any given placement costs the system more or less than the alternative is unknowable — not because the data were lost, but because no one has published the join.",
  "The system knows what it spends; it cannot say what a placement costs",
  "The brief's \u00a77 is an honesty monument: $1.67B \u00f7 67,777 gives $24.67K per person counted homeless — cumulative, federal-only, a \u2018scale comparison\u2019, by the authors' own label. The brief states in \u00a78 why the real metric doesn't exist: no organisation is credited with an outcome, so spend and outcome can never be joined at programme level. Los Angeles therefore argues about its homelessness budget with no published cost-per-placement, cost-per-retention, or cost-per-failure figure anywhere in the record.",
  "The archive can say what the system spends and, in principle, how many people exit — but it cannot divide one by the other, and neither can anyone else, because outcomes are recorded at CoC level and spend is tracked per provider with no edge joining them. The one number the public has, $24.67K per person, is a cumulative federal-only scale figure the authors mark with a dagger and disclaim twice. A county that re-argues its homelessness budget every cycle has no cost-per-placement baseline to argue against.",
  "Cost debates without outcome denominators collapse into ideology. Without cost-per-placement, \u2018interim housing is too expensive\u2019 and \u2018interim housing is cheaper than the street\u2019 are both unfalsifiable; funders cannot tell what works; and the county's budget negotiations proceed from totals, not prices. This is the metric that gives every other gap on this map its price tag.",
  "A published, reconsidered-annually cost-per-outcome series for the CoC: cost per permanent-housing placement, per 12-month retention, per sheltered night, per return-to-homelessness, and per street-encounter cycle, computed from an agreed HMIS spend-join with providers; method sheet public, every input sourced, small-cell rules visible.",
  [REPORT, USASP, HUD],
  [
    {"claim": "The brief's only cost metric: $1.67B \u00f7 67,777 = $24.67K per person counted homeless, labelled a cumulative scale comparison, not annual spend.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a77", "asOf": ASOF},
    {"claim": "No organisation is credited with an outcome, so spend and placement cannot be joined at provider level in the current record.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "Provider revenue ($659.44M across the 70 largest) is self-reported with differing fiscal years — the other side of the ratio is not a single-year figure either.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a73", "asOf": ASOF},
  ],
  {
    "counterparty": "labs-a-and-a-research-partner",
    "ask": "Compute and publish the first cost-per-outcome series on a two-quarter pilot: placements, retention at 12 months, returns to street.",
    "weBring": "The method sheet, the publication layer, and volunteers with analysis capacity.",
    "theyGain": "The budget fight gets a price list; the system's defenders and critics both lose their unfalsifiable numbers in the same release.",
    "firstStep": "A scoped pilot: permanent-supportive-housing providers, one fiscal year, one metric (cost per 12-month retention) — published with method.",
  },
  see=["no-provider-outcomes", "no-total-spending-ledger", "no-public-shelter-bed-status"]))

# ─────────────────────────────────────────────── №10
gaps.append(G(10, "no-clearance-outcome-chain",
  "No clearance-to-housing outcome chain: encampment operations documented, outcomes never",
  "coordination", "knowledge", "short", "build-together",
  "Counterparty: the two jurisdictions plus LAHSA jointly operate clearances; an outcome-reporting protocol needs their sign-off, not a statute.",
  3,
  "The archive's media layer records clearance after clearance — Venice, Westwood, Rampart Village, Koreatown, Sun Valley — and the record of what happened to the people cleared is a blank column in every story. A clearance-outcome reporting protocol closes the blank.",
  "The archive can document dozens of clearance stories and zero outcomes",
  "The brief's reporting layer catalogues coverage of LA encampment operations at length, and its outcome layer is empty by design: no provider is credited with a placement, and clearances are not joined to any housing record at all. The public record therefore contains dozens of descriptions of tents removed and nothing describing where the people went — a documentation asymmetry that makes the system's most visible action its least auditable one.",
  "Clearance is the loudest, most televised act of the LA system, and the archive's media tables reflect that: story after story of cleanups with residents returning, and no administrative record of the clearance-to-housing chain on either side of the operation. The brief's outcome limitation applies: nothing links an operation to a placement, a shelter bed, or a return. The two jurisdictions that run clearances publish no joint after-action outcome data, so the cycle is publicly documented only at its media edges.",
  "Clearances are where the system touches the most people in the most public way and leaves the least public record. Without an outcome chain, operations cannot be evaluated, the \u2018clearance is care\u2019 narrative cannot be checked, and none of the adjacent metrics (beds used after clearances, returns to the same corridor) can be computed. A reporting protocol converts the system's most contested act into its best-documented one.",
  "A clearance-outcome reporting protocol operating jointly across LAPD, LA Sanitation, the county and LAHSA: every planned encampment operation publishes, within 30 days, offers made (shelter, interim, permanent), acceptances, placements, and 90-day returns — point-in-time protected, aggregated, source-linked. Data collection rides on the by-name register; publication defaults to open.",
  [REPORT, LAT_COURT],
  [
    {"claim": "The archive's media layer indexes dozens of encampment-operation stories across LA neighbourhoods (Venice, Westwood, Rampart Village, Koreatown, Sun Valley and more).", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a76", "asOf": ASOF},
    {"claim": "Nothing in the archive links any clearance operation to an offer, a placement or a return; the brief states no organisation is credited with an outcome.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a78", "asOf": ASOF},
    {"claim": "City and county jointly fended off litigation over services in October 2026 — clearance accountability sits on the same contested, split-governance fault line.", "source": LAT_COURT, "sourceLabel": "Los Angeles Times · 2026-10-29", "asOf": "2026-10-29"},
  ],
  {
    "counterparty": "lapd-sanitation-labs-a-county",
    "ask": "Adopt the joint reporting protocol: every planned clearance publishes offers, acceptances, placements and 90-day returns within 30 days.",
    "weBring": "The protocol's full schema, a ready publication layer, and the media/administrative crosswalk already built from the archive.",
    "theyGain": "The end of the asymmetric story: the system's most visible act becomes its most checkable one, in both jurisdictions' own numbers.",
    "firstStep": "One busy division, one quarter: report offers/acceptances/placements for every planned clearance in that area, aggregate only.",
  },
  see=["no-provider-outcomes", "no-continuous-by-name-registry", "no-single-accountable-owner"]))

# ─────────────────────────────────────────────── №11
gaps.append(G(11, "no-provider-financial-register",
  "No consolidated financial register for the largest providers: revenue, federal awards and pay never in one place",
  "money-funding", "tooling", "mid", "build-now",
  "All inputs are public filings: Form 990s, USAspending award records, and disclosed officer compensation. A maintained register is desk work with a publication cadence.",
  3,
  "The archive assembled the joined picture once — revenue, federal money, officer pay — and its own data-quality footnotes show why it needs a maintained version: differing fiscal years, missing federal amounts, duplicate officer rows. A living register would hold every large provider to one public standard.",
  "The brief assembled it once; nobody maintains the living register",
  "The archive's \u00a73 is a one-time assembly of what should be a standing register: 70 organisations, $659.44M of self-reported 990 revenue, federal award totals, officer compensation, all joined. Its own footnotes name the decay: fiscal years differ between filers, many rows say \u2018not published\u2019, and officer records carry duplicates and stale titles. No maintained public register of the county's largest homelessness providers exists otherwise.",
  "The archive's organisation layer — revenue, federal awards, compensation, websites — is the most useful published cross-section of the LA provider economy, and its caveats are the spec for the missing institution: revenue figures aren't single-year; federal totals are unpublished for whole swaths of the sector; the officer tables carry duplicated rows with stale titles that nobody corrects. As a one-time audit it is invaluable; as a standing register with a review cadence, corrections and data-ready exports, it does not exist — which means the sector's financial picture re-decays between every research pass.",
  "Provider money is the one part of the transparency stack that is already public but unmaintained — which makes it among the cheapest to fix and among the most consequential: procurement decisions, council hearings, and the $1.67B federal flow all run against a picture that is years out of phase. A living register converts the archive's snapshot into a system asset with public correction rights.",
  "A maintained public register of LA homelessness providers: one row per organisation joining 990 revenue (with fiscal year stated), federal awards with amounts and counts, officer compensation with data-entry quality flags, and source links — recomputed each filing season, corrected through public issue-tracking, published as open data with a review-by date on every row.",
  [REPORT, USASP],
  [
    {"claim": "The 70 largest organisations reported $659.44M revenue on their latest Form 990s; the brief notes fiscal years differ between filers.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a73", "asOf": ASOF},
    {"claim": "Many organisations' federal award totals are recorded as \u2018not published\u2019 in the archive's joined table.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a73", "asOf": ASOF},
    {"claim": "The officer-compensation layer carries demonstrable duplicates (same person, same organisation, multiple rows across years); the archive does not itself maintain a live register.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a73", "asOf": ASOF},
  ],
  {
    "counterparty": "none",
    "ask": "",
    "weBring": "",
    "theyGain": "",
    "firstStep": "",
  },
  see=["no-total-spending-ledger", "no-provider-outcomes"]))

# ─────────────────────────────────────────────── №12
gaps.append(G(12, "no-municipal-criminalization-inventory",
  "No municipal criminalization inventory: state law catalogued, county cities unexamined",
  "law-criminalization", "knowledge", "short", "build-now",
  "Ordinances are published law; reading 88 city codes is desk research. No data agreement, no funding — a standing inventory is the work of a competent volunteer team.",
  2,
  "The archive's law layer for the jurisdiction is almost entirely state-level: housing-first repeal fights, statewide camping and panhandling restrictions, commitment statutes. The county's own city codes — where the daily policing of the unsheltered actually happens — have no public inventory at all.",
  "The archive knows the state's statutes; the county's city codes are blank",
  "The brief's law layer for Los Angeles records instruments at two jurisdictions — state and city — and the visible rows are overwhelmingly state-level: the Housing First mandate and the 2025 repeal attempt, statewide camping and panhandling restrictions, civil-commitment statutes. What the archive cannot show is the layer where enforcement actually meets the street: the municipal codes of the county's 88 cities, whose restrictions, permit requirements and citation patterns vary block to block.",
  "Criminalization scholarship for California is state-level by design — the brief's law table is built from statewide instruments (the Cicero repeal summary, the 2021 statewide restrictions supplement, the Treatment Advocacy Center's statutory map) — and the municipality-level layer for the county does not exist anywhere the archive can point to. The daily reality of the unsheltered in Los Angeles is shaped instead by municipal codes: where you may sit, sleep, store, and receive aid, block by block. That layer is un-inventoried; the archive's limitation statement about local law is a blank column waiting for content.",
  "Municipal criminalization is where the state-level debate quantifies into citations, confiscations and relocations — and it is precisely the layer nobody has catalogued. Without an inventory, the county's 88 cities cannot be compared, the reform debate cannot name its worst actors, and every state-level anti-criminalization victory conceals an unknown municipal residue. It is the cheapest possible layer to build and one of the most cited-upon when built.",
  "A standing per-city criminalization inventory for all 88 cities in the county: which acts are criminalised or restricted in each municipal code relating to sleeping, sitting, lying, camping, panhandling, storage and vehicle habitation, with ordinance numbers, effective dates and citation counts where published — table-driven, sourced to each city's own code, review-by date on every row.",
  [REPORT, HNH, HNH21],
  [
    {"claim": "The archive's law table for the jurisdiction shows state-level instruments: the Housing First mandate and its 2025 repeal attempt, and statewide camping/panhandling restrictions from the 2021 criminalization supplement.", "source": REPORT, "sourceLabel": "homeless-atlas · Los Angeles brief \u00a75", "asOf": ASOF},
    {"claim": "The 2025 Cicero summary catalogues the repeal and criminalization fight in state law; it contains no municipal ordinance matrix.", "source": HNH, "sourceLabel": "National Homelessness Law Center · May 2025", "asOf": ASOF},
    {"claim": "The archive's cited restriction sources (HNH 2021 supplement) are explicitly state-wide in coverage.", "source": HNH21, "sourceLabel": "National Homelessness Law Center · 2021 supplement", "asOf": ASOF},
  ],
  {
    "counterparty": "none",
    "ask": "",
    "weBring": "",
    "theyGain": "",
    "firstStep": "",
  },
  see=["no-single-accountable-owner"]))

# ─────────────────────────────────────────────── write
for g in gaps:
    for k in ("description", "why", "fill", "summary", "tagline",
              "rankNote", "permissionNote"):
        assert g.get(k), f"gap {g['number']} missing {k}"
    assert g["rank"] in range(0, 6)

(ROOT / "data").mkdir(parents=True, exist_ok=True)
json.dump(gaps, open(ROOT / "data" / "gaps.json", "w"),
          indent=1, ensure_ascii=False)

perms, doms, ranks = {}, {}, {}
for g in gaps:
    perms[g["permission"]] = perms.get(g["permission"], 0) + 1
    doms[g["domain"]] = doms.get(g["domain"], 0) + 1
    ranks[g["rank"]] = ranks.get(g["rank"], 0) + 1
print("gaps.json:", len(gaps), "entries")
print("permissions:", perms)
print("domains:", doms)
print("ranks:", ranks)
