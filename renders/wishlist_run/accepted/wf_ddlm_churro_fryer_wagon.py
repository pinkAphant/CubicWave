"""Fiesta churro fryer wagon with oil vat, churro rack, and sugar shelf."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D95F18")
STEEL = ("brushed_steel", "#C4CCD2")
DARK = ("painted_metal", "#24282C")
RUBBER = ("rubber", "#1E2024")
SUGAR = ("glass", "#F2EFE6")

WIDTH = 1350
DEPTH = 760
HEIGHT = 1950


def build():
    parts = []
    # 4 casters at z=0..120 (rx=90 centers Z at z=60)
    with s3d.facets(8):
        for wx in (-560, 560):
            for wy in (-280, 280):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", 120, 48), *RUBBER),
                    x=wx,
                    y=wy,
                    z=60,
                    rx=90,
                )
                parts.append(wheel)

    # Lower orange cart body (z=120..820) hollowed with cut
    cart_outer = s3d.at(
        s3d.material(s3d.box("churro_cart_body", WIDTH, DEPTH, 700), *ORANGE),
        z=120,
    )
    cart_cav = s3d.at(
        s3d.box("churro_cart_cavity", WIDTH - 60, DEPTH - 60, 640),
        z=180,
    )
    cart_body = s3d.cut(cart_outer, cart_cav)
    parts.append(cart_body)

    # Brushed steel oil vat recessed into top (z=820..960)
    vat_outer = s3d.at(
        s3d.material(s3d.box("steel_oil_vat", 560, 480, 140), *STEEL),
        x=-320,
        z=820,
    )
    vat_cav = s3d.at(
        s3d.box("steel_oil_vat_cavity", 500, 420, 120),
        x=-320,
        z=860,
    )
    oil_vat = s3d.cut(vat_outer, vat_cav)
    parts.append(oil_vat)

    # Extruded churro rack on right (z=820..1120)
    rack_base = s3d.at(
        s3d.material(s3d.box("churro_rack_base", 420, 420, 40), *DARK),
        x=380,
        z=820,
    )
    rack_post_l = s3d.at(
        s3d.material(s3d.box("churro_rack_post_l", 30, 30, 260), *DARK),
        x=200,
        y=180,
        z=860,
    )
    rack_post_r = s3d.at(
        s3d.material(s3d.box("churro_rack_post_r", 30, 30, 260), *DARK),
        x=560,
        y=180,
        z=860,
    )
    rack_bar = s3d.at(
        s3d.material(s3d.box("churro_rack_top_bar", 420, 30, 30), *DARK),
        x=380,
        y=180,
        z=1090,
    )
    parts.extend([rack_base, rack_post_l, rack_post_r, rack_bar])

    # Sugar-jar shelf on rear left (z=820..1240)
    shelf = s3d.at(
        s3d.material(s3d.box("sugar_jar_shelf", 360, 220, 30), *ORANGE),
        x=-440,
        y=220,
        z=820,
    )
    with s3d.facets(8):
        sugar_jar = s3d.at(
            s3d.material(s3d.cylinder("sugar_jar", 140, 220), *SUGAR),
            x=-440,
            y=220,
            z=850,
        )
        parts.extend([shelf, sugar_jar])

    # Tall rear awning canopy (z=820..1950)
    for px in (-620, 620):
        post = s3d.at(
            s3d.material(s3d.box(f"awning_post_{px}", 40, 40, 1130), *DARK),
            x=px,
            y=320,
            z=820,
        )
        parts.append(post)

    canopy = s3d.at(
        s3d.material(s3d.box("awning_canopy", WIDTH, DEPTH, 60), *ORANGE),
        z=1890,
    )
    parts.append(canopy)

    return s3d.assembly("wf_ddlm_churro_fryer_wagon", *parts)
