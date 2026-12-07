"""Beach-shack upright surfboard display rack in pine holding two watermelon-painted surfboards with crimson decks and seed inlays."""
import sand3d as s3d

PINE = ("pine", "#C89B62")
RIND_DARK = ("painted_metal", "#1F5E2E")
FLESH_RED = ("glossy_plastic", "#E83B4E")
SEED = ("glossy_plastic", "#231B18")


def build():
    parts = []
    base_l = s3d.at(s3d.material(s3d.box("rack_skid_left", 70, 560, 48), *PINE), x=-320, y=0, z=0)
    base_r = s3d.at(s3d.material(s3d.box("rack_skid_right", 70, 560, 48), *PINE), x=320, y=0, z=0)
    cross_f = s3d.at(s3d.material(s3d.box("rack_cross_front", 710, 64, 48), *PINE), x=0, y=-220, z=48)
    cross_b = s3d.at(s3d.material(s3d.box("rack_cross_back", 710, 64, 48), *PINE), x=0, y=220, z=48)
    cradle = s3d.at(s3d.material(s3d.box("rack_base_cradle", 710, 160, 48), *PINE), x=0, y=40, z=48)
    parts.extend([base_l, base_r, cross_f, cross_b, cradle])

    for i, px in enumerate([-320, 0, 320]):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_upright_{i}", 56, 56, 988), *PINE), x=px, y=180, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_arm_{i}", 56, 360, 48), *PINE), x=px, y=20, z=860))

    with s3d.facets(10):
        for i, bx in enumerate([-160, 160]):
            board_rail = s3d.at(s3d.material(s3d.extrude(f"surfboard_rail_{i}", s3d.ellipse(240, 44), 1460), *RIND_DARK), x=bx, y=40, z=96)
            board_deck = s3d.at(s3d.material(s3d.extrude(f"surfboard_deck_{i}", s3d.ellipse(190, 54), 1320), *FLESH_RED), x=bx, y=40, z=166)
            parts.extend([board_rail, board_deck])
            for j, sz in enumerate([480, 740, 1000]):
                parts.append(s3d.at(s3d.material(s3d.box(f"board_{i}_seed_{j}", 20, 64, 34), *SEED), x=bx + (28 if j % 2 == 0 else -28), y=40, z=sz))

    return s3d.assembly("wml_surfboard_rack", *parts)
