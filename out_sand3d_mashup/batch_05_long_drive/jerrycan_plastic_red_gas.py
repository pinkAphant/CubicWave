"""Molded red HDPE 18L unleaded gasoline jug with angled yellow spout (330x210x410 mm)."""
import sand3d as s3d

RED_PLASTIC = ("plastic", "#C42E28")
YEL_NOZZLE = ("plastic", "#E0B62B")
BLACK_CAP = ("plastic", "#232528")


def build():
    parts = []
    base = s3d.chamfer(s3d.material(s3d.box("jug_base", 330, 210, 290), *RED_PLASTIC), 22)
    parts.append(base)
    shoulder = s3d.chamfer(s3d.material(s3d.box("jug_shoulder", 290, 185, 75), *RED_PLASTIC), 18)
    parts.append(s3d.at(shoulder, x=-10, z=270))
    # Molded top handle + rear grip cutout post
    parts.append(s3d.at(s3d.material(s3d.box("top_grip", 160, 42, 32), *RED_PLASTIC), x=-45, z=370))
    parts.append(s3d.at(s3d.material(s3d.box("grip_pillar_f", 34, 42, 48), *RED_PLASTIC), x=20, z=335))
    parts.append(s3d.at(s3d.material(s3d.box("grip_pillar_r", 34, 42, 48), *RED_PLASTIC), x=-110, z=335))
    parts.append(s3d.at(s3d.material(s3d.box("rear_handle", 32, 42, 145), *RED_PLASTIC), x=-168, z=110))
    # Screw collar and angled yellow nozzle
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("collar", 58, 30), *BLACK_CAP), x=105, z=325, ry=25))
        parts.append(s3d.at(s3d.material(s3d.cone("nozzle", 34, 115, d2=20), *YEL_NOZZLE), x=122, z=350, ry=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_cap", 22, 18), *YEL_NOZZLE), x=-135, z=342))
    asm = s3d.assembly("jerrycan_plastic_red_gas", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
