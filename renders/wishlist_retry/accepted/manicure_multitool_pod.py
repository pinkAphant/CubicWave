"""4-in-1 folding pocket manicure multi-tool in brushed_steel casing."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8F97A2")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Folded brushed-steel pocket casing seated flush at z=0
    casing = s3d.at(s3d.material(s3d.box("pocket_casing", 26, 92, 14), *STEEL), z=0)
    parts.append(casing)

    # Fanned-out nail file blade extending along +Y
    file_blade = s3d.at(
        s3d.material(s3d.box("nail_file_blade", 22, 34, 4), *CHROME),
        y=60,
        z=2,
    )
    parts.append(file_blade)

    # Mini scissors blades extending along -Y
    for i, sx in enumerate((-6, 6)):
        blade = s3d.at(
            s3d.material(s3d.box(f"scissor_blade_{i}", 6, 36, 4), *CHROME),
            x=sx,
            y=-60,
            z=2,
        )
        parts.append(blade)

    # Ear-pick blade extending along +X
    ear_pick = s3d.at(
        s3d.material(s3d.box("ear_pick_blade", 24, 10, 4), *CHROME),
        x=22,
        y=18,
        z=2,
    )
    parts.append(ear_pick)

    return s3d.assembly("manicure_multitool_pod", *parts)
