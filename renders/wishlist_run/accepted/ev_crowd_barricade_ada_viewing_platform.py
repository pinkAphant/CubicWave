"""ADA accessible viewing platform with 1100 mm perimeter guardrails and sloped ramp."""
import sand3d as s3d

STEEL = ("steel", "#3C4248")
DECK = ("painted_metal", "#4C5A64")
ACCENT = ("painted_metal", "#E6B422")

W, D, H = 2400, 2200, 1380


def build():
    parts = []
    # Elevated modular deck riser (2400 x 1800 x 400 at y=+200)
    parts.append(s3d.at(s3d.material(s3d.box("platform_deck", 2400, 1800, 400), *DECK), y=200, z=0))
    # Sloped access ramp on front (-Y) rising from z=0 to z=400
    ramp = s3d.material(s3d.wedge("platform_ramp", 2400, 400, 400), *ACCENT)
    parts.append(s3d.at(ramp, y=-900, z=0))

    # 1100 mm perimeter guardrails on top of deck (z=400..1380)
    for side, rx in [("left", -1160), ("right", 1160)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"guardrail_{side}", 80, 1800, 980), *STEEL), x=rx, y=200, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("guardrail_back", 2240, 80, 980), *STEEL), y=1060, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("guardrail_front", 2240, 80, 980), *STEEL), y=-660, z=400))

    return s3d.assembly("ev_crowd_barricade_ada_viewing_platform", *parts)
