"""Mid-century walnut DJ console with 6 vinyl cubbies, twin turntables, and rotary mixer."""
import sand3d as s3d

WALNUT = ("walnut", "#6A4224")
DARK = ("painted_metal", "#22252A")
STEEL = ("brushed_steel", "#B8C0C8")
BRASS = ("brass", "#D6A84C")
RUBBER = ("rubber", "#1E2024")
VINYL = ("plastic", "#14161A")
RED = ("plastic", "#C83828")

W, D, H = 1800, 620, 1020


def build():
    parts = []
    # 4 tapered-look walnut legs (z=0..320)
    for lx in (-820, 820):
        for ly in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 64, 64, 320), *WALNUT), x=lx, y=ly, z=0))

    # Lower open vinyl crate shelf (z=320..640) with 6 cubby dividers
    crate_floor = s3d.at(s3d.material(s3d.box("crate_floor", W, D, 32), *WALNUT), z=320)
    crate_back = s3d.at(s3d.material(s3d.box("crate_back", W, 28, 288), *WALNUT), y=296, z=352)
    parts.extend([crate_floor, crate_back])
    for dx in (-886, -530, -176, 176, 530, 886):
        parts.append(s3d.at(s3d.material(s3d.box(f"cubby_div_{dx}", 28, D - 28, 288), *WALNUT), x=dx, y=-14, z=352))

    # Main console body (z=640..940)
    body = s3d.at(s3d.material(s3d.box("console_body", W, D, 300), *WALNUT), z=640)
    # Recessed turntable wells carved from top
    well_l = s3d.at(s3d.box("well_cut_l", 420, 420, 40), x=-560, z=910)
    well_r = s3d.at(s3d.box("well_cut_r", 420, 420, 40), x=-80, z=910)
    body = s3d.cut(body, well_l, well_r)
    parts.append(body)

    # Twin turntable platters & tonearms inside wells
    with s3d.facets(12):
        for side, tx in [("l", -560), ("r", -80)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"platter_{side}", 340, 24), *STEEL), x=tx, y=0, z=910))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vinyl_{side}", 300, 12), *VINYL), x=tx, y=0, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spindle_{side}", 24, 36), *BRASS), x=tx, y=0, z=946))
            parts.append(s3d.at(s3d.material(s3d.box(f"tonearm_{side}", 18, 220, 18), *STEEL), x=tx + 170, y=60, z=950))

    # Central rotary mixer deck (z=940..1020)
    mixer = s3d.at(s3d.material(s3d.box("rotary_mixer", 460, 480, 80), *DARK), x=520, z=940)
    parts.append(mixer)
    with s3d.facets(8):
        for mx in (380, 520, 660):
            for my in (-120, 0, 120):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{mx}_{my}", 44, 32), *BRASS), x=mx, y=my, z=1020))

    return s3d.assembly("ev_dj_booth_vinyl_crate_console", *parts)
