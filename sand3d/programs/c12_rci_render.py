"""Deterministic schematic SVG plans and axonometrics from exact RCI recipes.

These are source diagrams for plan review, deliberately labeled as such; they are
not substitutes for the shipped-GLB preview and physics gates.
"""
from __future__ import annotations

from html import escape
from pathlib import Path


def _rect(rect, fill, stroke="#333", extra=""):
    x0, y0, x1, y1 = rect
    return f'<rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="{fill}" stroke="{stroke}" {extra}/>'


def plan_svg(recipe):
    w, d = recipe["size_mm"]
    scale = min(760 / w, 760 / d)
    margin = 100
    width, height = w * scale + 2 * margin, d * scale + 2 * margin + 60
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.1f}" height="{height:.1f}" viewBox="0 0 {width:.1f} {height:.1f}">',
             '<rect width="100%" height="100%" fill="#f7f5ef"/>',
             f'<text x="{margin}" y="35" font-family="sans-serif" font-size="22" font-weight="700">{escape(recipe["id"])}</text>',
             f'<text x="{margin}" y="58" font-family="sans-serif" font-size="13">Exact source plan · dimensions in mm · not a GLB render</text>',
             f'<g transform="translate({width/2:.3f},{margin + d*scale/2:.3f}) scale({scale:.6f})">',
             _rect([-w/2, -d/2, w/2, d/2], "#e4e0d7", "#17242b", 'stroke-width="45"')]
    for route in recipe["pedestrian_routes"]:
        parts.append(_rect(route["rect_mm"], "#5ca9d6", "none", 'opacity="0.18"'))
    for route in recipe["vehicle_routes"]:
        clipped = [max(-w/2, route["rect_mm"][0]), max(-d/2, route["rect_mm"][1]),
                   min(w/2, route["rect_mm"][2]), min(d/2, route["rect_mm"][3])]
        if clipped[0] < clipped[2] and clipped[1] < clipped[3]:
            parts.append(_rect(clipped, "#e6a34b", "none", 'opacity="0.22"'))
    for stair in recipe["stairs"]:
        parts.append(_rect(stair["rect_mm"], "#8a6fb8", "#593e80", 'opacity="0.55" stroke-width="18"'))
        parts.append(_rect(stair["landing_rect_mm"], "#75b787", "#386c45", 'opacity="0.6" stroke-width="18"'))
        x0, y0, x1, y1 = stair["rect_mm"]
        for i in range(1, stair["risers"]):
            if stair["direction"] == "y+":
                y = y0 + i * stair["going_mm"]
                parts.append(f'<line x1="{x0}" y1="{-y}" x2="{x1}" y2="{-y}" stroke="#eee" stroke-width="12"/>')
    for wall in recipe["partitions"]:
        if wall["axis"] == "x":
            rect = [wall["center_mm"]-wall["length_mm"]/2, wall["at_mm"]-wall["thickness_mm"]/2,
                    wall["center_mm"]+wall["length_mm"]/2, wall["at_mm"]+wall["thickness_mm"]/2]
        else:
            rect = [wall["at_mm"]-wall["thickness_mm"]/2, wall["center_mm"]-wall["length_mm"]/2,
                    wall["at_mm"]+wall["thickness_mm"]/2, wall["center_mm"]+wall["length_mm"]/2]
        parts.append(_rect(rect, "#4c5154", "none"))
    for item in recipe["furniture"]:
        if item["floor"] == 0:
            color = "#b87c4d" if item["loot"] else "#6d817b"
            parts.append(_rect(item["rect_mm"], color, "#263238", 'opacity="0.82" stroke-width="15"'))
            x0, y0, x1, y1 = item["rect_mm"]
            parts.append(f'<text x="{(x0+x1)/2}" y="{-(y0+y1)/2}" text-anchor="middle" font-family="sans-serif" font-size="150" fill="#fff">{escape(item["kind"])}</text>')
    for edge, wall in recipe["exterior"].items():
        for opening in wall["openings"]:
            if opening["kind"] not in ("door", "rollup"):
                continue
            x, y = opening["center_mm"]
            parts.append(f'<circle cx="{x}" cy="{-y}" r="130" fill="#2c8b62" stroke="#fff" stroke-width="35"/>')
            parts.append(f'<text x="{x+180}" y="{-y-180}" font-family="sans-serif" font-size="150" fill="#174b37">{escape(opening["id"])}</text>')
    parts += ['</g>',
              f'<text x="{margin}" y="{height-25}" font-family="sans-serif" font-size="13">Blue: pedestrian routes · orange: vehicle approach · purple: stair · green circles: articulated access</text>',
              '</svg>']
    return "\n".join(parts)


def _project(point):
    x, y, z = point
    return (0.8660254 * (x - y), 0.5 * (x + y) - z)


def _box_faces(rect, z0, z1, colors):
    x0, y0, x1, y1 = rect
    top = [(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    side_x = [(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)]
    side_y = [(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)]
    return [(top, colors[0]), (side_x, colors[1]), (side_y, colors[2])]


def axonometric_svg(recipe):
    w, d = recipe["size_mm"]
    h = recipe["storeys"] * recipe["storey_height_mm"]
    boxes = [([-w/2,-d/2,w/2,d/2], 0, recipe["foundation_height_mm"], ("#d8d4ca","#aaa69e","#bebaaf"))]
    for item in recipe["furniture"]:
        if item["floor"] == 0:
            z = item["at_mm"][2]
            boxes.append((item["rect_mm"], z, z + item["size_mm"][2],
                          ("#b78555" if item["loot"] else "#79958c", "#725538", "#586f68")))
    projected = []
    for rect, z0, z1, colors in boxes:
        for face, color in _box_faces(rect, z0, z1, colors):
            projected.append((face, color))
    points = [_project(p) for face, _c in projected for p in face]
    roof = [_project(p) for p in [(-w/2,-d/2,h),(w/2,-d/2,h),(w/2,d/2,h),(-w/2,d/2,h)]]
    points += roof
    minx, maxx = min(p[0] for p in points), max(p[0] for p in points)
    miny, maxy = min(p[1] for p in points), max(p[1] for p in points)
    scale = min(760 / (maxx-minx), 650 / (maxy-miny))
    ox, oy = 450 - (minx+maxx)*scale/2, 410 - (miny+maxy)*scale/2
    def coords(face):
        return " ".join(f"{ox+x*scale:.2f},{oy+y*scale:.2f}" for x, y in face)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="820" viewBox="0 0 900 820">',
             '<rect width="100%" height="100%" fill="#f7f5ef"/>',
             f'<text x="55" y="42" font-family="sans-serif" font-size="22" font-weight="700">{escape(recipe["id"])}</text>',
             '<text x="55" y="67" font-family="sans-serif" font-size="13">Schematic source axonometric · ground-floor furniture · not a GLB render</text>']
    for face, color in projected:
        parts.append(f'<polygon points="{coords([_project(p) for p in face])}" fill="{color}" stroke="#35434a" stroke-width="1"/>')
    parts.append(f'<polygon points="{coords(roof)}" fill="none" stroke="#27363e" stroke-width="3" stroke-dasharray="9 6"/>')
    parts += ['<text x="55" y="785" font-family="sans-serif" font-size="13">Dashed outline: exact roof interface. Doors, apertures, and upper floors are detailed in the plan and recipe.</text>', '</svg>']
    return "\n".join(parts)


def write_recipe_renders(recipe, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    stem = f"{recipe['shape_id']}_{recipe['variant']}"
    (directory / f"{stem}_plan.svg").write_text(plan_svg(recipe))
    (directory / f"{stem}_axonometric.svg").write_text(axonometric_svg(recipe))
