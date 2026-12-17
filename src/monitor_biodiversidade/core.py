"""ARA 1030 Biodiversity Monitor — indicators and alerts core.

From species counts per habitat: richness, Shannon index H', Pielou
evenness, dominant share, baseline decline and alerts. Stdlib only.
"""
import math

PORTA_PADRAO = 10300


def _validar(raw):
    if not isinstance(raw, dict) or not isinstance(raw.get("habitats"), list):
        raise ValueError("input must be an object with a 'habitats' array")
    habitats = raw["habitats"]
    if not 1 <= len(habitats) <= 24:
        raise ValueError("habitats must have 1..24 items")
    out = []
    for i, h in enumerate(habitats):
        if not isinstance(h, dict):
            raise ValueError(f"habitats[{i}] must be an object")
        name = h.get("name")
        counts = h.get("counts")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"habitats[{i}].name is required")
        if not isinstance(counts, dict) or not counts:
            raise ValueError(f"habitats[{i}].counts must be a non-empty object")
        clean = {}
        for sp, n in counts.items():
            if not isinstance(n, (int, float)) or isinstance(n, bool) or n < 0 or n > 10**7:
                raise ValueError(f"count for {sp!r} out of range: {n!r}")
            if n > 0:
                clean[str(sp)] = int(n)
        if not clean:
            raise ValueError(f"habitats[{i}] has no positive counts")
        baseline = h.get("baselineRichness")
        if baseline is not None and (not isinstance(baseline, (int, float)) or baseline < 0):
            raise ValueError(f"habitats[{i}].baselineRichness out of range")
        out.append({"name": name, "baselineRichness": baseline, "counts": clean})
    return {"habitats": out}


def monitorar(raw):
    entrada = _validar(raw)
    habitats = []
    for h in entrada["habitats"]:
        counts = h["counts"]
        total = sum(counts.values())
        richness = len(counts)
        shannon = -sum((n / total) * math.log(n / total) for n in counts.values())
        evenness = shannon / math.log(richness) if richness > 1 else 1.0
        dominant, dom_n = max(counts.items(), key=lambda kv: kv[1])
        dom_share = dom_n / total
        alerts = []
        if richness < 5:
            alerts.append("low_richness")
        if dom_share > 0.5:
            alerts.append("dominance")
        base = h["baselineRichness"]
        if base and richness < 0.8 * base:
            alerts.append("decline")
        if not alerts and evenness >= 0.7:
            alerts.append("healthy")
        score = round(max(0, min(100,
            shannon / 3 * 55 + evenness * 30 + min(richness, 20) / 20 * 15
            - (18 if "decline" in alerts else 0) - (12 if "dominance" in alerts else 0))))
        species = [{"name": sp, "count": n, "share": round(n / total * 100, 1)}
                   for sp, n in sorted(counts.items(), key=lambda kv: -kv[1])]
        habitats.append({
            "name": h["name"], "richness": richness, "total": total,
            "shannon": round(shannon, 3), "evenness": round(evenness, 3),
            "dominantSpecies": dominant, "dominantShare": round(dom_share * 100, 1),
            "baselineRichness": base, "alerts": alerts, "score": score,
            "species": species,
        })
    overall = round(sum(h["score"] for h in habitats) / len(habitats))
    return {"input": entrada, "habitats": habitats, "overallScore": overall,
            "alertCount": sum(len(h["alerts"]) for h in habitats if "healthy" not in h["alerts"])}


def entrada_demo():
    return {"habitats": [
        {"name": "Gallery forest", "baselineRichness": 9, "counts": {
            "toucan": 14, "howler monkey": 9, "agouti": 22, "morpho butterfly": 31,
            "leafcutter ant": 48, "tree frog": 26, "capybara": 7, "harpy eagle": 2}},
        {"name": "Wetland edge", "baselineRichness": 8, "counts": {
            "heron": 18, "ibis": 25, "caiman": 6, "dragonfly": 64, "frog": 40, "snail kite": 4}},
        {"name": "Degraded pasture", "baselineRichness": 10, "counts": {
            "cattle egret": 72, "grasshopper": 55, "fire ant": 90}},
    ]}


def grafico_svg():
    """Deterministic SVG: Shannon index per demo habitat."""
    res = monitorar(entrada_demo())
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420" role="img" aria-label="Shannon index by habitat">',
             '<rect width="760" height="420" rx="24" fill="#0b0f14"/>',
             '<text x="36" y="52" fill="#eef4f8" font-family="sans-serif" font-size="25" font-weight="700">ARA 1030 · Biodiversity Monitor — Shannon H&#8242;</text>']
    for i, h in enumerate(res["habitats"]):
        y = 104 + i * 96
        w = int(h["shannon"] / 3 * 440)
        color = "#2ee6a8" if "healthy" in h["alerts"] else "#ffb03c"
        parts.append(f'<text x="36" y="{y + 24}" fill="#a8b6c2" font-family="sans-serif" font-size="19">{h["name"]}</text>')
        parts.append(f'<rect x="230" y="{y}" width="440" height="32" rx="16" fill="#ffffff22"/>')
        parts.append(f'<rect x="230" y="{y}" width="{w}" height="32" rx="16" fill="{color}"/>')
        parts.append(f'<text x="724" y="{y + 24}" fill="#eef4f8" font-family="sans-serif" font-size="20" font-weight="700" text-anchor="end">{h["shannon"]:.2f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
