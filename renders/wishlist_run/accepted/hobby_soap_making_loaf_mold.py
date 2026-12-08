"""Wooden loaf soap mold with silicone liner and three sliced artisan soap bars."""
import sand3d as s3d

PINE = ("pine", "#C6935A")
RUBBER = ("rubber", "#9B59B6")
SOAP_PINK = ("ceramic", "#F28AB2")
SOAP_CREAM = ("ceramic", "#F6F2E8")


def build():
    parts = []
    # Wooden loaf mold (280 x 110 x 95)
    bot = s3d.at(s3d.material(s3d.box("mold_bottom", 280, 110, 12), *PINE), z=0)
    side_l = s3d.at(s3d.material(s3d.box("mold_side_l", 14, 110, 83), *PINE), x=-133, z=12)
    side_r = s3d.at(s3d.material(s3d.box("mold_side_r", 14, 110, 83), *PINE), x=133, z=12)
    front = s3d.at(s3d.material(s3d.box("mold_front", 252, 14, 83), *PINE), y=-48, z=12)
    back = s3d.at(s3d.material(s3d.box("mold_back", 252, 14, 83), *PINE), y=48, z=12)
    parts.extend([bot, side_l, side_r, front, back])

    # Silicone liner
    liner = s3d.at(s3d.material(s3d.box("silicone_liner", 250, 80, 68), *RUBBER), z=12)
    parts.append(liner)

    # Three sliced artisan soap bars resting on top
    for i, sx in enumerate([-84, 0, 84]):
        bar = s3d.at(
            s3d.material(s3d.box(f"soap_bar_{i}", 72, 72, 24), *(SOAP_PINK if i % 2 == 0 else SOAP_CREAM)),
            x=sx,
            z=80,
        )
        parts.append(bar)

    return s3d.assembly("hobby_soap_making_loaf_mold", *parts)
