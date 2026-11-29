"""
B1 RTT stats from netlab_gen logs (read-only).
Targets: T2 www.iitd.ac.in, T3 8.8.8.8 (as in netlab_gen.py; handout PL-1 said T1/T3).
Does not open or modify .pcapng or .log files.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics
from pathlib import Path

ANALYSIS_DIR = Path(__file__).resolve().parent
B1_DIR = ANALYSIS_DIR.parent
WINDOWS = ["D1_W1", "D1_W2", "D1_W3", "D2_W1", "D2_W2", "D2_W3"]
TARGETS = ("T2", "T3")

RTT_RE = re.compile(r"time[=<](\d+)ms", re.I)
SECTION_RE = re.compile(r"-- ping (T[2-5])\s+(\S+)\s*--")
HEADER_RE = re.compile(r"netlab_gen roll=(\S+) day=(\d+) window=(\d+)")
SEED_RE = re.compile(r"SEED_TAG=(\S+)")
TS_RE = re.compile(r"^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]", re.M)


def median(xs: list[int]) -> float | None:
    return float(statistics.median(xs)) if xs else None


def p95_nearest_rank(xs: list[int]) -> int | None:
    """ceil(0.95 * n)-th value in the sorted sample (1-indexed)."""
    if not xs:
        return None
    s = sorted(xs)
    return s[math.ceil(0.95 * len(s)) - 1]


def p95_linear(xs: list[int]) -> float | None:
    """Linear interpolation percentile (numpy default / Excel PERCENTILE.INC style)."""
    if not xs:
        return None
    s = sorted(xs)
    n = len(s)
    if n == 1:
        return float(s[0])
    k = 0.95 * (n - 1)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return float(s[int(k)])
    return s[f] + (s[c] - s[f]) * (k - f)


def resolve_log(log_dir: Path, roll: str, window: str) -> Path:
    candidates = [
        log_dir / f"netlab_gen_{roll}_{window}.log",
        log_dir / f"netlab_gen_{roll}_{window}.log.txt",
    ]
    for path in candidates:
        if path.is_file():
            return path
    raise SystemExit(
        f"missing log for {roll} {window} under {log_dir} "
        f"(tried .log and .log.txt)"
    )


def parse_log(path: Path) -> tuple[dict, dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    meta: dict = {"source_log": str(path.name)}
    m = HEADER_RE.search(text)
    if m:
        meta["roll"] = m.group(1)
        meta["day"] = int(m.group(2))
        meta["window"] = int(m.group(3))
        meta["label"] = f"D{meta['day']}_W{meta['window']}"
        meta["band"] = f"W{meta['window']}"
    m = SEED_RE.search(text)
    if m:
        meta["seed_tag"] = m.group(1)
    m = TS_RE.search(text)
    if m:
        meta["log_start"] = m.group(1)

    sections: dict = {}
    for m in SECTION_RE.finditer(text):
        tag, host = m.group(1), m.group(2)
        start = m.end()
        nxt = re.search(
            r"\n\[\d{4}-\d{2}-\d{2}[^\]]*\] -- (?:ping|traceroute) ",
            text[start:],
        )
        end = start + nxt.start() if nxt else len(text)
        body = text[start:end]
        rtts = [int(x) for x in RTT_RE.findall(body)]
        sections[tag] = {
            "host": host,
            "rtts_ms": rtts,
            "n_replies": len(rtts),
            "script_timeout": "timed out after" in body.lower(),
            "request_timeouts": len(re.findall(r"Request timed out", body, re.I)),
        }
    return meta, sections


def run(roll: str, log_dir: Path, source_note: str) -> None:
    out_md = ANALYSIS_DIR / f"b1_rtt_stats_{roll}.md"
    out_json = ANALYSIS_DIR / f"b1_rtt_stats_{roll}.json"

    rows = []
    for w in WINDOWS:
        path = resolve_log(log_dir, roll, w)
        meta, sections = parse_log(path)
        for tag in TARGETS:
            sec = sections.get(tag, {})
            rtts = list(sec.get("rtts_ms", []))
            med = median(rtts)
            nr = p95_nearest_rank(rtts)
            lin = p95_linear(rtts)
            rows.append(
                {
                    "window": w,
                    "day": meta.get("day"),
                    "band": meta.get("band"),
                    "log_start": meta.get("log_start"),
                    "seed_tag": meta.get("seed_tag"),
                    "source_log": meta.get("source_log"),
                    "target": tag,
                    "host": sec.get("host"),
                    "n_replies": sec.get("n_replies", 0),
                    "script_timeout": sec.get("script_timeout", False),
                    "request_timeouts": sec.get("request_timeouts", 0),
                    "rtts_ms": rtts,
                    "min_ms": min(rtts) if rtts else None,
                    "max_ms": max(rtts) if rtts else None,
                    "mean_ms": round(statistics.mean(rtts), 3) if rtts else None,
                    "median_ms": med,
                    "p95_nearest_rank_ms": nr,
                    "p95_linear_ms": None if lin is None else round(lin, 3),
                }
            )

    pl2 = {}
    for band in ("W1", "W2", "W3"):
        pl2[band] = {}
        for tag in TARGETS:
            subset = [r for r in rows if r["band"] == band and r["target"] == tag]
            p95s = [r["p95_linear_ms"] for r in subset if r["p95_linear_ms"] is not None]
            pooled = []
            for r in subset:
                pooled.extend(r.get("rtts_ms") or [])
            pooled_lin = p95_linear(pooled)
            pooled_nr = p95_nearest_rank(pooled)
            pl2[band][tag] = {
                "by_window": {r["window"]: r["p95_linear_ms"] for r in subset},
                "n_pooled": len(pooled),
                "pooled_rtts_ms": pooled,
                "pooled_p95_linear_ms": None if pooled_lin is None else round(pooled_lin, 3),
                "pooled_p95_nearest_rank_ms": pooled_nr,
                "mean_of_day_p95_linear_ms": round(sum(p95s) / len(p95s), 3) if p95s else None,
            }

    worst = {}
    for tag in TARGETS:
        subset = [r for r in rows if r["target"] == tag and r["p95_linear_ms"] is not None]
        worst[tag] = max(subset, key=lambda r: r["p95_linear_ms"])["window"] if subset else None

    payload = {
        "roll": roll,
        "seed_tag": rows[0]["seed_tag"] if rows else None,
        "log_dir": str(log_dir),
        "notes": {
            "targets": "T2=www.iitd.ac.in, T3=8.8.8.8 from netlab_gen.py (handout PL-1 text said T1/T3)",
            "source": source_note,
            "p95_primary": "p95_linear_ms (use this for plots unless you prefer nearest-rank)",
            "pl2": "pooled D1+D2 samples per band, then linear p95 (not mean of daily p95s)",
            "p95_nearest_rank": "ceil(0.95*n)-th sorted sample; for n=20 this is the 19th value",
            "pcapng": "not opened",
            "logs": "read-only",
        },
        "worst_window_by_target_p95_linear": worst,
        "pl2_band_p95": pl2,
        "rows": rows,
    }

    out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    lines = []
    lines.append(f"# B1 RTT stats — {roll}")
    lines.append("")
    lines.append(f"Derived from `{log_dir.as_posix()}` only. Original logs and `.pcapng` untouched.")
    lines.append("")
    lines.append(f"- **SEED_TAG:** `{payload['seed_tag']}`")
    lines.append("- **Targets:** T2 = `www.iitd.ac.in`, T3 = `8.8.8.8` (script labels; not T1)")
    lines.append("- **Primary p95 for plots:** `p95_linear_ms` (linear interpolation)")
    lines.append("- **Also listed:** nearest-rank p95 for transparency")
    lines.append("")
    lines.append("## PL-1 — per window (median + p95)")
    lines.append("")
    lines.append("| Window | Start (log) | Target | Host | n | min | median | p95 (linear) | p95 (nearest) | max | mean | notes |")
    lines.append("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|")
    for r in rows:
        notes = []
        if r["script_timeout"]:
            notes.append("script timeout")
        if r["n_replies"] != 20:
            notes.append(f"n={r['n_replies']}")
        if r["request_timeouts"]:
            notes.append(f"req_timeouts={r['request_timeouts']}")
        lines.append(
            "| {window} | {start} | {target} | `{host}` | {n} | {mn} | {med} | {p95l} | {p95n} | {mx} | {mean} | {notes} |".format(
                window=r["window"],
                start=r["log_start"] or "",
                target=r["target"],
                host=r["host"] or "",
                n=r["n_replies"],
                mn=r["min_ms"],
                med=r["median_ms"],
                p95l=r["p95_linear_ms"],
                p95n=r["p95_nearest_rank_ms"],
                mx=r["max_ms"],
                mean=r["mean_ms"],
                notes="; ".join(notes) if notes else "",
            )
        )
    lines.append("")
    lines.append("### Raw RTT samples (ms)")
    lines.append("")
    for r in rows:
        lines.append(f"- **{r['window']} {r['target']}:** `{r['rtts_ms']}`")
    lines.append("")
    lines.append("## PL-2 — p95 by window band (pooled D1+D2, then p95)")
    lines.append("")
    lines.append("For each band, concatenate T2 or T3 ping RTTs from D1 and D2, then linear p95.")
    lines.append("Daily p95s and their mean are kept only as a comparison (not used in the plot).")
    lines.append("")
    lines.append("| Band | Target | n pooled | D1 p95 (lin) | D2 p95 (lin) | Mean of day p95s | **Pooled p95 (plot)** |")
    lines.append("|---|---|---:|---:|---:|---:|---:|")
    for band in ("W1", "W2", "W3"):
        for tag in TARGETS:
            by = pl2[band][tag]["by_window"]
            d1 = by.get(f"D1_{band}")
            d2 = by.get(f"D2_{band}")
            mean = pl2[band][tag]["mean_of_day_p95_linear_ms"]
            pooled = pl2[band][tag]["pooled_p95_linear_ms"]
            n = pl2[band][tag]["n_pooled"]
            lines.append(f"| {band} | {tag} | {n} | {d1} | {d2} | {mean} | **{pooled}** |")
    lines.append("")
    lines.append(f"## Quick answers ({roll} only)")
    lines.append("")
    lines.append(f"- Worst window by **T2** p95 (linear): **{worst['T2']}**")
    lines.append(f"- Worst window by **T3** p95 (linear): **{worst['T3']}**")
    lines.append("")
    lines.append(f"Machine-readable twin: `b1_rtt_stats_{roll}.json`")
    lines.append("")

    out_md.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out_md}")
    print(f"wrote {out_json}")
    for r in rows:
        print(
            f"{r['window']} {r['target']}: n={r['n_replies']} "
            f"median={r['median_ms']} p95_lin={r['p95_linear_ms']} "
            f"p95_nr={r['p95_nearest_rank_ms']}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="B1 T2/T3 median + p95 from netlab_gen logs")
    parser.add_argument("--roll", default="2024CS10499")
    parser.add_argument(
        "--log-dir",
        type=Path,
        default=B1_DIR / "logs" / "hostel",
        help="Directory containing netlab_gen_<ROLL>_D*_W*.log[.txt]",
    )
    parser.add_argument(
        "--source-note",
        default="Parsed Reply ... time=Nms lines from netlab_gen logs only",
    )
    args = parser.parse_args()
    run(args.roll, args.log_dir.resolve(), args.source_note)


if __name__ == "__main__":
    main()
