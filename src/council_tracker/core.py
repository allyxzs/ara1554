"""ARA 1554 City Council Tracker — pure core (stdlib only).

Educational tracker over data you supply. Not legal advice, not an official
gazette: confirm bills and votes in the council's official records.
"""
from datetime import date
REFERENCE = "2026-12-18"
STAGES = ["proposed", "committee", "debate", "voted", "enacted", "archived"]

def demo_payload():
    return {"reference_date": REFERENCE, "seats": 21, "bills": [
        {"id": "PL 101/2026", "title": "Bike lanes on Central Avenue", "author": "Ana", "stage": "debate", "votes_for": 0, "votes_against": 0, "updated": "2026-12-10"},
        {"id": "PL 087/2026", "title": "Night bus service", "author": "Bruno", "stage": "voted", "votes_for": 11, "votes_against": 10, "updated": "2026-11-28"},
        {"id": "PL 064/2026", "title": "School meals local sourcing", "author": "Carla", "stage": "enacted", "votes_for": 18, "votes_against": 2, "updated": "2026-10-15"},
        {"id": "PL 112/2026", "title": "Park lighting", "author": "Ana", "stage": "committee", "votes_for": 0, "votes_against": 0, "updated": "2026-07-01"},
        {"id": "PL 039/2026", "title": "Market fair permits", "author": "Diego", "stage": "archived", "votes_for": 4, "votes_against": 15, "updated": "2026-06-20"},
        {"id": "PL 120/2026", "title": "Library opening hours", "author": "Carla", "stage": "proposed", "votes_for": 0, "votes_against": 0, "updated": "2026-12-15"}]}

def analyze(p):
    if not isinstance(p, dict) or not isinstance(p.get("bills"), list):
        raise ValueError("payload must be an object with a bills list")
    ref = date.fromisoformat(str(p.get("reference_date", REFERENCE)))
    seats = int(p.get("seats", 0) or 0)
    by_stage = {s: 0 for s in STAGES}; authors = {}; close = []; stale = []; decided = approved = 0
    for b in p["bills"]:
        stage = str(b.get("stage", "proposed"))
        if stage not in by_stage: raise ValueError("unknown stage: " + stage)
        by_stage[stage] += 1
        authors[str(b.get("author", "?"))] = authors.get(str(b.get("author", "?")), 0) + 1
        vf, va = int(b.get("votes_for", 0) or 0), int(b.get("votes_against", 0) or 0)
        if stage in ("voted", "enacted", "archived") and vf + va > 0:
            decided += 1
            if vf > va: approved += 1
            if abs(vf - va) <= 2: close.append({"id": b.get("id"), "votes_for": vf, "votes_against": va, "margin": abs(vf - va)})
        upd = date.fromisoformat(str(b.get("updated", REFERENCE)))
        days = (ref - upd).days
        if stage not in ("enacted", "archived") and days > 90:
            stale.append({"id": b.get("id"), "stage": stage, "days_without_update": days})
    total = len(p["bills"])
    return {"agent": "ara1554", "reference_date": ref.isoformat(), "seats": seats,
            "total_bills": total, "by_stage": by_stage,
            "active_bills": total - by_stage["enacted"] - by_stage["archived"],
            "decided": decided, "approved": approved,
            "approval_rate_pct": round(100 * approved / decided) if decided else 0,
            "close_votes": close, "stale_bills": stale,
            "bills_by_author": dict(sorted(authors.items())),
            "disclaimer": "Educational tracker over supplied data; not legal advice. Confirm in official council records."}

def chart_svg(payload=None):
    r = analyze(payload or demo_payload())
    mx = max(r["by_stage"].values()) or 1; bars = ""
    for i, (stage, v) in enumerate(r["by_stage"].items()):
        y = 70 + i * 46
        bars += (f'<text x="30" y="{y+18}" fill="#e2e8f0" font-size="15">{stage}</text>'
                 f'<rect x="190" y="{y}" width="500" height="24" rx="8" fill="#1e293b"/>'
                 f'<rect x="190" y="{y}" width="{int(500*v/mx)}" height="24" rx="8" fill="#c084fc"/>'
                 f'<text x="705" y="{y+18}" fill="#c084fc" font-size="15">{v}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 380">'
            '<rect width="800" height="380" fill="#0b1020"/>'
            '<text x="30" y="42" fill="#eef2ff" font-size="22" font-family="sans-serif">ARA 1554 · Bills by stage</text>'
            + bars + f'<text x="30" y="362" fill="#94a3b8" font-size="14">{r["total_bills"]} bills · approval {r["approval_rate_pct"]}% · demo 2026-12-18</text></svg>\n')
