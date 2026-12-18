"""Stylized low-poly 4-tread diamond-plate stage access staircase with twin handrails."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
ALUM = ("aluminium", "#C8D0D8")

WIDTH = 1250
DEPTH = 1550
HEIGHT = 1200


def build():
    parts = []
    # 4 diamond-plate treads (1200 mm wide, 1500 mm deep, 1200 mm high)
    for i in range(4):
        tread_h = 300 * (i + 1)
        tread = s3d.at(
            s3d.material(s3d.box(f"stage_tread_{i}", WIDTH, 380, tread_h), *STEEL),
            x=0,
            y=-575 + i * 380,
            z=0,
        )
        parts.append(tread)

    # Twin tubular aluminium safety handrails on outer edges
    with s3d.facets(8):
        for side, sx in [("left", -600), ("right", 600)]:
            for p_idx, (py, pz) in enumerate([(-620, 300), (0, 750), (620, 1200)]):
                post = s3d.at(
                    s3d.material(s3d.cylinder(f"rail_post_{side}_{p_idx}", 36, 420), *ALUM),
                    x=sx,
                    y=py,
                    z=pz,
                )
                parts.append(post)
            rail = s3d.at(
                s3d.material(s3d.cylinder(f"handrail_{side}", 42, 1520), *ALUM),
                x=sx,
                y=-760,
                z=1179,
                rx=-90,
            )
            parts.append(rail)

    return s3d.assembly("ev_crowd_barricade_stage_access_stair", *parts)
