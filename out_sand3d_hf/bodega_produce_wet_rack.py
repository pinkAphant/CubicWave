"""Wall-backed refrigerated leafy-greens produce wet rack with 3 decks and mirror canopy."""
import sand3d as s3d

GREEN_METAL = ("painted_metal", "#2E593F")
BRUSHED = ("brushed_steel", "#C8D0D8")
DECK_BLACK = ("plastic", "#24282C")
LEAF_DARK = ("leaf", "#3D8B40")
LEAF_LIGHT = ("leaf", "#68B048")
MIRROR = ("glass", "#C8DCE4")
WARM_LIGHT = ("light", "#FFF4DC")

W, D, H = 1800, 860, 2050


def build():
    parts = []
    # Open-front green painted_metal base carcass (z=0..380) + back wall (z=380..1860) + side cheeks
    base = s3d.at(s3d.material(s3d.box("wet_rack_base", 1800, 840, 380), *GREEN_METAL), x=0, y=10, z=0)
    trim_rail = s3d.at(s3d.material(s3d.box("front_bumper_trim", 1792, 24, 48), *BRUSHED), x=0, y=-418, z=336)
    back_wall = s3d.at(s3d.material(s3d.box("rack_back_wall", 1792, 80, 1480), *GREEN_METAL), x=0, y=390, z=380)
    side_l = s3d.at(s3d.material(s3d.box("rack_side_cheek_left", 48, 852, 1480), *GREEN_METAL), x=-876, y=0, z=380)
    side_r = s3d.at(s3d.material(s3d.box("rack_side_cheek_right", 48, 852, 1480), *GREEN_METAL), x=876, y=0, z=380)
    parts.extend([base, trim_rail, back_wall, side_l, side_r])

    # 3 angled slatted plastic display decks filled with chunky green leaf clusters
    for d_i, (dz, dy) in enumerate(((420, -20), (800, 30), (1180, 80))):
        deck = s3d.at(
            s3d.material(s3d.box(f"display_deck_{d_i+1}", 1720, 620, 28), *DECK_BLACK),
            x=0, y=dy, z=dz, rx=-14,
        )
        parts.append(deck)
        for p_i in range(5):
            px = -640 + p_i * 320
            mat = LEAF_DARK if (p_i + d_i) % 2 == 0 else LEAF_LIGHT
            leaf = s3d.at(
                s3d.material(s3d.box(f"produce_cluster_{d_i+1}_{p_i+1}", 240, 420, 96), *mat),
                x=px, y=dy - 20, z=dz + 30, rx=-14,
            )
            parts.append(leaf)

    # Angled overhanging mirror-glass reflection canopy (z=1780..2050) + warm light mist bar
    canopy_top = s3d.at(s3d.material(s3d.box("canopy_roof_header", 1800, 836, 190), *GREEN_METAL), x=0, y=12, z=1860)
    mirror_pane = s3d.at(
        s3d.material(s3d.box("mirror_reflection_canopy", 1700, 460, 18), *MIRROR),
        x=0, y=-110, z=1800, rx=22,
    )
    mist_light = s3d.at(
        s3d.material(s3d.box("warm_mist_light_bar", 1680, 56, 24), *WARM_LIGHT),
        x=0, y=-340, z=1840,
    )
    parts.extend([canopy_top, mirror_pane, mist_light])

    return s3d.assembly("bodega_produce_wet_rack", *parts)
