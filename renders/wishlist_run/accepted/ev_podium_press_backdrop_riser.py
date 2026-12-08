"""Stylized low-poly press backdrop riser with step-and-repeat wall and 3 mics."""
import sand3d as s3d

FABRIC = ("fabric", "#24282E")
STEEL = ("steel", "#C4CCD4")
DARK = ("painted_metal", "#1E2228")
ACCENT = ("painted_metal", "#38B6FF")


def build():
    parts = []
    # Carpeted interview riser (2600 x 1200 x 220)
    riser = s3d.at(s3d.material(s3d.box("press_riser_deck", 2600, 1200, 220), *FABRIC), z=0)
    parts.append(riser)

    # Steel step-and-repeat backdrop wall (2600 x 120 x 2130 at y=+540, z=220..2350)
    backdrop = s3d.at(s3d.material(s3d.box("step_repeat_wall", 2600, 120, 2130), *STEEL), y=540, z=220)
    parts.append(backdrop)

    # 3 podium mics on stands
    with s3d.facets(8):
        for i, mx in enumerate((-750, 0, 750)):
            mic_base = s3d.at(s3d.material(s3d.cylinder(f"mic_base_{i}", 140, 30), *DARK), x=mx, y=-250, z=220)
            mic_stem = s3d.at(s3d.material(s3d.cylinder(f"mic_stem_{i}", 24, 420), *DARK), x=mx, y=-250, z=250)
            mic_head = s3d.at(s3d.material(s3d.cylinder(f"mic_head_{i}", 64, 110), *ACCENT), x=mx, y=-250, z=670)
            parts.extend([mic_base, mic_stem, mic_head])

    return s3d.assembly("ev_podium_press_backdrop_riser", *parts)
