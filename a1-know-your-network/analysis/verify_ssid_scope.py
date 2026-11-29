#!/usr/bin/env python3
"""Verify the A2.2 "Which SSIDs are everywhere vs. local?" section against the
raw `netsh` captures: the SSID-ubiquity table, the "one campus-wide ESS"
claim, and the LHC 510 -> LHC 114 roaming claim.

Every claim below is checked mechanically; nothing is asserted by hand.

Run from this directory:  python verify_ssid_scope.py
"""

import re
import sys
from collections import defaultdict

from verify_ap_counts import LOCATIONS       # one copy of the location -> files map

HIDDEN = "<hidden/blank>"
LOCS = ["Nalanda", "Vindhyachal", "LHC"]

SSID_RE = re.compile(r"^SSID\s+\d+\s*:\s*(.*?)\s*$")
BSSID_RE = re.compile(r"^\s*BSSID\s+\d+\s*:\s*([0-9a-fA-F:]{17})\s*$")
FIELD_RE = re.compile(r"^\s*(Band|Channel|Authentication)\s*:\s*(.+?)\s*$")

# The claims the report makes, as (SSID or pattern, expected set of locations).
CLAIMED_SCOPE = [
    ("IITD_WIFI",         {"Nalanda", "Vindhyachal", "LHC"}, "campus-wide ESS"),
    ("eduroam",           {"Nalanda", "Vindhyachal", "LHC"}, "campus-wide ESS"),
    ("IITD_Secure_GUEST", {"Nalanda", "Vindhyachal", "LHC"}, "campus-wide ESS"),
    (HIDDEN,              {"Nalanda", "Vindhyachal"},        "institute (hidden onboarding)"),
    ("IITD_IOT",          {"LHC"},                           "academic block"),
    ("eiot212",           {"LHC"},                           "academic block"),
]
# pattern-based claims: every SSID matching the regex must be local to that location
CLAIMED_LOCAL = [
    (r"^Airtel_", "Nalanda"), (r"^NC-", "Nalanda"),
    (r"^Deepak", "Nalanda"), (r"^OnePlus 12$", "Nalanda"),
    (r"^DIRECT-82-HP", "Vindhyachal"), (r"iPhone", "Vindhyachal"),
]
ENTERPRISE = {"IITD_WIFI", "eduroam", "IITD_Secure_GUEST"}

# The roaming claim: file -> (AP BSSID, channel, authentication substring).
CLAIMED_ROAM = [
    ("lhc-510-wifi-survey.md", "70:bd:96:6e:8e:2b", "36", "FT"),
    ("lhc-114-wifi-survey.md", "54:8a:ba:dd:6e:cb", "64", "FT-Roamed"),
]

_fails = []


def check(ok, label, detail=""):
    print("  [%s] %s%s" % ("PASS" if ok else "FAIL", label, ("  -- " + detail) if detail else ""))
    if not ok:
        _fails.append(label)
    return ok


def scan_records(path):
    """Yield (ssid, bssid, band, channel) for each BSSID in a scan listing."""
    ssid = bssid = band = None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = SSID_RE.match(line)
            if m:
                ssid, bssid = (m.group(1) or HIDDEN), None
                continue
            m = BSSID_RE.match(line)
            if m:
                bssid, band = m.group(1).lower(), None
                continue
            m = FIELD_RE.match(line)
            if m and bssid is not None:
                key, val = m.groups()
                if key == "Band":
                    band = val
                elif key == "Channel":
                    yield ssid, bssid, band, val
                    bssid = None


def associations(path):
    """Yield each `netsh wlan show interfaces` association block as a dict.

    The block runs from the "There is N interface(s) on the system" banner to
    the first unindented line after it -- in some captures the scan listing
    follows the association block in the same file, and its own Channel: /
    Authentication: lines must not bleed into the association.
    """
    block = None
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if "interface on the system" in line:
                if block:
                    yield block
                block = {}
                continue
            if block is None:
                continue
            if line.strip() and not line[0].isspace():   # block ended
                yield block
                block = None
                continue
            m = re.match(r"^\s{2,}([A-Za-z][A-Za-z0-9 \-()]*?)\s*:\s*(.*?)\s*$", line)
            if m:
                block.setdefault(m.group(1).strip(), m.group(2))
    if block:
        yield block


def main():
    # SSID -> location -> set of BSSIDs
    seen = defaultdict(lambda: defaultdict(set))
    for loc, files in LOCATIONS.items():
        for path in files:
            for ssid, bssid, band, chan in scan_records(path):
                seen[ssid][loc].add((bssid, band, chan))

    # ---------------------------------------------------------------- table
    print("Observed SSID scope (cells are distinct BSSID counts)\n")
    print("  %-34s %9s %13s %6s   %s" % ("SSID", "Nalanda", "Vindhyachal", "LHC", "scope"))
    print("  " + "-" * 92)
    for ssid in sorted(seen, key=lambda s: (-len(seen[s]), s.lower())):
        cells = [len(seen[ssid].get(l, ())) for l in LOCS]
        n = sum(1 for c in cells if c)
        scope = "all three" if n == 3 else ("2 of 3" if n == 2 else
                                            [l for l, c in zip(LOCS, cells) if c][0] + " only")
        print("  %-34s %9s %13s %6s   %s"
              % (ssid[:34], *[c or "-" for c in cells], scope))

    # ------------------------------------------------- claim 1: named scopes
    print("\nClaim: the ubiquity table's per-SSID scope")
    for ssid, want, note in CLAIMED_SCOPE:
        got = {l for l in LOCS if seen.get(ssid, {}).get(l)}
        check(got == want, "%-18s %s" % (ssid, note),
              "seen at %s" % (", ".join(sorted(got)) or "nowhere"))

    # ------------------------------------- claim 2: enterprise SSIDs are ESSs
    print("\nClaim: the three enterprise SSIDs are one ESS (same SSID, many BSSIDs)")
    for ssid in sorted(ENTERPRISE):
        per = {l: len(seen[ssid].get(l, ())) for l in LOCS}
        total = len(set().union(*[{b for b, _, _ in v} for v in seen[ssid].values()]))
        check(all(per[l] > 1 for l in LOCS) and total > 1,
              "%-18s many BSSIDs at every location" % ssid,
              "%s = %d distinct BSSIDs total"
              % (" / ".join("%s %d" % (l, per[l]) for l in LOCS), total))

    # --------------------------------------- claim 3: everything else is local
    print("\nClaim: everything outside the enterprise SSIDs is building-local")
    for pat, want in CLAIMED_LOCAL:
        matches = [s for s in seen if re.search(pat, s)]
        bad = [s for s in matches if {l for l in LOCS if seen[s].get(l)} != {want}]
        check(matches and not bad, "%-16s -> %s only" % (pat, want),
              "%d SSID(s) match%s" % (len(matches),
                                      "" if not bad else "; stray: " + ", ".join(bad)))
    multi = sorted(s for s in seen
                   if s not in ENTERPRISE and s != HIDDEN
                   and sum(1 for l in LOCS if seen[s].get(l)) > 1)
    check(not multi, "no other SSID spans more than one location",
          "spanning: " + ", ".join(multi) if multi else "checked %d SSIDs" % len(seen))

    # ------------------------------------------------ claim 4: the roam itself
    print("\nClaim: LHC 510 -> LHC 114 roam (IITD_WIFI, 5 GHz, FT)")
    assoc = {}
    for path, want_bssid, want_chan, want_auth in CLAIMED_ROAM:
        blocks = [b for b in associations(path) if b.get("AP BSSID")]
        if not check(len(blocks) == 1, "%s has one association record" % path,
                     "found %d" % len(blocks)):
            continue
        a = blocks[0]
        assoc[path] = a
        check(a.get("AP BSSID", "").lower() == want_bssid,
              "%s AP BSSID = %s" % (path[:11], want_bssid), "got %s" % a.get("AP BSSID"))
        check(a.get("Channel") == want_chan,
              "%s channel = %s" % (path[:11], want_chan), "got %s" % a.get("Channel"))
        check(want_auth in a.get("Authentication", ""),
              "%s authentication contains %s" % (path[:11], want_auth),
              "got %r" % a.get("Authentication"))
        check(a.get("SSID") == "IITD_WIFI" and a.get("Band", "").startswith("5"),
              "%s is IITD_WIFI on 5 GHz" % path[:11],
              "%s / %s / rx %s Mbps" % (a.get("SSID"), a.get("Band"), a.get("Receive rate (Mbps)")))

    if len(assoc) == 2:
        a510, a114 = (assoc[p] for p, *_ in CLAIMED_ROAM)
        check(a510["AP BSSID"] != a114["AP BSSID"] and a510["Channel"] != a114["Channel"],
              "the two associations are different APs on different channels")
        check(a510.get("Physical address") == a114.get("Physical address"),
              "same client radio in both rooms",
              "MAC %s" % a510.get("Physical address"))
        check("FT-Roamed" not in a510.get("Authentication", "")
              and "FT-Roamed" in a114.get("Authentication", ""),
              "the roam direction is 510 -> 114",
              "510 %r, then 114 %r" % (a510.get("Authentication"), a114.get("Authentication")))
        # both target BSSIDs should also turn up in the scans, i.e. same ESS
        for path, bssid, chan, _ in CLAIMED_ROAM:
            hits = {l for l in LOCS
                    for b, _, _ in seen["IITD_WIFI"].get(l, ()) if b == bssid}
            check(bool(hits), "%s appears in the IITD_WIFI scan list" % bssid,
                  "at " + ", ".join(sorted(hits)) if hits else "not scanned")

    print("\n%s" % ("Every claim in the section checks out."
                    if not _fails else "%d check(s) FAILED:\n  - %s"
                    % (len(_fails), "\n  - ".join(_fails))))
    return 1 if _fails else 0


if __name__ == "__main__":
    sys.exit(main())
