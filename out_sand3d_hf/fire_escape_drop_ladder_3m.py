"""Lower-storey counterweighted sliding dark steel fire-escape drop ladder (850x520x3200mm)."""
import sand3d as s3d

STEEL = ("steel", "#2B3036")
CAST = ("steel", "#454C54")


def build():
    # Fixed wall-mounted twin vertical steel guide channels (y=+140..+260)
    guide_l = s3d.at(s3d.material(s3d.box("guide_channel_l", 60, 120, 3200), *STEEL), x=-395, y=200, z=0)
    guide_r = s3d.at(s3d.material(s3d.box("guide_channel_r", 60, 120, 3200), *STEEL), x=395, y=200, z=0)

    # Wall mounting tie-bars spanning 850mm wide
    tie_b = s3d.at(s3d.material(s3d.box("wall_tie_bot", 730, 80, 60), *STEEL), x=0, y=220, z=100)
    tie_m = s3d.at(s3d.material(s3d.box("wall_tie_mid", 730, 80, 60), *STEEL), x=0, y=220, z=1600)
    tie_t = s3d.at(s3d.material(s3d.box("wall_tie_top", 730, 80, 60), *STEEL), x=0, y=220, z=3140)

    # Cast steel counterweight block
    counterweight = s3d.at(s3d.material(s3d.box("counterweight_block", 140, 100, 320), *CAST), x=295, y=200, z=2100)

    # Sliding 520mm wide 11-rung steel escape ladder (front at y=-260)
    rail_l = s3d.at(s3d.material(s3d.box("ladder_rail_l", 36, 400, 3000), *STEEL), x=-242, y=-60, z=100)
    rail_r = s3d.at(s3d.material(s3d.box("ladder_rail_r", 36, 400, 3000), *STEEL), x=242, y=-60, z=100)
    rungs = [
        s3d.at(s3d.material(s3d.box(f"ladder_rung_{i+1}", 448, 28, 28), *STEEL), x=0, y=-240, z=240 + i * 260)
        for i in range(11)
    ]
    ladder_leaf = s3d.group("fire_ladder_leaf", rail_l, rail_r, *rungs)
    s3d.joint(
        "fire_ladder_drop",
        ladder_leaf,
        on=s3d.bbox(guide_l, "+X-Y-Z"),
        kind="prismatic",
        axis="Z",
        range=(-1600, 0),
    )

    return s3d.assembly(
        "fire_escape_drop_ladder_3m",
        guide_l,
        guide_r,
        tie_b,
        tie_m,
        tie_t,
        counterweight,
        ladder_leaf,
    )
