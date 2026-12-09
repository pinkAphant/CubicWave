"""Tabletop walnut brass-pinned bagatelle game board seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
BRASS = ("brass", "#C49C42")
FELT = ("velvet", "#1F5E38")


def build():
    parts = []
    # Outer walnut frame (440 x 760 x 140)
    bot_rail = s3d.at(s3d.material(s3d.box("frame_bottom", 440, 760, 24), *WALNUT), z=0)
    top_rail = s3d.at(s3d.material(s3d.box("frame_top", 440, 760, 24), *WALNUT), z=116)
    parts.extend([bot_rail, top_rail])
    for sx in (-208, 208):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 24, 712, 92), *WALNUT), x=sx, z=24))

    # Green felt playfield
    parts.append(s3d.at(s3d.material(s3d.box("felt_playfield", 392, 712, 16), *FELT), z=24))

    # Brass pins (6x6x24)
    with s3d.facets(6):
        for py in (-180, -60, 60, 180):
            for px in (-120, -40, 40, 120):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"pin_{px}_{py}", 12, 24), *BRASS), x=px, y=py, z=40))

    # Brass plunger knob on right side
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plunger_knob", 36, 48), *BRASS), x=220, y=-280, z=60, ry=90))

    return s3d.assembly("game_bar_bagatelle_pin", *parts)
