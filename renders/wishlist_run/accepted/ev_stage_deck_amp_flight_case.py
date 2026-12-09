"""Stylized low-poly shock-mount guitar-amp road flight case on 4 casters."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#1C1E22")
RUBBER = ("rubber", "#1E2022")
ALUMINIUM = ("aluminium", "#C8D0D8")
STEEL = ("steel", "#2A2E34")

W, D, H = 880, 680, 1120


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 96, 64), *RUBBER),
                    x=sx * 340,
                    y=sy * 240,
                    z=0,
                )
                parts.append(caster)

    # Heavy shock-mount flight case body (z=64..920)
    case_body = s3d.at(
        s3d.material(s3d.box("flight_case_body", W, D, 856), *PAINTED_METAL),
        z=64,
    )
    parts.append(case_body)

    # 8 aluminium ball corners (4 bottom, 4 top)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for bz in (64, 880):
                corner = s3d.at(
                    s3d.material(s3d.box(f"ball_corner_{sx}_{sy}_{bz}", 64, 64, 40), *ALUMINIUM),
                    x=sx * (W // 2 - 32),
                    y=sy * (D // 2 - 32),
                    z=bz,
                )
                parts.append(corner)

    # Front recessed speaker grille + chrome handle bars
    grille = s3d.at(
        s3d.material(s3d.box("speaker_grille", 720, 24, 620), *STEEL),
        y=-D // 2 + 12,
        z=140,
    )
    handle_l = s3d.at(
        s3d.material(s3d.box("handle_l", 36, 48, 180), *ALUMINIUM),
        x=-W // 2 + 18,
        z=420,
    )
    handle_r = s3d.at(
        s3d.material(s3d.box("handle_r", 36, 48, 180), *ALUMINIUM),
        x=W // 2 - 18,
        z=420,
    )
    parts.extend([grille, handle_l, handle_r])

    # Top shock-mount isolation deck (z=920..1120)
    shock_deck = s3d.at(
        s3d.material(s3d.box("shock_mount_deck", W - 40, D - 40, 200), *PAINTED_METAL),
        z=920,
    )
    parts.append(shock_deck)

    return s3d.assembly("ev_stage_deck_amp_flight_case", *parts)
