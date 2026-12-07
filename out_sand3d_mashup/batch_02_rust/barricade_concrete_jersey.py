"""Heavy cast concrete highway jersey barrier with yellow hazard stripes 2200x720x1060 mm."""
import sand3d as s3d

CONCRETE = ("concrete", "#7E8082")
STRIPE = ("painted_metal", "#D6A428")
DARK = ("rock", "#606264")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_foot", 2200, 720, 280), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mid_slope", 2200, 480, 380), *CONCRETE), z=280))
    parts.append(s3d.at(s3d.material(s3d.box("upper_stem", 2200, 280, 400), *CONCRETE), z=660))
    for sx in (-740, 0, 740):
        parts.append(s3d.at(s3d.material(s3d.box(f"hazard_{sx}", 240, 296, 140), *STRIPE), x=sx, z=840))
    return s3d.assembly("barricade_concrete_jersey", *parts)
