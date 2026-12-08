"""Faceted translucent glass DJ podium with magenta LED strips and steel plinth."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
GLASS = ("glass", "#B8E8FF")
MAGENTA = ("light", "#FF38B8")

WIDTH = 1450
DEPTH = 720
HEIGHT = 1140


def build():
    parts = []
    # Brushed steel plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("steel_plinth", WIDTH, DEPTH, 120), *STEEL), z=0)
    parts.append(plinth)

    # Faceted translucent glass podium body (12-gon)
    with s3d.facets(12):
        podium_body = s3d.at(
            s3d.material(s3d.cylinder("glass_podium_body", 620, 880), *GLASS),
            z=120,
        )
        parts.append(podium_body)

        # Glowing magenta LED strips on the podium body
        for idx, lz in enumerate((260, 520, 780)):
            strip = s3d.at(
                s3d.material(s3d.cylinder(f"magenta_led_strip_{idx}", 640, 24), *MAGENTA),
                z=lz,
            )
            parts.append(strip)

    # Angled glass top deck reaching z=1140
    top_deck = s3d.at(
        s3d.material(s3d.box("glass_top_deck", 720, 520, 140), *GLASS),
        z=1000,
    )
    parts.append(top_deck)

    return s3d.assembly("ev_dj_booth_glowing_acrylic_podium", *parts)
