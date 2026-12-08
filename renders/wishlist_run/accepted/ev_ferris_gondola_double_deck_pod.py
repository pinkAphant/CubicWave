"""Two-tier observation gondola with spiral corner steps and open upper deck."""
import sand3d as s3d

BLUE = ("painted_metal", "#2B68A8")
GLASS = ("glass", "#9EC4D8")
STEEL = ("steel", "#343A40")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Suspension yoke seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("suspension_yoke", 120, 120, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_crossbar", 1400, 120, 120), *STEEL), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hanger_l", 80, 80, 420), *STEEL), x=-620, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("hanger_r", 80, 80, 420), *STEEL), x=620, z=240))

    # Lower cabin floor + upper deck floor
    parts.append(s3d.at(s3d.material(s3d.box("lower_floor", 1650, 1450, 120), *BLUE), z=660))
    parts.append(s3d.at(s3d.material(s3d.box("upper_deck_floor", 1650, 1450, 120), *BLUE), z=1420))

    # Lower glass window band
    parts.append(s3d.at(s3d.material(s3d.box("lower_glass_band", 1530, 1330, 640), *GLASS), z=780))

    # Four corner posts supporting upper deck
    for px in (-765, 765):
        for py in (-665, 665):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_post_{px}_{py}", 120, 120, 640), *BLUE), x=px, y=py, z=780))

    # Open upper deck guardrails
    parts.append(s3d.at(s3d.material(s3d.box("rail_front", 1650, 60, 60), *BRASS), y=-700, z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("rail_back", 1650, 60, 60), *BRASS), y=700, z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("rail_left", 60, 1450, 60), *BRASS), x=-795, z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("rail_right", 60, 1450, 60), *BRASS), x=795, z=1940))

    # Spiral corner steps connecting lower floor to upper deck
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"spiral_step_{i}", 320, 220, 40), *STEEL), x=620, y=-480 + i * 180, z=780 + i * 110))

    return s3d.assembly("ev_ferris_gondola_double_deck_pod", *parts)
