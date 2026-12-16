import json

from geo_cluster_dbscan import dbscan, hotspot_summary
from geo_cluster_dbscan.cli import main

POINTS = [
    (48.850, 2.350),
    (48.851, 2.351),
    (48.849, 2.349),
    (48.8505, 2.3505),
    (51.507, -0.128),
    (51.508, -0.127),
    (51.506, -0.129),
    (0.0, 0.0),
]


def test_clusters_and_noise():
    result = dbscan(POINTS, eps_m=500, min_samples=3)
    assert result["cluster_count"] == 2
    assert result["noise"] == [7]
    hotspots = hotspot_summary(POINTS, result["labels"])
    assert len(hotspots) == 2
    assert all(h["count"] >= 3 for h in hotspots)


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["hotspots"]
