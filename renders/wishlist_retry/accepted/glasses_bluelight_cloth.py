"""Clear-frame square blue-light computer glasses atop a folded sky-blue microfiber cloth."""
import sand3d as s3d

CLEAR = ("plastic", "#D8E4EC")
SKY = ("fabric", "#6CB8E0")


def build():
    parts = []
    # Folded sky-blue microfiber cleaning cloth at z=0..12
    cloth = s3d.at(s3d.material(s3d.box("microfiber_cloth", 136, 138, 12), *SKY), z=0)
    parts.append(cloth)

    # Clear-frame square blue-light glasses resting on cloth at z=12..38
    parts.append(s3d.at(s3d.material(s3d.box("lens_left", 54, 10, 38), *CLEAR), x=-32, y=-24, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("lens_right", 54, 10, 38), *CLEAR), x=32, y=-24, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("bridge", 14, 10, 12), *CLEAR), x=0, y=-24, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("temple_left", 10, 110, 10), *CLEAR), x=-63, y=26, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("temple_right", 10, 110, 10), *CLEAR), x=63, y=26, z=32))

    return s3d.assembly("glasses_bluelight_cloth", *parts)
