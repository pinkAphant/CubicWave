"""Compact black stamped-steel trunk scissor car jack with central lead screw and saddle (440x115x295 mm)."""
import sand3d as s3d

BLACK = ("painted_metal", "#282B30")
STEEL = ("steel", "#8C9298")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base_foot", 165, 110, 16), *BLACK))
    # Diamond scissor arms
    parts.append(s3d.at(s3d.material(s3d.box("arm_bl", 185, 58, 28), *BLACK), x=-92, z=78, ry=36))
    parts.append(s3d.at(s3d.material(s3d.box("arm_br", 185, 58, 28), *BLACK), x=92, z=78, ry=-36))
    parts.append(s3d.at(s3d.material(s3d.box("arm_tl", 185, 58, 28), *BLACK), x=-92, z=198, ry=-36))
    parts.append(s3d.at(s3d.material(s3d.box("arm_tr", 185, 58, 28), *BLACK), x=92, z=198, ry=36))
    # Central threaded lead screw + crank eye
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lead_screw", 20, 420), *STEEL), x=-210, z=148, ry=90))
        parts.append(s3d.at(s3d.material(s3d.torus("crank_eye", 46, 12), *STEEL), x=215, z=148, rx=90))
    # Top pinch-weld saddle
    parts.append(s3d.at(s3d.material(s3d.box("top_saddle", 125, 68, 28), *BLACK), z=266))
    asm = s3d.assembly("garage_jack_scissor_trunk", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
