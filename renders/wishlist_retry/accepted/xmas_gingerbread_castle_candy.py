"""Metric 320x280x360 mm multi-turret frosted gingerbread candy castle."""
import sand3d as s3d

BISCUIT = ("oak", "#9e6234")
TOWER = ("oak", "#a66838")
SNOW = ("snow", "#faf7f2")
PINK = ("plastic", "#ec4899")
GREEN = ("plastic", "#2e9e4b")


def build():
    parts = []
    # Frosted snow base (320x280x20)
    parts.append(s3d.at(s3d.material(s3d.box("snow_courtyard_base", 320, 280, 20), *SNOW), z=0))

    # Main gingerbread keep (180x140x180)
    parts.append(s3d.at(s3d.material(s3d.box("gingerbread_keep", 180, 140, 180), *BISCUIT), z=20))

    # 4 corner cylindrical towers (d=76, h=240) + icing roofs + gumdrop finials (total z=360)
    with s3d.facets(8):
        for i, (tx, ty) in enumerate(((-122, -82), (122, -82), (-122, 82), (122, 82))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"corner_tower_{i}", 76, 240), *TOWER), x=tx, y=ty, z=20))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tower_roof_{i}", 84, 60, d2=16), *SNOW), x=tx, y=ty, z=260))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"gumdrop_finial_{i}", 40), *GREEN), x=tx, y=ty, z=320))

    # Pink wafer drawbridge (120x50x16)
    parts.append(s3d.at(s3d.material(s3d.box("wafer_drawbridge", 120, 50, 16), *PINK), y=-95, z=20))

    # Snow icing battlements on keep roof
    for i, bx in enumerate((-60, 0, 60)):
        parts.append(s3d.at(s3d.material(s3d.box(f"icing_battlement_{i}", 36, 24, 32), *SNOW), x=bx, y=-58, z=200))

    return s3d.assembly("xmas_gingerbread_castle_candy", *parts)
