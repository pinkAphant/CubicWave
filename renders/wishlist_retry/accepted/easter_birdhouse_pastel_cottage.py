"""Pastel painted wooden spring birdhouse cottage with scalloped roof."""
import sand3d as s3d

MINT = ("oak", "#a7f3d0")
PINK = ("oak", "#f472b6")
LILAC = ("oak", "#c4b5fd")
BIRCH = ("birch", "#f5f0e6")
DARK = ("walnut", "#3b2a20")


def build():
    parts = []
    # Base plinth at z=0
    plinth = s3d.at(s3d.material(s3d.box("cottage_plinth", 180, 160, 16), *BIRCH), z=0)
    parts.append(plinth)

    # Cottage body (z=16..156)
    body = s3d.at(s3d.material(s3d.box("cottage_body", 160, 140, 140), *MINT), z=16)
    entry = s3d.at(s3d.extrude("entry_hole", s3d.polygon(8, 44), 40), y=-50, z=86, rx=90)
    body = s3d.cut(body, entry)
    parts.append(body)

    # Dowel perch under entry hole
    with s3d.facets(8):
        perch = s3d.at(s3d.material(s3d.cylinder("entry_perch", 12, 40), *BIRCH), y=-68, z=60, rx=90)
        parts.append(perch)

    # Mini flowerbox on front
    flowerbox = s3d.at(s3d.material(s3d.box("flowerbox", 110, 28, 24), *LILAC), y=-82, z=16)
    parts.append(flowerbox)
    for i, fx in enumerate((-32, 0, 32)):
        bloom = s3d.at(s3d.material(s3d.box(f"flower_bloom_{i}", 18, 18, 20), *PINK), x=fx, y=-82, z=40)
        parts.append(bloom)

    # Scalloped shingle roof (z=156..290)
    roof_base = s3d.at(s3d.material(s3d.box("roof_base", 210, 180, 18), *PINK), z=156)
    roof_peak = s3d.at(s3d.material(s3d.wedge("roof_peak", 200, 170, 116, top=20), *PINK), z=174)
    parts.extend([roof_base, roof_peak])

    # Scalloped shingle trim along roof eaves
    for i, sx in enumerate((-75, -25, 25, 75)):
        scallop = s3d.at(s3d.material(s3d.box(f"roof_scallop_{i}", 36, 12, 22), *LILAC), x=sx, y=-90, z=156)
        parts.append(scallop)

    return s3d.assembly("easter_birdhouse_pastel_cottage", *parts)
