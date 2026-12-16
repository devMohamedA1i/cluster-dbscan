# geo-cluster-dbscan

Haversine DBSCAN spatial clustering for grouping nearby POIs and detecting hotspots (core/border/noise). A Python package for geospatial geometry, spatial indexing, and routing that runs locally, with a test suite designed to pass completely offline.

## Problem

Density hotspots in POI streams need metres-based neighborhoods, not grid guessing. This DBSCAN clusters by great-circle epsilon with deterministic expansion.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Cluster demo points:

```bash
geo-cluster-dbscan --eps-m 500 --min-samples 3 --json
```

3. Cluster a points file:

```bash
geo-cluster-dbscan pois.jsonl --eps-m 1000
```

## Architecture

Neighborhoods precompute by haversine distance (O(n²), fine for offline batches). Expansion is breadth-first from core points; noise is index −1. Hotspot summaries report centroids and member lists.

## Usage

```python
from geo_cluster_dbscan import dbscan

result = dbscan(points, eps_m=500, min_samples=3)
print(result["clusters"])
```

CLI flags: positional `points` (or `-` for demo), `--eps-m`, `--min-samples`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
