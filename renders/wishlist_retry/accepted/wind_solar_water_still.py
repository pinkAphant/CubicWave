"""Sloped-glass desert solar water distillation still (1200x900x680mm)."""
import sand3d as s3d

PINE = ("pine", "#886A48")
RUBBER = ("rubber", "#222426")
GLASS = ("glass", "#CDE4EA")
JUG = ("plastic", "#DCD8CC")


def build():
    # Insulated trough box (1200x900x320)
    trough_outer = s3d.at(s3d.material(s3d.box("still_trough_outer", 1200, 900, 320), *PINE), x=0, y=0, z=0)
    trough_cut = s3d.at(s3d.box("trough_cavity", 1100, 800, 260), x=0, y=0, z=80)
    trough = s3d.cut(trough_outer, trough_cut)

    # Rubber-lined water basin inside trough
    basin = s3d.at(s3d.material(s3d.box("water_basin", 1080, 780, 140), *RUBBER), x=0, y=0, z=80)

    # Sloped 25-degree glass condensation pane reaching z=680
    pane = s3d.at(
        s3d.material(s3d.box("glass_pane", 1160, 860, 24), *GLASS),
        x=0,
        y=0,
        z=320,
        rx=-25,
    )

    # Front catch jug seated on trough front lip
    with s3d.facets(10):
        jug = s3d.at(s3d.material(s3d.cylinder("catch_jug", 220, 340), *JUG), x=420, y=-280, z=320)

    return s3d.assembly("wind_solar_water_still", trough, basin, pane, jug)
