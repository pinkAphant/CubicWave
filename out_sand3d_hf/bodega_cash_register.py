"""Countertop electronic cash register (420x440x290mm) with cash_drawer_slide."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#2B2F34")
DRAWER_MAT = ("plastic", "#22252A")
CHROME = ("chrome", "#D4DBE0")
BEIGE = ("plastic", "#D5CEBE")
KEY_DARK = ("plastic", "#363A40")
PAPER = ("plastic", "#F4F2EC")
GREEN_LED = ("light", "#48F07C")


def build():
    cy = 10
    # Lower cash-box shell hollowed at front with s3d.cut
    shell_outer = s3d.box("cash_box_outer", 420, 420, 110)
    shell_cut = s3d.at(s3d.box("cash_box_cut", 380, 380, 84), x=0, y=-30, z=14)
    cash_box = s3d.at(s3d.material(s3d.cut(shell_outer, shell_cut), *CHARCOAL), x=0, y=cy, z=0)

    # Sliding 5-compartment bill-and-coin drawer + chrome key-lock boss
    dr_outer = s3d.box("cash_drawer_outer", 370, 360, 74)
    dr_cut = s3d.at(s3d.box("cash_drawer_cut", 342, 332, 66), x=0, y=0, z=14)
    dr_tray = s3d.at(s3d.material(s3d.cut(dr_outer, dr_cut), *DRAWER_MAT), x=0, y=cy - 10, z=18)
    dr_front = s3d.at(s3d.material(s3d.box("cash_drawer_front", 410, 20, 90), *CHARCOAL), x=0, y=cy - 216, z=10)
    with s3d.facets(10):
        key_boss = s3d.at(s3d.material(s3d.cylinder("chrome_key_lock", 24, 14), *CHROME), x=0, y=cy - 216, z=44, rx=90)

    dr_grp = s3d.group("cash_drawer_group", dr_tray, dr_front, key_boss)
    s3d.joint(
        "cash_drawer_slide",
        dr_grp,
        on=s3d.bbox(cash_box, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 260),
    )

    # Upper beige terminal housing + 4x4 keycaps + receipt roll + swivel display
    upper_body = s3d.at(s3d.material(s3d.chamfer(s3d.box("terminal_housing", 360, 300, 106), 6), *BEIGE), x=0, y=cy + 40, z=110)
    parts = [cash_box, dr_grp, upper_body]

    for r in range(4):
        for c in range(4):
            kx = -120 + c * 42
            ky = cy - 45 + r * 36
            key = s3d.at(s3d.material(s3d.box(f"keycap_{r}_{c}", 22, 22, 14), *KEY_DARK), x=kx, y=ky, z=212)
            parts.append(key)

    receipt_roll = s3d.at(s3d.material(s3d.box("receipt_paper_roll", 68, 54, 40), *PAPER), x=110, y=cy + 65, z=210)
    disp_pillar = s3d.at(s3d.material(s3d.box("display_pillar", 32, 32, 40), *CHARCOAL), x=-80, y=cy + 120, z=210)
    disp_box = s3d.at(s3d.material(s3d.box("customer_display_box", 150, 50, 50), *CHARCOAL), x=-80, y=cy + 120, z=240)
    disp_led = s3d.at(s3d.material(s3d.box("display_green_readout", 120, 12, 30), *GREEN_LED), x=-80, y=cy + 94, z=250)
    parts.extend([receipt_roll, disp_pillar, disp_box, disp_led])

    return s3d.assembly("bodega_cash_register", *parts)
