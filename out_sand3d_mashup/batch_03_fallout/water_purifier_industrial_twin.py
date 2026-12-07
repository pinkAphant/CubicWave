"""Project Purity twin-tank industrial water purifier skid (1960x1180x2140mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#4B5D68")
TRIM = ("painted_metal", "#D6A828")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#48E4FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1960, 1180, 140), *STEEL), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_l", 680, 1720), *MAIN), x=-490, z=140))
        parts.append(s3d.at(s3d.material(s3d.dome("tank_l_cap", 680, 260), *TRIM), x=-490, z=1860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_r", 680, 1720), *MAIN), x=490, z=140))
        parts.append(s3d.at(s3d.material(s3d.dome("tank_r_cap", 680, 260), *TRIM), x=490, z=1860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bridge_pipe", 110, 980), *COPPER), x=-490, z=1680, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("sight_glass", 120, 48, 520), *WATER), x=-490, y=-340, z=720))
    return s3d.assembly("water_purifier_industrial_twin", *parts)
