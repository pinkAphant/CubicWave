"""Hand-Cranked Brass Centrifuge 460x460x520 mm seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2C3038")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D8F4FF")


def build():
    parts = []
    with s3d.facets(10):
        base = s3d.chamfer(s3d.box("centrifuge_baseplate", 460, 460, 40), 8)
        parts.append(s3d.material(s3d.at(base, z=0), *STEEL))
        housing = s3d.chamfer(s3d.box("gear_housing", 320, 320, 220), 12)
        parts.append(s3d.material(s3d.at(housing, z=40), *BRASS))
        # Side hand crank
        with s3d.facets(8):
            crank_arm = s3d.at(s3d.cylinder("crank_arm", 24, 120), x=160, z=150, ry=90)
            crank_grip = s3d.at(s3d.cylinder("crank_grip", 40, 90), x=230, z=150, ry=90)
            parts.append(s3d.material(crank_arm, *STEEL))
            parts.append(s3d.material(crank_grip, *BRASS))
        # Four-arm rotor holding tilted glass sample tubes
        with s3d.facets(10):
            rotor_hub = s3d.at(s3d.cylinder("rotor_hub", 120, 60), z=260)
            parts.append(s3d.material(rotor_hub, *BRASS))
            for i in range(4):
                arm = s3d.at(s3d.box(f"rotor_arm_{i}", 180, 24, 20), x=90, z=280, rz=i * 90)
                tube = s3d.at(s3d.cylinder(f"sample_tube_{i}", 44, 140), x=170, z=290, ry=20)
                parts.append(s3d.material(arm, *BRASS))
                parts.append(s3d.material(tube, *GLASS))
    return s3d.assembly("alchemy_brass_centrifuge", *parts)
