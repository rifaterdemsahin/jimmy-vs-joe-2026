#!/usr/bin/env python3
"""Download & compile real Natural Earth 50m GeoJSON coastlines, Great Lakes, and US state borders
into a compact SVG vector module: src/mapdata.js ($0, public domain Natural Earth data)."""
import json
import math
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEO = ROOT / "assets" / "geo"
OUT_JS = ROOT / "src" / "mapdata.js"

NE_URLS = {
    "ne_50m_countries.geojson": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson",
    "ne_50m_lakes.geojson": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_lakes.geojson",
    "ne_50m_states.geojson": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_1_states_provinces.geojson",
}

LON_CENTER = -96.5
LAT_CENTER = 39.2
SCALE = 920.0


def merc_y(lat_deg: float) -> float:
    lat = math.radians(max(-80.0, min(80.0, lat_deg)))
    return math.log(math.tan(math.pi / 4.0 + lat / 2.0))


Y_CENTER = merc_y(LAT_CENTER)


def project(lon: float, lat: float):
    x = 565.0 + math.radians(lon - LON_CENTER) * SCALE
    y = 535.0 - (merc_y(lat) - Y_CENTER) * SCALE
    return (x, y)


def point_line_dist(pt, a, b):
    x0, y0 = pt
    x1, y1 = a
    x2, y2 = b
    dx, dy = x2 - x1, y2 - y1
    if dx == 0 and dy == 0:
        return math.hypot(x0 - x1, y0 - y1)
    t = max(0.0, min(1.0, ((x0 - x1) * dx + (y0 - y1) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x0 - (x1 + t * dx), y0 - (y1 + t * dy))


def rdp(pts, eps: float):
    if len(pts) <= 2:
        return pts
    dmax, idx = 0.0, 0
    for i in range(1, len(pts) - 1):
        d = point_line_dist(pts[i], pts[0], pts[-1])
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        return rdp(pts[: idx + 1], eps)[:-1] + rdp(pts[idx:], eps)
    return [pts[0], pts[-1]]


def ring_bbox_intersects(ring, lon_min=-138, lon_max=-50, lat_min=14, lat_max=66):
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    return not (max(xs) < lon_min or min(xs) > lon_max or max(ys) < lat_min or min(ys) > lat_max)


def ring_area_px(px_pts):
    if len(px_pts) < 3:
        return 0.0
    s = 0.0
    for i in range(len(px_pts)):
        x1, y1 = px_pts[i]
        x2, y2 = px_pts[(i + 1) % len(px_pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) * 0.5


def geom_to_svg_path(geom, eps=1.6, min_area=18.0, filter_bbox=True):
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    parts = []
    for poly in polys:
        outer = poly[0]
        if filter_bbox and not ring_bbox_intersects(outer):
            continue
        px = [project(lon, lat) for lon, lat in outer]
        if ring_area_px(px) < min_area:
            continue
        simp = rdp(px, eps)
        if len(simp) >= 3:
            parts.append(" ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(simp)) + " Z")
    return " ".join(parts)


def ensure_geojson():
    GEO.mkdir(parents=True, exist_ok=True)
    for fname, url in NE_URLS.items():
        dest = GEO / fname
        if not dest.exists():
            print(f"Downloading {fname}...")
            urllib.request.urlretrieve(url, str(dest))


def main():
    ensure_geojson()
    countries = json.loads((GEO / "ne_50m_countries.geojson").read_text(encoding="utf-8"))
    lakes = json.loads((GEO / "ne_50m_lakes.geojson").read_text(encoding="utf-8"))
    states = json.loads((GEO / "ne_50m_states.geojson").read_text(encoding="utf-8"))

    country_paths = {}
    caribbean_parts = []
    for feat in countries["features"]:
        props = feat["properties"]
        iso = props.get("ISO_A3") or props.get("ADM0_A3") or ""
        name = props.get("NAME") or ""
        if iso == "CAN" or name == "Canada":
            country_paths["canada"] = geom_to_svg_path(feat["geometry"], eps=1.8, min_area=30.0)
        elif iso == "USA" or name == "United States of America":
            polys = feat["geometry"]["coordinates"] if feat["geometry"]["type"] == "MultiPolygon" else [feat["geometry"]["coordinates"]]
            us_parts = []
            for poly in polys:
                outer = poly[0]
                lons = [p[0] for p in outer]
                lats = [p[1] for p in outer]
                if max(lons) < -126 or min(lats) > 50 or max(lats) < 23:
                    continue
                px = [project(lon, lat) for lon, lat in outer]
                if ring_area_px(px) < 16.0:
                    continue
                simp = rdp(px, 1.5)
                if len(simp) >= 3:
                    us_parts.append(" ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(simp)) + " Z")
            country_paths["us"] = " ".join(us_parts)
        elif iso == "MEX" or name == "Mexico":
            country_paths["mexico"] = geom_to_svg_path(feat["geometry"], eps=1.5, min_area=18.0)
        elif iso in ("CUB", "BHS", "JAM", "HTI", "DOM", "GTM", "BLZ", "HND", "SLV", "NIC"):
            p = geom_to_svg_path(feat["geometry"], eps=1.8, min_area=12.0)
            if p:
                caribbean_parts.append(p)
    country_paths["caribbean"] = " ".join(caribbean_parts)

    great_lakes_names = {
        "Lake Superior", "Lake Michigan", "Lake Huron", "Lake Erie",
        "Lake Ontario", "Lake St. Clair", "Lake Winnipeg", "Great Salt Lake",
    }
    lake_parts = []
    for feat in lakes["features"]:
        nm = feat["properties"].get("name") or feat["properties"].get("NAME") or ""
        if nm in great_lakes_names:
            p = geom_to_svg_path(feat["geometry"], eps=1.1, min_area=10.0, filter_bbox=False)
            if p:
                lake_parts.append(p)
    country_paths["lakes"] = " ".join(lake_parts)

    us_states_all, ca_path, il_path = [], "", ""
    for feat in states["features"]:
        props = feat["properties"]
        if props.get("adm0_a3") != "USA":
            continue
        code = props.get("postal") or ""
        if code in ("AK", "HI"):
            continue
        p = geom_to_svg_path(feat["geometry"], eps=1.4, min_area=12.0, filter_bbox=False)
        if not p:
            continue
        us_states_all.append(p)
        if code == "CA":
            ca_path = p
        elif code == "IL":
            il_path = p

    tracy_xy = project(-121.4252, 37.7397)
    morris_xy = project(-88.4212, 41.3573)

    js = f"""// Compiled Natural Earth 50m Cartographic Vector Map (Contiguous US, Canada, Mexico, Great Lakes, US States)
(function () {{
  window.USMapData = {{
    paths: {{
      canada: {json.dumps(country_paths["canada"])},
      us: {json.dumps(country_paths["us"])},
      mexico: {json.dumps(country_paths["mexico"])},
      caribbean: {json.dumps(country_paths["caribbean"])},
      lakes: {json.dumps(country_paths["lakes"])},
      usStates: {json.dumps(" ".join(us_states_all))},
      california: {json.dumps(ca_path)},
      illinois: {json.dumps(il_path)}
    }},
    pins: {{
      tracy: {{ label: "TRACY, CA", xy: [{tracy_xy[0]:.1f}, {tracy_xy[1]:.1f}] }},
      morris: {{ label: "MORRIS, IL", xy: [{morris_xy[0]:.1f}, {morris_xy[1]:.1f}] }}
    }}
  }};
}})();
"""
    OUT_JS.write_text(js, encoding="utf-8")
    print(f"Compiled {OUT_JS} ({len(js)/1024:.1f} KB)")


if __name__ == "__main__":
    main()
