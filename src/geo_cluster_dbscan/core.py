"""Haversine DBSCAN spatial clustering for POI/hotspot detection."""

from __future__ import annotations

import math
from collections import deque


def haversine_m(lat1, lon1, lat2, lon2):
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    )
    return 2 * 6371008.8 * math.asin(min(1.0, math.sqrt(a)))


def dbscan(points, eps_m=1000, min_samples=3):
    pts = [(float(p[0]), float(p[1])) for p in points or []]
    n = len(pts)
    neighbors = []
    for i in range(n):
        neighbors.append(
            [
                j
                for j in range(n)
                if haversine_m(pts[i][0], pts[i][1], pts[j][0], pts[j][1]) <= eps_m
            ]
        )
    labels = [None] * n
    cluster_id = -1
    for i in range(n):
        if labels[i] is not None:
            continue
        if len(neighbors[i]) < min_samples:
            labels[i] = -1
            continue
        cluster_id += 1
        labels[i] = cluster_id
        queue = deque(neighbors[i])
        while queue:
            j = queue.popleft()
            if labels[j] == -1:
                labels[j] = cluster_id
            if labels[j] is not None:
                continue
            labels[j] = cluster_id
            if len(neighbors[j]) >= min_samples:
                queue.extend(neighbors[j])
    clusters = {}
    for idx, label in enumerate(labels):
        if label >= 0:
            clusters.setdefault(label, []).append(idx)
    noise = [i for i, label in enumerate(labels) if label == -1]
    return {"labels": labels, "clusters": clusters, "noise": noise, "cluster_count": len(clusters)}


def hotspot_summary(points, labels):
    groups = {}
    for idx, label in enumerate(labels or []):
        if label < 0:
            continue
        groups.setdefault(label, []).append(idx)
    hotspots = []
    for label, members in sorted(groups.items()):
        lats = [points[i][0] for i in members]
        lons = [points[i][1] for i in members]
        hotspots.append(
            {
                "cluster": label,
                "count": len(members),
                "centroid": [round(sum(lats) / len(lats), 8), round(sum(lons) / len(lons), 8)],
                "members": members,
            }
        )
    return hotspots
