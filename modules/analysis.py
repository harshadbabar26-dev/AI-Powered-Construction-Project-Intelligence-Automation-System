import pandas as pd

REQUIRED = ["item", "unit", "planned_qty", "actual_qty", "planned_rate", "actual_rate"]

def compare_boq(df):
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))
    out = df[REQUIRED].copy()
    for col in REQUIRED[2:]:
        out[col] = pd.to_numeric(out[col], errors="coerce").fillna(0)
    out["quantity_variance"] = out["actual_qty"] - out["planned_qty"]
    out["rate_variance"] = out["actual_rate"] - out["planned_rate"]
    out["planned_cost"] = out["planned_qty"] * out["planned_rate"]
    out["actual_cost"] = out["actual_qty"] * out["actual_rate"]
    out["cost_variance"] = out["actual_cost"] - out["planned_cost"]
    out["cost_variance_pct"] = out.apply(
        lambda r: (r["cost_variance"] / r["planned_cost"] * 100) if r["planned_cost"] else 0, axis=1
    )
    return out

def summarize_dpr(date, site, activity, planned, actual, workers, equipment, issues):
    pct = (actual / planned * 100) if planned else 0
    gap = planned - actual
    status = "On or ahead of plan" if actual >= planned else "Behind plan"
    summary = (
        f"{activity}: {actual:g} of {planned:g} units completed ({pct:.1f}%). "
        f"Quantity gap: {gap:g}. Workforce deployed: {workers}. "
        f"Status: {status}. Issues: {issues or 'None reported'}."
    )
    return {
        "date": str(date), "site": site, "activity": activity, "planned": planned,
        "actual": actual, "completion_pct": pct, "workers": workers,
        "equipment": equipment, "issues": issues, "management_summary": summary
    }
