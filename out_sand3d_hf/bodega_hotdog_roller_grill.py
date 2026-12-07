"""Countertop convenience-store hotdog roller grill seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CACF")
RED = ("plastic", "#D43830")
AMBER = ("light", "#FF9F1C")
CHROME = ("chrome", "#D8DFE4")
HOTDOG = ("leather", "#A8482B")
GLASS = ("glass", "#E4F2F6")


def build():
    # Control housing (580 x 460 x 160 at y=10, z=0 -> spans y=-220..+240)
    housing = s3d.at(s3d.material(s3d.box("grill_housing", 580, 460, 160), *STEEL), y=10, z=0)
    parts = [housing]

    # Dual red temperature dial knobs and amber power light on -Y front
    with s3d.facets(8):
        for kx in (-160, 160):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"temp_knob_{kx}", 36, 20), *RED),
                    x=kx,
                    y=-218,
                    z=76,
                    rx=90,
                )
            )
    parts.append(s3d.at(s3d.material(s3d.box("power_light", 24, 16, 24), *AMBER), y=-222, z=64))

    # 7 horizontal chrome roller cylinders (d=28, l=480) + 5 hotdog cylinders between rollers
    with s3d.facets(8):
        for i in range(7):
            ry_pos = -140 + i * 50
            rz_pos = 152 + i * 2
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_roller_{i}", 28, 480), *CHROME),
                x=-240,
                y=ry_pos,
                z=rz_pos,
                ry=90,
            )
            parts.append(roller)

        for j in range(5):
            hy_pos = -115 + j * 50
            hz_pos = 160 + j * 2
            dog = s3d.at(
                s3d.material(s3d.cylinder(f"hotdog_{j}", 26, 180), *HOTDOG),
                x=-90,
                y=hy_pos,
                z=hz_pos,
                ry=90,
            )
            parts.append(dog)

    # Clear glass sneeze guard shield (front, top, and 2 side cheeks -> 480 x 420 mm)
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_front", 556, 12, 248), *GLASS), y=-234, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_top", 556, 430, 12), *GLASS), y=-25, z=408))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_side_l", 12, 420, 248), *GLASS), x=-268, y=-16, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_side_r", 12, 420, 248), *GLASS), x=268, y=-16, z=160))

    return s3d.assembly("bodega_hotdog_roller_grill", *parts)
