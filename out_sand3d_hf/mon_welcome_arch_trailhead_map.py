"""Park trailhead timber welcome arch with side trail-map kiosk (3600x900x3100 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5E3A20")
PINE = ("pine", "#B98A4E")
GLASS = ("glass", "#AFD8E8")
MAP = ("painted_metal", "#3F6B3A")
STEEL = ("steel", "#9AA0A6")


def build():
    parts = []
    posts = [s3d.chamfer(s3d.at(s3d.box("walnut_post", 180, 180, 2550), x=px, z=0), 8)
             for px in (-1500, 700, 1700)]
    parts += [s3d.material(p, *WALNUT) for p in posts]

    beam = s3d.at(s3d.box("arch_beam", 2400, 160, 140), x=-400, z=2400)
    parts.append(s3d.material(beam, *PINE))

    roof = s3d.extrude("gable_roof", s3d.poly([(0, -450), (0, 450), (520, 0)]), 2700)
    roof = s3d.at(roof, x=950, z=2540, ry=-90)
    parts.append(s3d.material(roof, *PINE))
    ridge = s3d.at(s3d.box("roof_ridge_cap", 3600, 120, 60), x=0, z=3040)
    parts.append(s3d.material(ridge, *WALNUT))

    frame = s3d.join(
        s3d.at(s3d.box("map_frame", 1000, 100, 70), x=1200, z=1960),
        s3d.at(s3d.box("map_frame", 1000, 100, 70), x=1200, z=900),
        s3d.at(s3d.box("map_frame_side", 70, 100, 990), x=810, z=970),
        s3d.at(s3d.box("map_frame_side", 70, 100, 990), x=1590, z=970),
    )
    parts.append(s3d.material(frame, *WALNUT))
    panel = s3d.at(s3d.box("map_screen_panel", 840, 20, 1120), x=1200, y=38, z=905)
    parts.append(s3d.material(panel, *MAP))
    pane = s3d.at(s3d.box("map_glass_pane", 840, 12, 1120), x=1200, y=-42, z=905)
    parts.append(s3d.material(pane, *GLASS))
    bolts = [s3d.at(s3d.cylinder("map_bolt", 30, 24), x=bx, y=-40, z=1985, rx=90)
             for bx in (820, 1580)]
    parts.append(s3d.material(s3d.join(bolts[0], bolts[1]), *STEEL))

    return s3d.assembly("mon_welcome_arch_trailhead_map", *parts)
