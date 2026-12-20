"""Rooftop industrial rusted water tower on braced steel legs."""
import sand3d as s3d

RUST = ("steel", "#8a432b")
SLATE = ("steel", "#4f565e")
DARK = ("steel", "#2f343a")

WIDTH = 1600
DEPTH = 1600
HEIGHT = 2400


def build():
    parts = []

    with s3d.facets(8):
        # Four braced steel legs at z=0..1200
        for idx, (lx, ly) in enumerate(((-560, -560), (560, -560), (-560, 560), (560, 560))):
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_leg_{idx+1}", 110, 110, 1200), *SLATE), x=lx, y=ly, z=0))

        # Cross-bracing struts
        parts.append(s3d.at(s3d.material(s3d.box("brace_front", 1120, 48, 48), *SLATE), y=-560, z=560))
        parts.append(s3d.at(s3d.material(s3d.box("brace_back", 1120, 48, 48), *SLATE), y=560, z=560))
        parts.append(s3d.at(s3d.material(s3d.box("brace_left", 48, 1120, 48), *SLATE), x=-560, z=560))
        parts.append(s3d.at(s3d.material(s3d.box("brace_right", 48, 1120, 48), *SLATE), x=560, z=560))

        # Platform deck at z=1200..1240
        parts.append(s3d.at(s3d.material(s3d.box("platform_deck", 1360, 1360, 40), *DARK), z=1200))

        # Octagonal rusted water tank at z=1240..2040
        tank = s3d.at(s3d.material(s3d.cylinder("water_tank", 1180, 800), *RUST), z=1240)
        parts.append(tank)

        # Slate conical cap at z=2040..2400
        cap = s3d.at(s3d.material(s3d.cone("tank_cap", 1260, 360, d2=80), *SLATE), z=2040)
        parts.append(cap)

    return s3d.assembly("roof_rust_water_tower", *parts)
