"""wall_shoji_sliding_door — walkthrough doorframe with twin prismatic sliding shoji leaves.

Envelope: 3000 x 260 x 3000 mm (X in [-1500, +1500], Y in [-160, +100], Z in [0, 3000]).
Center 1800 x 2100 walkthrough opening is unobstructed; two multi-material shoji leaves
sit in Y in [-154, -104] and slide outward 0..560 mm along -X/+X on prismatic joints.
"""
import sand3d as s3d

HINOKI = ("walnut", "#2b221e")
TRACK = ("walnut", "#1d1714")
PAPER = ("light", "#ffe7b3")

PIECE_META = {
    "mass_kg": {"shoji_slide_l": 16.0, "shoji_slide_r": 16.0},
    "no_collider": ["track_floor"],
}


def shoji_leaf(side, w=898, h=2080, t=50):
    """Build one shoji door leaf centered at X=0, Y=0, base Z=0."""
    stile_w = 70
    inner_w = w - 2 * stile_w

    frame = s3d.material(
        s3d.at(s3d.box(f"frame_{side}", stile_w, t, h), x=-(w / 2 - stile_w / 2)),
        *HINOKI,
    )
    frame = s3d.join(
        frame,
        s3d.material(
            s3d.at(s3d.box("stile_r", stile_w, t, h), x=+(w / 2 - stile_w / 2)),
            *HINOKI,
        ),
    )
    # Rails and kick panel recessed 2 mm inside stile depth to prevent co-planar seams
    frame = s3d.join(
        frame,
        s3d.material(s3d.at(s3d.box("rail_b", inner_w, 46, 120), z=0), *HINOKI),
        s3d.material(s3d.at(s3d.box("rail_mid", inner_w, 42, 60), z=540), *HINOKI),
        s3d.material(s3d.at(s3d.box("rail_t", inner_w, 46, 90), z=1990), *HINOKI),
        s3d.material(s3d.at(s3d.box("kick", inner_w, 24, 420), z=120), *HINOKI),
    )
    # Kumiko lattice on front half (Y in [-22, 0] / [-19, -3]), clear of paper (Y in [+3, +17])
    for mx in (-190, 0, 190):
        frame = s3d.join(
            frame,
            s3d.material(
                s3d.at(s3d.box("muntin", 22, 22, 1390), x=mx, y=-11, z=600),
                *HINOKI,
            ),
        )
    for bz in (820, 1050, 1280, 1510, 1740):
        frame = s3d.join(
            frame,
            s3d.material(
                s3d.at(s3d.box("kumiko_bar", inner_w, 16, 20), y=-11, z=bz),
                *HINOKI,
            ),
        )

    paper = s3d.material(
        s3d.at(s3d.box(f"paper_{side}", inner_w, 14, 1390), y=10, z=600),
        *PAPER,
        emission=0.7,
    )
    return s3d.group(f"door_{side}", frame, paper)


def build():
    left = s3d.material(
        s3d.at(s3d.box("panel_left", 600, 200, 3000), x=-1200), *HINOKI
    )
    right = s3d.material(
        s3d.at(s3d.box("panel_right", 600, 200, 3000), x=+1200), *HINOKI
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", 1800, 200, 900), z=2100), *HINOKI
    )
    track_hood = s3d.material(
        s3d.at(s3d.box("track_hood", 3000, 60, 100), y=-130, z=2100), *TRACK
    )
    track_floor = s3d.material(
        s3d.at(s3d.box("track_floor", 3000, 60, 20), y=-130, z=0), *TRACK
    )

    door_l = s3d.at(shoji_leaf("l"), x=-451, y=-129, z=20)
    door_r = s3d.at(shoji_leaf("r"), x=+451, y=-129, z=20)

    s3d.joint(
        "shoji_slide_l",
        door_l,
        on=s3d.bbox(left, "+X-Z"),
        kind="prismatic",
        axis="-X",
        range=(0, 560),
    )
    s3d.joint(
        "shoji_slide_r",
        door_r,
        on=s3d.bbox(right, "-X-Z"),
        kind="prismatic",
        axis="X",
        range=(0, 560),
    )

    return s3d.assembly(
        "wall_shoji_sliding_door",
        left,
        right,
        lintel,
        track_hood,
        track_floor,
        door_l,
        door_r,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_shoji_sliding_door_3x3.glb")
