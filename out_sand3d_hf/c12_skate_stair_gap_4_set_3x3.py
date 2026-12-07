"""c12_skate_stair_gap_4_set_3x3: street-plaza 4-step stair with center rail and side ledges."""
import sand3d as s3d

CONCRETE = ("concrete", "#d4d0c5")
STEEL = ("steel", "#454c54")


def build():
    slab = s3d.material(
        s3d.at(s3d.box("plaza_slab", 3000, 3000, 200), z=0), *CONCRETE)
    deck = s3d.material(
        s3d.at(s3d.box("upper_deck", 3000, 900, 596), y=1050, z=200), *CONCRETE)

    steps = []
    for k in range(4):
        steps.append(s3d.material(
            s3d.at(s3d.box(f"step_{k}", 2100 - 8 * k, 320, 150 * (k + 1) + 12 - 2 * k),
                   y=-450 + 300 * k, z=188 + 2 * k),
            *CONCRETE))

    ledge_l = s3d.material(
        s3d.at(s3d.box("curb_ledge_left", 440, 2400, 404), x=-1275, y=0, z=196), *CONCRETE)
    ledge_r = s3d.material(
        s3d.at(s3d.box("curb_ledge_right", 440, 2400, 404), x=1275, y=0, z=196), *CONCRETE)

    with s3d.facets(12):
        rail = s3d.material(
            s3d.at(s3d.cylinder("center_handrail", 55, 1487), y=-50, z=650, rx=-70.3), *STEEL)
        stanchions = [
            s3d.material(s3d.at(s3d.cylinder(f"stanchion_{i}", 40, h), y=py, z=pz), *STEEL)
            for i, (py, pz, h) in enumerate([(1050, 790, 234), (-250, 490, 70), (-550, 340, 113)])
        ]

    guard_posts = [
        s3d.material(s3d.at(s3d.box(f"guard_post_{i}", 50, 50, 650), x=px, y=1425, z=790), *STEEL)
        for i, px in enumerate((-1000, 1000))
    ]
    guard_top = s3d.material(
        s3d.at(s3d.box("guard_top_rail", 2100, 55, 50), y=1425, z=1430), *STEEL)
    guard_mid = s3d.material(
        s3d.at(s3d.box("guard_mid_rail", 2100, 30, 30), y=1425, z=1100), *STEEL)

    return s3d.assembly(
        "c12_skate_stair_gap_4_set_3x3",
        slab, deck, *steps, ledge_l, ledge_r, rail, *stanchions,
        *guard_posts, guard_top, guard_mid)
