"""Stylized low-poly ringside judges scoring table with brass bell, laptops, and scorecards."""
import sand3d as s3d

FABRIC = ("fabric", "#1E2228")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#2A2E34")
SCREEN = ("light", "#48E89E")
PAPER = ("plastic", "#F4F6F8")

WIDTH = 2200
DEPTH = 780
HEIGHT = 780


def build():
    parts = []
    # 4 steel legs at z=0..720
    with s3d.facets(8):
        for lx in (-1020, 1020):
            for ly in (-310, 310):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"table_leg_{lx}_{ly}", 44, 720), *STEEL),
                        x=lx,
                        y=ly,
                        z=0,
                    )
                )

    # Skirted fabric tabletop at z=720..780
    top = s3d.at(
        s3d.material(s3d.box("scoring_tabletop", WIDTH, DEPTH, 60), *FABRIC),
        z=720,
    )
    parts.append(top)

    # Brass ring bell on left
    with s3d.facets(12):
        bell_base = s3d.at(
            s3d.material(s3d.cylinder("ring_bell_base", 140, 24), *BRASS),
            x=-820,
            y=0,
            z=780,
        )
        bell_dome = s3d.at(
            s3d.material(s3d.dome("ring_bell_dome", 120, 90), *BRASS),
            x=-820,
            y=0,
            z=804,
        )
        parts.extend([bell_base, bell_dome])

    # 3 laptops + 3 scorecard holders
    for idx, lx in enumerate((-260, 120, 500)):
        lap_base = s3d.at(
            s3d.material(s3d.box(f"laptop_base_{idx}", 280, 200, 18), *STEEL),
            x=lx,
            y=40,
            z=780,
        )
        lap_screen = s3d.at(
            s3d.material(s3d.box(f"laptop_screen_{idx}", 270, 18, 180), *SCREEN),
            x=lx,
            y=130,
            z=798,
            rx=-12,
        )
        card = s3d.at(
            s3d.material(s3d.box(f"scorecard_{idx}", 180, 240, 12), *PAPER),
            x=lx,
            y=-220,
            z=780,
        )
        parts.extend([lap_base, lap_screen, card])

    return s3d.assembly("ev_fitness_combat_judges_scoring_table", *parts)
