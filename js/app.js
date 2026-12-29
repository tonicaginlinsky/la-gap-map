/* LA Gap Map — shared helpers (no dependencies, no build step) */

const REF = {
  REPORT: "https://raw.githubusercontent.com/0xSero/homeless-atlas/master/reports/los-angeles.md",
  ATLAS: "https://github.com/0xSero/homeless-atlas",
  UK: "https://www.gapmap.uk/",
  REPO: "https://github.com/tonicaginlinsky/la-gap-map",
  ISSUES: "https://github.com/tonicaginlinsky/la-gap-map/issues/new",
  CIRCLE: "https://logos.co/activist-leader-steward",
};

async function getJSON(path) {
  const r = await fetch(path, { cache: "no-store" });
  if (!r.ok) throw new Error(`${path}: ${r.status}`);
  return r.json();
}

const fmtMoney = (v) => {
  if (v == null) return "not published";
  if (v >= 1e9) return `$${(v / 1e9).toFixed(2)}B`;
  if (v >= 1e6) return `$${(v / 1e6).toFixed(2)}M`;
  if (v >= 1e3) return `$${(v / 1e3).toFixed(1)}K`;
  return `$${v.toFixed(0)}`;
};
const fmtNum = (v) => (v == null ? "·" : Number(v).toLocaleString("en-US"));

const PERM_LABEL = { "build-now": "build now", "build-together": "build together", "state-led": "state led" };
const PERM_CLASS = { "build-now": "bn", "build-together": "bt", "state-led": "sl" };
const HORIZON_LABEL = { short: "short 0\u20132y", mid: "mid 2\u20137y", long: "long 7y+" };
const UCLASS = (r) => (r >= 5 ? "u5" : r >= 4 ? "u4" : r >= 3 ? "u3" : "u2");
const DOMAIN_META = {
  "data-accountability": { name: "Data & accountability", hue: 150 },
  "money-funding": { name: "Money & funding", hue: 42 },
  "shelter-housing": { name: "Shelter & housing", hue: 205 },
  "health-institutions": { name: "Health & institutions", hue: 280 },
  "law-criminalization": { name: "Law & criminalization", hue: 4 },
  "coordination": { name: "Coordination", hue: 235 },
};
const domainName = (slug) => (DOMAIN_META[slug] || { name: slug }).name;
const domainHue = (slug) => (DOMAIN_META[slug] || { hue: 120 }).hue;

const esc = (s) =>
  String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;");

const byNumber = (a, b) => (a.number || 999) - (b.number || 999);
