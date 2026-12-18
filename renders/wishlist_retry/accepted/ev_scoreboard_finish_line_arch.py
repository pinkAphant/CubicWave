"""Stylized low-poly inflatable marathon finish-line gantry with race timer."""
import sand3d as s3d

BLUE = ("painted_metal", "#265898")
WHITE = ("painted_metal", "#F4F6F8")
RED = ("light", "#FF3828")
DARK = ("painted_metal", "#1E2228")


def build():
    parts = []
    with s3d.facets(10):
        for side, sx in [("left", -1320), ("right", 1320)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gantry_foot_{side}", 340, 120), *BLUE), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gantry_pillar_{side}", 220, 2680), *BLUE), x=sx, z=120))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pillar_cap_{side}", 240), *WHITE), x=sx, z=2710))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finish_crossbeam", 260, 2860), *BLUE), x=-1430, z=2820, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("timer_housing", 760, 180, 320), *DARK), y=-140, z=2380))
    parts.append(s3d.at(s3d.material(s3d.box("timer_display", 640, 24, 200), *RED), y=-236, z=2440))
    parts.append(s3d.at(s3d.material(s3d.box("finish_banner", 2400, 32, 260), *WHITE), y=-130, z=2520))
    return s3d.assembly("ev_scoreboard_finish_line_arch", *parts)
