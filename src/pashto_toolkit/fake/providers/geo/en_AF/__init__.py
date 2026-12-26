import math
from decimal import Decimal
from typing import Any, Sequence, Tuple

from .. import Provider as GeoProvider


def inside(lat: float, lon: float, polygon: Sequence[Tuple[float, float]]) -> bool:
    """Ray casting: True when (lat, lon) lies inside ``polygon``."""
    result = False
    j = len(polygon) - 1
    for i, (lat_i, lon_i) in enumerate(polygon):
        lat_j, lon_j = polygon[j]
        if (lat_i > lat) != (lat_j > lat):
            crossing = (lon_j - lon_i) * (lat - lat_i) / (lat_j - lat_i) + lon_i
            if lon < crossing:
                result = not result
        j = i
    return result


def distance_to_edge_km(lat: float, lon: float, polygon: Sequence[Tuple[float, float]]) -> float:
    """Approximate distance in km from (lat, lon) to the nearest edge of ``polygon``.

    Longitude is scaled by cos(latitude), which is accurate to well under 1%
    across Afghanistan's span of latitude.
    """
    k = math.cos(math.radians(lat))
    best = float("inf")
    j = len(polygon) - 1
    for i in range(len(polygon)):
        ay, ax = polygon[j][0], polygon[j][1] * k
        by, bx = polygon[i][0], polygon[i][1] * k
        px, py = lon * k, lat
        dx, dy = bx - ax, by - ay
        t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy or 1.0)
        t = max(0.0, min(1.0, t))
        best = min(best, math.hypot(px - ax - t * dx, py - ay - t * dy))
        j = i
    return best * 111.2


class Provider(GeoProvider):
    """Coordinates inside Afghanistan.

    Points are drawn uniformly from the bounding box and kept only if they
    fall inside ``outline`` and at least ``edge_margin_km`` from its edge.

    The outline follows Natural Earth's admin-0 data, which draws lines of
    de facto administration. In the east and south that line is the Durand
    Line (in Pashto فرضي کرښه, "the imaginary line"), which Afghanistan has
    never recognised; the outline is used only to
    keep generated points within the area Afghanistan administers, and makes
    no claim about where the country ends.

    The outline is simplified, and Natural Earth's detailed 1:10m line lies at
    most 5.9 km inside it, so the 7 km margin keeps every point within the
    detailed outline too (checked in paper/experiments/run_all.py, E5).
    """

    #: Minimum distance, in km, between a generated point and the outline.
    edge_margin_km = 7.0

    #: Outline of Afghanistan as (latitude, longitude) vertices, simplified
    #: from Natural Earth's 1:50m admin-0 data (public domain).
    outline = (
        (37.348, 66.522), (37.371, 66.828), (37.335, 67.069), (37.235, 67.196),
        (37.210, 67.320), (37.267, 67.517), (37.227, 67.700), (37.064, 67.834),
        (36.950, 68.068), (37.013, 68.261), (37.138, 68.387), (37.334, 68.912),
        (37.117, 69.304), (37.208, 69.414), (37.399, 69.399), (37.553, 69.492),
        (37.610, 69.821), (37.547, 70.045), (37.582, 70.189), (37.664, 70.251),
        (37.924, 70.215), (38.075, 70.418), (38.334, 70.616), (38.456, 70.879),
        (38.307, 71.256), (38.170, 71.333), (37.918, 71.279), (37.910, 71.582),
        (37.128, 71.433), (36.845, 71.531), (36.697, 71.666), (36.694, 71.802),
        (36.983, 72.359), (37.029, 72.657), (37.173, 72.757), (37.268, 72.896),
        (37.462, 73.383), (37.419, 73.721), (37.329, 73.717), (37.262, 73.628),
        (37.239, 73.654), (37.329, 74.167), (37.415, 74.260), (37.419, 74.349),
        (37.394, 74.659), (37.232, 74.891), (37.291, 74.727), (37.158, 74.372),
        (37.022, 74.541), (36.826, 74.039), (36.888, 73.769), (36.830, 72.623),
        (36.701, 72.157), (36.432, 71.773), (36.436, 71.621), (36.378, 71.546),
        (36.042, 71.185), (35.834, 71.428), (35.547, 71.572), (35.408, 71.601),
        (35.289, 71.546), (35.183, 71.621), (34.967, 71.455), (34.868, 71.294),
        (34.530, 70.966), (34.369, 71.096), (34.050, 71.052), (33.952, 70.654),
        (33.961, 70.326), (34.052, 69.995), (34.007, 69.890), (33.898, 69.868),
        (33.621, 70.134), (33.369, 70.284), (33.289, 70.261), (33.112, 69.920),
        (33.064, 69.568), (33.020, 69.502), (32.764, 69.405), (32.683, 69.405),
        (32.434, 69.241), (31.937, 69.279), (31.667, 68.973), (31.646, 68.782),
        (31.803, 68.598), (31.754, 68.443), (31.803, 68.161), (31.678, 68.017),
        (31.506, 67.578), (31.344, 67.738), (31.218, 67.287), (31.306, 66.924),
        (31.195, 66.731), (30.997, 66.567), (30.912, 66.397), (30.608, 66.287),
        (30.321, 66.305), (30.110, 66.238), (29.969, 66.313), (29.836, 66.177),
        (29.559, 65.096), (29.544, 64.394), (29.392, 64.099), (29.498, 63.568),
        (29.408, 62.477), (29.859, 60.843), (30.832, 61.784), (30.913, 61.811),
        (31.285, 61.755), (31.382, 61.660), (31.495, 60.821), (31.877, 60.788),
        (32.249, 60.829), (33.059, 60.562), (33.138, 60.561), (33.505, 60.917),
        (33.639, 60.511), (34.095, 60.486), (34.307, 60.643), (34.319, 60.889),
        (34.518, 60.726), (34.654, 60.951), (34.856, 61.080), (35.094, 61.150),
        (35.272, 61.100), (35.312, 61.189), (35.514, 61.279), (35.620, 61.262),
        (35.629, 61.345), (35.432, 61.621), (35.444, 61.984), (35.290, 62.213),
        (35.171, 62.308), (35.251, 62.463), (35.255, 62.688), (35.446, 63.057),
        (35.678, 63.170), (35.846, 63.130), (36.012, 64.010), (36.113, 64.092),
        (36.341, 64.511), (37.132, 64.816), (37.238, 65.090), (37.251, 65.555),
        (37.468, 65.641), (37.569, 65.765), (37.415, 66.108),
    )

    def _local_point(self) -> Tuple[Decimal, Decimal]:
        lats = [lat for lat, _ in self.outline]
        lons = [lon for _, lon in self.outline]
        lat_lo, lat_hi = int(min(lats) * 1_000_000), int(max(lats) * 1_000_000)
        lon_lo, lon_hi = int(min(lons) * 1_000_000), int(max(lons) * 1_000_000)
        while True:
            lat = self.random_int(lat_lo, lat_hi)
            lon = self.random_int(lon_lo, lon_hi)
            y, x = lat / 1_000_000, lon / 1_000_000
            if inside(y, x, self.outline) and distance_to_edge_km(y, x, self.outline) >= self.edge_margin_km:
                return Decimal(lat).scaleb(-6), Decimal(lon).scaleb(-6)

    def local_latlng(self, *args: Any, **kwargs: Any) -> Tuple[str, str]:
        """A (latitude, longitude) pair inside Afghanistan, as strings."""
        lat, lon = self._local_point()
        return str(lat), str(lon)

    def local_latitude(self) -> Decimal:
        return self._local_point()[0]

    def local_longitude(self) -> Decimal:
        return self._local_point()[1]
