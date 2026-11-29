"""
Parse the three A2.1 traceroute source files, combine every RTT sample seen
for each distinct hop IP, and print the median RTT per hop.

Usage: python compute_hop_rtts.py
"""
import re
from pathlib import Path
from statistics import median

BASE = Path(__file__).parent
FILES = [
    BASE / "music-room-internal-traceroutes.md",
    BASE / "harsh-music-room-external-traceroutes.md",
    BASE / "music-room-external-traceroutes.md",
]

HOP_LINE = re.compile(r"^\s*\d{1,2}\s+\S")
MS = re.compile(r"(\d+)\s*ms")
IP = re.compile(r"(\d{1,3}(?:\.\d{1,3}){3})\s*$")


def parse_file(path, samples):
    for raw in path.read_text(encoding="utf-8").splitlines():
        if "Request timed out" in raw:
            continue
        if not HOP_LINE.match(raw):
            continue
        ip_match = IP.search(raw.strip())
        if not ip_match:
            continue
        ip = ip_match.group(1)
        for ms in MS.findall(raw):
            samples.setdefault(ip, []).append(int(ms))


def main():
    samples = {}
    for f in FILES:
        parse_file(f, samples)

    report_hops = [
        "10.184.0.13", "10.254.236.26", "10.254.236.6", "10.254.208.6",
        "10.255.109.100", "10.255.107.3", "10.119.233.65",
        "10.1.207.69", "10.119.234.162",
    ]

    print(f"{'Hop IP':<16}{'n':>4}  {'median':>7}  {'min':>4}  {'max':>4}")
    for ip in report_hops:
        vals = samples.get(ip, [])
        if not vals:
            print(f"{ip:<16}  no samples found")
            continue
        print(f"{ip:<16}{len(vals):>4}  {median(vals):>6.1f}  {min(vals):>4}  {max(vals):>4}")

    print("\nAll distinct hop IPs seen (for cross-check):")
    for ip in sorted(samples, key=lambda x: tuple(int(p) for p in x.split("."))):
        vals = samples[ip]
        print(f"{ip:<16}{len(vals):>4}  {median(vals):>6.1f}  {min(vals):>4}  {max(vals):>4}")


if __name__ == "__main__":
    main()
