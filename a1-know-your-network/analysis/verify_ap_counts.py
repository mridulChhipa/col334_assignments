#!/usr/bin/env python3
"""Recompute Table 12 of the A2.2 wireless report straight from the raw
`netsh wlan show networks mode=bssid` captures, and diff the result against
the numbers printed in the report.

Counting rules (the ones the report states):
  SSIDs      distinct SSID names seen at the location (a hidden/blank SSID
             counts once, as one name)
  BSSIDs     distinct BSSID MACs, de-duplicated across the spots that make
             up one location
  AP-blocks  distinct first-five-octet MAC prefixes over those BSSIDs
  2.4 / 5    the same de-duplicated BSSIDs split by their Band field

Run from this directory:  python verify_ap_counts.py
"""

import re
import sys
from collections import defaultdict

LOCATIONS = {
    "Nalanda":     ["nalanda-wifi-survey.md"],
    "Vindhyachal": ["vindhyachal-wifi-survey.md", "vindhyachal-gym-wifi-survey.md"],
    "LHC":         ["lhc-510-wifi-survey.md", "lhc-114-wifi-survey.md"],
}

# what the report's Table 12 claims: SSIDs, BSSIDs, AP-blocks, 2.4 GHz, 5 GHz
REPORT = {
    "Nalanda":     (27, 137, 59, 94, 43),
    "Vindhyachal": (6, 117, 29, 61, 56),
    "LHC":         (5, 24, 5, 7, 17),
    "Union":       (None, 278, 93, 162, 116),
}

SSID_RE = re.compile(r"^SSID\s+\d+\s*:\s*(.*?)\s*$")
BSSID_RE = re.compile(r"^\s*BSSID\s+\d+\s*:\s*([0-9a-fA-F:]{17})\s*$")
BAND_RE = re.compile(r"^\s*Band\s*:\s*(.+?)\s*$")


def parse(path):
    """Yield (ssid, bssid, band) for every BSSID block in one capture file."""
    ssid = None
    bssid = None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = SSID_RE.match(line)
            if m:
                ssid, bssid = m.group(1), None
                continue
            m = BSSID_RE.match(line)
            if m:
                bssid = m.group(1).lower()
                continue
            m = BAND_RE.match(line)
            if m and bssid is not None:
                yield ssid, bssid, m.group(1)
                bssid = None          # one Band line per BSSID


def collect(files):
    ssids = set()
    band_of = {}                       # bssid -> band  (de-duplicates BSSIDs)
    conflicts = []
    for path in files:
        seen_any = False
        for ssid, bssid, band in parse(path):
            seen_any = True
            ssids.add(ssid)
            if bssid in band_of and band_of[bssid] != band:
                conflicts.append((bssid, band_of[bssid], band))
            band_of[bssid] = band
        if not seen_any:
            print("  ! no BSSID records parsed out of %s" % path, file=sys.stderr)
    return ssids, band_of, conflicts


def stats(ssids, band_of):
    blocks = {b.rsplit(":", 1)[0] for b in band_of}
    g24 = sum(1 for v in band_of.values() if v.startswith("2.4"))
    g5 = sum(1 for v in band_of.values() if v.startswith("5"))
    return (len(ssids), len(band_of), len(blocks), g24, g5)


def main():
    per_loc, all_ssids, all_bands = {}, set(), {}
    raw_totals = {}
    for loc, files in LOCATIONS.items():
        ssids, band_of, conflicts = collect(files)
        per_loc[loc] = stats(ssids, band_of)
        raw_totals[loc] = sum(1 for f in files for _ in parse(f))
        all_ssids |= ssids
        all_bands.update(band_of)
        for c in conflicts:
            print("  ! %s: %s reported as both %s and %s" % ((loc,) + c), file=sys.stderr)
    per_loc["Union"] = stats(all_ssids, all_bands)

    cols = ["SSIDs", "BSSIDs", "AP-blocks", "2.4 GHz", "5 GHz"]
    print("%-13s %s" % ("Location", "  ".join("%-22s" % c for c in cols)))
    print("-" * 128)
    bad = 0
    for loc in ["Nalanda", "Vindhyachal", "LHC", "Union"]:
        cells = []
        for got, want in zip(per_loc[loc], REPORT[loc]):
            if want is None:
                cells.append("%-22s" % ("%d (not in table)" % got))
            elif got == want:
                cells.append("%-22s" % ("%d  OK" % got))
            else:
                cells.append("%-22s" % ("%d  MISMATCH (report %d)" % (got, want)))
                bad += 1
        print("%-13s %s" % (loc, "  ".join(cells)))

    print()
    for loc in LOCATIONS:
        raw, dedup = raw_totals[loc], per_loc[loc][1]
        print("%-13s raw BSSID records %3d -> %3d distinct (%d duplicate%s across spots)"
              % (loc, raw, dedup, raw - dedup, "" if raw - dedup == 1 else "s"))
    total_raw = sum(raw_totals.values())
    print("%-13s raw BSSID records %3d -> %3d distinct" % ("Union", total_raw, per_loc["Union"][1]))
    print("\nSSID names per location:")
    for loc, files in LOCATIONS.items():
        names = sorted(collect(files)[0], key=lambda s: (s == "", s.lower()))
        print("  %-12s %s" % (loc, ", ".join(n if n else "<hidden/blank>" for n in names)))

    print("\n%d cell(s) disagree with the report." % bad if bad else
          "\nEvery cell matches the report.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
