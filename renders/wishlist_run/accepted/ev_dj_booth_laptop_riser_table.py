"""Stylized low-poly DJ laptop riser table with cantilevered riser and headphone hook."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#22262C")
ALU = ("aluminium", "#B8C0C8")
RUBBER = ("rubber", "#1E2024")
SCREEN = ("light", "#48E5FF")


def build():
    parts = []
    # Four folding tubular legs seated at z=0
    with s3d.facets(8):
        for lx in (-620, 620):
            for ly in (-280, 280):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"desk_leg_{lx}_{ly}", 36, 860), *DARK_METAL),
                        x=lx,
                        y=ly,
                        z=0,
                    )
                )

    # Main desk top (1350 x 680 x 40 at z=860..900)
    desk_top = s3d.at(
        s3d.material(s3d.box("desk_top", 1350, 680, 40), *DARK_METAL),
        z=860,
    )
    parts.append(desk_top)

    # Cantilevered aluminium laptop riser on rear-left
    riser_post = s3d.at(
        s3d.material(s3d.box("riser_post", 40, 40, 110), *ALU),
        x=-420,
        y=220,
        z=900,
    )
    riser_shelf = s3d.at(
        s3d.material(s3d.box("riser_shelf", 360, 220, 20), *ALU),
        x=-420,
        y=160,
        z=1010,
    )
    parts.extend([riser_post, riser_shelf])

    # Open laptop resting on riser shelf
    laptop_base = s3d.at(
        s3d.material(s3d.box("laptop_base", 300, 210, 16), *RUBBER),
        x=-420,
        y=150,
        z=1030,
    )
    laptop_screen = s3d.at(
        s3d.material(s3d.box("laptop_screen", 290, 16, 190), *SCREEN),
        x=-420,
        y=250,
        z=1046,
        rx=-12,
    )
    parts.extend([laptop_base, laptop_screen])

    # Side headphone hook arm + rubber hook
    hook_arm = s3d.at(
        s3d.material(s3d.box("headphone_hook_arm", 24, 120, 24), *ALU),
        x=660,
        y=-220,
        z=820,
    )
    hook_tip = s3d.at(
        s3d.material(s3d.box("headphone_hook_tip", 24, 24, 56), *RUBBER),
        x=660,
        y=-270,
        z=820,
    )
    parts.extend([hook_arm, hook_tip])

    return s3d.assembly("ev_dj_booth_laptop_riser_table", *parts)
