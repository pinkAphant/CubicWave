"""Sloped-glass desert solar water distillation still."""
import sand3d as s3d

PINE = ("pine", "#886A48")
RUBBER = ("rubber", "#222426")
GLASS = ("glass", "#CDE4EA")
PLASTIC = ("plastic", "#DCD8CC")


def build():
    trough_outer = s3d.at(s3d.material(s3d.box("pine_trough", 1200, 900, 220), *PINE), z=0)
    trough_cav = s3d.at(s3d.box("trough_cavity", 1120, 820, 180), z=60)
    trough = s3d.cut(trough_outer, trough_cav)

    basin = s3d.at(s3d.material(s3d.box("rubber_basin", 1100, 800, 120), *RUBBER), z=60)

    pane = s3d.at(s3d.material(s3d.box("glass_pane", 1160, 860, 24), *GLASS), z=220, rx=25)

    with s3d.facets(10):
        jug = s3d.at(s3d.material(s3d.cylinder("catch_jug", 220, 280), *PLASTIC), x=420, y=-220, z=220)

    return s3d.assembly("wind_solar_water_still", trough, basin, pane, jug)
