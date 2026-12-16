"""CLI for geo-cluster-dbscan."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import dbscan, hotspot_summary


def build_parser():
    p = argparse.ArgumentParser(
        prog="geo-cluster-dbscan", description="Cluster points with haversine DBSCAN."
    )
    p.add_argument(
        "points",
        nargs="?",
        default="-",
        type=Path,
        help="JSONL {lat, lon} points (demo if omitted)",
    )
    p.add_argument("--eps-m", type=float, default=1000)
    p.add_argument("--min-samples", type=int, default=3)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if str(args.points) == "-":
            points = [(48.85, 2.35), (48.851, 2.351), (48.849, 2.349), (51.5, -0.12)]
        else:
            rows = [
                json.loads(line)
                for line in args.points.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            points = [(r["lat"], r["lon"]) for r in rows]
        result = dbscan(points, eps_m=args.eps_m, min_samples=args.min_samples)
        hotspots = hotspot_summary(points, result["labels"])
        payload = {"labels": result["labels"], "noise": result["noise"], "hotspots": hotspots}
        print(
            json.dumps(payload, indent=2)
            if args.json
            else f"clusters={result['cluster_count']} noise={result['noise']}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
