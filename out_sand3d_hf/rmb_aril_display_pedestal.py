"""Gallery display pedestal with marble plinth, walnut column, glass vitrine case, and halved rambutan sculpture."""
import sand3d as s3d

MARBLE = ("marble", "#EAE5DC")
WALNUT = ("walnut", "#5A3822")
BRASS = ("brass", "#D6AA44")
GLASS = ("glass", "#DDF2F8")
CRIMSON = ("painted_metal", "#B81D3A")
PEARL = ("ceramic", "#F7F3EA")


def build():
    parts = []
    # Marble stepped base seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("marble_plinth", 440, 440, 80), *MARBLE), z=0)
    column = s3d.at(s3d.material(s3d.box("walnut_column", 320, 320, 820), *WALNUT), z=80)
    deck = s3d.at(s3d.material(s3d.box("vitrine_deck", 380, 380, 36), *BRASS), z=900)
    parts.extend([plinth, column, deck])

    # Halved rambutan sculpture on mount disc (embedded 8mm into deck so z=928 != z=936)
    with s3d.facets(12):
        mount_disc = s3d.at(s3d.material(s3d.cylinder("brass_mount_disc", 140, 24), *BRASS), z=928)
        cup_raw = s3d.at(s3d.cylinder("rambutan_rind_cup", 190, 110), z=952)
        rind_cup = s3d.material(s3d.shell(cup_raw, 20, open="+Z"), *CRIMSON)
        aril = s3d.at(s3d.material(s3d.sphere("pearly_aril_core", 130), *PEARL), z=972)
        seed = s3d.at(s3d.material(s3d.sphere("walnut_seed_core", 56), *WALNUT), z=1082)
        parts.extend([mount_disc, rind_cup, aril, seed])

        for i, (sx, sy) in enumerate([(-85, 0), (85, 0), (0, -85), (0, 85)]):
            spike = s3d.at(
                s3d.material(s3d.cone(f"rind_spike_{i}", 24, 48, d2=10), *CRIMSON),
                x=sx,
                y=sy,
                z=1062,
            )
            parts.append(spike)

    # Glass vitrine hood (open -Z)
    vitrine_raw = s3d.at(s3d.box("vitrine_glass_hood", 350, 350, 280), z=936)
    vitrine = s3d.material(s3d.shell(vitrine_raw, 10, open="-Z"), *GLASS)
    parts.append(vitrine)

    return s3d.assembly("rmb_aril_display_pedestal", *parts)
