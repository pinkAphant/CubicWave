"""Engraved chrome hinged metal cigarette case open at 60 degrees."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
BRASS = ("brass", "#D8A84E")
FABRIC = ("fabric", "#F4F0E6")


def build():
    parts = []
    # Lower case body (86 x 14 x 12 at z=0)
    lower = s3d.at(s3d.material(s3d.box("case_lower_body", 86, 14, 12), *CHROME), z=0)
    parts.append(lower)

    # Upper lid hinged at +Y (+Y = -Z, -Y = +Z) rotated open by 60 degrees
    lid = s3d.at(s3d.material(s3d.box("case_upper_lid", 86, 14, 10), *CHROME), y=7, z=12, rx=-60)
    parts.append(lid)

    # Row of 6 fabric cigarettes seated inside lower body
    with s3d.facets(6):
        for i in range(6):
            cx = -30 + i * 12
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cigarette_{i}", 8, 10), *FABRIC), x=cx, y=0, z=12))

    # Brass elastic bar across cigarettes
    parts.append(s3d.at(s3d.material(s3d.box("brass_elastic_bar", 74, 4, 4), *BRASS), y=-4, z=16))

    return s3d.assembly("cig_case_chrome_hinged", *parts)
