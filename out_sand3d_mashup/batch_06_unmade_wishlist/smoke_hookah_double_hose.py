"""Tall two-hose lounge hookah with dual hose ports and emerald glass base (200x200x610 mm)."""
import sand3d as s3d

GLASS = ("glass", "#1E7A4A")
CHROME = ("chrome", "#D8DEE6")
CLAY = ("ceramic", "#8C3B2B")
HOSE = ("rubber", "#242830")


def build():
    parts = []
    with s3d.facets(12):
        vase_prof = s3d.poly([(0, 0), (84, 0), (96, 82), (48, 175), (36, 235), (0, 235)])
        parts.append(s3d.material(s3d.revolve("double_vase", vase_prof), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_stem", 32, 285), *CHROME), z=235))
        parts.append(s3d.at(s3d.material(s3d.cone("ash_tray", 170, 16, 46), *CHROME), z=475))
        parts.append(s3d.at(s3d.material(s3d.cone("shisha_bowl", 38, 62, 72), *CLAY), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("port_l", 16, 42), *CHROME), x=-22, z=265, ry=-55))
        parts.append(s3d.at(s3d.material(s3d.cylinder("port_r", 16, 42), *CHROME), x=22, z=265, ry=55))
        parts.append(s3d.at(s3d.material(s3d.torus("hose_l", 110, 14), *HOSE), x=-68, z=180, ry=-60))
        parts.append(s3d.at(s3d.material(s3d.torus("hose_r", 110, 14), *HOSE), x=68, z=180, ry=60))
    return s3d.assembly("smoke_hookah_double_hose", *parts)
