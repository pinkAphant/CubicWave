"""Twin-rotor Wankel rotary engine with peanut housings and intake plenum."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
IRON = ("steel", "#383C42")
BLUE = ("painted_metal", "#2E5888")
DARK = ("steel", "#22252A")

WIDTH = 520
DEPTH = 560
HEIGHT = 620


def build():
    parts = []
    # Compact lower sump & iron mounting plates at z=0
    sump = s3d.at(s3d.material(s3d.box("engine_sump", 340, 420, 90), *DARK), z=0)
    plate_bot = s3d.at(s3d.material(s3d.box("iron_plate_bot", 420, 480, 36), *IRON), z=90)
    plate_mid = s3d.at(s3d.material(s3d.box("iron_plate_mid", 420, 480, 36), *IRON), z=240)
    parts.extend([sump, plate_bot, plate_mid])

    # Twin peanut-shaped aluminium rotor housings (z=126..460)
    for side, hx in [("left", -115), ("right", 115)]:
        housing = s3d.at(
            s3d.material(s3d.box(f"rotary_housing_{side}", 210, 360, 334), *ALU),
            x=hx,
            z=126,
        )
        parts.append(housing)

    # Top intake plenum & upper iron cover (z=460..620)
    top_cover = s3d.at(s3d.material(s3d.box("iron_top_cover", 420, 480, 40), *IRON), z=460)
    plenum = s3d.at(s3d.material(s3d.box("intake_plenum", 320, 260, 120), *BLUE), z=500)
    parts.extend([top_cover, plenum])

    # Front eccentric pulley & snout (y=-280..-240)
    with s3d.facets(12):
        pulley = s3d.at(
            s3d.material(s3d.cylinder("crank_pulley", 140, 40), *DARK),
            x=0,
            y=-240,
            z=180,
            rx=90,
        )
        parts.append(pulley)

    return s3d.assembly("engine_wankel_rotary_twin", *parts)
