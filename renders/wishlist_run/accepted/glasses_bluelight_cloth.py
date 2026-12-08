"""Clear-frame square blue-light computer glasses atop a folded sky-blue microfiber cloth."""
import sand3d as s3d

CLOTH = ("fabric", "#6CB8E0")
FRAME = ("plastic", "#D8E4EC")
LENS = ("glass", "#E8F4FA")


def build():
    parts = []
    # Folded microfiber cleaning cloth at z=0..14
    cloth_bot = s3d.at(s3d.material(s3d.box("cloth_fold_bottom", 148, 108, 8), *CLOTH), z=0)
    cloth_top = s3d.at(s3d.material(s3d.box("cloth_fold_top", 136, 96, 8), *CLOTH), z=8)
    parts.extend([cloth_bot, cloth_top])

    # Clear-frame square blue-light glasses resting on cloth at z=14..38
    parts.append(s3d.at(s3d.material(s3d.box("lens_left", 48, 10, 34), *LENS), x=-32, y=-12, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("lens_right", 48, 10, 34), *LENS), x=32, y=-12, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("bridge", 20, 10, 12), *FRAME), y=-12, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("rim_top", 124, 10, 10), *FRAME), y=-12, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("temple_left", 10, 108, 10), *FRAME), x=-62, y=36, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("temple_right", 10, 108, 10), *FRAME), x=62, y=36, z=32))

    return s3d.assembly("glasses_bluelight_cloth", *parts)
