"""Vintage brass wedding card birdcage with domed finial roof and hinged door."""
import sand3d as s3d

BRASS = ("brass", "#D4A23E")
FABRIC = ("fabric", "#F4F0EA")

WIDTH = 320
DEPTH = 320
HEIGHT = 560


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal base plinth seated at z=0
        base_plinth = s3d.at(
            s3d.material(s3d.cylinder("cage_base_plinth", 320, 24), *BRASS),
            z=0,
        )
        parts.append(base_plinth)

        # 8 vertical brass corner bars (d=16) from z=24 to z=320
        for i in range(8):
            bx = int(round(152 * __import__("math").cos(__import__("math").radians(22.5 + i * 45))))
            by = int(round(152 * __import__("math").sin(__import__("math").radians(22.5 + i * 45))))
            bar = s3d.at(
                s3d.material(s3d.cylinder(f"cage_bar_{i}", 16, 296), *BRASS),
                x=bx,
                y=by,
                z=24,
            )
            parts.append(bar)

        # Top octagonal ring at z=320..344
        top_ring = s3d.at(
            s3d.material(s3d.cylinder("cage_top_ring", 320, 24), *BRASS),
            z=320,
        )
        parts.append(top_ring)

        # Domed finial roof (z=344..560)
        dome = s3d.at(
            s3d.material(s3d.dome("cage_dome_roof", 300, 180), *BRASS),
            z=344,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("cage_finial", 36), *BRASS),
            z=524,
        )
        parts.extend([dome, finial])

    # Hinged card door on front (-Y)
    door_frame = s3d.at(
        s3d.material(s3d.box("cage_door_frame", 120, 16, 280), *BRASS),
        y=-152,
        z=24,
    )
    door_bars = []
    for dx in (-36, 0, 36):
        bar = s3d.at(
            s3d.material(s3d.box(f"cage_door_bar_{dx}", 12, 12, 280), *BRASS),
            x=dx,
            y=-152,
            z=24,
        )
        door_bars.append(bar)
    door_group = s3d.group("cage_door_group", door_frame, *door_bars)
    s3d.joint(
        "cage_door_hinge",
        door_group,
        on=s3d.bbox(base_plinth, "-X-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )
    parts.append(door_group)

    # Fabric envelopes inside
    with s3d.facets(4):
        for i, (ex, ey) in enumerate(((-45, -25), (45, -25), (0, 45))):
            env = s3d.at(
                s3d.material(s3d.box(f"fabric_envelope_{i}", 72, 48, 24), *FABRIC),
                x=ex,
                y=ey,
                z=24,
            )
            parts.append(env)

    return s3d.assembly("sd_card_birdcage_ornate_brass_dome", *parts)
