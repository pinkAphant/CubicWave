"""Half-stack guitar amplifier rig with 4x12 speaker cabinet and tube head."""
import sand3d as s3d

LEATHER = ("leather", "#1E2024")
RUBBER = ("rubber", "#2C3036")
METAL = ("painted_metal", "#23262C")
CHROME = ("chrome", "#D4DCE2")
RED = ("light", "#FF4242")


def build():
    parts = []
    # Slanted 4x12 speaker cabinet (740 x 360 x 760)
    cab_outer = s3d.at(s3d.material(s3d.box("cab_shell", 740, 360, 760), *LEATHER), z=0)
    cab_cav = s3d.at(s3d.box("cab_cavity", 680, 320, 700), z=30)
    cab = s3d.cut(cab_outer, cab_cav)
    parts.append(cab)

    # 4 visible rubber speaker cones behind grill frame
    with s3d.facets(8):
        for sx in (-165, 165):
            for sz in (200, 540):
                cone = s3d.at(
                    s3d.material(s3d.cylinder(f"spk_{sx}_{sz}", 240, 24), *RUBBER),
                    x=sx,
                    y=-168,
                    z=sz,
                    rx=90,
                )
                parts.append(cone)

    # Chrome corner protectors on cabinet
    for cx in (-356, 356):
        for cz in (14, 732):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"corner_{cx}_{cz}", 28, 28, 28), *CHROME), x=cx, y=-166, z=cz)
            )

    # Tube amp head (740 x 340 x 360) seated on cabinet at z=760
    head_outer = s3d.at(s3d.material(s3d.box("head_shell", 740, 340, 360), *METAL), z=760)
    head_cav = s3d.at(s3d.box("head_cavity", 680, 300, 300), z=790)
    head = s3d.cut(head_outer, head_cav)
    parts.append(head)

    # Chrome control panel strip + red power jewel
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 660, 20, 64), *CHROME), y=-174, z=1040))
    with s3d.facets(8):
        jewel = s3d.at(s3d.material(s3d.cylinder("power_jewel", 24, 16), *RED), x=-280, y=-176, z=1060, rx=90)
        parts.append(jewel)

    return s3d.assembly("hobby_amp_head_4x12_cab_stack", *parts)
