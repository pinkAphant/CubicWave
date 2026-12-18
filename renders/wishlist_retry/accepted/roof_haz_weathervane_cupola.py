"""Industrial gray and safety yellow rooftop weathervane cupola."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
DARK = ("steel", "#2A2E33")


def build():
    parts = []
    # Octagonal base curb seated at z=0
    with s3d.facets(8):
        curb = s3d.at(s3d.material(s3d.cylinder("cupola_base_curb", 900, 120), *GRAY), z=0)
        parts.append(curb)

    # 4 corner support columns (z=120..620)
    for i, (cx, cy) in enumerate([(-280, -280), (280, -280), (-280, 280), (280, 280)]):
        col = s3d.at(s3d.material(s3d.box(f"cupola_col_{i}", 80, 80, 500), *YELLOW), x=cx, y=cy, z=120)
        parts.append(col)

    # Louvered vent drum (z=620..920)
    drum = s3d.at(s3d.material(s3d.box("cupola_vent_drum", 640, 640, 300), *DARK), z=620)
    parts.append(drum)

    # Octagonal roof cap (z=920..1280)
    with s3d.facets(8):
        roof = s3d.at(s3d.material(s3d.cone("cupola_roof_cap", 900, 360, d2=120), *YELLOW), z=920)
        parts.append(roof)

    # Vertical mast + directional N/S/E/W crossbars + arrow (z=1280..1850)
    with s3d.facets(8):
        mast = s3d.at(s3d.material(s3d.cylinder("weathervane_mast", 44, 570), *DARK), z=1280)
        parts.append(mast)

    cross_ns = s3d.at(s3d.material(s3d.box("weathervane_cross_ns", 40, 760, 40), *DARK), z=1560)
    cross_ew = s3d.at(s3d.material(s3d.box("weathervane_cross_ew", 760, 40, 40), *DARK), z=1560)
    arrow_shaft = s3d.at(s3d.material(s3d.box("weathervane_arrow", 900, 24, 24), *YELLOW), z=1740)
    arrow_head = s3d.at(s3d.material(s3d.wedge("weathervane_arrowhead", 140, 120, 120), *YELLOW), x=420, z=1730)
    parts.extend([cross_ns, cross_ew, arrow_shaft, arrow_head])

    return s3d.assembly("roof_haz_weathervane_cupola", *parts)
