"""diner_espresso_machine_2group - 740x540x520 mm commercial 2-group cafe espresso machine."""
import sand3d as s3d

W, D, H = 740, 540, 520
CHROME = ("chrome", "#D8E0E6")
RED = ("painted_metal", "#A62626")
STEEL = ("brushed_steel", "#C4CCD2")
BLACK = ("plastic", "#1E2024")
BRASS = ("brass", "#D6A84A")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # drip tray deck z=0..80 with recessed grate
    tray = _b("drip_tray_body", W, D, 80, STEEL, z=0)
    tray_cav = _b("tray_cavity_tool", W - 120, D - 120, 30, STEEL, z=50)
    p.append(s3d.cut(tray, tray_cav))
    for i in range(6):
        p.append(_b(f"grate_slot_{i}", W - 140, 14, 26, ("painted_metal", "#2C3036"),
                    y=-140 + i * 56, z=47))

    # stepped boiler body: red lower band, chrome upper
    p.append(_b("boiler_red_band", W - 40, D - 40, 150, RED, z=80))
    p.append(_b("boiler_chrome_upper", W - 60, D - 60, 190, CHROME, z=230))
    p.append(_b("boiler_top_cap", W - 100, D - 100, 40, CHROME, z=420))

    with s3d.facets(12):
        for sx, tag in ((-1, "l"), (1, "r")):
            # grouphead cylinders along Y at front (rx=90: span [y-h, y])
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"grouphead_{tag}", 90, 110), *CHROME),
                x=sx * 170, y=-145, z=190, rx=90))
            # portafilter head + angled handle
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"portafilter_head_{tag}", 70, 50), *BLACK),
                x=sx * 170, y=-215, z=150, rx=90))
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"portafilter_handle_{tag}", 30, 40), *BLACK),
                x=sx * 170, y=-228, z=160, rx=125))
        # twin pressure dials protruding from upper front face
        for sx, tag in ((-1, "l"), (1, "r")):
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"dial_bezel_{tag}", 76, 20), *BRASS),
                x=sx * 150, y=-240, z=360, rx=90))
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"dial_face_{tag}", 60, 8), *BLACK),
                x=sx * 150, y=-260, z=360, rx=90))
        # twin steam wands with rubber sleeves
        for sx, tag in ((-1, "l"), (1, "r")):
            wand = s3d.wire(f"steam_wand_{tag}", [
                (sx * 300, -60, 300), (sx * 330, -140, 240),
                (sx * 330, -200, 170)], 22)
            p.append(s3d.material(wand, *BRASS))
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"steam_grip_{tag}", 34, 60), *BLACK),
                x=sx * 330, y=-200, z=170, rx=55))
        # raised cup-warmer gallery rail z=460..520
        for sx, tag in ((-1, "l"), (1, "r")):
            p.append(s3d.at(s3d.material(
                s3d.cylinder(f"warmer_post_{tag}", 20, 60), *CHROME),
                x=sx * (W / 2 - 100), z=460))
        cross = s3d.at(s3d.material(
            s3d.cylinder("cup_rail_cross", 20, W - 200), *CHROME),
            y=0, z=510, ry=90, x=-(W - 200) // 2)
        p.append(cross)
    return s3d.assembly("diner_espresso_machine_2group", *p)
