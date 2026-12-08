"""Stylized low-poly 4-tread diamond-plate stage access stair with twin handrails."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
ALU = ("aluminium", "#C8D0D8")

W, D, H = 1250, 1550, 1200


def build():
    parts = []
    # 4 diamond-plate treads (300 mm rise each, 300 mm going)
    for i in range(4):
        tread = s3d.at(
            s3d.material(s3d.box(f"stage_tread_{i}", W, 320, 40), *STEEL),
            y=-525 + i * 320,
            z=260 + i * 300,
        )
        parts.append(tread)

    # Twin side stringer plates connecting treads to floor
    for sx in (-600, 600):
        stringer = s3d.at(
            s3d.material(s3d.box(f"stage_stringer_{sx}", 50, 1400, 120), *STEEL),
            x=sx,
            y=0,
            z=0,
        )
        parts.append(stringer)

    # Twin tubular aluminium safety handrails
    with s3d.facets(8):
        for sx in (-580, 580):
            post_f = s3d.at(
                s3d.material(s3d.cylinder(f"rail_post_f_{sx}", 40, 900), *ALU),
                x=sx,
                y=-525,
                z=300,
            )
            post_b = s3d.at(
                s3d.material(s3d.cylinder(f"rail_post_b_{sx}", 40, 900), *ALU),
                x=sx,
                y=525,
                z=1200,
            )
            rail = s3d.at(
                s3d.material(s3d.cylinder(f"handrail_{sx}", 44, 1500), *ALU),
                x=sx,
                y=750,
                z=1178,
                rx=90,
            )
            parts.extend([post_f, post_b, rail])

    return s3d.assembly("ev_crowd_barricade_stage_access_stair", *parts)
