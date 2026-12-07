"""Bare 15-inch rusted stamped-steel car rim with beaded flanges and vent slots (410x410x185 mm)."""
import sand3d as s3d

RUST = ("steel", "#7D482C")
DARK_RUST = ("steel", "#4F3223")


def build():
    parts = []
    with s3d.facets(24):
        parts.append(s3d.at(s3d.material(s3d.tube("rim_drum", 385, 360, 185), *RUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("bead_bot", 392, 18), *DARK_RUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("bead_top", 392, 18), *DARK_RUST), z=167))
        dish = s3d.at(s3d.material(s3d.cylinder("center_dish", 364, 24), *RUST), z=115)
        cuts = [s3d.at(s3d.cylinder("hub_hole", 68, 50), z=105)]
        for ang in range(0, 360, 60):
            cuts.append(s3d.at(s3d.cylinder(f"vent_{ang}", 46, 50), x=125, z=105, rz=ang))
        parts.append(s3d.cut(dish, *cuts))
    asm = s3d.assembly("spare_wheel_bare_rusted_rim", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
