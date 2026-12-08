"""4-in-1 folding pocket manicure multi-tool in brushed_steel casing."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8F97A2")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Main brushed_steel casing (26 x 92 x 14 at z=0)
    casing = s3d.at(s3d.material(s3d.box("multitool_casing", 26, 92, 14), *STEEL), z=0)
    parts.append(casing)

    # Fanned-out nail file blade (top)
    file_blade = s3d.at(
        s3d.material(s3d.box("nail_file_blade", 22, 48, 10), *CHROME),
        y=24,
        z=12,
    )
    parts.append(file_blade)

    # Mini scissors blades (left & right)
    for side, sx in [("left", -1), ("right", 1)]:
        blade = s3d.at(
            s3d.material(s3d.box(f"scissor_blade_{side}", 10, 42, 10), *CHROME),
            x=sx * 8,
            y=22,
            z=12,
            rz=sx * 10,
        )
        parts.append(blade)

    # Ear-pick blade (bottom)
    ear_pick = s3d.at(
        s3d.material(s3d.box("ear_pick_blade", 14, 34, 10), *CHROME),
        y=-26,
        z=12,
    )
    parts.append(ear_pick)

    return s3d.assembly("manicure_multitool_pod", *parts)
