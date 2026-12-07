"""Rolling 5-caster chrome hospital IV drip stand."""
import math
import sand3d as s3d

STEEL = ("brushed_steel", "#BCC4CC")
CHROME = ("chrome", "#DCE2E8")
RUBBER = ("rubber", "#22252A")
GLASS = ("glass", "#D8F2F6")


def build():
    parts = []

    with s3d.facets(10):
        hub = s3d.at(
            s3d.material(s3d.cylinder("base_center_hub", 72, 48), *STEEL),
            z=44,
        )
        lower_mast = s3d.at(
            s3d.material(s3d.cylinder("lower_chrome_mast", 32, 1080), *CHROME),
            z=80,
        )
        collar = s3d.at(
            s3d.material(s3d.cylinder("height_lock_collar", 44, 48), *RUBBER),
            z=1140,
        )
        upper_mast = s3d.at(
            s3d.material(s3d.cylinder("upper_chrome_mast", 22, 810), *CHROME),
            z=1170,
        )
        parts.extend([hub, lower_mast, collar, upper_mast])

    # Weighted 5-star base with 5 black rubber casters (540 x 540 footprint)
    with s3d.facets(8):
        for i in range(5):
            deg = 18 + i * 72
            rad = math.radians(deg)
            r_leg = 290 if i == 3 else 263
            cx = round(r_leg * math.cos(rad))
            cy = round(r_leg * math.sin(rad))
            caster = s3d.at(
                s3d.material(s3d.cylinder(f"caster_wheel_{i}", 40, 42), *RUBBER),
                x=cx,
                y=cy,
                z=0,
            )
            leg = s3d.at(
                s3d.material(s3d.box(f"star_leg_{i}", r_leg - 30, 28, 24), *STEEL),
                x=round((r_leg * 0.5 + 15) * math.cos(rad)),
                y=round((r_leg * 0.5 + 15) * math.sin(rad)),
                z=38,
                rz=deg,
            )
            parts.extend([caster, leg])

    # Top twin curved ram-horn hooks & translucent saline IV fluid pillow bag
    for side, sx in (("l", -1), ("r", 1)):
        hook_arm = s3d.at(
            s3d.material(s3d.box(f"iv_hook_arm_{side}", 140, 14, 14), *CHROME),
            x=sx * 70,
            y=0,
            z=1944,
            ry=-sx * 18,
        )
        hook_tip = s3d.at(
            s3d.material(s3d.box(f"iv_hook_tip_{side}", 14, 14, 42), *CHROME),
            x=sx * 134,
            y=0,
            z=1934,
        )
        parts.extend([hook_arm, hook_tip])

    saline_bag = s3d.at(
        s3d.material(s3d.box("saline_iv_bag", 96, 36, 176), *GLASS),
        x=134,
        y=0,
        z=1766,
    )
    parts.append(saline_bag)

    return s3d.assembly("clinic_iv_drip_stand", *parts)
