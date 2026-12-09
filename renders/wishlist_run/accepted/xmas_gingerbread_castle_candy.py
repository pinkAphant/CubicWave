"""Multi-turret frosted gingerbread candy castle."""
import sand3d as s3d

BISCUIT = ("oak", "#9E6234")
TOWER = ("oak", "#A66838")
SNOW = ("snow", "#FAF7F2")
WAFER = ("plastic", "#EC4899")
GUMDROP = ("plastic", "#2E9E4B")


def build():
    parts = []
    # Main keep (160x160x220)
    parts.append(s3d.at(s3d.material(s3d.box("keep_body", 160, 160, 220), *BISCUIT), z=0))
    # 4 cylindrical corner towers (d=76, h=280)
    with s3d.facets(8):
        for tx in (-110, 110):
            for ty in (-100, 100):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tower_{tx}_{ty}", 76, 280), *TOWER), x=tx, y=ty, z=0))
                parts.append(s3d.at(s3d.material(s3d.sphere(f"finial_{tx}_{ty}", 32), *GUMDROP), x=tx, y=ty, z=280))
    # Snow icing battlements on keep
    for bx in (-60, 0, 60):
        for by in (-60, 60):
            parts.append(s3d.at(s3d.material(s3d.box(f"batt_{bx}_{by}", 36, 36, 40), *SNOW), x=bx, y=by, z=220))
    # Pink wafer drawbridge
    parts.append(s3d.at(s3d.material(s3d.box("drawbridge", 110, 80, 16), *WAFER), y=-110, z=0))
    return s3d.assembly("xmas_gingerbread_castle_candy", *parts)
