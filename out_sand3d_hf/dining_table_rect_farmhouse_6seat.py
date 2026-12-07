"""dining_table_rect_farmhouse_6seat: 1800x920x760 rectangular farmhouse pine table.

Four chunky turned pine corner legs (80x80x715) linked by recessed 90mm apron
rails (clear knee height 625mm) under a thick chamfered plank-grooved pine
tabletop (1800x920x45 at z=715..760) with 10mm breadboard end joints.
"""
import sand3d as s3d

W, D, H = 1800, 920, 760
PINE = ("pine", "#C59B65")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "table_body",
    "mass_kg": {"table_body": 42.0},
    "root_extras": {"propRole": "dining_table", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # four chunky chamfered pine corner legs 80x80x715
    legs = []
    for i, (x, y) in enumerate([(-820, -380), (820, -380), (-820, 380), (820, 380)]):
        leg = s3d.at(s3d.box(f"leg_{i+1}", 80, 80, 715), x=x, y=y, z=0)
        legs.append(s3d.material(s3d.chamfer(leg, 6, "all"), *PINE))

    # recessed apron rails: top at z=700, bottom z=615; ends buried in leg volumes
    body = s3d.material(
        s3d.at(s3d.box("apron_front", 1600, 40, 85), y=-380, z=615), *PINE)
    body = s3d.join(
        body,
        s3d.material(s3d.at(s3d.box("apron_back", 1600, 40, 85), y=380, z=615), *PINE),
        s3d.material(s3d.at(s3d.box("apron_left", 40, 800, 85), x=-820, z=615), *PINE),
        s3d.material(s3d.at(s3d.box("apron_right", 40, 800, 85), x=820, z=615), *PINE),
        # corner blocks tying aprons into the leg tops just under the top
        s3d.material(s3d.at(s3d.box("corner_block_fl", 76, 76, 12), x=-820, y=-380, z=700), *PINE),
        s3d.material(s3d.at(s3d.box("corner_block_fr", 76, 76, 12), x=820, y=-380, z=700), *PINE),
        s3d.material(s3d.at(s3d.box("corner_block_bl", 76, 76, 12), x=-820, y=380, z=700), *PINE),
        s3d.material(s3d.at(s3d.box("corner_block_br", 76, 76, 12), x=820, y=380, z=700), *PINE),
    )

    # thick chamfered pine tabletop 1800x920x45 at z=715..760
    top = s3d.at(s3d.box("table_top", 1800, 920, 45), z=715)
    top = s3d.chamfer(top, 6, "top")
    top = s3d.material(top, *PINE)

    # plank grooves along X + 10mm breadboard end joint grooves near each end
    for i, y in enumerate([-230, 0, 230]):
        top = s3d.cut(top,
                      s3d.at(s3d.box(f"plank_groove_{i+1}", 1600, 8, 8), y=y, z=752))
    for i, x in enumerate([-780, 780]):
        top = s3d.cut(top,
                      s3d.at(s3d.box(f"breadboard_groove_{i+1}", 10, 860, 8), x=x, z=748))

    return s3d.assembly("dining_table_rect_farmhouse_6seat", *legs, body, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_table_rect_farmhouse_6seat.glb")
