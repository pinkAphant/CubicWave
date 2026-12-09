"""Stainless hazmat-suit drying and blower rack with twin air-duct arms."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9AA0A6")
BLUE = ("painted_metal", "#385A78")
RUBBER = ("rubber", "#22252A")

WIDTH = 1200
DEPTH = 620
HEIGHT = 1950


def build():
    parts = []
    # Tubular H-base at z=0..40
    for side, sx in [("left", -1), ("right", 1)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"rack_foot_{side}", 60, DEPTH, 40), *STEEL),
            x=sx * (WIDTH // 2 - 30),
            z=0,
        )
        upright = s3d.at(
            s3d.material(s3d.box(f"rack_upright_{side}", 50, 50, HEIGHT - 40), *STEEL),
            x=sx * (WIDTH // 2 - 30),
            z=40,
        )
        parts.extend([foot, upright])

    crossbar = s3d.at(
        s3d.material(s3d.box("rack_crossbar", WIDTH - 120, 40, 40), *STEEL),
        z=180,
    )
    parts.append(crossbar)

    # Lower heated blower box seated on crossbar at z=220..520
    blower_box = s3d.at(
        s3d.material(s3d.box("heated_blower_box", 520, 320, 300), *BLUE),
        z=220,
    )
    parts.append(blower_box)

    # Twin upright air-duct arms + shoulder hanger bars at z=1950
    for side, sx in [("left", -1), ("right", 1)]:
        duct_arm = s3d.at(
            s3d.material(s3d.box(f"air_duct_arm_{side}", 120, 120, 320), *STEEL),
            x=sx * 320,
            z=HEIGHT - 320,
        )
        hanger_bar = s3d.at(
            s3d.material(s3d.box(f"shoulder_hanger_{side}", 420, 40, 40), *RUBBER),
            x=sx * 210,
            z=HEIGHT - 40,
        )
        parts.extend([duct_arm, hanger_bar])

    return s3d.assembly("hazmat_suit_drying_rack", *parts)
