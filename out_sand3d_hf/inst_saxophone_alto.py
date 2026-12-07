"""Gleaming brass alto saxophone cradled in a folding black steel stand."""
import math
import sand3d as s3d

STEEL = ("steel", "#24272B")
RUBBER = ("rubber", "#1B1D20")
BRASS = ("brass", "#E3B748")
PEARL = ("plastic", "#F4F1E8")
MOUTHPIECE = ("plastic", "#22252A")


def build():
    parts = []

    # Folding black steel sax floor stand at z=0 (340 x 320 mm footprint)
    stand_post = s3d.at(
        s3d.material(s3d.box("stand_center_post", 24, 24, 520), *STEEL),
        x=0,
        y=10,
        z=16,
    )
    upper_yoke = s3d.at(
        s3d.material(s3d.box("stand_upper_yoke", 110, 56, 22), *RUBBER),
        x=0,
        y=-2,
        z=524,
    )
    lower_cradle = s3d.at(
        s3d.material(s3d.box("stand_lower_cradle", 110, 80, 22), *RUBBER),
        x=0,
        y=-20,
        z=162,
    )
    parts.extend([stand_post, upper_yoke, lower_cradle])

    with s3d.facets(4):
        for i, (fx, fy) in enumerate(((0, 134), (-155, -80), (155, -80))):
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_{i}", 30, 18), *RUBBER),
                x=fx,
                y=fy,
                z=0,
            )
            leg = s3d.material(
                s3d.loft(
                    f"stand_leg_{i}",
                    s3d.at(s3d.circle(16), x=fx, y=fy, z=12),
                    s3d.at(s3d.circle(16), x=0, y=10, z=110 + i * 5),
                ),
                *STEEL,
            )
            parts.extend([foot, leg])

    # Signature J-curved conical brass saxophone body + upturned flared bell
    with s3d.facets(12):
        sax_body = s3d.material(
            s3d.loft(
                "sax_conical_body",
                s3d.at(s3d.circle(48), x=0, y=-10, z=172),
                s3d.at(s3d.circle(36), x=0, y=-10, z=410),
                s3d.at(s3d.circle(26), x=0, y=-10, z=640),
            ),
            *BRASS,
        )
        sax_bow = s3d.material(
            s3d.loft(
                "sax_bottom_bow",
                s3d.at(s3d.circle(46), x=0, y=-10, z=180),
                s3d.at(s3d.circle(54), x=0, y=-68, z=174),
                s3d.at(s3d.circle(58), x=0, y=-96, z=226),
            ),
            *BRASS,
        )
        sax_bell = s3d.material(
            s3d.loft(
                "sax_flared_bell",
                s3d.at(s3d.circle(58), x=0, y=-96, z=226),
                s3d.at(s3d.circle(78), x=0, y=-104, z=320),
                s3d.at(s3d.circle(124), x=0, y=-110, z=386),
            ),
            *BRASS,
        )
        parts.extend([sax_body, sax_bow, sax_bell])

    # Arched neck crook + matte-black mouthpiece (top at z=740)
    with s3d.facets(8):
        neck_crook = s3d.material(
            s3d.loft(
                "sax_neck_crook",
                s3d.at(s3d.circle(24), x=0, y=-10, z=636),
                s3d.at(s3d.circle(20), x=0, y=-54, z=708),
                s3d.at(s3d.circle(18), x=0, y=-106, z=724),
            ),
            *BRASS,
        )
        mouthpiece = s3d.at(
            s3d.material(s3d.cylinder("sax_mouthpiece", 22, 48), *MOUTHPIECE),
            x=0,
            y=-104,
            z=718,
            rx=76,
        )
        parts.extend([neck_crook, mouthpiece])

    # Proud brass key cups and pearl-white finger buttons along the spine
    with s3d.facets(6):
        for k_idx, kz in enumerate((330, 385, 440, 495, 550)):
            key_cup = s3d.at(
                s3d.material(s3d.cylinder(f"brass_key_cup_{k_idx}", 20, 14), *BRASS),
                x=0,
                y=-26,
                z=kz,
                rx=90,
            )
            pearl_btn = s3d.at(
                s3d.material(s3d.cylinder(f"pearl_button_{k_idx}", 14, 12), *PEARL),
                x=0,
                y=-32,
                z=kz,
                rx=90,
            )
            parts.extend([key_cup, pearl_btn])

    return s3d.assembly("inst_saxophone_alto", *parts)
