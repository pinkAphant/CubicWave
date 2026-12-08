"""Carved copal-wood winged jaguar alebrije seated at z=0."""
import sand3d as s3d

TEAL = ("painted_metal", "#228A84")
MAGENTA = ("painted_metal", "#E0287A")
GOLD = ("painted_metal", "#E8B838")
BLACK = ("painted_metal", "#1E2025")


def build():
    parts = []
    # Four tucked front paws at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            paw = s3d.at(
                s3d.material(s3d.box(f"jaguar_paw_{sx}_{sy}", 68, 96, 56), *TEAL),
                x=sx * 68,
                y=-170,
                z=0,
            )
            parts.append(paw)

    # Plump seated jaguar body (y=-180..+180)
    body = s3d.at(
        s3d.material(s3d.box("jaguar_body", 240, 360, 220), *TEAL),
        y=0,
        z=48,
    )
    parts.append(body)

    # Magenta dotted spots on flanks
    for sx in (-1, 1):
        for sy in (-100, 0, 100):
            spot = s3d.at(
                s3d.material(s3d.box(f"jaguar_spot_{sx}_{sy}", 16, 48, 48), *MAGENTA),
                x=sx * 120,
                y=sy,
                z=140,
            )
            parts.append(spot)

    # Head + snout + ears + gold eyes
    head = s3d.at(
        s3d.material(s3d.box("jaguar_head", 170, 150, 140), *TEAL),
        y=-190,
        z=240,
    )
    snout = s3d.at(
        s3d.material(s3d.box("jaguar_snout", 110, 60, 64), *MAGENTA),
        y=-280,
        z=260,
    )
    parts.extend([head, snout])

    for sx in (-1, 1):
        ear = s3d.at(
            s3d.material(s3d.box(f"jaguar_ear_{sx}", 44, 36, 56), *MAGENTA),
            x=sx * 56,
            y=-150,
            z=370,
        )
        eye = s3d.at(
            s3d.material(s3d.box(f"jaguar_eye_{sx}", 24, 16, 24), *GOLD),
            x=sx * 44,
            y=-266,
            z=320,
        )
        parts.extend([ear, eye])

    # Spread bat wings (total width 420 mm)
    for sx in (-1, 1):
        wing = s3d.at(
            s3d.material(s3d.box(f"jaguar_wing_{sx}", 90, 220, 260), *MAGENTA),
            x=sx * 165,
            y=40,
            z=120,
            ry=sx * 18,
        )
        parts.append(wing)

    # Curled tail along +Y (total depth 680 mm)
    tail = s3d.at(
        s3d.material(s3d.box("jaguar_tail", 56, 320, 56), *TEAL),
        x=100,
        y=320,
        z=48,
    )
    tail_tip = s3d.at(
        s3d.material(s3d.box("jaguar_tail_tip", 64, 64, 96), *MAGENTA),
        x=100,
        y=460,
        z=48,
    )
    parts.extend([tail, tail_tip])

    return s3d.assembly("wf_ddlm_alebrije_winged_jaguar", *parts)
