#!/usr/bin/env python3
"""Verify the A2.2 channel-overlap section (Table 13 plus the prose that
follows it) against the raw `netsh` captures.

Checks, in order:
  1. the 2.4 GHz occupancy table, cell by cell
  2. "all 246 institute 2.4 GHz radios stay on 1/6/11"
  3. "8 personal routers at Nalanda off-grid -- 3:1, 4:2, 8:1, plus 5/7/10"
  4. "57 BSSIDs on ch 1 at Nalanda, 37 on ch 11 at Vindhyachal"
  5. "utilisation 40-77%"  (netsh prints a raw 0-255 load AND a percentage)
  6. "5 GHz is clean: 116 BSSIDs over ten DFS/UNII channels"

Run from this directory:  python verify_channels.py
"""

import re
import sys
from collections import defaultdict

from verify_ap_counts import LOCATIONS
from verify_ssid_scope import associations

HIDDEN = "<hidden/blank>"
LOCS = ["Nalanda", "Vindhyachal", "LHC"]

# SSIDs run by the institute; everything else is a personal router / hotspot.
# The hidden SSID is not in this set: some hidden BSSIDs are institute radios
# and some are phone hotspots, so they are classified by MAC block instead
# (see institute_filter) rather than lumped in either direction.
INSTITUTE_SSIDS = {"IITD_WIFI", "eduroam", "IITD_Secure_GUEST", "IITD_IOT", "eiot212"}
NON_OVERLAPPING = {1, 6, 11}

SSID_RE = re.compile(r"^SSID\s+\d+\s*:\s*(.*?)\s*$")
BSSID_RE = re.compile(r"^\s*BSSID\s+\d+\s*:\s*([0-9a-fA-F:]{17})\s*$")
FIELD_RE = re.compile(r"^\s*(Band|Channel|Signal)\s*:\s*(.+?)\s*$")
UTIL_RE = re.compile(r"^\s*Channel Utilization\s*:\s*(\d+)\s*\((\d+)\s*%\)")

# Table 13 as printed: location -> {channel: count}, plus the off-grid column
REPORT_TABLE = {
    "Nalanda":     {1: 57, 6: 27, 11: 2, 3: 1, 4: 2, 5: 1, 7: 1, 8: 1, 10: 2},
    "Vindhyachal": {1: 12, 6: 12, 11: 37},
    "LHC":         {1: 1, 6: 4, 11: 2},
}
REPORT_OFFGRID = {"Nalanda": 8, "Vindhyachal": 0, "LHC": 0}
REPORT_INSTITUTE_24 = 246
REPORT_5G_BSSIDS = 116
REPORT_5G_CHANNELS = 10
REPORT_UTIL_RANGE = (40, 77)

_fails = []


def check(ok, label, detail=""):
    print("  [%s] %s%s" % ("PASS" if ok else "FAIL", label, ("  -- " + detail) if detail else ""))
    if not ok:
        _fails.append(label)
    return ok


def records(path):
    """Yield one dict per BSSID block: ssid, bssid, band, channel, util_raw, util_pct."""
    ssid = None
    cur = None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = SSID_RE.match(line)
            if m:
                if cur:
                    yield cur
                    cur = None
                ssid = m.group(1) or HIDDEN
                continue
            m = BSSID_RE.match(line)
            if m:
                if cur:
                    yield cur
                cur = {"ssid": ssid, "bssid": m.group(1).lower(),
                       "band": None, "chan": None, "util_raw": None, "util_pct": None}
                continue
            if cur is None:
                continue
            m = UTIL_RE.match(line)
            if m:
                cur["util_raw"], cur["util_pct"] = int(m.group(1)), int(m.group(2))
                continue
            m = FIELD_RE.match(line)
            if m:
                key, val = m.groups()
                if key == "Band":
                    cur["band"] = val
                elif key == "Channel":
                    cur["chan"] = int(val)
    if cur:
        yield cur


def collect():
    """location -> {bssid: record}, de-duplicated across the spots of a location."""
    out = {}
    for loc, files in LOCATIONS.items():
        by_bssid = {}
        for path in files:
            for r in records(path):
                by_bssid.setdefault(r["bssid"], r)
        out[loc] = by_bssid
    return out


def institute_filter(data):
    """Return is_institute(record).

    A BSSID is institute if it advertises a known institute SSID, or if it is
    hidden but shares an AP MAC-block (first five octets) with one that does --
    i.e. the same physical AP also beacons IITD_WIFI/eduroam/etc. Hidden BSSIDs
    on an unrelated block are personal (they are locally-administered MACs, the
    signature of a phone hotspot).
    """
    inst_blocks = {r["bssid"].rsplit(":", 1)[0]
                   for d in data.values() for r in d.values()
                   if r["ssid"] in INSTITUTE_SSIDS}

    def is_institute(r):
        return (r["ssid"] in INSTITUTE_SSIDS
                or (r["ssid"] == HIDDEN and r["bssid"].rsplit(":", 1)[0] in inst_blocks))
    return is_institute


def main():
    data = collect()
    is24 = lambda r: (r["band"] or "").startswith("2.4")
    is5 = lambda r: (r["band"] or "").startswith("5")
    is_institute = institute_filter(data)

    # ------------------------------------------- 1. reproduce the 2.4 GHz table
    print("2.4 GHz occupancy, recomputed (de-duplicated BSSIDs)\n")
    chans = sorted({r["chan"] for d in data.values() for r in d.values() if is24(r)})
    hdr = "  %-13s" % "Location" + "".join("%5s" % c for c in chans) + "%9s%8s" % ("total", "table")
    print(hdr)
    print("  " + "-" * (len(hdr) - 2))
    occ = {}
    for loc in LOCS:
        counts = defaultdict(int)
        for r in data[loc].values():
            if is24(r):
                counts[r["chan"]] += 1
        occ[loc] = counts
        table_total = sum(REPORT_TABLE[loc].values())
        print("  %-13s" % loc + "".join("%5s" % (counts.get(c) or "-") for c in chans)
              + "%9d%8d" % (sum(counts.values()), table_total))
    print()

    print("Claim: Table 13's per-cell 2.4 GHz counts")
    for loc in LOCS:
        printed, actual = REPORT_TABLE[loc], occ[loc]
        diffs = ["ch %d: table %d, actual %d" % (c, printed.get(c, 0), actual.get(c, 0))
                 for c in sorted(set(printed) | set(actual))
                 if printed.get(c, 0) != actual.get(c, 0)]
        check(not diffs, "%-12s all channel cells match" % loc,
              "; ".join(diffs) if diffs else "%d BSSIDs" % sum(actual.values()))
    off = {loc: sum(n for c, n in occ[loc].items() if c not in NON_OVERLAPPING) for loc in LOCS}
    for loc in LOCS:
        check(off[loc] == REPORT_OFFGRID[loc], "%-12s off-grid column = %d"
              % (loc, REPORT_OFFGRID[loc]), "actual %d" % off[loc])

    # --------------------------------- 2. institute radios all on 1 / 6 / 11
    print("\nClaim: all %d institute 2.4 GHz radios stay on 1/6/11" % REPORT_INSTITUTE_24)
    inst = [r for loc in LOCS for r in data[loc].values() if is24(r) and is_institute(r)]
    pers = [r for loc in LOCS for r in data[loc].values() if is24(r) and not is_institute(r)]
    strays = [r for r in inst if r["chan"] not in NON_OVERLAPPING]
    check(not strays, "no institute BSSID sits off the 1/6/11 grid",
          "strays: %s" % ", ".join("%s ch%s" % (r["bssid"], r["chan"]) for r in strays[:5])
          if strays else "checked %d institute BSSIDs" % len(inst))
    check(len(inst) == REPORT_INSTITUTE_24, "the institute 2.4 GHz count is %d" % REPORT_INSTITUTE_24,
          "actual %d institute + %d personal = %d BSSIDs on 2.4 GHz"
          % (len(inst), len(pers), len(inst) + len(pers)))
    inst_all = [r for loc in LOCS for r in data[loc].values() if is_institute(r)]
    on_grid = [r for loc in LOCS for r in data[loc].values()
               if is24(r) and r["chan"] in NON_OVERLAPPING]
    print("      nearby figures, for reference: %d institute BSSIDs on both bands, "
          "%d institute on 5 GHz,\n      %d of all %d 2.4 GHz BSSIDs sit on the 1/6/11 grid"
          % (len(inst_all), len(inst_all) - len(inst), len(on_grid), len(inst) + len(pers)))

    # --------------------------------------- 3. the 8 off-grid personal routers
    print("\nClaim: 8 personal routers at Nalanda off-grid (3:1, 4:2, 8:1, plus 5/7/10)")
    nal_off = [r for r in data["Nalanda"].values()
               if is24(r) and r["chan"] not in NON_OVERLAPPING]
    breakdown = defaultdict(int)
    for r in nal_off:
        breakdown[r["chan"]] += 1
    check(len(nal_off) == 8, "8 off-grid BSSIDs at Nalanda", "actual %d" % len(nal_off))
    check(all(not is_institute(r) for r in nal_off),
          "all of them are personal, not institute",
          ", ".join("%s%s" % (r["ssid"], "" if r["ssid"] != HIDDEN else
                              " (%s, locally-administered MAC)" % r["bssid"])
                    for r in sorted(nal_off, key=lambda r: r["chan"])))
    want_bd = {3: 1, 4: 2, 8: 1, 5: 1, 7: 1, 10: 2}
    check(dict(breakdown) == want_bd, "per-channel breakdown 3:1, 4:2, 8:1, 5/7/10",
          "actual " + ", ".join("%d:%d" % (c, breakdown[c]) for c in sorted(breakdown)))

    # ------------------------------------------- 4. the co-channel saturation
    print("\nClaim: 57 BSSIDs on ch 1 at Nalanda, 37 on ch 11 at Vindhyachal")
    check(occ["Nalanda"].get(1) == 57, "Nalanda ch 1 = 57", "actual %s" % occ["Nalanda"].get(1))
    check(occ["Vindhyachal"].get(11) == 37, "Vindhyachal ch 11 = 37",
          "actual %s" % occ["Vindhyachal"].get(11))

    # ---------------------------------------------- 5. the utilisation figures
    print("\nClaim: utilisation 40-77% on those saturated channels")
    # netsh prints "Channel Utilization: 200 (78 %)" -- a raw 0-255 load byte and
    # the percentage it works out to. Check the claim against both readings.
    def util(recs):
        raw = sorted(r["util_raw"] for r in recs if r["util_raw"] is not None)
        pct = sorted(r["util_pct"] for r in recs if r["util_pct"] is not None)
        return raw, pct

    for loc, ch in [("Nalanda", 1), ("Vindhyachal", 11)]:
        raw, pct = util([r for r in data[loc].values() if is24(r) and r["chan"] == ch])
        print("      %-12s ch %-2d  n=%-3d raw load %3d-%3d  ->  %d%%-%d%% utilisation"
              % (loc, ch, len(raw), raw[0], raw[-1], pct[0], pct[-1]))
    sat = [r for r in data["Nalanda"].values() if is24(r) and r["chan"] == 1] + \
          [r for r in data["Vindhyachal"].values() if is24(r) and r["chan"] == 11]
    raws, pcts = util(sat)
    lo, hi = REPORT_UTIL_RANGE
    check(bool(pcts) and (pcts[0], pcts[-1]) == (lo, hi),
          "the %d-%d%% range is the reported *percentage*" % (lo, hi),
          "actual percentage range %d-%d%%" % (pcts[0], pcts[-1]) if pcts else "no data")
    check(bool(raws) and (raws[0], raws[-1]) == (lo, hi),
          "...or the raw 0-255 load byte", "actual raw range %d-%d" % (raws[0], raws[-1])
          if raws else "no data")
    hottest = max((r for _, d in data.items() for r in d.values()
                   if r["util_pct"] is not None), key=lambda r: r["util_pct"])
    check(hottest["util_pct"] >= hi, "some radio anywhere reaches %d%%" % hi,
          "busiest radio on campus is %s ch%d at %d%% (raw %d)"
          % (hottest["bssid"], hottest["chan"], hottest["util_pct"], hottest["util_raw"]))

    # -- related: A5's F-3 quotes the same two Vindhyachal figures as percentages
    print("\nRelated claim (A5 F-3): \"Channel Utilization of 70% and 78% at 1 and 5"
          " connected stations\"")
    # informational: does not count towards the pass/fail tally
    for want_raw in (78, 70):
        hits = [r for r in data["Vindhyachal"].values()
                if is24(r) and r["chan"] == 11 and r["util_raw"] == want_raw]
        if hits:
            print("  [info] %d BSSID(s) report raw load %d, which netsh itself renders as"
                  " %d%% -- stations: %s"
                  % (len(hits), want_raw, hits[0]["util_pct"],
                     ", ".join(sorted({r["ssid"] for r in hits}))))
        else:
            print("  [info] no ch-11 BSSID at Vindhyachal reports raw load %d" % want_raw)

    # ------------------------------------------------------- 6. the 5 GHz side
    print("\nClaim: 5 GHz is clean -- %d BSSIDs over %d channels"
          % (REPORT_5G_BSSIDS, REPORT_5G_CHANNELS))
    g5 = [r for loc in LOCS for r in data[loc].values() if is5(r)]
    g5chans = sorted({r["chan"] for r in g5})
    check(len(g5) == REPORT_5G_BSSIDS, "%d BSSIDs on 5 GHz" % REPORT_5G_BSSIDS,
          "actual %d" % len(g5))
    check(len(g5chans) == REPORT_5G_CHANNELS, "spread over %d channels" % REPORT_5G_CHANNELS,
          "actual %d: %s" % (len(g5chans), g5chans))
    busiest = defaultdict(int)
    for r in g5:
        busiest[r["chan"]] += 1
    print("      5 GHz occupancy: " + ", ".join("ch%d:%d" % (c, busiest[c]) for c in g5chans))
    print("      busiest 5 GHz channel holds %d BSSIDs vs %d on the busiest 2.4 GHz channel"
          % (max(busiest.values()), max(max(o.values()) for o in occ.values())))

    # ------------------------------------------------- 7. the band-steering tail
    print("\nClaim: clients are band-steered onto 5 GHz (both LHC associations, 573.5 Mbps)")
    assoc = [(p, a) for p in ["lhc-510-wifi-survey.md", "lhc-114-wifi-survey.md",
                              "nearest-access-point-observations.md"]
             for a in associations(p) if a.get("AP BSSID")]
    lhc = [a for p, a in assoc if p.startswith("lhc")]
    check(all(a.get("Band", "").startswith("5") for a in lhc),
          "both LHC associations are on 5 GHz",
          " / ".join("%s ch%s" % (a.get("Band"), a.get("Channel")) for a in lhc))
    check(all(a.get("Receive rate (Mbps)") == "573.5" for a in lhc),
          "both negotiated 573.5 Mbps",
          " / ".join("rx %s, tx %s" % (a.get("Receive rate (Mbps)"), a.get("Transmit rate (Mbps)"))
                     for a in lhc))
    check(all(a.get("Band", "").startswith("5") for _, a in assoc),
          "every association recorded anywhere on campus is 5 GHz",
          "%d association records, channels %s"
          % (len(assoc), sorted({int(a.get("Channel", 0)) for _, a in assoc})))

    print("\n%s" % ("Every claim in the section checks out."
                    if not _fails else "%d check(s) FAILED:\n  - %s"
                    % (len(_fails), "\n  - ".join(_fails))))
    return 1 if _fails else 0


if __name__ == "__main__":
    sys.exit(main())
