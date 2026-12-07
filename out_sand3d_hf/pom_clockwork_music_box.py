"""Inlaid walnut and crimson-velvet clockwork music box with hinged lid, brass pin cylinder, and steel acoustic comb."""
import sand3d as s3d

WALNUT = ("walnut", "#58341F")
CRIMSON = ("velvet", "#8D182B")
BRASS = ("brass", "#D6A84C")
STEEL = ("brushed_steel", "#B8C0C8")

WIDTH = 280
DEPTH = 200
HEIGHT = 150


def build():
    parts = []
    # Four brass ball feet (28 x 28 x 20) at z=0..20
    with s3d.facets(8):
        for fx in (-110, 110):
            for fy in (-70, 70):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"box_foot_{fx}_{fy}", 28, 20), *BRASS),
                        x=fx,
                        y=fy,
                        z=0,
                    )
                )

    # Carved walnut lower chest with open cavity at z=20..110
    chest_outer = s3d.at(
        s3d.material(s3d.box("music_box_chest", WIDTH, DEPTH, 90), *WALNUT),
        z=20,
    )
    chest_cut = s3d.at(
        s3d.box("chest_cavity_cut", WIDTH - 36, DEPTH - 36, 70),
        z=48,
    )
    chest = s3d.cut(chest_outer, chest_cut)
    parts.append(chest)

    # Crimson velvet lining floor inside cavity at z=48..58
    parts.append(
        s3d.at(
            s3d.material(s3d.box("velvet_liner", WIDTH - 44, DEPTH - 44, 10), *CRIMSON),
            z=48,
        )
    )

    # Brass clockwork cylinder & steel acoustic comb inside cavity
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("clockwork_drum", 38, 120), *BRASS),
                x=-30,
                y=20,
                z=70,
                ry=90,
            )
        )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("steel_comb_plate", 120, 44, 14), *STEEL),
            x=-30,
            y=-36,
            z=58,
        )
    )
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("winding_key_shaft", 18, 36), *BRASS),
                x=WIDTH // 2 - 4,
                y=0,
                z=65,
                ry=90,
            )
        )

    # Hinged inlaid walnut lid at z=110..150
    lid_panel = s3d.at(
        s3d.material(s3d.box("music_box_lid", WIDTH - 12, DEPTH - 12, 32), *WALNUT),
        z=110,
    )
    lid_inlay = s3d.at(
        s3d.material(s3d.box("lid_brass_inlay", 160, 100, 10), *BRASS),
        z=142,
    )
    lid_grp = s3d.group("music_box_lid_grp", lid_panel, lid_inlay)
    parts.append(
        s3d.joint(
            "music_box_lid_hinge",
            lid_grp,
            on=s3d.bbox(chest, "+Y+Z"),
            kind="revolute",
            axis="X",
            range=(0, 95),
        )
    )

    return s3d.assembly("pom_clockwork_music_box", *parts)
